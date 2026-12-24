"""Print what the user typed in each session of a staged run, from the transcripts.

Usage: python -X utf8 typed_messages.py <project's transcript folder> <run's folder>

<project's transcript folder> is ~/.claude/projects/<project>. A session belongs to the run when its first
message names the run's folder, written as in the opening message (design/<run>). So the staging sessions are
listed too, and so is any other session that was opened on the run; the line above each one shows how it opened.
What the user typed while a session was working is stored apart from the rest, and is marked "(while it worked)".
Prints nothing under a session the user never typed in.
A run whose sessions stood in several projects: once for each project's folder. A session that was opened before
the run had a folder (its planning session, often) isn't found: read that one by hand.
A line that can't be read (cut off while the session was writing, or damaged) is named with its number: what the user
typed may stand in it, so look before the session is archived.
Exits 1 if no session of the run is found, or if a line of one couldn't be read.
"""
import glob
import json
import os
import re
import sys


def plain(content):
    if isinstance(content, str):
        return content
    return "\n".join(x.get("text", "") for x in content or [] if isinstance(x, dict) and x.get("type") == "text")


def clean(t):
    return re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S).strip()


def kind(holder):
    origin = holder.get("origin")
    return origin.get("kind") if isinstance(origin, dict) else origin


def read(path):
    """The first message, what the user typed: (time, mark, text), in the file's order, and the numbers of unreadable lines."""
    first, typed, cut = "", [], []
    with open(path, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                e = json.loads(line)
            except ValueError:
                cut.append(n)  # cut off while the session was writing, or damaged
                continue
            a = e.get("attachment") or {}
            if e.get("type") == "user":
                t = plain((e.get("message") or {}).get("content", ""))
                first = first or t
                if kind(e) == "human" and clean(t):
                    typed.append((e.get("timestamp", ""), "", clean(t)))
            elif a.get("type") == "queued_command" and a.get("commandMode") == "prompt":
                t = clean(plain(a.get("prompt", "")))
                if t and kind(a) in ("human", None) and not t.startswith("<side-sessions-event"):
                    mark = "(while it worked) " if kind(a) else "(while it worked, sender not recorded) "
                    typed.append((e.get("timestamp", ""), mark, t))
    return first, typed, cut


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    folder = re.escape(sys.argv[2].replace("\\", "/").strip("/")) + r"(?![\w-])"
    found = total = unread = others = 0
    for path in sorted(glob.glob(os.path.join(sys.argv[1], "*.jsonl")), key=os.path.getmtime):
        first, typed, cut = read(path)
        if not re.search(folder, first.replace("\\", "/")):
            others += bool(cut)
            continue
        found += 1
        total += len(typed)
        said = clean(first)
        if said.startswith("Background (from") and "\n\n" in said:
            said = said.split("\n\n", 1)[1]  # what the app puts before the message itself
        opened = re.search(r"You are (?:the )?(?:staging )?session[^.\n]*", said, re.I)
        opening = " ".join((opened[0] if opened else said).split())[:100]
        print(f"== {os.path.basename(path)[:8]}, typed here: {len(typed)}. Opened: {opening}")
        for when, mark, t in typed:
            print(f"{when[:16]}Z | {mark}{t}")
        if cut:
            unread += len(cut)
            print(f"   NOT READ: line {', '.join(map(str, cut))} of {path}. Something the user typed may stand there.")
    print(f"{found} sessions of {sys.argv[2]}, {total} messages typed" + (f", {unread} lines NOT READ" if unread else ""))
    if others:
        print(f"{others} other sessions here have lines that couldn't be read; if one of them belongs to the run, it is missing above")
    return 0 if found and not unread else 1


if __name__ == "__main__":
    sys.exit(main())
