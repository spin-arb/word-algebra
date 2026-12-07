"""Word-level notions for several patterns, appcw ch. 6 sec. 6.6 (definitions only, written for this investigation)."""
from itertools import product

def P(u, v):
    """P(u, v) of p. 295: shifts p in 1..|u|-1 at which v can start inside u, compatibly."""
    lu, lv = len(u), len(v)
    return [p for p in range(1, lu) if all(v[i] == u[i + p] for i in range(min(lu - p, lv)))]

def occ(text, w):
    """1-based start positions."""
    l = len(w)
    return [i + 1 for i in range(len(text) - l + 1) if text[i:i + l] == w]

def reduced(fam):
    """(A1): no word of the family is a factor of another."""
    return all(a == b or a not in b for a in fam for b in fam) and len(set(fam)) == len(fam)

def words(alpha, lmin, lmax):
    for l in range(lmin, lmax + 1):
        for t in product(alpha, repeat=l):
            yield ''.join(t)

def families(alpha, lmin, lmax, q):
    ws = list(words(alpha, lmin, lmax))
    from itertools import combinations
    for fam in combinations(ws, q):
        if reduced(fam):
            yield fam

def det(M):
    """Exact determinant over Q by elimination."""
    from fractions import Fraction as F
    m = [[F(x) for x in r] for r in M]
    n, d = len(m), F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return d

def solve(A, b):
    """Exact solution of A x = b over Q; None if singular."""
    from fractions import Fraction as F
    n = len(A)
    m = [[F(x) for x in A[i]] + [F(b[i])] for i in range(n)]
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None:
            return None
        m[c], m[piv] = m[piv], m[c]
        pv = m[c][c]
        m[c] = [x / pv for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [m[i][n] for i in range(n)]
