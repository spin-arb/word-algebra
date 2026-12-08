"""Exact checks of Lothaire III sec. 7.5 (appcw-ms pp. 377-383) on a finite realisation.

Realisation (LOG.md): a first-order Markov source with transition matrix P and
stationary vector pi acts on step functions; in mass coordinates indexed by the
next letter, G_b has column b equal to (p_{b,a})_a and zeros elsewhere, G = P^T,
integration is the all-ones row and the dominant projector is pi 1^T.
All arithmetic is exact (sympy Rational). Run: python3 -I operators.py
"""
from itertools import product
from math import comb, factorial
import sympy as sp

R = sp.Rational
z, y = sp.symbols("z y")


class Source:
    def __init__(self, name, letters, P):
        self.name, self.A = name, letters
        self.V = len(letters)
        self.P = sp.Matrix(P)
        assert all(sum(self.P.row(i)) == 1 for i in range(self.V))
        ns = (self.P.T - sp.eye(self.V)).nullspace()[0]
        self.pi = ns / sum(ns)
        self.one = sp.ones(1, self.V)
        self.idx = {a: i for i, a in enumerate(letters)}
        self.Gl = {}
        for b in letters:
            j = self.idx[b]
            M = sp.zeros(self.V, self.V)
            for a in letters:
                M[self.idx[a], j] = self.P[j, self.idx[a]]
            self.Gl[b] = M
        self.G = sum(self.Gl.values(), sp.zeros(self.V, self.V))
        self.Proj = self.pi * self.one
        self.N = self.G - self.Proj

    def Gw(self, w):
        M = sp.eye(self.V)
        for x in w:  # (7.1.3): G_{w.u} = G_u o G_w, first letter applied first
            M = self.Gl[x] * M
        return M

    def prob(self, w):  # direct chain probability, independent of the operators
        if not w:
            return R(1)
        p = self.pi[self.idx[w[0]]]
        for s, t in zip(w, w[1:]):
            p *= self.P[self.idx[s], self.idx[t]]
        return p

    def op(self, lang, zz=1):
        return sum((zz ** len(w) * self.Gw(w) for w in lang), sp.zeros(self.V, self.V))

    def PL(self, lang):
        return sum(self.prob(w) for w in lang)

    def words(self, n):
        return ["".join(t) for t in product(self.A, repeat=n)]


SOURCES = [
    Source("M1", "ab", [[R(1, 3), R(2, 3)], [R(3, 4), R(1, 4)]]),
    Source("M2", "abc", [[R(1, 2), R(1, 4), R(1, 4)], [R(1, 5), R(1, 5), R(3, 5)], [R(1, 3), R(1, 2), R(1, 6)]]),
    Source("B1", "ab", [[R(1, 3), R(2, 3)], [R(1, 3), R(2, 3)]]),
]
PATTERNS = {
    "ab": {"W1": [["a"], ["b"]], "W2": [["ab"], ["ba", "b"]], "W3": [["a", "bb"], ["aa"], ["b"]],
           "W4": [["aba"]], "W5": [["ab", "b"], ["ab", "b"]]},
    "abc": {"W6": [["ac"], ["b", "ca"]], "W7": [["a"], ["b"], ["c"]]},
}

out = []
READINGS = ("R1", "R2", "R3")


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


def check(label, ok):
    say(("PASS " if ok else "FAIL ") + label)
    return ok


# ---------------------------------------------------------------- 7.1 / 7.5.1
def operator_identities(S):
    I = sp.eye(S.V)
    check(f"{S.name} (7.1.2) P(w) = int G_w[phi] for all w, |w|<=4",
          all((S.one * S.Gw(w) * S.pi)[0] == S.prob(w) for n in range(1, 5) for w in S.words(n)))
    check(f"{S.name} (7.1.3) G_(wu) = G_u G_w, |w|,|u|<=2",
          all(S.Gw(w + u) == S.Gl[u[-1]] * S.Gw(w + u[:-1]) for w in S.words(2) for u in S.words(2)))
    check(f"{S.name} G pi = pi, 1 G = 1 (lambda = 1, phi stationary, 1 left eigenvector)",
          S.G * S.pi == S.pi and S.one * S.G == S.one)
    check(f"{S.name} (7.5.6) P o P = P", S.Proj * S.Proj == S.Proj)
    check(f"{S.name} (7.5.7) P o N = N o P = 0", S.Proj * S.N == sp.zeros(S.V) and S.N * S.Proj == sp.zeros(S.V))
    check(f"{S.name} (7.5.8) G^i = P + N^i, 1<=i<=8", all(S.G ** i == S.Proj + S.N ** i for i in range(1, 9)))
    lhs = (I - z * S.G).inv()
    Rz = (I - z * S.N).inv() - S.Proj
    check(f"{S.name} (7.5.9) (I-zG)^-1 = P/(1-z) + R(z)", sp.simplify(lhs - S.Proj / (1 - z) - Rz) == sp.zeros(S.V))
    ser = sp.zeros(S.V)
    for k in range(9):
        ser += z ** k * (S.G ** k - S.Proj)
    diff = (Rz - ser).applyfunc(lambda e: sp.series(e, z, 0, 9).removeO())
    check(f"{S.name} (7.5.10) R(z) = sum_k z^k (G^k - P) to order z^8", sp.simplify(diff) == sp.zeros(S.V))
    g = sp.Matrix(sp.symbols(f"g0:{S.V}"))
    check(f"{S.name} (7.5.11) N[phi] = 0 and P[g] = phi int g",
          S.N * S.pi == sp.zeros(S.V, 1) and sp.simplify(S.Proj * g - S.pi * (S.one * g)[0]) == sp.zeros(S.V, 1))
    check(f"{S.name} (7.5.12) int P[g] = int g, int N[g] = 0",
          sp.expand((S.one * S.Proj * g)[0] - (S.one * g)[0]) == 0 and sp.expand((S.one * S.N * g)[0]) == 0)
    ev = sorted(S.N.eigenvals(), key=lambda e: -abs(complex(e)))
    say(f"  {S.name} spectrum of N: {ev}; spectral radius nu = {max(abs(complex(e)) for e in ev):.6f} < 1")
    # (7.5.13) for finite (hence nondense) languages
    langs = [l for pats in PATTERNS.get(S.A, {}).values() for l in pats]
    check(f"{S.name} (7.5.13) int P B P[g] = P(B) int g for every panel language",
          all(sp.expand((S.one * S.Proj * S.op(B) * S.Proj * g)[0] - S.PL(B) * (S.one * g)[0]) == 0 for B in langs))
    # (7.1.2) for arbitrary functions and the eigenvalue remark of p. 378
    a = S.A[0]
    e = sp.zeros(S.V, 1); e[S.idx[S.A[-1]]] = 1
    say(f"  {S.name} p. 378 'P(w) int f = int G_w[f] for any f': w = {a}, f = indicator of I_{S.A[-1]}: "
        f"int G_w[f] = {(S.one * S.Gw(a) * e)[0]}, P(w) int f = {S.prob(a) * (S.one * e)[0]}")
    bad = []
    for n in (1, 2, 3):
        for w in S.words(n):
            if S.prob(w) != 0 and S.prob(w) not in S.Gw(w).eigenvals():
                bad.append((w, S.prob(w), list(S.Gw(w).eigenvals())))
    say(f"  {S.name} p. 378 'P(w) is an eigenvalue of G_w': {len(bad)} failures among |w|<=3; first: {bad[:2]}")
    return Rz


def corr_c(S, B, C):
    """(7.5.14): P(B)P(C) c(B,C) = int C o R(1) o B [phi]."""
    R1 = (sp.eye(S.V) - S.N).inv() - S.Proj
    return (S.one * S.op(C) * R1 * S.op(B) * S.pi)[0] / (S.PL(B) * S.PL(C))


def check_corr(S):
    langs = [l for pats in PATTERNS[S.A].values() for l in pats]
    ok = True
    for B in langs:
        for C in langs:
            closed = corr_c(S, B, C) * S.PL(B) * S.PL(C)
            # direct: P(B A^k C) by explicit word sums, k <= 4, compared with the operator term
            for k in range(5):
                direct = sum(S.prob(b + x + c) for b in B for c in C for x in S.words(k))
                opk = (S.one * S.op(C) * S.G ** k * S.op(B) * S.pi)[0]
                ok &= direct == opk
            # the series sum_k [P(B A^k C) - P(B)P(C)] equals the closed form: tail is a geometric series in N
            Kt = 40
            partial = sum((S.one * S.op(C) * (S.G ** k - S.Proj) * S.op(B) * S.pi)[0] for k in range(Kt))
            tail = (S.one * S.op(C) * S.N ** Kt * (sp.eye(S.V) - S.N).inv() * S.op(B) * S.pi)[0]
            ok &= sp.simplify(partial + tail - closed) == 0
    check(f"{S.name} (7.5.14) P(B A^k C) = int C G^k B [phi] by explicit words (k<=4) and the series identity, all panel pairs", ok)


# --------------------------------------------------------------- Theorem 7.5.1
def occ_count(text, W):
    """Number of occurrences of the generalised pattern W as ordered disjoint blocks (7.5.2)."""
    d = len(W)
    n = len(text)
    # f[i][p] = number of ways to place blocks i..d-1 in text[p:]
    f = [[0] * (n + 2) for _ in range(d + 1)]
    for p in range(n + 1):
        f[d][p] = 1
    for i in range(d - 1, -1, -1):
        for p in range(n, -1, -1):
            tot = f[i][p + 1] if p < n else 0
            for w in W[i]:
                if text.startswith(w, p):
                    tot += f[i + 1][p + len(w)]
            f[i][p] = tot
    return f[0][0]


def mean_gf(S, W):
    Q = (sp.eye(S.V) - z * S.G).inv()
    M = Q
    for Wi in W:
        M = Q * S.op(Wi, z) * M
    return sp.cancel((S.one * M * S.pi)[0])


def laurent_at_1(F, order):
    """Coefficients a_j of (1-z)^{-j}, j = order..1, in the principal part of F at z = 1."""
    Fy = sp.cancel(F.subs(z, 1 - y))
    num, den = sp.fraction(Fy)
    m = 0
    while sp.expand(den).subs(y, 0) == 0:
        den = sp.cancel(den / y); m += 1
    s = sp.series(num / den, y, 0, m + 1).removeO()
    return {j: sp.nsimplify(sp.expand(s).coeff(y, m - j)) for j in range(1, m + 1)}, m


def theorem_751_mean(S, name, W):
    d = len(W)
    F = mean_gf(S, W)
    # brute force E(Omega_n), n <= 9
    ser = sp.series(F, z, 0, 10).removeO()
    ok = all(sum(S.prob(t) * occ_count(t, W) for t in S.words(n)) == ser.coeff(z, n) for n in range(0, 10))
    check(f"{S.name} {name} operator GF of E(Omega_n) = brute force over all texts, n <= 9", ok)
    a, m = laurent_at_1(F, d + 1)
    PW = sp.prod([S.PL(Wi) for Wi in W])
    T = sum(sum(len(w) * S.prob(w) for w in Wi) / S.PL(Wi) for Wi in W)
    Cw = sum(corr_c(S, W[i - 1], W[i]) for i in range(1, d))
    check(f"{S.name} {name} Thm 7.5.1(i): pole order {m} = d+1, a_(d+1) = P(W) = {PW}", m == d + 1 and a[d + 1] == PW)
    check(f"{S.name} {name} Thm 7.5.1(i): a_d = P(W)[C(W) - T(W)] = {PW * (Cw - T)} (got {a[d]})", a[d] == PW * (Cw - T))
    return F, PW, T


# ----------------------------------------------------- variance via automaton
def occurrence_nfa(W):
    """States: ('g', i) gap after i blocks; ('t', i, s) inside block i+1 having read prefix s.
    Accepting paths on a text are in bijection with occurrences."""
    d = len(W)
    states = [("g", i) for i in range(d + 1)]
    for i, Wi in enumerate(W):
        prefs = sorted({w[:k] for w in Wi for k in range(1, len(w))})
        states += [("t", i, s) for s in prefs]
    ix = {s: k for k, s in enumerate(states)}
    letters = sorted({c for Wi in W for w in Wi for c in w})

    def step(st, x):
        res = []
        if st[0] == "g":
            i = st[1]
            res.append(("g", i))
            if i < d:
                res += enter(i, x)
        else:
            _, i, s = st
            res += enter(i, s + x)
        return res

    def enter(i, s):
        r = []
        if s in W[i]:
            r.append(("g", i + 1))
        if ("t", i, s) in ix:
            r.append(("t", i, s))
        return r

    return states, ix, step


def exact_moments(S, W, K):
    """Exact E(Omega_n) and E(Omega_n^2), n <= K, by the Markov x NFA x NFA transfer realisation."""
    states, ix, step = occurrence_nfa(W)
    ns = len(states)
    from fractions import Fraction as Fr
    Pf = [[Fr(int(sp.numer(S.P[i, j])), int(sp.denom(S.P[i, j]))) for j in range(S.V)] for i in range(S.V)]
    pif = [Fr(int(sp.numer(S.pi[i])), int(sp.denom(S.pi[i]))) for i in range(S.V)]
    trans = {}
    for st in states:
        for x in S.A:
            trans[(ix[st], x)] = [ix[t] for t in step(st, x)]
    g0, acc = ix[("g", 0)], ix[("g", len(W))]
    # one-occurrence vector v1[(letter, q)] and pair vector v2[(letter, q1, q2)]
    m1 = [Fr(0)] * (K + 1)
    m2 = [Fr(0)] * (K + 1)
    m1[0] = Fr(1) if len(W) == 0 else Fr(0)
    v1 = v2 = None
    for n in range(1, K + 1):
        n1, n2 = {}, {}
        for x in S.A:
            xi = S.idx[x]
            if n == 1:
                px = {None: pif[xi]}
                src1 = {(None, g0): Fr(1)}
                src2 = {(None, g0, g0): Fr(1)}
            else:
                src1, src2 = v1, v2
            for (l, q), val in src1.items():
                p = pif[xi] if l is None else Pf[l][xi]
                if p == 0:
                    continue
                for t in trans[(q, x)]:
                    key = (xi, t)
                    n1[key] = n1.get(key, 0) + val * p
            for (l, q1, q2), val in src2.items():
                p = pif[xi] if l is None else Pf[l][xi]
                if p == 0:
                    continue
                for t1 in trans[(q1, x)]:
                    for t2 in trans[(q2, x)]:
                        key = (xi, t1, t2)
                        n2[key] = n2.get(key, 0) + val * p
        v1, v2 = n1, n2
        m1[n] = sum(v for (l, q), v in v1.items() if q == acc)
        m2[n] = sum(v for (l, q1, q2), v in v2.items() if q1 == acc and q2 == acc)
    return m1, m2, ns


def poly_part(seq, S, nmult, maxdeg):
    """Exact polynomial part of a sequence s_n = Q(n) + sum c_j mu_j^n n^k (mu_j in spec(P)\\{1} or 0, mult <= nmult).
    Annihilate the non-unit part with g(E) = E^nmult * h(E)^nmult, h = charpoly(P)/(x-1); then invert g(E) on
    polynomials of degree <= maxdeg (g(1) != 0)."""
    x = sp.symbols("x")
    h = sp.quo(S.P.charpoly(x).as_expr(), x - 1, x)
    g = sp.Poly(sp.expand(x ** nmult * h ** nmult), x)
    co = g.all_coeffs()[::-1]  # co[j] multiplies s_{n+j}
    D = len(co) - 1
    t = [sum(co[j] * seq[n + j] for j in range(D + 1)) for n in range(maxdeg + 2)]
    # t is a polynomial of degree <= maxdeg; fit it exactly
    nn = sp.symbols("n")
    tp = sp.interpolate([(i, t[i]) for i in range(maxdeg + 1)], nn)
    assert sp.expand(tp.subs(nn, maxdeg + 1) - t[maxdeg + 1]) == 0, "annihilated sequence not polynomial"
    # solve g(E) Q = tp for polynomial Q of degree maxdeg
    cs = sp.symbols(f"q0:{maxdeg + 1}")
    Q = sum(cs[k] * nn ** k for k in range(maxdeg + 1))
    lhs = sum(co[j] * Q.subs(nn, nn + j) for j in range(D + 1))
    sol = sp.solve(sp.Poly(sp.expand(lhs - tp), nn).all_coeffs(), cs, dict=True)[0]
    return sp.expand(Q.subs(sol)), nn


def overlap_prob(S, B, C, reading):
    """P(B up C) under the frozen readings R1-R3 (LOG.md)."""
    confs = []  # (first word, second word, overlap length)

    def add(F, G):
        for f in F:
            for g in G:
                for L in range(1, min(len(f), len(g)) + 1):
                    if f[len(f) - L:] == g[:L]:
                        confs.append((f, g, L))

    add(B, C)
    add(C, B)
    if reading == "R4":  # post-hoc: every intersecting placement of f in B and g in C, counted once
        tot = 0
        for f in B:
            for g in C:
                for off in range(-len(g) + 1, len(f)):
                    lo, hi = min(0, off), max(len(f), off + len(g))
                    word = [None] * (hi - lo)
                    okp = True
                    for i, ch in enumerate(f):
                        word[i - lo] = ch
                    for i, ch in enumerate(g):
                        k = off + i - lo
                        if word[k] is not None and word[k] != ch:
                            okp = False; break
                        word[k] = ch
                    if okp:
                        tot += S.prob("".join(word))
        return tot
    if reading == "R1":
        confs = list(dict.fromkeys(confs))
    elif reading == "R2":
        seen = set(); keep = []
        for c in confs:
            f, g, L = c
            full = (L == len(f) == len(g))
            if full and c in seen:
                continue
            seen.add(c); keep.append(c)
        confs = keep
    return sum(S.prob(f + g[L:]) for f, g, L in confs)


def sigma2_printed(S, W, reading):
    d = len(W)
    PW = sp.prod([S.PL(Wi) for Wi in W])
    T = sum(sum(len(w) * S.prob(w) for w in Wi) / S.PL(Wi) for Wi in W)
    mtot = 0
    for i in range(1, d + 1):
        for j in range(1, d + 1):
            B, C = W[i - 1], W[j - 1]
            mij = corr_c(S, B, C) + corr_c(S, C, B) + overlap_prob(S, B, C, reading) / (S.PL(B) * S.PL(C))
            mtot += comb(i + j - 2, i - 1) * comb(2 * d - i - j, d - i) * mij
    return PW ** 2 * (R(d) - 2 * T) / (factorial(d) * factorial(d - 1)) + PW ** 2 * mtot / factorial(2 * d - 1)


def theorem_751_var(S, name, W):
    d = len(W)
    states, _, _ = occurrence_nfa(W)
    ns = len(states)
    mult = ns * ns * S.V
    hdeg = S.V - 1
    K = mult * (1 + hdeg) + 2 * d + 4
    m1, m2, _ = exact_moments(S, W, K)
    # brute-force cross-check of the automaton at small n
    ok = all(sum(S.prob(t) * occ_count(t, W) ** 2 for t in S.words(n)) == m2[n] and
             sum(S.prob(t) * occ_count(t, W) for t in S.words(n)) == m1[n] for n in range(1, 8))
    check(f"{S.name} {name} automaton moments = brute force, n <= 7", ok)
    q1, nn = poly_part([sp.Rational(v.numerator, v.denominator) for v in m1], S, mult, d)
    q2, _ = poly_part([sp.Rational(v.numerator, v.denominator) for v in m2], S, mult, 2 * d)
    var = sp.Poly(sp.expand(q2 - q1 ** 2), nn)
    lead = var.coeff_monomial(nn ** (2 * d - 1))
    check(f"{S.name} {name} Var(Omega_n) polynomial part has degree 2d-1 = {2 * d - 1}", var.degree() == 2 * d - 1)
    say(f"  {S.name} {name} exact sigma^2 = {lead} = {float(lead):.10g}")
    for rd in READINGS:
        s2 = sp.nsimplify(sigma2_printed(S, W, rd))
        say(f"  {S.name} {name} printed sigma^2 under {rd}: {s2} ({'equal' if s2 == lead else 'differs'})")
    return lead, q1, q2


if __name__ == "__main__":  # noqa
    for S in SOURCES:
        say(f"== source {S.name}: P = {S.P.tolist()}, pi = {list(S.pi)}")
        operator_identities(S)
        check_corr(S)
        for name, W in PATTERNS[S.A].items():
            theorem_751_mean(S, name, W)
            theorem_751_var(S, name, W)
    with open(__file__.replace("operators.py", "operators.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
