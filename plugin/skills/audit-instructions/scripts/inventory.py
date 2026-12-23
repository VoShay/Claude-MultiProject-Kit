"""List places to look in an instruction file. It judges nothing and gives no score.

  python -I -X utf8 inventory.py <file> --root <project root> [--tree <file with one project path a line>]

1. Names of files that lead nowhere, or only to another place than the text says.
2. Script options named in the text that the script's own source doesn't hold.
3. Path patterns of the target, and of the project's rules files, that match no file: such a rule never loads.
4. Lines with an absolute word, for step 4 of the checkup.
Reads only. Without --tree it lists the project's files itself.
"""
import argparse, collections, os, re, sys
from pathlib import Path

EXT = r'(?:md|py|ps1|sh|js|mjs|ts|json|jsonl|yaml|yml|toml|txt|csv|html|css|xlsx|docx|pptx|pdf|db|ini|cfg|xml)'
SKIP = {'.git', 'node_modules', '__pycache__', '.venv', 'venv'}
ABSOLUTE = re.compile(r"\b(never|always|only|every|all|any|no|none|nothing|nobody|each|must|whole|without exception)\b", re.I)

def project_files(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for f in files:
            yield (Path(d) / f).relative_to(root).as_posix()

def names(line):
    """File-like names on a line: in backticks, as a link target, or bare with a known extension."""
    out = []
    for m in re.finditer(r'`([^`]+)`|\]\(([^)\s]+)\)|(?<![\w/\\.`(])((?:[\w.-]+[/\\])*[\w.-]+\.' + EXT + r')\b', line):
        text = m.group(1) or m.group(2) or m.group(3)
        whole = text.strip().strip('"')
        if re.search(r'\.' + EXT + r'$', whole) and not re.match(r'(python|py|git|node|npx?)\b', whole):
            out.append(whole)                       # may hold spaces
        elif re.match(r'^[\w.~ -]+[/\\]$', whole):
            out.append(whole)
        else:
            out += re.findall(r'(?:[\w.~:-]+[/\\])*[\w.-]+\.' + EXT + r'\b', whole)
    return out

def patterns(lines):
    """The patterns under `paths:` in a file's front matter, with their line numbers."""
    if not lines or lines[0].strip() != '---': return []
    out, inside = [], False
    for n, line in enumerate(lines[1:], 2):
        if line.strip() == '---': return out
        m = re.match(r'paths:\s*(.*)$', line)
        if m: inside, text = True, m.group(1)
        elif inside and re.match(r'\s*-\s', line): text = re.sub(r'^\s*-\s+', '', line)
        elif inside and re.match(r'\S', line): inside = False; continue
        else: continue
        text = re.sub(r'\s+#.*$', '', text).strip()
        if text.startswith('[') and text.endswith(']'): text = text[1:-1]
        # a comma parts two patterns, but not inside {a,b}
        out += [(n, x.strip().strip('"\'')) for x in re.split(r',(?![^{]*\})', text) if x.strip().strip('"\'')]
    return []                                       # no end of the front matter: there is none

def as_regex(pattern):
    out, i, deep = '', 0, 0
    p = re.sub(r'^\./', '', pattern.replace('\\', '/'))
    while i < len(p):
        c = p[i]
        if p.startswith('**/', i): out += '(?:.*/)?'; i += 3; continue
        if p.startswith('**', i): out += '.*'; i += 2; continue
        if c == '*': out += '[^/]*'
        elif c == '?': out += '[^/]'
        elif c == '{' and '}' in p[i:]: out += '(?:'; deep += 1
        elif c == '}' and deep: out += ')'; deep -= 1
        elif c == ',' and deep: out += '|'
        else: out += re.escape(c)
        i += 1
    return re.compile(out, re.I)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('--root', required=True); ap.add_argument('--tree')
    a = ap.parse_args()
    root, target = Path(a.root).resolve(), Path(a.file).resolve()
    tree = ([x.strip().replace('\\', '/') for x in Path(a.tree).read_text(encoding='utf-8-sig').splitlines() if x.strip()]
            if a.tree else list(project_files(root)))
    low = {p.lower(): p for p in tree}
    base = {}
    for p in tree: base.setdefault(p.rsplit('/', 1)[-1].lower(), []).append(p)
    folders = {'/'.join(p.lower().split('/')[:i]) for p in tree for i in range(1, p.count('/') + 1)}
    try: here = target.parent.relative_to(root).as_posix()
    except ValueError: here = ''
    parents, d = [''], here if here != '.' else ''
    while d:
        parents.append(d.lower() + '/'); d = d.rsplit('/', 1)[0] if '/' in d else ''
    lines = target.read_text(encoding='utf-8-sig').splitlines()

    missing, seen, scripts, passed = [], set(), {}, []
    own = root.name.lower() + '/'                   # the project folder's own name, written before a path
    for n, line in enumerate(lines, 1):
        for span in re.findall(r'`([^`]+)`|\]\(([^)]+)\)', line):
            span = (span[0] or span[1]).strip()
            if (re.search(r'<[^<>]+>|[*{}|$]|\.\.\.|\u2026', span) and not re.search(r'\s', re.sub(r'<[^<>]*>', '', span))
                    and re.search(r'[/\\]|\.' + EXT + r'$', span) and not re.match(r'https?:', span) and (n, span) not in passed): passed.append((n, span))
        for name in names(line):
            if re.match(r'-|\.' + EXT + r'$', name) or re.search(r'[<>*{}|$]|\.\.\.|^https?:', name): continue
            q = re.sub(r'^\./', '', name.replace('\\', '/')).lower()
            if re.match(r'^(~|[a-z]:|/|\.\./)', q):
                full = Path(os.path.expanduser(name.replace('\\', '/')))
                ok = (full if full.is_absolute() else target.parent / full).exists()
                if not ok and name not in seen: missing.append((n, name, None, 'outside the project; not found from here'))
                seen.add(name); continue
            if q == own: continue
            if q.startswith(own) and not any(p.startswith(own) for p in low):
                q = q[len(own):]; name = name.replace('\\', '/')[-len(q):]
            if q.endswith('/'): hit = [f for f in folders if f == q[:-1] or f.endswith('/' + q[:-1])]
            else: hit = [low[p + q] for p in parents if p + q in low]
            if q.endswith('.py') or q.endswith('.ps1'):
                scripts.setdefault(q.rsplit('/', 1)[-1], hit or base.get(q.rsplit('/', 1)[-1], []))
            if hit or name in seen: continue
            seen.add(name)
            tail = [p for p in tree if p.lower().endswith('/' + q)]
            same = base.get(q.rsplit('/', 1)[-1], [])
            missing.append((n, name, tail, same))

    print('## Names to check (a template or an output that the work itself makes is no fault)')
    # Many names are written from a working folder that the text sets: find it, and say which.
    prefix = collections.Counter(p[:-len(name.replace('\\', '/').removeprefix('./'))] for n, name, tail, same in missing
                                 if tail and '/' in name.replace('\\', '/') for p in tail)
    work = [k for k, c in prefix.most_common(1) if c > 1]
    if work: print(f'  (names are read from "{work[0]}" where they fit there: does the text say so?)')
    bare, shown = [], 0
    for n, name, tail, same in missing:
        if tail is None: print(f'  line {n}: {name}: {same}')
        elif not same: print(f'  line {n}: {name}: NO SUCH FILE in the project')
        elif not tail: print(f'  line {n}: {name}: not at that path; one of that name is at {", ".join(same[:3])}')
        elif work and any(p == work[0] + name.replace('\\', '/') for p in tail): continue
        elif '/' not in name.replace('\\', '/'): bare.append(f'{name} (line {n}, {len(tail)} of that name)' if len(tail) > 1 else name); continue
        else: print(f'  line {n}: {name}: no such path from here; it would fit {", ".join(tail[:3])}')
        shown += 1
    if bare: print('  named without a folder, and found: ' + '; '.join(bare))
    if not shown: print('  none that lead nowhere')
    if passed: print('  not checked, a placeholder or pattern in the name: ' + '; '.join(f'line {n}: {name}' for n, name in passed))

    print('\n## Script options that the source does not hold')
    found = False
    for n, line in enumerate(lines, 1):
        for span in re.findall(r'`([^`]*\.(?:py|ps1)\b[^`]*)`', line):
            script = re.search(r'([\w.-]+\.(?:py|ps1))\b', span).group(1)
            for opt in re.findall(r'(?<!\S)(--[a-z][\w-]*)', span.split(script, 1)[1]):
                for p in scripts.get(script.lower(), [])[:2]:
                    f = root / p
                    if not f.exists(): print(f'  line {n}: {script} {opt}: script not readable here'); found = True
                    elif opt not in f.read_text(encoding='utf-8', errors='replace'):
                        print(f'  line {n}: {p} has no "{opt}"'); found = True
    if not found: print('  none')

    print('\n## Path patterns that match no file (a folder left out of --tree looks the same)')
    found, rules = False, {target: lines}
    for p in tree:
        if re.match(r'\.claude/rules/.*\.md$', p, re.I) and (root / p).exists():
            rules.setdefault((root / p).resolve(), (root / p).read_text(encoding='utf-8-sig', errors='replace').splitlines())
    for f, text in rules.items():
        for n, pattern in patterns(text):
            r = as_regex(pattern)
            if not any(r.fullmatch(p) for p in tree):
                print(f'  {f.name}, line {n}: {pattern}'); found = True
    if not found: print('  none')

    print('\n## Lines with an absolute word: does anything rely on an exception?')
    code = False
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith('```'): code = not code
        words = sorted({w.lower() for w in ABSOLUTE.findall(line)})
        strong = [w for w in words if w in ('never', 'only', 'no', 'none', 'nothing', 'nobody', 'always', 'must', 'every', 'without exception')]
        if strong and not code:
            m = re.search(r'\b(' + '|'.join(strong) + r')\b', line, re.I); s = max(0, m.start() - 60)
            print(f'  {n} [{", ".join(strong)}] {line[s:s + 150].strip()}')

if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf-8', errors='replace')
    main()
