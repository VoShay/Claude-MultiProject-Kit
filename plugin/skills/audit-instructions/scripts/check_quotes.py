"""Check that each quote of a review sheet stands in the file that the sheet names for it.

  python -I -X utf8 check_quotes.py <sheet> --root <project root> [--also <file or folder> ...] [--exclude <folder or file> ...]

Reads the quotes in "..." after **Where:** or **Against:**, and those of a finding on one line (a list item that
opens with [high], [medium] or [low]) with the indented lines under it. Quotes in any other place are only counted. What follows **Change:**, **Change, made:** or the like is new wording: it is
counted, not checked. It lists the quotes that no file holds, those that stand in another file than the one named
before them, and what it couldn't check: quotes under four words, quotation marks that don't pair, and findings
with no quote it could read. It ends with exit code 1 when a quote is missing or stands in another file, and
when no quote was checked at all (it then says NOT CHECKED).
Spaces, line breaks, capitals, underscores and Markdown marks are ignored, so INPUT_A and inputa count as the same: look
at names of files, settings and variables yourself; "..." inside a
quote splits it. It reads every text file under the root, but never opens or lists what --exclude names.
A name without its folder, such as a bare CLAUDE.md, fits every file of that name, so a quote from another
one of them passes: write the path. A name with spaces that fits no file is read from its last word on.
Reads only.
"""
import argparse, os, re, sys
from pathlib import Path

SKIP = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}
TEXT = {'.md', '.txt', '.py', '.ps1', '.json', '.yml', '.yaml', '.toml', '.sh', '.js', '.ts', '.html', '.css', '.csv'}
NAME = re.compile(r'[\w.~:/\\-]*[\w-]\.(?:md|txt|py|ps1|json|ya?ml|toml|sh|js|ts|html|css|csv)\b(?:\.txt\b)?')

LABEL = re.compile(r'(?=\*\*(?:Where|Against|Change\b[^*:]{0,40})(?::\*\*|\*\*:))')
LEVEL = r'\**\[(?:high|medium|low)\b[^\]]*\]'
ONE_LINE = re.compile(r'\s*(?:[-*+]|\d+[.)])\s+(?:\d+[.)]\s+)?' + LEVEL, re.I)     # a whole finding in a list item
HEADED = re.compile(r'#+\s.*?' + LEVEL, re.I)                                     # a finding with lines of its own

def pieces(sheet):
    """(line number, text, kind) of each part of the sheet that can hold quotes; kind: 'old', 'new', 'unread', 'finding' or 'end'."""
    lines = sheet.splitlines(); i = 0
    while i < len(lines):
        at, line = i + 1, lines[i]; i += 1
        one = bool(ONE_LINE.match(line))
        if one or HEADED.match(line): yield at, '', 'finding'
        elif re.match(r'#+\s', line): yield at, '', 'end'
        while one and i < len(lines) and re.match(r'\s+\S', lines[i]) and not ONE_LINE.match(lines[i]):   # its wrapped lines and bullets
            line += ' ' + lines[i].strip(); i += 1
        for seg in LABEL.split(line):
            if LABEL.match(seg) and seg.startswith('**Change'): yield at, seg, 'new'
            elif one or re.match(r'\*\*(?:Where|Against)(?::|\*\*:)', seg): yield at, seg, 'old'
            else: yield at, seg, 'unread'

def plain(s):
    s = s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2026', '...')
    return re.sub(r'\s+', ' ', re.sub(r'[*_`\\]', '', s)).strip().lower()

def quotes(text):
    """(start, end, words) of each outermost quote, and whether every mark found its partner."""
    out, depth, start, opened = [], 0, 0, False
    for i, ch in enumerate(text):
        if ch not in '"\u201c\u201d': opened = False; continue
        before, after = text[i - 1:i], text[i + 1:i + 2]
        if ch == '"':
            can_open = (not before or before in ' \t([{/\u2014*`' or opened) and bool(after) and after not in ' \t'
            can_close = bool(before) and before not in ' \t' and not opened and (not after or after in ' \t.,;:!?)]}/\u2014*`"\u201d')
            opens = can_open and not (can_close and depth) if can_open or can_close else depth == 0
        else: opens = ch == '\u201c'
        if opens:
            if depth == 0: start = i
            depth += 1
        elif depth:
            depth -= 1
            if depth == 0: out.append((start, i, text[start + 1:i]))
        else: return out, False
        opened = opens
    return out, depth == 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('sheet'); ap.add_argument('--root', required=True)
    ap.add_argument('--also', nargs='*', default=[]); ap.add_argument('--exclude', nargs='*', default=[])
    a = ap.parse_args(); root = Path(a.root).resolve(); sheet = Path(a.sheet).resolve()
    norm = lambda p: os.path.normcase(str(p))
    closed = []
    for x in a.exclude:
        p = (root / x).resolve()                    # an absolute path stays as it is
        if not p.exists(): sys.exit(f'--exclude {x}: no such file or folder ({p}). Nothing was read.')
        closed.append(norm(p))
    def shut(p):
        p = norm(p); return any(p == c or p.startswith(c.rstrip(os.sep) + os.sep) for c in closed)
    texts = {}                                      # path as shown -> its words
    for place in [root, *(Path(x).resolve() for x in a.also)]:
        if not place.exists(): sys.exit(f'{place}: no such file or folder. Nothing was checked.')
        if shut(place): continue
        walk = [(str(place.parent), [], [place.name])] if place.is_file() else os.walk(place)
        for d, dirs, files in walk:
            dirs[:] = [x for x in dirs if x not in SKIP and not shut(Path(d) / x)]
            for f in files:
                p = Path(d) / f
                if p.suffix.lower() in TEXT and p != sheet and not shut(p) and p.stat().st_size < 2_000_000:
                    texts[p.as_posix()] = plain(p.read_text(encoding='utf-8', errors='replace'))
    low = {p: p.lower() for p in texts}
    def named(before):
        """The files that the words before a quote name; and the names that fit none."""
        hit, lost = [], []
        for m in NAME.finditer(before):
            name, words = m[0], before[:m.start()].split(' ')
            if words[-1] == '':                     # a name may hold spaces: take in the words before it, if a file fits
                for k in range(max(0, len(words) - 13), len(words) - 1):
                    longer = (' '.join(words[k:]).lstrip('`"\'([*') + name).replace('\\', '/').removeprefix('./')
                    end = '/' + longer.lower()
                    if any(low[p].endswith((end, end + '.txt')) or low[p] == end[1:] for p in texts): name = longer; break
            parts = [x for x in name.replace('\\', '/').lower().split('/') if x not in ('', '.', '..', '~')]
            fit = []
            for k in range(len(parts)):             # the longest end of the name that fits
                end = '/' + '/'.join(parts[k:]); fit = [p for p in texts if low[p].endswith((end, end + '.txt'))]
                if fit: break
            if fit: hit += fit
            else: lost.append(name)
        for name in re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)+', NAME.sub(' ', before.lower())):   # a skill, by its name
            hit += [p for p in texts if low[p].endswith((f'/{name}/skill.md', f'/{name}/skill.md.txt'))]
        return hit, lost
    short = lambda p: p[len(root.as_posix()) + 1:] if p.startswith(root.as_posix() + '/') else p
    n = bad = new = 0; unread = []; brief, unnamed, silent, open_at = [], {}, [], None
    for i, seg, kind in pieces(sheet.read_text(encoding='utf-8-sig')):
        if kind in ('finding', 'end'):
            if open_at: silent.append(str(open_at))
            open_at = i if kind == 'finding' else None
            continue
        if kind in ('new', 'unread') and not quotes(seg)[1]:
            print(f'line {i}: the quotation marks don\'t pair, so some quote here is not counted: {seg[:100].strip()}')
        if kind == 'new': new += len(quotes(seg)[0]); continue
        if kind == 'unread':
            unread += [str(i) for _, _, q in quotes(seg)[0] if len(plain(q).split()) > 3]; continue
        found, paired = quotes(seg); at, files, lost = 0, [], []
        if not paired: print(f'line {i}: the quotation marks don\'t pair, so some quote here is not checked: {seg[:100].strip()}')
        for start, end, q in found:
            before = seg[at:start]; hit, gone = named(before); at = end + 1
            # '"..." and "..."': the second quote is from the same file as the first
            if hit or gone or not re.fullmatch(r'[\s,;&*]*(?:and|or|then)?[\s,;*]*', before): files, lost = hit, gone
            for part in re.split(r'\.\.\.|\u2026', q):
                part = plain(part).strip(' .,;:')
                if not part: continue
                open_at = None
                if len(part.split()) < 4: brief.append(f'line {i}: "{part}"'); continue
                n += 1; where = [p for p in texts if part in texts[p]]
                if not where: bad += 1; print(f'line {i}: not found: "{part[:140]}"')
                elif files and not set(files) & set(where):
                    bad += 1; print(f'line {i}: not in {short(files[0])}, but in {", ".join(map(short, where[:3]))}: "{part[:100]}"')
                elif not files:
                    unnamed.setdefault((', '.join(lost) or 'no file name', ', '.join(map(short, where[:3])) + (' and others' if len(where) > 3 else '')), []).append(str(i))
    if open_at: silent.append(str(open_at))
    if unnamed: print('Found, but the file named before it was not recognized. Is it the one you mean?')
    for (said, stands), at in unnamed.items(): print(f'  {said}: stands in {stands} (line {", ".join(dict.fromkeys(at))})')
    if brief: print('Under four words, not checked; look yourself: ' + '; '.join(brief))
    if new: print(f'After **Change:**, taken as new wording and not checked: {new}. Compare any old words there yourself.')
    if silent: print(f'Findings with no quote that could be read: {len(silent)} (line {", ".join(silent)}). Look yourself.')
    if unread: print(f'Quotes in other places of the sheet, not checked: {len(unread)} (line {", ".join(dict.fromkeys(unread))}). Is one of them a finding in another form?')
    if not n:
        print('NOT CHECKED: no quote of four words or more was read, so this is no pass. Quotes are read after **Where:** or '
              '**Against:**, and in list items that open with [high], [medium] or [low].')
        return 1
    print(f'{n} quotes checked, {bad} not found or in another file')
    return 1 if bad else 0

if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='replace')
    sys.exit(main())
