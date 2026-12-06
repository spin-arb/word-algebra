"""Independent check of law:defect-graph-bound-refinement.
c(X): components of G_X, edge x - xw iff w X* ∩ X* nonempty (meeting reachable from dangling w).
For each non-code: r <= c (acow 6.2.3), c non-increasing along EVERY flattening sequence (all admissible
choices explored, memoised on the current set), r = c when c <= 2, and the strict sets."""
from itertools import combinations, product
from rewrite import _reach, _pairs
import indep as I

def c(S):
    S = sorted(S); par = {s: s for s in S}
    def f(s):
        while par[s] != s: s = par[s]
        return s
    for x, y in _pairs(S):
        if "" in _reach(S, x[len(y):]): par[f(x)] = f(y)
    return len({f(s) for s in S})

def steps(S):
    for x, y in _pairs(S):
        w = x[len(y):]
        if "" in _reach(S, w):
            yield frozenset((S - {x}) | {w})

memo = {}
def all_monotone(S):
    """True iff c never increases along any flattening sequence from S; returns set of final bases."""
    if S in memo: return memo[S]
    cs, finals, ok = c(S), set(), True
    nxt = list(steps(S))
    if not nxt: finals.add(S)
    for T in nxt:
        okT, fT = all_monotone(T)
        ok = ok and okT and c(T) <= cs
        finals |= fT
    memo[S] = (ok, frozenset(finals))
    return memo[S]

def words(L): return ["".join(p) for n in range(1, L + 1) for p in product("ab", repeat=n)]
frozen = [X for k in (1, 2, 3) for X in combinations(words(4), k)] + list(combinations(words(3), 4))
if __name__ != "__main__": ext = []
else: ext = [X for X in combinations(words(4), 4) if max(map(len, X)) == 4]
for name, dom in ((("frozen range", frozen), ("extension: 4-sets with a word of length 4", ext)) if __name__ == "__main__" else ()):
    n = nc = strict = bad = 0; least = {}
    for X in dom:
        n += 1; S = frozenset(X)
        if I.is_code(X): continue
        nc += 1
        ok, finals = all_monotone(S)
        r = len(I.oracle_hull(X, "free")); cc = c(S)
        if not ok or len(finals) != 1 or len(next(iter(finals))) != r or r > cc or (cc <= 2 and r != cc):
            bad += 1; print("FAIL", X, ok, finals, r, cc)
        if r < cc:
            strict += 1; least.setdefault(sum(map(len, X)), []).append(X)
    m = min(least) if least else None
    print(name, "sets", n, "noncodes", nc, "strict", strict, "failures", bad,
          "least Lg", m, least.get(m))
