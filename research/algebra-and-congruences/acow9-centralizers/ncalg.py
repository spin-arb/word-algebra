"""Noncommutative polynomials over F_P and the constructions of Lothaire II ch. 9.

Independent implementation (claim algebra-and-congruences--acow9-centralizers).
A polynomial is a dict {word (tuple of letters): coefficient in F_P}, zero
coefficients removed. Letters are small ints ordered as ints.
"""
from __future__ import annotations

import itertools

import numpy as np

P = 2147483647  # 2^31 - 1, prime; k = F_P


# ---------------------------------------------------------------- arithmetic
def norm(a):
    return {w: c % P for w, c in a.items() if c % P}


def add(a, b, s=1):
    out = dict(a)
    for w, c in b.items():
        out[w] = (out.get(w, 0) + s * c) % P
    return {w: c for w, c in out.items() if c}


def mul(a, b):
    out = {}
    for u, c in a.items():
        for v, d in b.items():
            w = u + v
            out[w] = (out.get(w, 0) + c * d) % P
    return {w: c for w, c in out.items() if c}


def scal(c, a):
    return norm({w: c * x for w, x in a.items()})


def power(a, n):
    out = {(): 1}
    for _ in range(n):
        out = mul(out, a)
    return out


def word(*letters):
    return {tuple(letters): 1}


def deg(a):
    return max((len(w) for w in a), default=-1)


def commutator(a, b):
    return add(mul(a, b), mul(b, a), -1)


def inv(c):
    return pow(c % P, P - 2, P)


# ------------------------------------------- leader order and division (9.2.1)
def leader(a):
    """Greatest word of a in the order: longer first, then lexicographic."""
    return max(a, key=lambda w: (len(w), w))


def divide(a, b, trace=None):
    """Leader-based left division a = b q + r, deg r < deg b (Thm 9.2.1).

    Returns (q, r) or None if some step finds that leader(b) is not a prefix
    of the current leader (which the theorem excludes when a, b have a
    nonzero common right multiple). trace, if a list, receives step records.
    """
    q, cur = {}, dict(a)
    db = deg(b)
    lb = leader(b)
    lc_b = b[lb]
    while cur and deg(cur) >= db:
        lu = leader(cur)
        if lu[: len(lb)] != lb:
            if trace is not None:
                trace.append(("non-prefix", lu, lb))
            return None
        u1 = lu[len(lb):]
        lam = cur[lu] * inv(lc_b) % P
        q = add(q, {u1: lam})
        cur = add(cur, mul(b, {u1: lam}), -1)
        if trace is not None:
            trace.append(("step", lu, u1))
    return q, cur


# ---------------------------------------------------- omega order (9.4.1)
def omega_cmp(u, v):
    """Compare u^omega and v^omega lexicographically; -1, 0, 1.

    Agreement on the first |u|+|v| letters forces equality (Fine-Wilf)."""
    n = len(u) + len(v)
    for i in range(n):
        x, y = u[i % len(u)], v[i % len(v)]
        if x != y:
            return -1 if x < y else 1
    return 0


def primitive_root(w):
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w[:d] * (n // d) == w:
            return w[:d]
    return w


def omega_max_root(Y):
    """The shortest m with m^omega maximal over nonempty words in Y."""
    best = None
    for a in Y:
        for w in a:
            if not w:
                continue
            if best is None or omega_cmp(w, best) > 0:
                best = w
    return None if best is None else primitive_root(best)


def project_powers(a, m):
    """f(a): keep the coefficients of the words m^n, n >= 0."""
    out = {}
    for w, c in a.items():
        if len(w) % len(m) == 0 and w == m * (len(w) // len(m)):
            out[w] = c
    return out


# --------------------------------------------- centralizers by linear algebra
def words_upto(alphabet, D):
    out = []
    for n in range(D + 1):
        out.extend(itertools.product(alphabet, repeat=n))
    return out


def nullspace_mod(M):
    """Basis (rows) of the right nullspace of M over F_P. M: int64 array."""
    M = M.copy() % P
    rows, cols = M.shape
    piv_cols = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + nz[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * inv(int(M[r, c]))) % P
        col = M[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if nzr.size:
            # M[i] -= col[i] * M[r], done in two halves to stay below 2^63
            f = col[nzr][:, None]
            row = M[r][None, :]
            lo = row & 0xFFFF
            hi = row >> 16
            t = (f * hi) % P
            t = (t * 65536) % P
            t = (t + f * lo) % P
            M[nzr] = (M[nzr] - t) % P
        piv_cols.append(c)
        r += 1
    free = [c for c in range(cols) if c not in set(piv_cols)]
    basis = []
    for fc in free:
        v = np.zeros(cols, dtype=np.int64)
        v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = (-M[i, fc]) % P
        basis.append(v)
    return basis


def centralizer_upto(p, alphabet, D):
    """Basis of Z_{<=D} = {r : deg r <= D, p r = r p} over F_P."""
    cols = words_upto(alphabet, D)
    dp = deg(p)
    eq_words = words_upto(alphabet, D + dp)
    idx = {w: i for i, w in enumerate(eq_words)}
    M = np.zeros((len(eq_words), len(cols)), dtype=np.int64)
    for j, w in enumerate(cols):
        c = commutator(p, {w: 1})
        for u, x in c.items():
            M[idx[u], j] = x
    keep = np.nonzero(M.any(axis=1))[0]
    basis = nullspace_mod(M[keep])
    return [{cols[i]: int(v[i]) for i in np.nonzero(v)[0]} for v in basis]


def span_rank(polys):
    """Rank over F_P of a list of polynomials."""
    if not polys:
        return 0
    ws = sorted({w for a in polys for w in a})
    idx = {w: i for i, w in enumerate(ws)}
    M = np.zeros((len(polys), len(ws)), dtype=np.int64)
    for i, a in enumerate(polys):
        for w, c in a.items():
            M[i, idx[w]] = c
    # rank = cols - nullity of M^T ... use rows: rank of M = len(polys) - dim left nullspace
    return len(polys) - len(nullspace_mod(M.T.copy()))


def degree_profile(basis):
    """Degrees attained by nonzero elements of span(basis): reduce to echelon
    form with respect to leaders; the set of leader degrees is the answer."""
    rows = [dict(b) for b in basis]
    out = []
    while rows:
        rows.sort(key=lambda a: (len(leader(a)), leader(a)), reverse=True)
        top = rows.pop(0)
        lt = leader(top)
        out.append(top)
        new = []
        for a in rows:
            if lt in a:
                a = add(a, scal(a[lt] * inv(top[lt]), top), -1)
            if a:
                new.append(a)
        rows = new
    return out  # elements with pairwise distinct leaders
