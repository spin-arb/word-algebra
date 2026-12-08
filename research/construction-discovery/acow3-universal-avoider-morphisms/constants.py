#!/usr/bin/env python3
"""Checks C3 (Problem 3.2.1 / H-Z), C5 (Theorem 3.3.5 constants) and C6 (recoding g, Lemma 3.3.6)
of acow-ms ch. 3 pp. 111-116.  Exact integer / rational arithmetic.
Run: python3 constants.py c3 | c5 | c6
"""
import os, sys, itertools
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ZIMIN = os.path.abspath(os.path.join(HERE, '..', '..', 'equations-and-constraints', 'zimin-avoidability'))
sys.path.insert(0, ZIMIN)
sys.path.insert(0, HERE)
import zimin  # noqa: E402
from avoider import divides, pstr  # noqa: E402


def c3():
    import enumerate_reducible as er
    R = er.build(4)
    Z = {m: zimin.zimin(m) for m in range(0, 8)}
    for n in range(0, 5):
        pats = sorted(R[n], key=lambda p: (len(p), p))
        least = {}
        for p in pats:
            if not p:
                least[p] = 0
                continue
            m = next((m for m in range(1, 8) if divides(p, Z[m])), None)
            least[p] = m
        hz = all(least[p] is not None and least[p] <= n for p in pats)
        dist = {}
        for p in pats:
            dist[least[p]] = dist.get(least[p], 0) + 1
        print('n=%d reducible=%d  least m with p | Z_m: %s  H-Z (m <= n): %s' % (n, len(pats), dict(sorted(dist.items(), key=lambda t: (t[0] is None, t[0]))), hz))
    # control: irreducible patterns, <= 3 variables, length <= 7, divide no Z_m for m <= 5
    irr = [p for p in zimin.patterns(3, 7) if p and not zimin.reducible(p)]
    bad = [pstr(p) for p in irr if any(divides(p, Z[m]) for m in range(1, 6))]
    print('control: %d irreducible patterns (<=3 vars, len<=7); dividing some Z_m (m<=5): %d %s' % (len(irr), len(bad), bad[:5]))
    # Problem 3.2.1's hint as a step law: if p -> q by deleting a free set and q | Z_m, then p | Z_{m+1}
    viol = 0
    checked = 0
    for n in range(1, 5):
        for p in R[n]:
            for F in zimin.free_sets(p):
                q = zimin.delete(p, F)
                if q in R[n - len(F)]:
                    for m in range(0, 5):
                        if (not q or divides(q, Z[m])):
                            checked += 1
                            if not divides(p, Z[m + 1]):
                                viol += 1
    print('hint step law (p -F-> q, q | Z_m  =>  p | Z_{m+1}): %d instances, %d violations' % (checked, viol))


def N_of(n):
    return 4 * ((n + 2) // 2)  # 4 * ceil((n+1)/2)


def T_of(n):
    N = N_of(n)
    return Fr((N - 1) * (n + 1) * (n + 2), 2) + n * n + 2 * n + 4


def S_seq(nmax):
    S = {1: 3}
    for n in range(2, nmax + 1):
        S[n] = T_of(n) + 2 * S[n - 1] + sum(i * S[n + 1 - i] for i in range(2, n + 1))
    return S


def c5(nmax=80):
    import math
    thr = 1 / (1 - 2 ** (-1 / 3))
    print('lambda threshold (1 - 2^(-1/3))^(-1) = %.6f (printed ~ 4.847)' % thr)
    # K(lambda) = (1 - 1/lambda)^(-2) + 2/lambda - 1 < 1  <=>  (1 - x)^3 > 1/2 at x = 1/lambda  (shown in the log)
    lam = Fr(5)
    K = (1 - 1 / lam) ** -2 + 2 / lam - 1
    print('K(5) =', K, '=', float(K))
    ratios = [(n, T_of(n) / lam ** n) for n in range(1, nmax + 1)]
    nstar, rmax = max(ratios, key=lambda t: t[1])
    C = max(Fr(3) / lam, rmax / (1 - K))
    print('max_n T_n/5^n at n=%d: %s = %.4f;  C = %s = %.4f  (printed: C < 200)' % (nstar, rmax, float(rmax), C, float(C)))
    # T_n / 5^n is decreasing for n >= 1 beyond nmax?  T_n is a cubic, so ratio -> 0; check monotone from n=1
    mono = all(ratios[i][1] >= ratios[i + 1][1] for i in range(len(ratios) - 1))
    print('T_n/5^n non-increasing on 1..%d: %s' % (nmax, mono))
    S = S_seq(nmax)
    okC = all(S[n] <= C * lam ** n for n in S)
    ok200 = all(S[n] < 200 * 5 ** n for n in S)
    best = max(S[n] / lam ** n for n in S)
    print('S_n <= C 5^n for n<=%d: %s;  S_n < 200*5^n: %s;  max S_n/5^n = %.4f' % (nmax, okC, ok200, float(best)))
    print('S_1..S_8 =', [int(S[n]) for n in range(1, 9)])
    # growth: ratio S_n / S_{n-1}
    print('S_n/S_(n-1) for n=%d..%d: %s' % (nmax - 3, nmax, [round(float(S[n] / S[n - 1]), 5) for n in range(nmax - 3, nmax + 1)]))
    # growth rate: S_n ~ c rho^n with 1 = 2/rho + sum_{i>=2} i rho^(1-i), i.e. K(rho) = 1, i.e. rho = (1 - 2^(-1/3))^(-1)
    print('S_n / rho^n for n = 20, 40, 80 (rho = threshold):', [round(float(S[n]) / thr ** n, 6) for n in (20, 40, 80)])
    # sharper constant by the printed argument with C = 3: base n <= 4 exact, step for n >= 5 needs T_n/5^n <= 9/80
    base = all(S[n] <= 3 * lam ** n for n in range(1, 5))
    step = all(T_of(n) / lam ** n <= Fr(9, 80) for n in range(5, nmax + 1))
    ratioT = all(T_of(n + 1) <= 5 * T_of(n) for n in range(1, nmax + 1))
    print('C = 3: base S_n <= 3*5^n (n<=4): %s; T_n/5^n <= 9/80 for 5<=n<=%d: %s; T_(n+1) <= 5 T_n (n<=%d): %s'
          % (base, nmax, step, nmax, ratioT))
    print('S_n/5^n for n=1..6:', [str(S[n] / lam ** n) for n in range(1, 7)])


def g_images(n, B):
    """g(a_i) of p. 112 over {a, b}; B[1..n-1]; z_r = (a b^r)^{B_{n-r} - 1} a b^{n + r N_n}"""
    N = N_of(n)
    z = {r: ('a' + 'b' * r) * (B[n - r] - 1) + 'a' + 'b' * (n + r * N) for r in range(1, n)}
    imgs = []
    for i in range(N):
        s = 'a' * (B[n - 1] + 1) + 'b' * (n + i)
        for r in range(1, n):
            s += z[r] + 'b' * i
        s += 'a' + 'b' * (n + n * N + i) + 'a'
        imgs.append(s)
    return N, imgs


def occurrences(u, s):
    return [j for j in range(len(s) - len(u) + 1) if s.startswith(u, j)]


def M_of(n, B):
    return T_of(n) + 2 * B[n - 1] + sum(i * B[n + 1 - i] for i in range(2, n + 1))


def c6():
    S = S_seq(8)
    cases = [(n, {i: int(S[i]) for i in range(1, n)}, 'B_i = S_i') for n in range(2, 7)]
    for n in range(2, 5):
        for Bs in itertools.product(range(2, 7), repeat=n - 1):
            cases.append((n, {i: Bs[i - 1] for i in range(1, n)}, 'B=%s' % (Bs,)))
    marker_bad = ident_bad = four_bad = range_bad = 0
    ident_rows = []
    for n, B, tag in cases:
        N, imgs = g_images(n, B)
        for r in range(0, n + 1):
            for i in range(N):
                u = 'a' + 'b' * (n + r * N + i) + 'a'
                own = occurrences(u, imgs[i])
                others = sum(len(occurrences(u, imgs[j])) for j in range(N) if j != i)
                if len(own) != 1 or others != 0:
                    marker_bad += 1
        M = M_of(n, B)
        gmax = max(len(s) for s in imgs)
        rhs = gmax + B[n - 1] + 1
        if M != rhs:
            ident_bad += 1
            if len(ident_rows) < 12 and (tag == 'B_i = S_i' or n == 2):
                ident_rows.append((n, tag, int(M), gmax + B[n - 1] + 1, int(M) - (gmax + B[n - 1] + 1)))
        if M < 4 * B[n - 1]:
            four_bad += 1
        # every maximal b-run lies in 0 .. n + (n+1) N - 1
        runs = [len(t) for s in imgs for t in s.split('a') if t]
        if max(runs) > n + (n + 1) * N - 1:
            range_bad += 1
    print('cases:', len(cases))
    print('marker uniqueness failures (Lemma 3.3.6, first paragraph):', marker_bad)
    print('M = max|g(a_i)| + B_{n-1} + 1 failures:', ident_bad, 'of', len(cases))
    for row in ident_rows:
        print('   n=%d %s: M=%d, max|g|+B_{n-1}+1=%d, difference %d' % row)
    print('M >= 4 B_{n-1} failures:', four_bad, '; b-run range failures:', range_bad)
    return


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'c5'
    {'c3': c3, 'c5': c5, 'c6': c6}[what]()
