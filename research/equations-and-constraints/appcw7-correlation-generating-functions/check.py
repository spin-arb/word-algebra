#!/usr/bin/env python3
"""Exact finite checks of Lothaire III ch. 7 (appcw-ms pp. 329-398) identities.

Memoryless (Bernoulli) sources only, exact rational arithmetic, all texts up to
length L enumerated. Each check prints PASS/FAIL with the item it tests.
Finite checks are verification evidence, not proofs.

Usage: python3 check.py [L]   (default L = 12)
"""
import itertools
import sys
from fractions import Fraction as F
from math import comb, factorial

L = int(sys.argv[1]) if len(sys.argv) > 1 else 12
RESULTS = []


def report(label, ok, detail=""):
    RESULTS.append((label, ok))
    print(("PASS " if ok else "FAIL ") + label + (("  [" + detail + "]") if detail else ""))


# ---------- power series (truncated at degree L) ----------
def s_const(c):
    return [F(c)] + [F(0)] * L


def s_add(a, b):
    return [x + y for x, y in zip(a, b)]


def s_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def s_mul(a, b):
    out = [F(0)] * (L + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(L + 1 - i):
                out[i + j] += x * b[j]
    return out


def s_inv(a):
    assert a[0] != 0
    out = [F(0)] * (L + 1)
    out[0] = 1 / a[0]
    for n in range(1, L + 1):
        out[n] = -sum(a[k] * out[n - k] for k in range(1, n + 1)) / a[0]
    return out


def s_poly(coeffs):  # dict degree -> coefficient
    out = [F(0)] * (L + 1)
    for d, c in coeffs.items():
        if d <= L:
            out[d] += c
    return out


Z = s_poly({1: F(1)})
ONE = s_const(1)


def s_pow(a, k):
    out = ONE
    for _ in range(k):
        out = s_mul(out, a)
    return out


# ---------- source model ----------
def prob(word, p):
    out = F(1)
    for c in word:
        out *= p[c]
    return out


def occurrences(text, w):
    m = len(w)
    return sum(1 for i in range(len(text) - m + 1) if text[i:i + m] == w)


def texts(alphabet, n):
    return ("".join(t) for t in itertools.product(alphabet, repeat=n))


def autocorrelation_positions(w):
    """P(w): k in 1..m with prefix of length k equal to suffix of length k."""
    m = len(w)
    return [k for k in range(1, m + 1) if w[:k] == w[m - k:]]


def S_series(w, p):
    """S(z) = sum_{k in P(w)} P(w_{k+1..m}) z^{m-k}  (7.2.4)-(7.2.5), memoryless."""
    m = len(w)
    return s_poly({m - k: prob(w[k:], p) for k in autocorrelation_positions(w)})


def D_series(w, p):
    """D(z) = (1-z) S(z) + z^m P(w)  (7.2.24)."""
    m = len(w)
    return s_add(s_mul(s_sub(ONE, Z), S_series(w, p)), s_poly({m: prob(w, p)}))


def distribution(w, p, n, alphabet):
    dist = {}
    for t in texts(alphabet, n):
        r = occurrences(t, w)
        dist[r] = dist.get(r, F(0)) + prob(t, p)
    return dist


PANEL_P = {"uniform": {"a": F(1, 2), "b": F(1, 2)}, "p(a)=1/3": {"a": F(1, 3), "b": F(2, 3)}}
PANEL_W = sorted({"a", "aa", "ab", "aaa", "aba", "abb", "abab", "aabaa", "ababa"}
                 | {"".join(t) for k in range(1, 5) for t in itertools.product("ab", repeat=k)},
                 key=lambda s: (len(s), s))

# ---------- section 7.2: exact string matching ----------
def check_exact_string():
    for pname, p in PANEL_P.items():
        dists = {}
        for w in PANEL_W:
            dists[w] = [distribution(w, p, n, "ab") for n in range(L + 1)]
        ok_N0 = ok_N0_p349 = ok_Nr = ok_mean = ok_var = ok_var_early = True
        ok_dual_full = ok_dual_r1 = ok_ET = True
        first_var_n = {}
        for w in PANEL_W:
            m = len(w)
            P = prob(w, p)
            S = S_series(w, p)
            D = D_series(w, p)
            Dinv = s_inv(D)
            emp = lambda n, r: dists[w][n].get(r, F(0))
            # (7.2.18) N_0(z) = S/D, and the p. 349 display z^m S/D
            N0 = s_mul(S, Dinv)
            if any(N0[n] != emp(n, 0) for n in range(L + 1)):
                ok_N0 = False
            N0b = s_mul(s_poly({m: F(1)}), N0)
            if all(N0b[n] == emp(n, 0) for n in range(L + 1)):
                pass
            else:
                ok_N0_p349 = False
            # (7.2.34) N_r(z) = z^m P(w) (D+z-1)^{r-1} / D^{r+1}
            for r in range(1, 5):
                Nr = s_mul(s_mul(s_poly({m: P}), s_pow(s_add(D, s_sub(Z, ONE)), r - 1)), s_pow(Dinv, r + 1))
                if any(Nr[n] != emp(n, r) for n in range(L + 1)):
                    ok_Nr = False
            # (7.2.25) mean, (7.2.30) variance n c1 + c2 for n >= 2m-1
            S1 = sum(S)
            dS1 = sum(i * c for i, c in enumerate(S))
            c1 = P * (2 * S1 - 1 - (2 * m - 1) * P)
            c2 = P * ((m - 1) * (3 * m - 1) * P - (m - 1) * (2 * S1 - 1) - 2 * dS1)
            first = None
            for n in range(L + 1):
                mean = sum(r * q for r, q in dists[w][n].items())
                var = sum(r * r * q for r, q in dists[w][n].items()) - mean * mean
                if n >= m and mean != (n - m + 1) * P:
                    ok_mean = False
                holds = var == n * c1 + c2
                if n >= 2 * m - 1 and not holds:
                    ok_var = False
                if holds and first is None:
                    first = n
                if not holds:
                    first = None
            first_var_n[w] = first
            # duality (p. 349): (1-u)T(u,z) + u(1-z)N(z,u) = 1, coefficientwise in z^n u^j
            # P(T_j = n) = P(N_n >= j) - P(N_{n-1} >= j), T_0 = 0.
            def tail(n, j):
                if n < 0:
                    return F(0)
                return sum(q for r, q in dists[w][n].items() if r >= j)
            for n in range(L + 1):
                for j in range(0, 5):
                    Tcoef = lambda jj: (tail(n, jj) - tail(n - 1, jj)) if jj >= 0 else F(0)
                    lhs_T = Tcoef(j) - Tcoef(j - 1)  # [u^j](1-u)T
                    def Ncoef(nn, jj, include0):
                        if nn < 0 or jj < 0 or (jj == 0 and not include0):
                            return F(0)
                        return dists[w][nn].get(jj, F(0))
                    for include0, flag in ((True, "full"), (False, "r1")):
                        lhs = lhs_T + Ncoef(n, j - 1, include0) - Ncoef(n - 1, j - 1, include0)
                        rhs = F(1) if (n == 0 and j == 0) else F(0)
                        if lhs != rhs:
                            if flag == "full":
                                ok_dual_full = False
                            else:
                                ok_dual_r1 = False
            # (7.2.46) E(T_w) = S(1)/P(w) = sum_{k in P(w)} 1/P(w_1^k)
            if S1 / P != sum(1 / prob(w[:k], p) for k in autocorrelation_positions(w)):
                ok_ET = False
        report(f"(7.2.18) N_0(z) = S(z)/D(z), all panel patterns, n<={L}, {pname}", ok_N0)
        report(f"p.349 display N_0(z) = z^m S(z)/D(z) as a generating function, {pname} (expected FAIL: extra z^m)", ok_N0_p349)
        report(f"(7.2.19)-(7.2.23),(7.2.34) N_r(z) for r=1..4, {pname}", ok_Nr)
        report(f"(7.2.25) E N_n = (n-m+1)P(w) for n>=m, {pname}", ok_mean)
        report(f"(7.2.30) Var N_n = n c1 + c2 for n>=2m-1, {pname}", ok_var)
        report(f"p.349 duality with N(z,u) including r=0, {pname}", ok_dual_full)
        report(f"p.349 duality with N(z,u)=sum_(r>=1) as defined on p.336, {pname} (expected FAIL)", ok_dual_r1)
        report(f"(7.2.46) S(1)/P(w) = sum_(k in P(w)) 1/P(w_1^k), {pname}", ok_ET)
        sharp = {w: n for w, n in first_var_n.items() if n is not None and n < 2 * len(w) - 1}
        print(f"  note: least n from which (7.2.30) holds, where below 2m-1 ({pname}): " +
              (", ".join(f"{w}:{n}" for w, n in sorted(sharp.items(), key=lambda x: (len(x[0]), x[0]))) or "none"))


# ---------- Theorem 7.2.3 / 7.2.5 language decompositions (word level) ----------
def check_languages(w, Lw=10):
    A = "ab"
    allw = [""] + [t for n in range(1, Lw + 1) for t in texts(A, n)]
    occ = lambda x: occurrences(x, w)
    m = len(w)
    T = lambda r: {x for x in allw if occ(x) == r}
    R = {x for x in allw if occ(x) == 1 and x.endswith(w)}
    U = {u for u in allw if len(u) + m <= Lw and occ(w + u) == 1}
    M = {v for v in allw if len(v) + m <= Lw and occ(w + v) == 2 and (w + v).endswith(w)}
    Sset = {w[k:] for k in autocorrelation_positions(w)}
    Lm = Lw - m  # range where U, M are complete
    def mult(lists):
        out = {}
        for x in lists:
            out[x] = out.get(x, 0) + 1
        return out
    ok = True
    # (7.2.7) T_r = R M^{r-1} U, unique factorisation, lengths <= Lw
    for r in (1, 2, 3):
        prods = [""]
        prods = [x for x in R]
        for _ in range(r - 1):
            prods = [x + v for x in prods for v in M if v and len(x + v) <= Lw]
        prods = [x + u for x in prods for u in U if len(x + u) <= Lw]
        if mult(prods) != {x: 1 for x in T(r)}:
            ok = False
    # (7.2.9) T_0 w = R S  (multiset), lengths <= Lw
    lhs = mult([x + w for x in T(0) if len(x) + m <= Lw])
    rhs = mult([x + s for x in R for s in Sset if len(x + s) <= Lw])
    ok &= lhs == rhs
    # (7.2.10) M* = A* w + S  (multiset of factorisations), lengths <= Lm
    Mp = [v for v in M if v and len(v) <= Lm]
    star = {"": 1}
    frontier = {"": 1}
    while frontier:
        nxt = {}
        for x, c in frontier.items():
            for v in Mp:
                if len(x + v) <= Lm:
                    nxt[x + v] = nxt.get(x + v, 0) + c
        for x, c in nxt.items():
            star[x] = star.get(x, 0) + c
        frontier = nxt
    rhs = {}
    for x in allw:
        if len(x) <= Lm:
            c = (1 if x.endswith(w) else 0) + (1 if x in Sset else 0)
            if c:
                rhs[x] = c
    ok &= star == rhs
    # (7.2.11) U A = M + U - {eps}, lengths <= Lm
    lhs = mult([u + a for u in U for a in A if len(u) + 1 <= Lm])
    rhs = mult([v for v in M if len(v) <= Lm] + [u for u in U if u and len(u) <= Lm])
    ok &= lhs == rhs
    # (7.2.12) w(M - eps) + R = A R + {w} (as multisets), lengths <= Lw
    lhs = mult([w + v for v in M if v and len(w + v) <= Lw] + [x for x in R])
    rhs = mult([a + x for a in A for x in R if len(x) + 1 <= Lw] + [w])
    ok &= lhs == rhs
    return ok


def check_language_panel():
    ok = all(check_languages(w) for w in ["a", "ab", "aa", "aba", "abab", "aabaa", "ababa", "abb"])
    report("Thm 7.2.3 (7.2.7),(7.2.9) and Thm 7.2.5 (7.2.10)-(7.2.12) as word multisets, |x|<=10", ok)


# ---------- section 7.3.1: reduced pattern sets ----------
def mat_series_mul(Aa, Bb):
    n = len(Aa)
    return [[[sum((s_mul(Aa[i][k], Bb[k][j])[d] for k in range(n)), F(0)) for d in range(L + 1)]
             for j in range(n)] for i in range(n)]


def mat_series_inv(Aa):
    """Inverse of a matrix of power series with invertible constant term."""
    n = len(Aa)
    import copy
    # Gauss-Jordan over the ring of truncated series (pivot constant terms nonzero)
    Mx = [row[:] + [ONE if i == j else s_const(0) for j in range(n)] for i, row in enumerate(copy.deepcopy(Aa))]
    for c in range(n):
        piv = next(r for r in range(c, n) if Mx[r][c][0] != 0)
        Mx[c], Mx[piv] = Mx[piv], Mx[c]
        inv = s_inv(Mx[c][c])
        Mx[c] = [s_mul(inv, x) for x in Mx[c]]
        for r in range(n):
            if r != c and any(Mx[r][c]):
                f = Mx[r][c]
                Mx[r] = [s_sub(x, s_mul(f, y)) for x, y in zip(Mx[r], Mx[c])]
    return [row[n:] for row in Mx]


def corr_series(w, u, p):
    """S_{w,u}(z) = sum_{k in P(w,u)} P(u_{k+1..m}) z^{m-k}, P(w,u) = {k: suffix_k(w) = prefix_k(u)}."""
    m = len(u)
    return s_poly({m - k: prob(u[k:], p) for k in range(1, min(len(w), m) + 1) if w[len(w) - k:] == u[:k]})


def count_set(Wset, text):
    return sum(occurrences(text, w) for w in Wset)


def check_reduced_sets():
    sets = [["ab", "ba"], ["aa", "bb"], ["aab", "aba"], ["aba", "bab"], ["abb", "bba", "bab"]]
    ok_gf = ok_mean = ok_var = True
    for pname, p in PANEL_P.items():
        for Wset in sets:
            K = len(Wset)
            m = len(Wset[0])
            Smat = [[corr_series(wi, wj, p) for wj in Wset] for wi in Wset]
            wvec = [prob(x, p) for x in Wset]
            # D(z) = (1-z) S(z) + z^m 1 w^t
            Dm = [[s_add(s_mul(s_sub(ONE, Z), Smat[i][j]), s_poly({m: wvec[j]})) for j in range(K)] for i in range(K)]
            Dinv = mat_series_inv(Dm)
            Mm = mat_series_mul([[s_add(Dm[i][j], s_sub(Z, ONE) if i == j else s_const(0)) for j in range(K)] for i in range(K)], Dinv)
            ImM = [[s_sub(ONE if i == j else s_const(0), Mm[i][j]) for j in range(K)] for i in range(K)]
            geo = s_inv(s_sub(ONE, Z))
            Uv = [s_mul(geo, sum((ImM[i][j] for j in range(K)), s_const(0)) if False else
                         [sum(ImM[i][j][d] for j in range(K)) for d in range(L + 1)]) for i in range(K)]
            Rv = [s_mul(s_mul(s_poly({m: F(1)}), geo), [sum(wvec[i] * ImM[i][j][d] for i in range(K)) for d in range(L + 1)])
                  for j in range(K)]
            dist = []
            for n in range(L + 1):
                dd = {}
                for t in texts("ab", n):
                    r = count_set(Wset, t)
                    dd[r] = dd.get(r, F(0)) + prob(t, p)
                dist.append(dd)
            Mpow = [[ONE if i == j else s_const(0) for j in range(K)] for i in range(K)]
            for r in range(1, 4):
                if r > 1:
                    Mpow = mat_series_mul(Mpow, Mm)
                tot = s_const(0)
                for i in range(K):
                    for j in range(K):
                        tot = s_add(tot, s_mul(s_mul(Rv[i], Mpow[i][j]), Uv[j]))
                if any(tot[n] != dist[n].get(r, F(0)) for n in range(L + 1)):
                    ok_gf = False
            PW = sum(wvec)
            S1 = [[sum(Smat[i][j]) for j in range(K)] for i in range(K)]
            dS1 = [[sum(d * c for d, c in enumerate(Smat[i][j])) for j in range(K)] for i in range(K)]
            wS1 = sum(wvec[i] * (S1[i][j] - (1 if i == j else 0)) for i in range(K) for j in range(K))
            wdS1 = sum(wvec[i] * dS1[i][j] for i in range(K) for j in range(K))
            for n in range(m, L + 1):
                mean = sum(r * q for r, q in dist[n].items())
                var = sum(r * r * q for r, q in dist[n].items()) - mean * mean
                if mean != (n - m + 1) * PW:
                    ok_mean = False
                pred = (n - m + 1) * (PW + PW ** 2 - 2 * m * PW ** 2 + 2 * wS1) + m * (m - 1) * PW ** 2 - 2 * wdS1
                if n >= 2 * m - 1 and var != pred:
                    ok_var = False
    report("Thm 7.3.2 (7.3.2),(7.3.4)-(7.3.7): N_r(z)=R^t M^(r-1) U, r=1..3, reduced sets, both sources", ok_gf)
    report("Thm 7.3.3(i) mean (n-m+1)P(W), reduced sets", ok_mean)
    report("Thm 7.3.3(i) variance formula for n>=2m-1, reduced sets", ok_var)
    # Example 7.3.1 correlation matrix from the definition
    p = {"A": F(1, 5), "C": F(3, 10), "G": F(3, 10), "T": F(1, 5)}
    W = ["ATT", "TAT"]
    Sm = [[{d: c for d, c in enumerate(corr_series(x, y, p)) if c} for y in W] for x in W]
    expected = [[{0: F(1)}, {2: F(1, 25)}], [{1: F(1, 5)}, {0: F(1), 2: F(1, 25)}]]
    report("Example 7.3.1 by definition: S = [[1, z^2/25],[z/5, 1+z^2/25]]", Sm == expected, str(Sm))
    printed = [[{0: F(1)}, {0: F(1), 2: F(1, 25)}], [{0: F(1), 1: F(1, 5)}, {0: F(1), 2: F(1, 25)}]]
    report("Example 7.3.1 as printed (off-diagonal constant 1) equals the definition (expected FAIL)", Sm == printed)


# ---------- section 7.3.2: de Bruijn automaton ----------
def debruijn(Wset, p, u_power_of):
    A = sorted(p)
    Mx = max(len(w) for w in Wset) - 1
    states = ["".join(t) for t in itertools.product(A, repeat=Mx)]
    T = {}
    for b in states:
        for a in A:
            phi = count_set(Wset, b + a) - count_set(Wset, b)
            T[(b, (b + a)[1:])] = (p[a], phi)
    return states, T, Mx


def check_debruijn():
    Wset = ["ab", "aab", "aba"]
    p = PANEL_P["p(a)=1/3"]
    states, T, Mx = debruijn(Wset, p, None)
    phi = {k: v[1] for k, v in T.items()}
    ok_ex = phi[("aa", "ab")] == 2 and phi[("ab", "ba")] == 1 and phi[("ba", "ab")] == 1
    report("Example 7.3.4 by (7.3.10): exponents aa->ab 2, ab->ba 1, ba->ab 1 (printed: 1, 2, 0)", ok_ex,
           str(sorted(phi.items())))
    # PGF via x^t T^(n-M) 1 as polynomials in u: dict state -> dict exponent -> prob
    ok = True
    for n in range(Mx, L + 1):
        vec = {b: {count_set(Wset, b): prob(b, p)} for b in states}
        for _ in range(n - Mx):
            nv = {b: {} for b in states}
            for (b, bh), (pa, ph) in T.items():
                for e, c in vec[b].items():
                    nv[bh][e + ph] = nv[bh].get(e + ph, F(0)) + c * pa
            vec = nv
        pgf = {}
        for b in states:
            for e, c in vec[b].items():
                pgf[e] = pgf.get(e, F(0)) + c
        emp = {}
        for t in texts("ab", n):
            r = count_set(Wset, t)
            emp[r] = emp.get(r, F(0)) + prob(t, p)
        if {k: v for k, v in pgf.items() if v} != emp:
            ok = False
    report("Thm 7.3.5 (7.3.12) read as x^t(u) T(u)^(n-M) 1 = E u^N_n(W), W={ab,aab,aba}, M<=n<=L", ok)
    # cycle weights of the elementary cycles of the de Bruijn graph
    def cycles(weights):
        out = []
        nodes = states
        for start in nodes:
            stack = [(start, [start])]
            while stack:
                v, path = stack.pop()
                for (b, bh) in weights:
                    if b != v:
                        continue
                    if bh == start:
                        if min(path) == start:
                            out.append(sum(weights[(path[i], path[(i + 1) % len(path)])] for i in range(len(path))))
                    elif bh not in path and bh > start:
                        stack.append((bh, path + [bh]))
        return sorted(out)
    correct = cycles(phi)
    printed_phi = dict(phi)
    printed_phi[("aa", "ab")] = 1
    printed_phi[("ab", "ba")] = 2
    printed_phi[("ba", "ab")] = 0
    printed = cycles(printed_phi)
    report("Example 7.3.4 (continued) cycle weights 0,3,2,0,0,1 come from the printed matrix", printed == sorted([0, 3, 2, 0, 0, 1]),
           f"printed {printed}, by definition {correct}")
    from math import gcd
    g = 0
    for c in correct:
        g = gcd(g, c)
    report("Example 7.3.4: psi_W = 1 also for the corrected weights", g == 1)
    # Lemma 7.3.6(ii): Lambda(0) = log lambda(1) = 0 since T(1) stochastic; Lambda'(0) = P(W)
    rows_ok = all(sum(pa for (b, bh), (pa, ph) in T.items() if b == s) == 1 for s in states)
    # stationary vector of T(1): for memoryless de Bruijn chain it is P(b)
    pi = {b: prob(b, p) for b in states}
    stat = all(sum(pi[b] * pa for (b, bh), (pa, ph) in T.items() if bh == s) == pi[s] for s in states)
    dlam = sum(pi[b] * pa * ph for (b, bh), (pa, ph) in T.items())  # l^t T'(1) r with r = 1
    PW = sum(prob(w, p) for w in Wset)
    report("Lemma 7.3.6(ii): T(1) stochastic so Lambda(0)=0 (printed Lambda(0)=1), Lambda'(0)=P(W)",
           rows_ok and stat and dlam == PW, f"lambda'(1)={dlam}, P(W)={PW}")


# ---------- section 7.3.3: (l,k) sequences ----------
def check_lk():
    ok = True
    for l, k in [(1, 3), (0, 2), (2, 4), (1, 1)]:
        D = s_poly({j: F(1) for j in range(l, k + 1)})
        Tlk = s_mul(D, s_inv(s_sub(ONE, s_mul(Z, D))))
        den = s_add(s_add(s_poly({0: F(1)}), s_poly({1: F(-1)})), s_add(s_poly({l + 1: F(-1)}), s_poly({k + 2: F(1)})))
        closed = s_mul(s_add(s_poly({l: F(1)}), s_poly({k + 1: F(-1)})), s_inv(den))
        cnt = [0] * (L + 1)
        for n in range(L + 1):
            for t in texts("01", n):
                runs = t.split("1")
                if all(l <= len(r) <= k for r in runs):
                    cnt[n] += 1
        if [int(x) for x in Tlk] != cnt or Tlk != closed:
            ok = False
    report("(7.3.30)-(7.3.31): T_lk(z) counts binary words all of whose 0-runs (incl. ends) have length in [l,k]", ok)
    # Example 7.3.11: exact integer counts of (1,3) sequences against the residue expansion
    seq = [0] * 200
    for n in range(200):
        seq[n] = ([0, 1, 1, 1][n] if n < 4 else 0) + sum(seq[n - j] for j in (2, 3, 4) if n - j >= 0)
    # rho0: unique positive root of 1 - z^2 - z^3 - z^4, by 60-digit bisection
    from decimal import Decimal as Dd, getcontext
    getcontext().prec = 60
    lo, hi = Dd("0.5"), Dd("0.8")
    for _ in range(220):
        mid = (lo + hi) / 2
        if 1 - mid ** 2 - mid ** 3 - mid ** 4 > 0:
            lo = mid
        else:
            hi = mid
    r0 = lo
    C = (r0 + r0 ** 2 + r0 ** 3) / ((2 * r0 + 3 * r0 ** 2 + 4 * r0 ** 3) * r0)  # -N(r0)/(Q'(r0) r0)
    res = lambda n: abs(Dd(seq[n]) - C * r0 ** (-n) - Dd((-1) ** (n + 1)) / 3)
    r1, r2 = max(res(n) for n in range(60, 66)), max(res(n) for n in range(160, 166))
    # the remaining poles have modulus |rho1| = 1.2106..., so residuals should shrink by about 0.826^100
    ok_own = r2 < r1 * Dd("0.84") ** 100
    report("Example 7.3.11 recomputed: [z^n]T_13 = C(1/rho0)^n + (1/3)(-1)^(n+1) + O(0.83^n), C=%.6f, 1/rho0=%.6f" % (C, 1 / r0), ok_own,
           "max residual n=60..65: %.2e, n=160..165: %.2e" % (r1, r2))
    src = [abs(seq[n] - 0.594 * 1.465 ** n - 0.189 * (-1) ** (n + 1)) / seq[n] for n in (40, 41)]
    report("Example 7.3.11 printed constants 0.594(1.465)^n + 0.189(-1)^(n+1) (expected FAIL)", max(src) < 1e-3,
           "relative error at n=40,41: %.3f, %.3f" % tuple(src))


# ---------- section 7.4: subsequence (hidden) patterns ----------
def omega(text, W, Dc):
    """number of position tuples i1<...<im with x_ij = w_j and i_{j+1}-i_j <= d_j (d_j=None: unbounded)."""
    m = len(W)
    n = len(text)
    # dp over positions: ways[j][i] = number of partial tuples matching W[:j+1] ending at i
    ways = [[0] * n for _ in range(m)]
    for i in range(n):
        if text[i] == W[0]:
            ways[0][i] = 1
    for j in range(1, m):
        d = Dc[j - 1]
        for i in range(n):
            if text[i] != W[j]:
                continue
            lo = 0 if d is None else max(0, i - d)
            ways[j][i] = sum(ways[j - 1][k] for k in range(lo, i))
    return sum(ways[m - 1])


def check_subsequence():
    cases = [("ab", [None]), ("aa", [None]), ("aba", [None, None]), ("abb", [None, None]),
             ("ab", [2]), ("aba", [2, None]), ("aab", [None, 3])]
    Lsub = min(L, 12)
    ok_mean = True
    for pname, p in PANEL_P.items():
        for W, Dc in cases:
            m = len(W)
            Fset = [d for d in Dc if d is not None]
            b = 1 + sum(1 for d in Dc if d is None)
            # (7.4.6): O(z) = (1/(1-z))^{b+1} prod p_wi z prod (1-z^d)/(1-z)
            O = s_mul(s_pow(s_inv(s_sub(ONE, Z)), b + 1), s_poly({m: prob(W, p)}))
            for d in Fset:
                O = s_mul(O, s_poly({j: F(1) for j in range(d)}))
            for n in range(Lsub + 1):
                E = sum(omega(t, W, Dc) * prob(t, p) for t in texts("ab", n))
                if E != O[n]:
                    ok_mean = False
    report("(7.4.5)-(7.4.6): E(Omega_n) = [z^n] O(z) exactly, hidden patterns with gaps (d=None unbounded)", ok_mean)
    # unconstrained variance: Var(Omega_n) is eventually a polynomial of degree 2m-1 with leading
    # coefficient P(W)^2 kappa^2 / (2m-1)!, kappa^2 from (7.4.13)
    ok_var = True
    notes = []
    for pname, p in PANEL_P.items():
        for W in ["ab", "aa", "aba", "abb", "aab"]:
            m = len(W)
            N = 14 if m == 3 else 12
            vals = []
            for n in range(N + 1):
                E = E2 = F(0)
                for t in texts("ab", n):
                    o = omega(t, W, [None] * (m - 1))
                    q = prob(t, p)
                    E += o * q
                    E2 += o * o * q
                vals.append(E2 - E * E)
            deg = 2 * m - 1
            # finite differences of order deg+1 must vanish on the tail
            diffs = vals[:]
            for _ in range(deg + 1):
                diffs = [diffs[i + 1] - diffs[i] for i in range(len(diffs) - 1)]
            n0 = next(i for i in range(len(diffs)) if all(x == 0 for x in diffs[i:]))
            # leading coefficient: deg-th difference / deg!
            dd = vals[:]
            for _ in range(deg):
                dd = [dd[i + 1] - dd[i] for i in range(len(dd) - 1)]
            lead = dd[-1] / factorial(deg)
            k2 = sum(comb(r + s - 2, r - 1) * comb(2 * m - r - s, m - r) * ((1 / p[W[r - 1]] if W[r - 1] == W[s - 1] else 0) - 1)
                     for r in range(1, m + 1) for s in range(1, m + 1))
            pred = prob(W, p) ** 2 * k2 / factorial(deg)
            notes.append(f"{W}/{pname}: poly from n={n0}, lead {lead} vs {pred}")
            if lead != pred or len(diffs) - n0 < 2:
                ok_var = False
    report("Thm 7.4.4 + (7.4.13): unconstrained Var(Omega_n) ~ P(W)^2 kappa^2 n^(2m-1)/(2m-1)!, exact leading coefficient", ok_var)
    for s in notes:
        print("  note: " + s)


# ---------- section 7.6: typical suffix-trie depth ----------
def check_depth():
    ok_corr = True
    ok_src = True
    for pname, p in PANEL_P.items():
        for n in range(1, min(L, 10) + 1):
            # exact P(D_n >= k) by enumeration
            ge = [F(0)] * (n + 2)
            for t in texts("ab", n):
                q = prob(t, p)
                for i in range(n):
                    dmax = 0
                    for k in range(1, n - i + 1):
                        if occurrences(t, t[i:i + k]) >= 2:
                            dmax = k
                    for k in range(1, dmax + 1):
                        ge[k] += q / n
            for k in range(1, n + 1):
                s1 = F(0)
                for wd in texts("ab", k):
                    s1 += distribution_one(wd, p, n)
                corr = (F(n - k + 1) - s1) / n
                src = 1 - s1 / n
                if ge[k] != corr:
                    ok_corr = False
                if ge[k] != src:
                    ok_src = False
    report("p.384 identity P(D_n>=k) = ((n-k+1) - sum_|w|=k P(N_n(w)=1))/n, n<=10", ok_corr)
    report("p.384 as printed P(D_n>=k) = 1 - (1/n) sum_|w|=k N'_n,w(0) (expected FAIL for k>=2)", ok_src)


_one_cache = {}


def distribution_one(w, p, n):
    key = (w, tuple(sorted(p.items())), n)
    if key not in _one_cache:
        _one_cache[key] = sum(prob(t, p) for t in texts("ab", n) if occurrences(t, w) == 1)
    return _one_cache[key]


if __name__ == "__main__":
    print(f"texts up to length L={L}; panel patterns: {', '.join(PANEL_W)}")
    check_exact_string()
    check_language_panel()
    check_reduced_sets()
    check_debruijn()
    check_lk()
    check_subsequence()
    check_depth()
    fails = [lab for lab, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS)} checks, {len(RESULTS) - len(fails)} PASS, {len(fails)} FAIL")
