"""Independent second-reader checks for the free-hull records (written without reading hull.py/hulls.py
internals). Oracle: the m-hull base Y satisfies Alph_Y(X) = Y (an unused element could be removed,
since every type is closed under subsets), so Y is the set of pieces of some choice of one
factorisation per x in X. Enumerate all such unions W that have type m, and return the unique one
with W ⊆ V* for every other candidate V. No cardinality bound, no rewriting, no First-surjectivity."""
import sys
from functools import lru_cache
from itertools import combinations, product

def rev(w): return w[::-1]

def sp_sets(W):
    """Classical Sardinas-Patterson: U1 = W^-1 W \\ {e}, U_{n+1} = W^-1 U_n  u  U_n^-1 W.
    Returns (is_code, is_omega_code)."""
    W = set(W)
    def quot(L, R):
        return {r[len(l):] for l in L for r in R if r.startswith(l)}
    U = quot(W, W) - {""}
    seen = []
    while True:
        if "" in U: return (False, False)
        if not U: return (True, True)
        fz = frozenset(U)
        if fz in seen: return (True, False)   # periodic nonempty: code, not omega-code
        seen.append(fz)
        U = quot(W, U) | quot(U, W)

def is_code(W): return sp_sets(W)[0]
def is_omega(W): return sp_sets(W)[1]
def is_zeta(W): return is_omega(W) and is_omega([rev(w) for w in W])
def is_prefix(W):
    W = list(W)
    return all(not (u != v and v.startswith(u)) for u in W for v in W)
TYPE = {"free": is_code, "omega": is_omega, "zeta": is_zeta, "ru": is_prefix}

def factorisations(x):
    n = len(x)
    for mask in range(1 << (n - 1)):
        cuts = [0] + [i + 1 for i in range(n - 1) if mask >> i & 1] + [n]
        yield frozenset(x[cuts[i]:cuts[i + 1]] for i in range(len(cuts) - 1))

def in_star(w, W):
    ok = [True] + [False] * len(w)
    for i in range(1, len(w) + 1):
        ok[i] = any(ok[i - len(y)] and w[i - len(y):i] == y for y in W if len(y) <= i)
    return ok[-1]

def candidates(X, typ=None):
    X = sorted(set(X))
    F = [list(set(factorisations(x))) for x in X]
    out = set()
    def dfs(i, W):
        if typ is not None and not typ(W): return
        if i == len(X):
            out.add(frozenset(W)); return
        for f in F[i]:
            dfs(i + 1, W | f)
    dfs(0, frozenset())
    return out

def oracle_hull(X, mode):
    C = candidates(X, TYPE[mode])
    best = [W for W in C if all(all(in_star(w, V) for w in W) for V in C)]
    assert len(best) == 1, (X, mode, best)
    return sorted(best[0], key=lambda w: (len(w), w))

def comb_rank(X):
    return min(len(W) for W in candidates(X))

def ranks(X):
    return (comb_rank(X), len(oracle_hull(X, "ru")), len(oracle_hull(X, "omega")),
            len(oracle_hull(X, "free")), len(set(X)))
