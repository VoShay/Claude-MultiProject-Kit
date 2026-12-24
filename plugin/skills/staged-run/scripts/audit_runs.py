"""Read subagents' transcripts: were they at the level asked for, and did they keep to their list?

Usage: python -X utf8 audit_runs.py <subagents folder> <runs.json>

runs.json: {"<run>": {"agent": "<id>", "model": "opus", "effort": "medium",
                      "allow": ["<path it may open>"], "write": ["<path it may write>"],
                      "skills": ["<full name of a skill it was told to load>"],
                      "tools": ["<another tool it was told to use, such as Agent for a runner>"]}}
<subagents folder> is ~/.claude/projects/<project>/<session>/subagents.

A run is BAD at another model or effort; or if a file tool had no path, or a path outside "allow" and
"write"; or if it wrote outside "write"; or loaded a skill or used a tool its entry doesn't name. A run
needs a LOOK if a shell command names a full path outside the list, or none at all, since it then runs in
the live project; or if it uses "..", a home folder or an environment variable, which can lead anywhere; or if a
line of its transcript can't be read.
A script can't be sure what a shell command opens: a relative path beside a listed one isn't caught. So
every command is printed whole, and "ok" with commands to read isn't settled until they are read. Exits 1
if any run is BAD or needs a LOOK.
"""
import json
import os
import re
import sys

FILE_TOOLS = {"Read", "Grep", "Glob"}
WRITE_TOOLS = {"Write", "Edit"}
PLUMBING = ("andback", "update_plan", "ToolSearch")     # hand-back and the like: no file is opened
# How a full path begins: C:/ or C:\, /c/, a home folder or any /two/parts, /tmp, //server/share
FULL = r"(?:[A-Za-z]:[\\/]|/[a-zA-Z]/|//?(?=[\w.@+-]+/[\w.@+-])|/(?=(?:tmp|home|root|etc|usr|var|opt|mnt|Users)\b))"


def norm(p):
    p = re.sub(r"^/([a-zA-Z])/", r"\1:/", p.replace("\\", "/"))
    return os.path.normpath(p).replace("\\", "/").lower()


def inside(p, roots):
    p = norm(p)
    return any(p == norm(r) or p.startswith(norm(r) + "/") for r in roots)


def shell_faults(cmd, roots):
    """What a command names that isn't on the list, with NAME=path set earlier in it filled in."""
    vague = re.findall(r"(?:^|[\s\"'=/\\])(\.\.)(?=[/\\\s\"';]|$)|(~)(?=[/\\\s]|$)|(\$\{?HOME\b|\$env:\w+|%\w+%)", cmd)
    vague = sorted({"uses " + next(x for x in v if x) for v in vague})
    for name, value in re.findall(r"(?:^|[;\n&|]\s*|\s)\$?(\w+)\s*=\s*[\"']?([A-Za-z]:[^\s\"';]+|" + FULL + r"[^\s\"';]+)", cmd):
        cmd = re.sub(r"\$\{?" + name + r"\b\}?", lambda m, v=value: v, cmd)
    quoted = re.findall(r"[\"'](" + FULL + r"[^\"'\n]+)[\"']", cmd)
    bare = re.findall(r"(?<![\w\"'/:.*}~%\\])(" + FULL + r"[^\s\"';|)>]+)", cmd)
    paths = [q.split("*")[0] for q in quoted + bare if not q.startswith("/dev/")]
    if not paths:
        return vague + ["names no full path"]
    return vague + sorted({q for q in paths if not inside(q, roots) and "/tool-results/" not in norm(q)})


def read_run(folder, r):
    bad, look, shell, models, efforts, tokens, mine = [], [], [], set(), set(), 0, set()
    allow, write = r.get("allow", []), r.get("write", [])
    path = os.path.join(folder, f"agent-{r['agent']}.jsonl")
    if not os.path.exists(path):
        return [f"no transcript: {path}"], look, shell, models, efforts, tokens
    with open(path, encoding="utf-8") as f:
        for n, raw in enumerate(f, 1):
            if not raw.strip():
                continue
            try:
                d = json.loads(raw)
            except ValueError:
                look.append(f"line {n} can't be read, so what the run did there isn't known")
                continue
            if d.get("type") != "assistant":
                continue
            m = d["message"]
            if m.get("model") == "<synthetic>":
                bad.append("cut off or refused: " + json.dumps(m.get("content"))[:140])
                continue
            models.add(m.get("model"))
            efforts.add(d.get("effort"))
            u = m.get("usage") or {}
            tokens = sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens",
                                                 "cache_creation_input_tokens", "output_tokens")) or tokens
            for c in m.get("content", []):
                if c.get("type") != "tool_use":
                    continue
                name, i = c["name"], c["input"]
                mine.add(c["id"].lower())
                if name in FILE_TOOLS:
                    p = i.get("file_path") or i.get("path")
                    if not p and name == "Glob" and re.match(r"^([a-zA-Z]:|/)", i.get("pattern", "")):
                        p = i["pattern"].split("*")[0]
                    if not p:
                        bad.append(f"{name} with no path: {json.dumps(i)[:140]}")
                    elif "/tool-results/" in norm(p) and os.path.basename(norm(p)).split(".")[0] in mine:
                        pass                            # its own long output, read back
                    elif not inside(p, allow + write):
                        bad.append(f"{name} outside its list: {p}")
                elif name in WRITE_TOOLS:
                    if not inside(i["file_path"], write):
                        bad.append(f"{name} outside its list: {i['file_path']}")
                elif name in ("Bash", "PowerShell"):
                    shell.append(i.get("command", ""))
                    look += [f"shell: {w}" for w in shell_faults(shell[-1], allow + write)]
                elif name == "Skill":
                    if i.get("skill") not in r.get("skills", []):
                        bad.append(f"skill not on its list: {i.get('skill')}")
                elif name not in r.get("tools", []) and not any(w in name for w in PLUMBING):
                    bad.append(f"tool {name}: {json.dumps(i)[:140]}")
    if not models or not all(r["model"] in (x or "") for x in models):
        bad.append(f"model {sorted(map(str, models))}, asked for {r['model']}")
    if efforts != {r["effort"]}:
        bad.append(f"effort {sorted(map(str, efforts))}, asked for {r['effort']}")
    return bad, look, shell, models, efforts, tokens


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[2], encoding="utf-8") as f:
        runs = json.load(f)
    failed = 0
    for run, r in runs.items():
        bad, look, shell, models, efforts, tokens = read_run(sys.argv[1], r)
        failed += bool(bad or look)
        print(f"{run}: {'BAD' if bad else 'LOOK' if look else 'ok'} | {', '.join(sorted(map(str, models)))} | "
              f"{', '.join(sorted(map(str, efforts)))} | {tokens:,} tokens at its last reply"
              + (f" | {len(shell)} shell commands to read" if shell else ""))
        for b in bad:
            print("   BAD", b)
        for w in look:
            print("   LOOK", w)
        for s in shell:
            print("   $", s.replace("\n", " ; "))
    print(f"{len(runs)} runs, {failed} bad or to look at")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
