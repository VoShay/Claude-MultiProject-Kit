"""Print what the user typed in each sub session of a staged run, from the transcripts.

Usage: python -X utf8 typed_messages.py <project's transcript folder> <run's folder>

<project's transcript folder> is ~/.claude/projects/<project>. A sub session is one whose first message
opens "You are Session <letter>" and names the run's folder, written as in the opening message (design/<run>).
Prints nothing under a session the user never typed in.
Exits 1 if no session of the run is found.
"""
import glob
import json
import os
import re
import sys


def text(entry):
    c = (entry.get("message") or {}).get("content", "")
    if isinstance(c, str):
        return c
    return "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    found = 0
    for path in sorted(glob.glob(os.path.join(sys.argv[1], "*.jsonl")), key=os.path.getmtime):
        with open(path, encoding="utf-8") as f:
            users = [e for e in map(json.loads, f) if e.get("type") == "user"]
        first = next((text(e) for e in users if text(e)), "")
        opened = re.search(r"You are Session (\w+)", first)
        if not opened or not re.search(re.escape(sys.argv[2].strip("/")) + r"(?![\w-])", first):
            continue
        found += 1
        print(f"== Session {opened[1]}, {os.path.basename(path)[:8]}")
        for e in users:
            if (e.get("origin") or {}).get("kind") != "human":
                continue
            t = re.sub(r"<system-reminder>.*?</system-reminder>", "", text(e), flags=re.S).strip()
            if t:
                print(f"{e['timestamp'][:16]}Z | {t}")
    print(f"{found} sessions of {sys.argv[2]}")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
