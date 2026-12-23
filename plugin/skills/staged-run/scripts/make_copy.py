"""Build a test copy of a project from one commit, or compare two copies.

Usage: python -X utf8 make_copy.py <repo> <commit> <destination folder> [path to leave out ...]
       python -X utf8 make_copy.py --compare <copy A> <copy B>

Always leaves out HANDOFF.md, agenda.md and homeless.md at the root, which can say what a run is
testing. After the destination, name the run's own folder and anything else that mentions the run or
holds a finished answer: archives, finished items. Each is a whole folder or file, not the
beginning of a name. One that matches nothing exits 1, since what it was to hide is still in the copy. The
destination must not exist. --compare prints what differs and exits 1.
"""
import hashlib
import io
import os
import subprocess
import sys
import tarfile

ALWAYS = ("HANDOFF.md", "agenda.md", "homeless.md")


def build(repo, commit, dest, more=()):
    assert not os.path.exists(dest), f"{dest} exists"
    more = [p.replace("\\", "/").removeprefix("./").rstrip("/") for p in more]
    out_of_copy = tuple(more) + ALWAYS          # the named ones first, so that each counts its own
    data = subprocess.run(["git", "-C", repo, "-c", "core.autocrlf=false", "archive", commit],
                          check=True, capture_output=True).stdout
    kept, dropped = 0, {p: 0 for p in out_of_copy}
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for m in tar.getmembers():
            if not m.isfile():
                continue
            hit = next((p for p in out_of_copy if m.name == p or m.name.startswith(p + "/")), None)
            if hit:
                dropped[hit] += 1
                continue
            path = os.path.join(dest, m.name)
            os.makedirs(os.path.dirname(path) or dest, exist_ok=True)
            with open(path, "wb") as f:
                f.write(tar.extractfile(m).read())
            kept += 1
    print(f"{kept} files in {dest}")
    missed = [p for p in more if not dropped[p]]
    for p in missed:
        print(f"NOTHING LEFT OUT for: {p}")
    return 1 if missed else 0


def digest(root):
    assert os.path.isdir(root), f"{root} is not a folder"
    found = {}
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for n in names:
            p = os.path.join(folder, n)
            with open(p, "rb") as f:
                found[os.path.relpath(p, root)] = hashlib.sha256(f.read()).hexdigest()
    assert found, f"{root} holds no file"
    return found


def compare(a, b):
    x, y = digest(a), digest(b)
    diff = sorted(k for k in x.keys() | y.keys() if x.get(k) != y.get(k))
    print("same" if not diff else "DIFFERENT:\n" + "\n".join(diff))
    return 1 if diff else 0


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--compare":
        sys.exit(compare(sys.argv[2], sys.argv[3]))
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    sys.exit(build(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]))
