"""Second-reading sp routines, written independently of the first reading's code.

sp(S) = 1 + longest avoiding sequence (no factor s_i...s_j idempotent).
State after a prefix: the bitmask of its suffix products. Appending x maps the
state P to {p x : p in P} u {x}; the step is allowed iff no member is idempotent.
"""
import sys
from functools import lru_cache
from itertools import product

sys.setrecursionlimit(100000)


def idempotents(t):
    return {e for e in range(len(t)) if t[e][e] == e}


def sp(t):
    n = len(t)
    E = idempotents(t)
    idem_mask = sum(1 << e for e in E)
    rows = t
    memo = {}
    onpath = set()

    def step(P, x):
        Q = 1 << x
        p = P
        while p:
            low = p & -p
            i = low.bit_length() - 1
            Q |= 1 << rows[i][x]
            p ^= low
        return Q

    def L(P):
        if P in memo:
            return memo[P]
        if P in onpath:
            raise RuntimeError("cycle: infinite avoiding sequence")
        onpath.add(P)
        best = 0
        for x in range(n):
            Q = step(P, x)
            if Q & idem_mask:
                continue
            best = max(best, 1 + L(Q))
        onpath.discard(P)
        memo[P] = best
        return best

    return L(0) + 1


def sp_naive(t, maxlen=10):
    """Brute force over all sequences; returns 1 + longest avoiding length found."""
    n = len(t)
    E = idempotents(t)
    best = 0
    for m in range(1, maxlen + 1):
        found = False
        for seq in product(range(n), repeat=m):
            bad = False
            for i in range(m):
                v = seq[i]
                if v in E:
                    bad = True; break
                for j in range(i + 1, m):
                    v = t[v][seq[j]]
                    if v in E:
                        bad = True; break
                if bad:
                    break
            if not bad:
                found = True; break
        if found:
            best = m
        else:
            return best + 1
    return None  # inconclusive


def g_table(N):
    g = [1] + [0] * N
    for m in range(1, N + 1):
        g[m] = max((r + 1) * s * g[m - r - s] for r in range(m) for s in range(1, m - r + 1))
    return g


def closure(gens, compose):
    elems = list(dict.fromkeys(gens))
    idx = {e: i for i, e in enumerate(elems)}
    k = 0
    while k < len(elems):
        a = elems[k]
        for b in list(elems):
            for c in (compose(a, b), compose(b, a)):
                if c not in idx:
                    idx[c] = len(elems); elems.append(c)
        k += 1
    t = [[idx[compose(a, b)] for b in elems] for a in elems]
    return t


def is_assoc(t):
    n = len(t)
    return all(t[t[x][y]][z] == t[x][t[y][z]] for x in range(n) for y in range(n) for z in range(n))
