"""Exact and numerical checks of Lothaire III sec. 7.6 (appcw-ms pp. 383-394), memoryless sources.
Run: python3 -I section76.py"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, floor, sqrt, log
import mpmath as mp
import sympy as sp

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


def check(label, ok):
    say(("PASS " if ok else "FAIL ") + label)


SRC = {"B1": {"a": Fr(1, 3), "b": Fr(2, 3)}, "U2": {"a": Fr(1, 2), "b": Fr(1, 2)}}


def P(p, w):
    r = Fr(1)
    for c in w:
        r *= p[c]
    return r


def words(A, k):
    return ["".join(t) for t in product(A, repeat=k)]


def has_period(w, i):
    return all(w[j] == w[j + i] for j in range(len(w) - i))


# (7.6.7): probability that a random word of length k has period i (border k - i)
for name, p in SRC.items():
    ok = True
    for k in range(1, 15):
        W = words("ab", k)
        for i in range(1, k + 1):
            q, r = divmod(k, i)
            formula = sum(pj ** (q + 1) for pj in p.values()) ** r * sum(pj ** q for pj in p.values()) ** (i - r)
            direct = sum(P(p, w) for w in W if has_period(w, i))
            ok &= formula == direct
            pm = max(p.values())
            ok &= direct <= pm ** (k - i)
    check(f"{name} (7.6.7) exact by enumeration and the bound P_k(k-i in P(w)) <= p^(k-i), k <= 14", ok)


def autocorr(p, w, z):
    m = len(w)
    return sum(P(p, w[kk:]) * z ** (m - kk) for kk in range(1, m + 1) if w[:kk] == w[m - kk:])


# (7.6.6) with the constants of the proof: delta = sqrt(p), theta = 1/(1-p), rho = 1.1
for name, p in SRC.items():
    pm = float(max(p.values()))
    delta, theta, rho = sqrt(pm), 1 / (1 - pm), 1.1
    ok = rho * delta < 1
    worst = 1.0
    for k in range(1, 17):
        mass = sum(float(P(p, w)) for w in words("ab", k)
                   if abs(float(autocorr(p, w, Fr(11, 10))) - 1) <= (rho * delta) ** k * theta)
        ok &= mass >= 1 - theta * delta ** k - 1e-12
        worst = min(worst, mass - (1 - theta * delta ** k))
    check(f"{name} (7.6.6) with delta=sqrt(p_max), theta=1/(1-p_max), rho=1.1, k <= 16 (min slack {worst:.4g})", ok)


# D_n(i), the chain before (7.6.1), Lemma 7.6.1 (7.6.2) and Lemma 7.6.3, coefficientwise
def occ(text, w):
    return sum(1 for i in range(len(text) - len(w) + 1) if text.startswith(w, i))


def Dn_dist(p, n):
    dist = {}
    for t in words("ab", n):
        pt = P(p, t)
        for i in range(n):
            best = 0
            for k in range(1, n - i + 1):
                if occ(t, t[i:i + k]) >= 2:
                    best = k
            dist[best] = dist.get(best, 0) + pt / n
    return dist


z, u = sp.symbols("z u")
for name, p in SRC.items():
    okchain_printed = okchain_fixed = ok762 = True
    for n in range(1, 9):
        dist = Dn_dist(p, n)
        for k in range(1, n + 1):
            lhs = sum(v for l, v in dist.items() if l >= k)
            P1 = sum(sum(P(p, t) for t in words("ab", n) if occ(t, w) == 1) for w in words("ab", k))
            okchain_printed &= lhs == 1 - P1 / n
            okchain_fixed &= lhs == Fr(n - k + 1, n) - P1 / n
    check(f"{name} p. 384 chain as printed: P(D_n >= k) = 1 - (1/n) sum_w P(N_n(w) = 1), 1 <= k <= n <= 8", okchain_printed)
    check(f"{name} p. 384 chain with the window count: P(D_n >= k) = (n-k+1)/n - (1/n) sum_w P(N_n(w) = 1)", okchain_fixed)
    # (7.6.2) coefficientwise: compare [z^n] of the printed right side with n D_n(u) and with D_n(u)
    nmax = 6
    rhs = 0
    for k in range(1, nmax + 1):
        for w in words("ab", k):
            Sw = sum(sp.Rational(int(c.numerator), int(c.denominator)) * z ** e
                     for e, c in [(len(w) - kk, P(p, w[kk:])) for kk in range(1, k + 1) if w[:kk] == w[k - kk:]])
            Pw = sp.Rational(P(p, w).numerator, P(p, w).denominator)
            Dw = (1 - z) * Sw + z ** k * Pw
            rhs += (z * u) ** k * Pw / Dw ** 2
    rhs_s = sp.series((1 - u) / u * rhs, z, 0, nmax + 1).removeO()
    res = []
    for n in range(1, nmax + 1):
        dist = Dn_dist(p, n)
        Dn = sum(sp.Rational(v.numerator, v.denominator) * u ** l for l, v in dist.items())
        cn = sp.expand(rhs_s.coeff(z, n))
        res.append((sp.simplify(cn - n * Dn) == 0, sp.simplify(cn - Dn) == 0,
                    sp.simplify(cn - n * Dn + sum(u ** j for j in range(1, n + 1))) == 0))
    say(f"  {name} (7.6.2) [z^n] RHS = n D_n(u)? {[r[0] for r in res]}; = D_n(u)? {[r[1] for r in res]}")
    check(f"{name} (7.6.2) corrected: [z^n] RHS = n D_n(u) - (u + u^2 + ... + u^n), n <= {nmax}", all(r[2] for r in res))
    # the generating function of P(N_n(w) = 1) used before Lemma 7.6.1: z^|w| P(w) / D_w(z)^2
    okN = True
    for w in ["a", "ab", "aa", "aba", "aab"]:
        k = len(w)
        Sw = sum(sp.Rational(c.numerator, c.denominator) * z ** e
                 for e, c in [(k - kk, P(p, w[kk:])) for kk in range(1, k + 1) if w[:kk] == w[k - kk:]])
        Pw = sp.Rational(P(p, w).numerator, P(p, w).denominator)
        ser = sp.series(z ** k * Pw / ((1 - z) * Sw + z ** k * Pw) ** 2, z, 0, 10).removeO()
        for n in range(0, 10):
            direct = sum(P(p, t) for t in words("ab", n) if occ(t, w) == 1)
            okN &= ser.coeff(z, n) == sp.Rational(direct.numerator, direct.denominator)
    check(f"{name} p. 384 sum_n P(N_n(w)=1) z^n = z^|w| P(w)/D_w(z)^2, five words, n <= 9", okN)
    # Lemma 7.6.3: P(D^T_n(1) < k) = sum_{|w|=k} P(w)(1-P(w))^{n-1}, by enumerating n independent prefixes
    okT = True
    for n in range(1, 5):
        for k in range(1, 5):
            W = words("ab", k)
            direct = Fr(0)
            for tup in product(W, repeat=n):
                if all(tup[j] != tup[0] for j in range(1, n)):
                    pr = Fr(1)
                    for x in tup:
                        pr *= P(p, x)
                    direct += pr
            okT &= direct == sum(P(p, w) * (1 - P(p, w)) ** (n - 1) for w in W)
    check(f"{name} Lemma 7.6.3 tail formula by enumeration of n <= 4 independent prefixes, k <= 4", okT)

# Lemma 7.6.7 expansions, symbolically in P = P(w)
Pw, e, kk = sp.symbols("P epsilon k", positive=True)
s0, s1, s2, s3 = sp.symbols("s0 s1 s2 s3")
Z = sp.symbols("Z")
S = s0 + s1 * (Z - 1) + s2 / 2 * (Z - 1) ** 2 + s3 / 6 * (Z - 1) ** 3
for kv in (3, 5, 8):
    D = (1 - Z) * S + Pw * Z ** kv
    a1, a2 = sp.symbols("a1 a2")
    A = 1 + a1 * Pw + a2 * Pw ** 2
    ser = sp.expand(sp.series(D.subs(Z, A), Pw, 0, 3).removeO())
    sol = sp.solve([ser.coeff(Pw, 1), ser.coeff(Pw, 2)], [a1, a2], dict=True)[0]
    A = A.subs(sol)
    C = sp.series(sp.diff(D, Z).subs(Z, A), Pw, 0, 2).removeO()
    E = sp.series(sp.diff(D, Z, 2).subs(Z, A), Pw, 0, 2).removeO()
    okA = sp.simplify(sol[a1] - 1 / s0) == 0
    okC = sp.simplify(sp.expand(C) - (-s0 + (kv - 2 * s1 / s0) * Pw)) == 0
    okE = sp.simplify(sp.expand(E) - (-2 * s1 + (kv * (kv - 1) - 3 * s2 / s0) * Pw)) == 0
    check(f"Lemma 7.6.7 expansions of A_w, C_w, E_w to first order in P(w), |w| = {kv}", okA and okC and okE)

# Lemma 7.6.8 residue: numerically, contribution of the root A_w for a concrete word
mp.mp.dps = 40
p = SRC["B1"]
for w in ["aab", "abab", "bbbab"]:
    k = len(w)
    Sp = [(k - j, float(P(p, w[j:]))) for j in range(1, k + 1) if w[:j] == w[k - j:]]
    Pv = mp.mpf(P(p, w).numerator) / P(p, w).denominator
    Sf = lambda x: sum(c * x ** ex for ex, c in Sp)
    Df = lambda x: (1 - x) * Sf(x) + x ** k * Pv
    Aw = mp.findroot(Df, 1 + Pv)
    C = mp.diff(Df, Aw); E = mp.diff(Df, Aw, 2)
    for n in (10, 25):
        res = mp.residue if hasattr(mp, "residue") else None
        g = lambda x: x ** (k - n - 1) / Df(x) ** 2
        r = 1e-6
        num = mp.quad(lambda th: g(Aw + r * mp.exp(1j * th)) * 1j * r * mp.exp(1j * th), [0, 2 * mp.pi]) / (2j * mp.pi)
        formula = -Aw ** (k - n - 1) * ((n + 1 - k) / (C ** 2 * Aw) + E / C ** 3)
        ok = abs(num - formula) < 1e-8 * abs(formula)
        check(f"Lemma 7.6.8 residue at A_w equals -A^(|w|-n-1)((n+1-|w|)/(C^2 A) + E/C^3), w={w}, n={n}", ok)

# Lemma 7.6.11 and (7.6.10): sign of kappa
p_, q_ = mp.mpf(1) / 3, mp.mpf(2) / 3
h = -(p_ * mp.log(p_) + q_ * mp.log(q_))
for uu in (mp.mpf("0.8"), mp.mpf("0.95")):
    kap = mp.findroot(lambda s: uu * (p_ ** (1 - s) + q_ ** (1 - s)) - 1, 0.1)

    def DT(n):
        tot = mp.mpf(0)
        for k in range(0, 400):
            inner = mp.fsum(mp.binomial(k, j) * p_ ** j * q_ ** (k - j) * (1 - p_ ** j * q_ ** (k - j)) ** (n - 1)
                            for j in range(k + 1))
            tot += uu ** k * inner
        return (1 - uu) / uu * tot

    n1, n2 = 10 ** 4, 10 ** 5
    slope = mp.log(DT(n2) / DT(n1)) / mp.log(10)
    say(f"  Lemma 7.6.11, u = {uu}: kappa(u) from u sum p^(1-kappa) = 1 is {mp.nstr(kap, 8)}; "
        f"log10 D^T_(1e5)/D^T_(1e4) = {mp.nstr(slope, 8)} (printed n^kappa predicts {mp.nstr(kap, 6)}, n^-kappa predicts {mp.nstr(-kap, 6)})")
for t in (mp.mpf("0.01"), mp.mpf("-0.01")):
    kap = mp.findroot(lambda s: mp.exp(t) * (p_ ** (1 - s) + q_ ** (1 - s)) - 1, 0)
    say(f"  (7.6.10) t = {t}: kappa(e^t)/t = {mp.nstr(kap / t, 8)}; printed c1 = 1/h = {mp.nstr(1 / h, 8)}")

open(__file__.replace("section76.py", "section76.out"), "w").write("\n".join(out) + "\n")
