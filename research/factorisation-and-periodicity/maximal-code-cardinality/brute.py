"""R2 cross-check: all n-subsets of binary words of length <= n-1 with Kraft sum 1 that are codes
(code test by BFS over dangling suffixes, written separately from maxcodes.is_code), classified,
counted up to letter swap."""
import sys, itertools
from fractions import Fraction

def code_bfs(X):
    X = set(X)
    start = set()
    for x in X:
        for y in X:
            if x != y and y.startswith(x):
                start.add(y[len(x):])
    seen, todo = set(start), list(start)
    while todo:
        d = todo.pop()
        if d in X:
            return False
        for x in X:
            for nd in ([x[len(d):]] if x.startswith(d) and len(x) > len(d) else []) + \
                      ([d[len(x):]] if d.startswith(x) and len(d) > len(x) else []):
                if nd not in seen:
                    seen.add(nd); todo.append(nd)
    return True

def cls(X):
    p = not any(x != y and y.startswith(x) for x in X for y in X)
    s = not any(x != y and y.endswith(x) for x in X for y in X)
    return "bifix" if p and s else "prefix" if p else "suffix" if s else "neither"

for n in map(int, sys.argv[1:]):
    W = ["".join(t) for l in range(1, n) for t in itertools.product("ab", repeat=l)]
    reps = set(); cnt = {}
    for X in itertools.combinations(W, n):
        if sum(Fraction(1, 2 ** len(x)) for x in X) != 1 or not code_bfs(X):
            continue
        sw = tuple(sorted(("".join("b" if c == "a" else "a" for c in x) for x in X), key=lambda w: (len(w), w)))
        me = tuple(sorted(X, key=lambda w: (len(w), w)))
        r = min(me, sw)
        if r not in reps:
            reps.add(r); cnt[cls(X)] = cnt.get(cls(X), 0) + 1
    print(f"n={n}: {len(reps)} up to swap;", ", ".join(f"{c} {v}" for c, v in sorted(cnt.items())))
