# usage: confirm.sh LABEL CASES PATHS...  -- main lane A/B/A/B on the whole machine; variant = working tree, control = stash of PATHS
lab=$1; cases=$2; shift 2
# Fill these in: your trial worktree, your own benchmark script inside it, and the cases of your regular checks.
repo="C:/path/to/your/worktree"; bench="path/to/bench.py"; gate="case1,case2"
cd "$repo" || exit 1
# Without a change in PATHS there is nothing to stash, and "stash pop" would bring back an older stash of yours.
git diff --quiet HEAD -- "$@" && { echo "no uncommitted change in: $*"; exit 1; }
for r in 1 2; do
  git stash push -q -- "$@" || exit 1; python "$bench" $cases --label "$lab control" | cut -c1-260; git stash pop -q
  python "$bench" $cases --label "$lab variant" | cut -c1-260
done
python "$bench" "$gate" --label "$lab gate" | cut -c1-260
