"""Generalized subsequence occurrences (appcw sec. 7.5, pp. 377-383): exact moments.

A source is (letters, pi, Q): a stationary order-1 Markov chain whose state is the
last letter (memoryless when every row of Q equals pi).  A generalized pattern is a
tuple of finite languages.  Omega_n counts d-tuples of disjoint, left-to-right
intervals spelling w_1 in W_1, ..., w_d in W_d (p. 378).

Exact first and second moments come from a transfer recursion over pairs of paths
of the occurrence automaton; `brute` enumerates texts as an independent oracle.
Standard library only; Fractions throughout.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def word_prob(w, src):
    letters, pi, Q = src
    p = pi[w[0]]
    for a, b in zip(w, w[1:]):
        p *= Q[a][b]
    return p


def lang_prob(B, src):
    return sum(word_prob(w, src) for w in B)


def count_occ(x, W):
    """Number of occurrences of the generalized pattern W in the text x (direct DP)."""
    d = len(W)
    n = len(x)
    # f[j][t] = number of ways to place W_1..W_j inside x[:t]
    f = [[0] * (n + 1) for _ in range(d + 1)]
    for t in range(n + 1):
        f[0][t] = 1
    for j in range(1, d + 1):
        for t in range(1, n + 1):
            s = f[j][t - 1]
            for w in W[j - 1]:
                L = len(w)
                if L <= t and x[t - L:t] == w:
                    s += f[j - 1][t - L]
            f[j][t] = s
    return f[d][n]


def brute(n, W, src):
    letters, pi, Q = src
    m1 = F(0)
    m2 = F(0)
    for t in product(letters, repeat=n):
        x = "".join(t)
        p = word_prob(x, src)
        c = count_occ(x, W)
        m1 += p * c
        m2 += p * c * c
    return m1, m2


def automaton(W):
    """States: ('g', j) gap after j words; ('w', j, w, pos) inside word w of W_{j+1}."""
    d = len(W)
    states = [("g", j) for j in range(d + 1)]
    for j in range(d):
        for w in W[j]:
            for pos in range(1, len(w)):
                states.append(("w", j, w, pos))
    idx = {s: i for i, s in enumerate(states)}

    def step(s, a):
        out = []
        if s[0] == "g":
            j = s[1]
            out.append(("g", j))
            if j < d:
                for w in W[j]:
                    if w[0] == a:
                        out.append(("g", j + 1) if len(w) == 1 else ("w", j, w, 1))
        else:
            _, j, w, pos = s
            if w[pos] == a:
                out.append(("g", j + 1) if pos + 1 == len(w) else ("w", j, w, pos + 1))
        return out

    return states, idx, step


def moments(nmax, W, src):
    """Return lists E[n], E2[n] for n = 0..nmax (exact)."""
    letters, pi, Q = src
    states, idx, step = automaton(W)
    d = len(W)
    S = len(states)
    trans = {a: [[idx[t] for t in step(s, a)] for s in states] for a in letters}
    start = idx[("g", 0)]
    fin = idx[("g", d)]
    # single-copy vector v[a][s]: expected number of paths ending in s, last letter a
    E = [F(1) if d == 0 else F(0)]
    E2 = [E[0]]
    v1 = None
    v2 = None
    for n in range(1, nmax + 1):
        if n == 1:
            nv1 = {a: [F(0)] * S for a in letters}
            nv2 = {a: {} for a in letters}
            for a in letters:
                for t in trans[a][start]:
                    nv1[a][t] += pi[a]
                for t1 in trans[a][start]:
                    for t2 in trans[a][start]:
                        nv2[a][(t1, t2)] = nv2[a].get((t1, t2), F(0)) + pi[a]
        else:
            nv1 = {a: [F(0)] * S for a in letters}
            nv2 = {a: {} for a in letters}
            for b in letters:
                for a in letters:
                    q = Q[a][b]
                    if q == 0:
                        continue
                    va = v1[a]
                    for s in range(S):
                        x = va[s]
                        if x:
                            for t in trans[b][s]:
                                nv1[b][t] += q * x
                    tb = trans[b]
                    acc = nv2[b]
                    for (s1, s2), x in v2[a].items():
                        qx = q * x
                        for t1 in tb[s1]:
                            for t2 in tb[s2]:
                                k = (t1, t2)
                                acc[k] = acc.get(k, F(0)) + qx
        v1, v2 = nv1, nv2
        E.append(sum(v1[a][fin] for a in letters))
        E2.append(sum(v2[a].get((fin, fin), F(0)) for a in letters))
    return E, E2


# ---- the printed quantities of (7.5.14)-(7.5.18) ----

def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_inv(A):
    n = len(A)
    M = [list(r) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]


def gap_sum_matrix(src):
    """K = sum_{k>=0} (Q^{k+1} - Pi) = Z - I, Z = (I - Q + Pi)^{-1}; indexed by letters."""
    letters, pi, Q = src
    n = len(letters)
    A = [[F(int(i == j)) - Q[a][b] + pi[b] for j, b in enumerate(letters)] for i, a in enumerate(letters)]
    Z = mat_inv(A)
    return {a: {b: Z[i][j] - F(int(i == j)) for j, b in enumerate(letters)} for i, a in enumerate(letters)}


def c_coef(B, C, src, K=None):
    """c(B, C) of (7.5.14): P(B)P(C)c = sum_k [P(B A^k C) - P(B)P(C)]."""
    letters, pi, Q = src
    if K is None:
        K = gap_sum_matrix(src)
    tot = F(0)
    for b in B:
        for c in C:
            tot += word_prob(b, src) * K[b[-1]][c[0]] * word_prob(c, src) / pi[c[0]]
    return tot / (lang_prob(B, src) * lang_prob(C, src))


def c_coef_truncated(B, C, src, kmax):
    letters, pi, Q = src
    tot = F(0)
    PB, PC = lang_prob(B, src), lang_prob(C, src)
    Qk = Q  # Q^{k+1}
    for k in range(kmax + 1):
        s = F(0)
        for b in B:
            for c in C:
                s += word_prob(b, src) * Qk[b[-1]][c[0]] * word_prob(c, src) / pi[c[0]]
        tot += s - PB * PC
        Qk = {a: {x: sum(Qk[a][y] * Q[y][x] for y in letters) for x in letters} for a in letters}
    return tot / (PB * PC)


def overlap_triples(B, C):
    """All (b, u, c) with u nonempty, bu in X, uc in Y, ordered by (X, Y) in {(B,C),(C,B)}.
    Returns dict: triple -> set of orders in which it arises."""
    out = {}
    for X, Y, tag in ((B, C, "BC"), (C, B, "CB")):
        for x in X:
            for y in Y:
                for L in range(1, min(len(x), len(y)) + 1):
                    if x[len(x) - L:] == y[:L]:
                        trip = (x[:len(x) - L], x[len(x) - L:], y[L:])
                        out.setdefault(trip, set()).add(tag)
    return out


def d_coef(B, C, src, reading):
    trips = overlap_triples(B, C)
    PB, PC = lang_prob(B, src), lang_prob(C, src)
    if reading == "set":
        words = {b + u + c for (b, u, c) in trips}
        tot = sum(word_prob(w, src) for w in words)
    elif reading == "union":  # each triple once
        tot = sum(word_prob(b + u + c, src) for (b, u, c) in trips)
    elif reading == "ordered":  # each (triple, order) once, full coincidence once
        tot = F(0)
        for (b, u, c), tags in trips.items():
            k = len(tags)
            if b == "" and c == "":
                k = 1
            tot += k * word_prob(b + u + c, src)
    elif reading == "placements":  # every consistent relative placement of x in B, y in C
        # whose intervals intersect (post-freeze repair; containment included)
        tot = F(0)
        for x in B:
            for y in C:
                for s in range(-(len(y) - 1), len(x)):
                    lo, hi = min(0, s), max(len(x), s + len(y))
                    buf = [None] * (hi - lo)
                    ok = True
                    for i, ch in enumerate(x):
                        buf[i - lo] = ch
                    for i, ch in enumerate(y):
                        k = s + i - lo
                        if buf[k] is not None and buf[k] != ch:
                            ok = False
                            break
                        buf[k] = ch
                    if ok:
                        tot += word_prob("".join(buf), src)
    else:
        raise ValueError(reading)
    return tot / (PB * PC)


def printed_mean_terms(W, src):
    d = len(W)
    PW = F(1)
    for B in W:
        PW *= lang_prob(B, src)
    T = sum(sum(len(w) * word_prob(w, src) for w in B) / lang_prob(B, src) for B in W)
    K = gap_sum_matrix(src)
    Cw = sum((c_coef(W[i - 1], W[i], src, K) for i in range(1, d)), F(0))
    return PW, T, Cw


def printed_sigma2(W, src, reading):
    d = len(W)
    PW, T, _ = printed_mean_terms(W, src)
    K = gap_sum_matrix(src)
    mW = F(0)
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            B, C = W[i - 1], W[j - 1]
            m = c_coef(B, C, src, K) + c_coef(C, B, src, K) + d_coef(B, C, src, reading)
            mW += comb(i + j - 2, i - 1) * comb(2 * d - i - j, d - i) * m
    from math import factorial
    return PW * PW * (F(d) - 2 * T) / (factorial(d) * factorial(d - 1)) + PW * PW * mW / factorial(2 * d - 1)


def poly_fit(xs, ys):
    """Exact Newton/Lagrange fit; returns coefficient list c[0..deg] (deg = len-1)."""
    n = len(xs)
    coef = [F(0)] * n
    for i in range(n):
        # basis polynomial l_i
        num = [F(1)]
        den = F(1)
        for j in range(n):
            if j == i:
                continue
            num = [F(0)] + num
            for k in range(len(num) - 1):
                num[k] -= xs[j] * num[k + 1]
            den *= xs[i] - xs[j]
        for k in range(n):
            coef[k] += ys[i] * num[k] / den
    return coef


def poly_eval(c, x):
    return sum(ck * x ** k for k, ck in enumerate(c))
