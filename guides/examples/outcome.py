"""Outcome or path? Compare a JSON file of results with the frozen reference's ("gold"), row by row (the user, 2026-12-20: a difference in path does not matter, one in outcome does).

usage: outcome.py GOLD.json NEW.json

Each file holds {table: [rows]}, and each row has a "key" and a "score". Each row that is not identical is put in one class:
  same-answer  the same answer (every field listed in ANSWER is equal);
               only figures differ (last-digit float rounding). Path only.
  tie          a different answer whose score is within 1e-9 (relative) of gold's: an equally good answer. Path only.
  outcome      a different answer with a different score: a real change. Its relative score change is reported.
Also: the top-25 order by score, and whether any row is missing.
"""
import json, sys

# Fill this in: the fields of a row that say what the answer is, as against figures worked out from it.
ANSWER = ()


def num_diff(a, b, path=""):
    """Largest relative difference over the numbers in two equal-shaped values; None if they differ in shape or in text."""
    if isinstance(a, bool) or isinstance(b, bool):
        return 0.0 if a == b else None
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return 0.0 if a == b else abs(a - b) / max(abs(a), abs(b), 1e-300)
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys(): return None
        m = 0.0
        for k in a:
            d = num_diff(a[k], b[k])
            if d is None: return None
            m = max(m, d)
        return m
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): return None
        m = 0.0
        for x, y in zip(a, b):
            d = num_diff(x, y)
            if d is None: return None
            m = max(m, d)
        return m
    return 0.0 if a == b else None


def compare(g, n):
    out = {}
    for ty in g:
        G = {r["key"]: r for r in g[ty] if isinstance(r, dict) and "key" in r}
        N = {r["key"]: r for r in n.get(ty, []) if isinstance(r, dict) and "key" in r}
        c = dict(rows=len(G), identical=0, same_answer=0, tie=0, outcome=0, missing=len(set(G) - set(N)), extra=len(set(N) - set(G)),
                 same_answer_max_rel=0.0, outcome_worst=0.0, outcome_mean=0.0, outcome_keys=[])
        losses = []
        for k, a in G.items():
            b = N.get(k)
            if b is None: continue
            if a == b: c["identical"] += 1; continue
            if all(a.get(f) == b.get(f) for f in ANSWER):
                c["same_answer"] += 1
                d = num_diff(a, b)
                c["same_answer_max_rel"] = max(c["same_answer_max_rel"], d if d is not None else float("nan"))
                continue
            sa, sb = a.get("score") or 0, b.get("score") or 0
            if sa and abs(sa - sb) / abs(sa) < 1e-9: c["tie"] += 1; continue
            c["outcome"] += 1
            rel = (sb - sa) / sa if sa else 0
            losses.append(rel); c["outcome_keys"].append((k, round(rel, 5)))
        if losses:
            c["outcome_worst"] = min(losses); c["outcome_mean"] = sum(losses) / len(losses)
        c["outcome_keys"] = sorted(c["outcome_keys"], key=lambda x: x[1])[:8]
        top = lambda R: [r["key"] for r in sorted(R.values(), key=lambda r: -(r.get("score") or 0))[:25]]
        c["top25_same_order"] = top(G) == top(N)
        out[ty] = c
    return out


if __name__ == "__main__":
    if not ANSWER: sys.exit("Fill in ANSWER first: with no fields listed, every changed row would count as the same answer.")
    g, n = (json.load(open(p, encoding="utf8")) for p in sys.argv[1:3])
    for ty, c in compare(g, n).items():
        print(ty, json.dumps(c))
