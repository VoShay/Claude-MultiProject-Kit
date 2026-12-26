#!/usr/bin/env python3
"""Join a run board's tabs into one page, index.html, in the same folder.

    python -X utf8 build_board.py <board folder>
    python -X utf8 build_board.py --check <tab file>     look for faults in one tab, write nothing

The folder holds board.txt and one .md file for each tab. board.txt:

    title: Night run board
    description: Two to four plain sentences on what the page is.
    tabs:
    decision-board
    settled
    fonts
    changes

A line "closed: December 26, 2026" above "tabs:" marks every tab as a closed run's.
The tabs stand on the page in that order. A tab file that isn't listed goes at the
end, and the script says so. README.md is never a tab.

A tab file opens with "# <name>" and, on line 2, "Updated 10:40 AM, December 24, 2026, by <writer>".
After that: ## and ### headings, paragraphs, bullets, numbered lists, tables,
**bold**, *italic*, `code`, [text](https://...) and [text](#other-tab).

Anything else stops the build with the file and the line, and index.html stays as it was.
Exit code: 0 built, 1 a fault in the files, 2 wrong use. Standard library only.
"""
import datetime as dt
import html
import re
import sys
from pathlib import Path

MONTHS = ("january february march april may june july august "
          "september october november december").split()
SLACK = dt.timedelta(minutes=2)
LIST = {"ul": re.compile(r"[-*] +(.+)"), "ol": re.compile(r"(\d+)\. +(.+)")}


class Fault(Exception):
    def __init__(self, path, line, text):
        super().__init__(f"{path.name}:{line}: {text}")


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig").splitlines()
    except UnicodeDecodeError:
        raise Fault(path, 1, "this file isn't UTF-8 text") from None


def settings(folder):
    path = folder / "board.txt"
    if not path.is_file():
        raise Fault(path, 1, "missing: it holds the page's title, description and tabs")
    found, tabs, in_tabs = {}, [], False
    for n, line in enumerate(read(path), 1):
        line = line.strip()
        if not line:
            continue
        if in_tabs:
            if re.match(r"(title|description|closed):", line):
                raise Fault(path, n, "this line goes above tabs:")
            name = line.removesuffix(".md")
            if name in tabs:
                raise Fault(path, n, f"the tab {name} is listed twice")
            if not (folder / f"{name}.md").is_file():
                raise Fault(path, n, f"there is no tab file {name}.md")
            tabs.append(name)
        elif line == "tabs:":
            in_tabs = True
        elif (m := re.fullmatch(r"(title|description|closed): *(.+)", line)):
            found[m[1]] = m[2]
        else:
            raise Fault(path, n, "expected title:, description: or tabs:")
    for key in ("title", "description"):
        if key not in found:
            raise Fault(path, 1, f"no {key}: line")
    if len(found["description"]) > 600:
        raise Fault(path, 1, "the description is over 600 characters")
    return found["title"], found["description"], found.get("closed"), tabs


def check_time(path, line, now):
    """Line 2 must give a time and a date that aren't ahead of the clock."""
    clock = re.search(r"\b(\d{1,2}):(\d\d)(?: ?([AP])M)?\b", line, re.I)
    day = re.search(rf"\b({'|'.join(MONTHS)}) (\d{{1,2}})(?:, (\d{{4}}))?\b", line, re.I)
    if not (line.startswith("Updated ") and clock and day and re.search(r"\bby \S", line)):
        raise Fault(path, 2, 'expected "Updated <time>, <month day, year>, by <writer>"')
    hour = int(clock[1])
    if clock[3]:
        if not 1 <= hour <= 12:
            raise Fault(path, 2, "that time doesn't exist")
        hour = hour % 12 + (12 if clock[3].upper() == "P" else 0)
    try:
        when = dt.datetime(int(day[3] or now.year), MONTHS.index(day[1].lower()) + 1,
                           int(day[2]), hour, int(clock[2]))
    except ValueError:
        raise Fault(path, 2, "that time or date doesn't exist") from None
    if not day[3] and when - now > dt.timedelta(days=300):
        return  # no year given, and written before New Year
    if when > now + SLACK:
        raise Fault(path, 2, f"this time is ahead of the clock ({now:%Y-%m-%d %H:%M}): "
                             "take it from the clock, not from memory")


class Tab:
    def __init__(self, path, keys, now):
        self.path, self.key, self.keys = path, path.stem, keys
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", self.key):
            raise Fault(path, 1, "a tab file's name takes small letters, digits and hyphens only")
        self.lines = read(path)
        if not self.lines or not re.match(r"# +\S", self.lines[0]):
            raise Fault(path, 1, 'no title: the first line must be "# <name of the tab>"')
        self.name = self.lines[0][1:].strip()
        self.when = self.lines[1].strip() if len(self.lines) > 1 else ""
        check_time(path, self.when, now)
        self.html = self.body(2)

    def inline(self, text, n):
        codes = []

        def keep(m):
            codes.append(f"<code>{html.escape(m[1])}</code>")
            return f"\0{len(codes) - 1}\0"

        def link(m):
            label, target = m[1], m[2]
            if target.startswith("#"):
                if self.keys is not None and html.unescape(target[1:]) not in self.keys:
                    raise Fault(self.path, n, f"there is no tab {target}")
            elif not re.fullmatch(r"https://\S+", target):
                raise Fault(self.path, n, f"a link goes to https:// or to #<tab>, not to {target}")
            return f'<a href="{target}">{label}</a>'

        text = re.sub(r"`([^`]+)`", keep, text.replace("\0", ""))
        text = html.escape(text, quote=True)
        text = re.sub(r"\[([^\]]+)\]\(([^)]*)\)", link, text)
        # Markup only between the tags, so that * or ** in an address stays as it is.
        parts = re.split(r"(<a [^>]*>)", text)
        text = "".join(p if p.startswith("<a ") else re.sub(
            r"(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>",
            re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)) for p in parts)
        return re.sub(r"\0(\d+)\0", lambda m: codes[int(m[1])], text)

    def body(self, i):
        out, lines = [], self.lines
        while i < len(lines):
            line, n = lines[i], i + 1
            if not line.strip():
                i += 1
            elif (m := re.match(r"(#{2,3}) +(.+)", line)):
                level = len(m[1])
                out.append(f"<h{level}>{self.inline(m[2], n)}</h{level}>")
                i += 1
            elif line.startswith("|"):
                block, i = self.table(i)
                out.append(block)
            elif (tag := next((t for t, p in LIST.items() if p.match(line)), None)):
                block, i = self.list(i, tag)
                out.append(block)
            else:
                self.plain(i)
                words = [line.strip()]
                i += 1
                while i < len(lines) and lines[i].strip() and not self.starts_block(lines[i]):
                    self.plain(i)
                    words.append(lines[i].strip())
                    i += 1
                out.append(f"<p>{self.inline(' '.join(words), n)}</p>")
        return "\n".join(out)

    @staticmethod
    def starts_block(line):
        return line.startswith(("|", "#")) or any(p.match(line) for p in LIST.values())

    def plain(self, i):
        """Stop at a form that this script would print as raw signs."""
        line = self.lines[i]
        for pattern, what in ((r"#", "only ## and ### headings below the title"),
                              (r"\s*(```|~~~)", "no code blocks"),
                              (r"\s*>", "no quote blocks"),
                              (r"\s+([-*]|\d+\.) ", "no list inside a list"),
                              (r"\s+\|", "a table starts at the edge of the line"),
                              (r"\s*([-*_])( *\1){2,}\s*$", "no dividing lines"),
                              (r"\s*!\[", "no pictures")):
            if re.match(pattern, line):
                raise Fault(self.path, i + 1, what)

    def list(self, i, tag):
        items, first, lines = [], i, self.lines
        while i < len(lines) and (m := LIST[tag].match(lines[i])):
            words, n = [m[m.lastindex].strip()], i + 1
            i += 1
            while i < len(lines) and re.match(r"\s+\S", lines[i]):
                self.plain(i)
                words.append(lines[i].strip())
                i += 1
            items.append(f"<li>{self.inline(' '.join(words), n)}</li>")
        start = int(LIST["ol"].match(lines[first])[1]) if tag == "ol" else 1
        at = f' start="{start}"' if start != 1 else ""
        return f"<{tag}{at}>{''.join(items)}</{tag}>", i

    def table(self, i):
        first, rows = i, []
        while i < len(self.lines) and self.lines[i].startswith("|"):
            line = self.lines[i].strip()
            if not re.search(r"(?<!\\)\|$", line[1:]):
                raise Fault(self.path, i + 1, "a table row ends with |")
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line[1:-1])]
            if rows and len(cells) != len(rows[0]):
                raise Fault(self.path, i + 1, f"this row has {len(cells)} cells and the table's "
                                              f"first row {len(rows[0])} (a | inside a cell is written \\|)")
            rows.append(cells)
            i += 1
        if len(rows) < 2 or not all(re.fullmatch(r":?-+:?", c) for c in rows[1]):
            raise Fault(self.path, first + 1, "a table's second row is |---|---|")
        head = "".join(f"<th>{self.inline(c, first + 1)}</th>" for c in rows[0])
        label = [html.escape(re.sub(r"[*`]", "", c), quote=True) for c in rows[0]]
        out = []
        for k, row in enumerate(rows[2:], first + 3):
            out.append("<tr>" + "".join(f'<td data-l="{h}">{self.inline(c, k)}</td>'
                                        for h, c in zip(label, row)) + "</tr>")
        wide = ' class="wide"' if len(rows[0]) > 3 else ""
        return (f"<table{wide}><thead><tr>{head}</tr></thead>"
                f"<tbody>{''.join(out)}</tbody></table>"), i


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@</title>
<meta name="claude:search" content="@ABOUT@">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#16181a);--ink:light-dark(#16181a,#eceef0);--mute:light-dark(#555c63,#a8b0b8);--line:light-dark(#d3d7db,#3a4046)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 system-ui,sans-serif;overflow-x:clip;overflow-wrap:break-word}
nav{position:sticky;top:0;z-index:1;background:var(--bg);border-bottom:2px solid var(--line);display:flex;flex-wrap:wrap;gap:6px;padding:8px 16px}
nav a{flex:none;padding:0 12px;font-size:17px;line-height:44px;border-radius:6px;color:var(--ink);text-decoration:none;font-weight:600}
nav a[aria-selected=true]{background:var(--ink);color:var(--bg)}
a:focus-visible{outline:3px solid var(--mute);outline-offset:2px}
main{max-width:820px;margin:0 auto;padding:20px 16px 60px}a{color:inherit}
h1{font-size:34px;line-height:1.1;margin:0}h2{font-size:25px;line-height:1.2;margin:36px 0 8px}h3{font-size:20px;line-height:1.3;margin:26px 0 6px}
p,ul,ol{margin:10px 0}ul,ol{padding-left:1.4em}li{margin:7px 0}.when{color:var(--mute);font-size:16px;margin:4px 0 18px}.closed{font-weight:700}
code{font-size:.9em;overflow-wrap:anywhere}
table{width:100%;border-collapse:collapse;margin:12px 0}th,td{text-align:left;vertical-align:top;padding:9px 12px 9px 0;border-bottom:1px solid var(--line)}th{font-size:16px;color:var(--mute);font-weight:600}
@media(max-width:600px){nav{flex-wrap:nowrap;overflow-x:auto;padding:6px 10px;gap:2px}nav a{padding:0 10px;font-size:16px}table{font-size:17px}
.wide thead{display:none}.wide tr{display:block;border-bottom:1px solid var(--line);padding:8px 0}.wide td{display:block;border:0;padding:1px 0}.wide td:first-child{font-weight:700}.wide td:empty{display:none}.wide td:not(:first-child)::before{content:attr(data-l) ": ";color:var(--mute)}}
</style></head><body>
<nav role="tablist" aria-label="Tabs">@NAV@</nav>
<main>@TABS@</main>
<script>{
const tabs=[...document.querySelectorAll('nav a')];
const show=()=>{const k=location.hash.slice(1),on=tabs.find(a=>a.hash.slice(1)===k)||tabs[0];
for(const a of tabs){a.setAttribute('aria-selected',a===on);document.getElementById('p-'+a.hash.slice(1)).hidden=a!==on}
const nav=on.parentNode;nav.scrollLeft=on.offsetLeft-(nav.clientWidth-on.offsetWidth)/2;scrollTo(0,0)};
addEventListener('hashchange',show);show();
}</script></body></html>
"""


def build(folder, now=None):
    """Return the names of the tabs and of those not listed; write index.html."""
    now = now or dt.datetime.now()
    title, about, closed, listed = settings(folder)
    files = {p.stem: p for p in sorted(folder.glob("*.md")) if p.name.lower() != "readme.md"}
    extra = [k for k in files if k not in listed]
    order = listed + extra
    if not order:
        raise Fault(folder / "board.txt", 1, "no tabs")
    tabs = [Tab(files[k], order, now) for k in order]
    esc = lambda s: html.escape(s, quote=True)
    note = f'<p class="closed">This run closed on {esc(closed)}.</p>' if closed else ""
    parts = {
        "TITLE": esc(title), "ABOUT": esc(about),
        "NAV": "".join(f'<a role="tab" id="tab-{t.key}" aria-controls="p-{t.key}" '
                       f'href="#{t.key}">{esc(t.name)}</a>' for t in tabs),
        "TABS": "\n".join(f'<section role="tabpanel" id="p-{t.key}" aria-labelledby="tab-{t.key}">'
                          f'<h1>{esc(t.name)}</h1><p class="when">{esc(t.when)}</p>{note}\n{t.html}</section>'
                          for t in tabs)}
    page = re.sub(r"@(TITLE|ABOUT|NAV|TABS)@", lambda m: parts[m[1]], PAGE)
    (folder / "index.html").write_text(page, encoding="utf-8", newline="\n")
    return order, extra


def main(argv):
    if len(argv) == 2 and argv[0] == "--check" and Path(argv[1]).is_file():
        try:
            Tab(Path(argv[1]), None, dt.datetime.now())
        except Fault as fault:
            print(f"Fault. {fault}", file=sys.stderr)
            return 1
        print("No fault found (links to other tabs not checked)")
        return 0
    if len(argv) != 1 or not Path(argv[0]).is_dir():
        print("usage: build_board.py <board folder>, or --check <tab file>", file=sys.stderr)
        return 2
    folder = Path(argv[0]).resolve()
    try:
        order, extra = build(folder)
    except Fault as fault:
        print(f"Not built. {fault}", file=sys.stderr)
        return 1
    print(f"Built {folder / 'index.html'}: {len(order)} tabs ({', '.join(order)})")
    if extra:
        print(f"Not listed in board.txt, put at the end: {', '.join(extra)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
