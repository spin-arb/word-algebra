"""Binary rank laws and cone-affinity computation for the bijective BWT (BBWT).

Reuses ../bijective-bwt-lyndon-composition/bbwt.py (merged in #136) read-only.
Binary words are tuples over {0 < 1}; a = 0, b = 1.
"""
import os, sys, itertools, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bijective-bwt-lyndon-composition'))
from bbwt import bbwt, lyndon_factorisation, words  # noqa: E402

def periodic_key(seq, start, length, sign):
    m = len(seq)
    return tuple(sign * seq[(start + t) % m] for t in range(length))

# ---- R1: b-side rank law -------------------------------------------------------
def bbwt_rank_b(w):
    """w = a^g1 b ... a^gr b a^l. Positions of b in BBWT from the gap word alone."""
    w = tuple(w); n = len(w)
    l = n - len(tuple(itertools.dropwhile(lambda x: x == 0, w[::-1])))
    u = w[:n - l]
    if not u:
        return w
    g = []; run = 0
    for x in u:
        if x == 0: run += 1
        else: g.append(run); run = 0
    # block coding: Lyndon factors of u = blocks grouped by the Lyndon factors of g under reversed numeric order
    cycles = [[-x for x in f] for f in lyndon_factorisation(tuple(-x for x in g))]
    occ = []  # (gap, tail key) per b-occurrence; tail = following gaps, cyclic in the factor; smaller word <=> larger gaps
    K = 2 * len(g) + 2
    for c in cycles:
        for t in range(len(c)):
            occ.append((c[t], periodic_key(c, t + 1, K, -1)))
    pos = []
    for i, (gb, tb) in enumerate(occ):
        p = 1 + sum(max(0, g2 - gb) for g2, _ in occ)
        p += sum(1 for j, (g2, t2) in enumerate(occ) if j != i and g2 >= gb and (t2 < tb or (t2 == tb and g2 == gb and j < i)))
        pos.append(p)
    L = [0] * len(u)
    for p in pos: L[p - 1] = 1
    return (0,) * l + tuple(L)

# ---- R2: a-side rank law -------------------------------------------------------
def bbwt_rank_a(w):
    """w = b^l a b^g1 ... a b^gr. Positions of a in BBWT from the gap word alone."""
    w = tuple(w); n = len(w)
    l = n - len(tuple(itertools.dropwhile(lambda x: x == 1, w)))
    u = w[l:]
    if not u:
        return w
    g = []
    for x in u:
        if x == 0: g.append(0)
        else: g[-1] += 1
    cycles = [list(f) for f in lyndon_factorisation(tuple(g))]
    occ = []  # (h = run before this a, cyclic; tail key = runs from this a on)
    K = 2 * len(g) + 2
    for c in cycles:
        for t in range(len(c)):
            occ.append((c[t - 1], periodic_key(c, t, K, 1)))
    pos = []
    for i, (h, ta) in enumerate(occ):
        p = 1 + sum(min(h2 + 1, h) for h2, _ in occ)
        p += sum(1 for j, (h2, t2) in enumerate(occ) if j != i and h2 >= h and (t2 < ta or (t2 == ta and h2 == h and j < i)))
        pos.append(p)
    L = [1] * len(u)
    for p in pos: L[p - 1] = 0
    return tuple(L) + (1,) * l

# ---- cones -------------------------------------------------------------------
def weak_orders(r):
    """Ordered set partitions of range(r): classes listed from smallest value to largest."""
    def rec(items):
        if not items:
            yield []; return
        for k in range(1, len(items) + 1):
            for first in itertools.combinations(items, k):
                rest = [x for x in items if x not in first]
                for tail in rec(rest):
                    yield [list(first)] + tail
    return list(rec(list(range(r))))

def gaps_from(p, wo, r):
    """p = (v1, d2, ..., dc): class values v1, v1+d2, ...; v1 >= 0, dk >= 1 parameterise the cone."""
    v = list(itertools.accumulate(p)); g = [0] * r
    for c, cls in enumerate(wo):
        for t in cls: g[t] = v[c]
    return g

def word_b(g):
    return tuple(x for gg in g for x in (0,) * gg + (1,))

def word_a(g):
    return tuple(x for gg in g for x in (0,) + (1,) * gg)

def F_b(g):
    """BBWT(a^g1 b ... a^gr b) = b a^x1 b ... b a^xr; returns (x1..xr)."""
    L = bbwt(word_b(g)); p = [i for i, x in enumerate(L) if x == 1]
    assert p[0] == 0
    return [p[t + 1] - p[t] - 1 for t in range(len(p) - 1)] + [len(L) - 1 - p[-1]]

def F_a(g):
    """BBWT(a b^g1 ... a b^gr) = b^y0 a b^y1 ... b^y(r-1) a; returns (y0..y(r-1))."""
    L = bbwt(word_a(g)); p = [i for i, x in enumerate(L) if x == 0]
    assert p[-1] == len(L) - 1
    return [p[0]] + [p[t + 1] - p[t] - 1 for t in range(len(p) - 1)]

# fixed point a^g1 b ... a^gr b a^l  <=>  l = g1 and F_b(g) = (g2, ..., gr, g1)
# fixed point b^l a b^g1 ... a b^gr  <=>  l = gr and F_a(g) = (gr, g1, ..., g(r-1))
def target_b(g): return g[1:] + g[:1]
def target_a(g): return g[-1:] + g[:-1]
def fixed_word_b(g): return word_b(g) + (0,) * g[0]
def fixed_word_a(g): return (1,) * g[-1] + word_a(g)

def affine_fit(F, wo, r):
    c = len(wo); base = [0] + [1] * (c - 1)
    f0 = F(gaps_from(base, wo, r)); cols = []
    for k in range(c):
        p = base[:]; p[k] += 1
        fk = F(gaps_from(p, wo, r)); cols.append([fk[t] - f0[t] for t in range(r)])
    const = [f0[t] - sum(cols[k][t] * base[k] for k in range(c)) for t in range(r)]
    return const, cols

def eval_affine(A, p, r):
    const, cols = A
    return [const[t] + sum(cols[k][t] * p[k] for k in range(len(p))) for t in range(r)]

def solve_affine(M, rhs):
    """Rational solution set of M x = rhs: (particular, basis) or None."""
    m = len(M); n = len(M[0])
    A = [[Fr(x) for x in row] + [Fr(b)] for row, b in zip(M, rhs)]
    piv = []; row = 0
    for col in range(n):
        pr = next((i for i in range(row, m) if A[i][col] != 0), None)
        if pr is None: continue
        A[row], A[pr] = A[pr], A[row]
        pv = A[row][col]; A[row] = [x / pv for x in A[row]]
        for i in range(m):
            if i != row and A[i][col] != 0:
                f = A[i][col]; A[i] = [a - f * b for a, b in zip(A[i], A[row])]
        piv.append(col); row += 1
    if any(A[i][n] != 0 for i in range(row, m)):
        return None
    part = [Fr(0)] * n
    for i, col in enumerate(piv): part[col] = A[i][n]
    basis = []
    for f in [c for c in range(n) if c not in piv]:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, col in enumerate(piv): v[col] = -A[i][f]
        basis.append(v)
    return part, basis

def fixed_system(A, wo, r, tgt):
    c = len(wo)
    def G(p): return [x - y for x, y in zip(eval_affine(A, p, r), tgt(gaps_from(p, wo, r)))]
    g0 = G([0] * c)
    M = [[G([1 if q == k else 0 for q in range(c)])[t] - g0[t] for k in range(c)] for t in range(r)]
    return M, [-x for x in g0], G
