#!/usr/bin/env bash
# usage: confirm.sh LABEL CASES PATHS...  -- main lane A/B/A/B on the whole machine; variant = working tree, control = stash of PATHS
# Stops at the first benchmark that fails. Whenever it stops, it puts your change back, or says where the copy of it is.
lab=$1; cases=$2; shift 2; paths=("$@")
# Fill these in: your trial worktree, your own benchmark script inside it, and the cases of your regular checks.
repo="C:/path/to/your/worktree"; bench="path/to/bench.py"; gate="case1,case2"
set -o pipefail                                       # else "| cut" hides a benchmark that failed
cd "$repo" || exit 1
# Without a change in PATHS there is nothing to stash, and "stash pop" would bring back an older stash of yours.
git diff --quiet HEAD -- "${paths[@]}" && { echo "no uncommitted change in: ${paths[*]}"; exit 1; }
change() { git diff --binary HEAD -- "${paths[@]}"; }
top() { git rev-parse -q --verify refs/stash; }
copy="$(git rev-parse --absolute-git-dir)/confirm-$(date +%Y%m%d-%H%M%S)-$$.patch"
change > "$copy" && [ -s "$copy" ] || { echo "couldn't save a copy of your change, so nothing was run"; exit 1; }
was=$(top)
lost() { trap - EXIT; echo "STOPPED: $1. Your change as it was: $copy. See also: git status, git stash list"; exit 1; }
back() { [ "$(top)" = "$was" ] || git stash pop -q || lost "your change couldn't be put back"
         change | cmp -s - "$copy" || lost "the files in PATHS are not as they were"; }
trap 'back; rm -f "$copy"' EXIT; trap 'exit 130' INT TERM
run() { python "$bench" $1 --label "$lab $2" | cut -c1-260 || { echo "STOPPED: the benchmark failed ($2)"; exit 1; }; }
for r in 1 2; do
  git stash push -q -- "${paths[@]}" || exit 1; run "$cases" control; back
  run "$cases" variant; back
done
run "$gate" gate
