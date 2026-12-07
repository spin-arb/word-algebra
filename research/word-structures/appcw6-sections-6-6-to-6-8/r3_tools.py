"""(a) Theorem 6.8.2 (p. 317), Chen-Stein: exact d_TV(L(W), Po(lambda)) for W = N(w), the
    occurrence count of w, under M0, against (1 - e^-lambda)/lambda (b1 + b2) + min(1, sqrt(2/(lambda e))) b3,
    with B_alpha = {beta : |beta - alpha| <= l - 1}, so b3 = 0 under M0.
(b) Sec. 6.8.4 (p. 321): the coefficient recurrence f(d) = p_d - sum_{i=1}^{min(d,s)} f(d-i) q_i for a
    rational generating function, applied to the waiting time T(w) (end of first occurrence) in M0,
    whose generating function is computed here from brute force on its first coefficients and from
    the classical correlation form mu(w) t^l / (mu(w) t^l + (1 - t) C(t)) (not a statement of this chapter).
(c) Tables 6.1 and 6.2 (p. 310): internal consistency of score = (N - Nhat)/sigma under printed rounding,
    rank monotonicity, and the text's quoted figures (pp. 308-309).
(d) (6.8.4) (p. 318) versus (6.8.6) (p. 320): canonical compound Poisson parameters for the declumped
    representation of N(w), computed exactly; compares lambda = sum_k lambda nu_k with the printed
    lambda = sum_k k nu_k.
"""
import math
from fractions import Fraction as F
from itertools import product
import models as m


def dtv_poisson(dist, lam):
    K = max(dist) + 60
    po = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(K)]
    return 0.5 * (sum(abs(float(dist.get(k, 0)) - po[k]) for k in range(K)) + max(0.0, 1 - sum(po)))


def part_a():
    print('(a) Theorem 6.8.2, count form, W = N(w) under M0 binary (1/3, 2/3), B_alpha = |beta-alpha| <= l-1')
    M = m.m0('ab', [1, 2])
    worst = None
    cases = viol = 0
    for w in ['aa', 'ab', 'aaa', 'aab', 'aba', 'abb', 'aaaa', 'aaab', 'aabb', 'abab']:
        l = len(w)
        for n in range(l, 15):
            dist = {}
            for x, p in M.words(n):
                c = len(m.occ(x, w))
                dist[c] = dist.get(c, 0) + p
            I = range(1, n - l + 2)
            pw = M.mu(w)
            lam = float(len(I) * pw)
            b1 = sum(float(pw * pw) for a in I for b in I if abs(a - b) <= l - 1)
            b2 = 0.0
            for a in I:
                for b in I:
                    if a != b and abs(a - b) <= l - 1:
                        d = abs(a - b)
                        b2 += float(M.mu(w[:d] + w)) if d in m.P(w, w) else 0.0
            bound = (1 - math.exp(-lam)) / lam * (b1 + b2)
            d = dtv_poisson(dist, lam)
            cases += 1
            viol += d > bound + 1e-12
            r = d / bound
            if worst is None or r > worst[0]:
                worst = (r, w, n, d, bound)
    print(f'  {cases} (w, n) cases, n <= 14: inequality violated in {viol}; largest d_TV/bound = {worst[0]:.4f} (w={worst[1]}, n={worst[2]}, d_TV={worst[3]:.5f}, bound={worst[4]:.5f})')


def part_b():
    print('\n(b) Sec. 6.8.4 recurrence on the waiting-time generating function, M0 binary (1/3, 2/3)')
    M = m.m0('ab', [1, 2])
    for w in ['aa', 'aba', 'aab', 'aaa']:
        l = len(w)
        # C(t) = sum over periods p (and 0) of mu(w_{l-p+1..l}) t^p, i.e. the autocorrelation polynomial
        C = [F(0)] * l
        C[0] = F(1)
        for p in m.P(w, w):
            C[p] = M.mu(w[l - p:])
        # numerator p(t) = mu(w) t^l ; denominator mu(w) t^l + (1 - t) C(t)
        num = [F(0)] * (l + 1); num[l] = M.mu(w)
        den = [F(0)] * (l + 1)
        for i, c in enumerate(C):
            den[i] += c; den[i + 1] -= c
        den[l] += M.mu(w)
        q0 = den[0]
        pcoef = [x / q0 for x in num]; qcoef = [x / q0 for x in den]
        f = []
        for d in range(13):
            pd = pcoef[d] if d < len(pcoef) else F(0)
            f.append(pd - sum(f[d - i] * qcoef[i] for i in range(1, min(d, len(qcoef) - 1) + 1)))
        # brute force: P(T = d) = P(first occurrence ends at d)
        brute = []
        for d in range(13):
            s = F(0)
            if d >= l:
                for x, p in M.words(d):
                    o = m.occ(x, w)
                    if o and o[0] == d - l + 1:
                        s += p
            brute.append(s)
        print(f'  w={w}: recurrence coefficients f(0..12) = brute-force P(T = d): {f == brute}')


def part_c():
    print('\n(c) Tables 6.1 and 6.2 (p. 310): score vs (N - Nhat)/sigma within printed rounding')
    t61 = [  # w, N, N1hat, s1, score1, rank1, N2hat, s2, score2, rank2
        ('ctag', 14, 101.8, 9.5, -9.21, 2, 28.7, 4.7, -3.10, 27),
        ('tagt', 71, 104.0, 9.6, -3.42, 57, 47.3, 5.8, 4.07, 246),
        ('ccat', 218, 191.1, 12.6, 2.12, 180, 168.6, 10.0, 4.94, 253),
        ('gctg', 406, 255.2, 14.3, 10.52, 254, 394.6, 11.9, 0.96, 170),
        ('ccgg', 328, 169.7, 12.0, 13.16, 256, 273.5, 11.6, 4.68, 252)]
    t62 = [('tag', 217, 481.2, 17.6, -15.04, 1), ('cat', 803, 869.4, 21.6, -3.07, 18),
           ('cca', 675, 706.5, 19.9, -1.58, 25), ('agt', 595, 590.2, 19.1, 0.25, 34),
           ('gct', 856, 806.6, 20.7, 2.39, 46), ('cgg', 963, 772.1, 21.0, 9.10, 60),
           ('ccg', 884, 684.3, 19.7, 10.15, 61), ('ctg', 1169, 802.4, 20.8, 17.63, 63)]

    def ok(N, Nh, s, sc):
        lo = min((N - (Nh + a)) / (s + b) for a in (-.05, .05) for b in (-.05, .05))
        hi = max((N - (Nh + a)) / (s + b) for a in (-.05, .05) for b in (-.05, .05))
        return lo - 0.005 <= sc <= hi + 0.005, (N - Nh) / s

    rows = []
    for w, N, n1, s1, c1, r1, n2, s2, c2, r2 in t61:
        rows.append(('6.1 M1', w) + ok(N, n1, s1, c1) + (c1,))
        rows.append(('6.1 M2', w) + ok(N, n2, s2, c2) + (c2,))
    for w, N, n1, s1, c1, r1 in t62:
        rows.append(('6.2 M1', w) + ok(N, n1, s1, c1) + (c1,))
    for r in rows:
        print(f'  {r[0]} {r[1]}: (N-Nhat)/sigma = {r[3]:.3f}, printed {r[4]}, within rounding: {r[2]}')
    def mono(pairs):
        pairs = sorted(pairs, key=lambda x: x[1])
        return all(a[0] <= b[0] for a, b in zip(pairs, pairs[1:]))
    print('  rank order agrees with score order: 6.1 M1', mono([(r[4], r[5]) for r in t61]),
          '6.1 M2', mono([(r[8], r[9]) for r in t61]), '6.2', mono([(r[4], r[5]) for r in t62]))
    print('  text p. 309: "406 occurrences of gctg", "expected 394 times under M2", "expected only 255 times" (M1):',
          t61[3][1] == 406, round(t61[3][6]) == 394 or int(t61[3][6]) == 394, round(t61[3][2]) == 255)
    print('  text p. 309: "ctg occurs 1169 times":', t62[-1][1] == 1169)
    print('  text p. 309: "ccat is expected only 191 times under M2" vs Table 6.1: M1 Nhat =', t61[2][2], ', M2 Nhat =', t61[2][6])


def part_d():
    print('\n(d) Canonical compound Poisson parameters, (6.8.4) vs (6.8.6), declumped representation of N(w)')
    M = m.m0('ab', [1, 2])
    for w, n in [('aa', 10), ('aba', 10), ('aaa', 11)]:
        # clump-size indicators: 1I_{alpha,k} = a clump of exactly k occurrences starts at alpha
        lamk = {}
        EW = F(0)
        for x, p in M.words(n):
            o = m.occ(x, w)
            EW += p * len(o)
            # split occurrences into clumps (consecutive occurrences overlapping)
            cl = []
            for s in o:
                if cl and s <= cl[-1][-1] + len(w) - 1:
                    cl[-1].append(s)
                else:
                    cl.append([s])
            for c in cl:
                lamk[len(c)] = lamk.get(len(c), 0) + p
        lam_668 = sum(lamk.values())
        nu = {k: v / lam_668 for k, v in lamk.items()}
        print(f'  w={w}, n={n}: lambda (6.8.6) = {float(lam_668):.6f}; sum nu_k = {sum(nu.values())}; '
              f'lambda * sum k nu_k = {float(lam_668 * sum(k * v for k, v in nu.items())):.6f} = E N(w) = {float(EW):.6f}; '
              f'printed (6.8.4) lambda = sum k nu_k = {float(sum(k * v for k, v in nu.items())):.6f}')


if __name__ == '__main__':
    part_a(); part_b(); part_c(); part_d()
