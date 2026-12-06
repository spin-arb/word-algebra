"""Appended checks (after check.py): H10 series problems 11.3.2, 11.3.3, 11.4.1 and H11 (bridge to the
Gessel-Reutenauer / eBWT records). Output: results_problems.txt."""
import sys, os
from itertools import product
from stats import *

OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


# Bivariate truncated series: dict {(t_deg, q_deg): coeff}; also u for q-Eulerian.
def series_recip_qpoch(a, D):
    """1/(q)_a as power series in q to degree D."""
    out = [0] * (D + 1)
    r = [1] + [0] * D
    den = list(qpoch(a))
    for i in range(D + 1):
        c = r[i]
        out[i] = c
        for j, y in enumerate(den):
            if i + j <= D:
                r[i + j] -= c * y
    return out


def ser_mul(a, b, D):
    out = [0] * (D + 1)
    for i, x in enumerate(a):
        if x and i <= D:
            for j, y in enumerate(b):
                if i + j > D:
                    break
                out[i + j] += x * y
    return out


NMAX = 9
D = NMAX * (NMAX - 1) // 2 + 2
# ---- q-Euler: tan + sec = (1 + S)/C with S = sum_{a odd} (-1)^((a-1)/2) t^a/(q)_a, C = sum_{a even} (-1)^(a/2) t^a/(q)_a
# coefficient arrays over t: list of q-series
S = [[0] * (D + 1) for _ in range(NMAX + 1)]
C = [[0] * (D + 1) for _ in range(NMAX + 1)]
for a in range(NMAX + 1):
    r = series_recip_qpoch(a, D)
    if a % 2:
        S[a] = [((-1) ** ((a - 1) // 2)) * x for x in r]
    else:
        C[a] = [((-1) ** (a // 2)) * x for x in r]
num = [list(x) for x in S]
num[0] = [1] + [0] * D
# divide num by C in t (C[0] = 1)
Q = [[0] * (D + 1) for _ in range(NMAX + 1)]
for n in range(NMAX + 1):
    acc = list(num[n])
    for m in range(1, n + 1):
        prod_ = ser_mul(C[m], Q[n - m], D)
        acc = [x - y for x, y in zip(acc, prod_)]
    Q[n] = acc
EUL = {}
for n in range(NMAX + 1):
    e = ser_mul(list(qpoch(n)), Q[n], D)
    EUL[n] = trim(e)
say("== 11.3.2 / 11.4.1 q-Euler numbers")


def alternating(n):
    if n == 0:
        return [()]
    target = tuple([2] * (n // 2) + ([1] if n % 2 else []))
    return [sg for sg in all_perms(n) if perm_shape(sg) == target]


ALT = {}
for n in range(0, NMAX + 1):
    alt = alternating(n)
    ALT[n] = alt
    di = trim(dist(alt, imaj)) if alt and n else [1]
    dv = trim(dist(alt, inv)) if alt and n else [1]
    say(f"  n={n}: alternating {len(alt)}, EUL_n(1)={sum(EUL[n])}, imaj matches {di == EUL[n]}, inv matches {dv == EUL[n]}")
# quadratic recurrence (p. 339, read from the rendered page): EUL_{n+1} = sum_{0<=j<=(n-1)/2} [n,2j+1] q^{n-2j-1} EUL_{2j+1} EUL_{n-2j-1}
ok = []
for n in range(1, NMAX):
    tot = []
    j = 0
    while 2 * j + 1 <= n:
        term = pmul(pmul(qbinom(n, 2 * j + 1), [0] * (n - 2 * j - 1) + [1]), pmul(EUL[2 * j + 1], EUL[n - 2 * j - 1]))
        tot = padd(tot, term)
        j += 1
    ok.append((n + 1, trim(tot) == EUL[n + 1]))
say("  recurrence EUL_{n+1} for n+1 = 2..%d:" % NMAX, ok)
# q-differential equation D_q(tan+sec) = 1 + tan(t)(tan(tq)+sec(tq)); in t-coefficients, with f_n = EUL_n/(q)_n:
# [t^n] D_q f = f_{n+1} (1 - q^{n+1}); tan(t) = odd part of f; (tan+sec)(tq) has coefficients f_m q^m.
f = Q
lhs_ok = []
for n in range(0, NMAX):
    left = ser_mul(f[n + 1], [1] + [0] * n + [-1], D)
    right = [0] * (D + 1)
    if n == 0:
        right[0] = 1
    for m in range(n + 1):
        odd = f[m] if m % 2 else [0] * (D + 1)
        sh = [0] * (n - m) + f[n - m][:D + 1 - (n - m)]
        right = [x + y for x, y in zip(right, ser_mul(odd, sh, D))]
    lhs_ok.append(left[:D - n] == right[:D - n])
say("  q-differential equation, t-degrees 0..%d:" % (NMAX - 1), all(lhs_ok))

# ---- q-Eulerian (11.3.3): sum_n A_n(u,q) t^n/(q)_n = (1-u)/(1 - u e((1-u)t; q))
#      = 1/(1 - u sum_{a>=1} (1-u)^(a-1) t^a/(q)_a)
say("== 11.3.3 q-Eulerian polynomials")
NE = 8
DE = NE * (NE - 1) // 2 + 2
# G[a] = coefficient of t^a in u*sum (1-u)^(a-1) t^a/(q)_a: dict u_deg -> q-series
from math import comb
G = {}
for a in range(1, NE + 1):
    r = series_recip_qpoch(a, DE)
    G[a] = {}
    for b in range(a):
        c = comb(a - 1, b) * (-1) ** b
        G[a][b + 1] = [c * x for x in r]
# H = 1/(1-G): H_0 = 1, H_n = sum_{a=1..n} G_a H_{n-a}
H = {0: {0: [1] + [0] * DE}}
for n in range(1, NE + 1):
    acc = {}
    for a in range(1, n + 1):
        for ua, sa in G[a].items():
            for ub, sb in H[n - a].items():
                p = ser_mul(sa, sb, DE)
                acc[ua + ub] = [x + y for x, y in zip(acc.get(ua + ub, [0] * (DE + 1)), p)]
    H[n] = acc
okall = True
for n in range(1, NE + 1):
    P = all_perms(n)
    for k in range(1, n + 1):
        cls = [sg for sg in P if len(des_set(sg)) == k - 1]
        coef = trim(ser_mul(list(qpoch(n)), H[n].get(k, [0] * (DE + 1)), DE)[:n * (n - 1) // 2 + 1])
        okall &= coef == trim(dist(cls, imaj))
say(f"  coefficient of u^k in A_n(u,q) = perms with k-1 descents by imaj, n<={NE}: {okall}")

# ---- H11 bridge: sigma(pi(a)) = pi(succ(a)) and equality with the eBWT FL-map of the Lyndon factors
say("== H11 Gessel normalisation as the eBWT FL-map (reversed letter order)")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ebwt-multi-necklace-first-return"))
from ebwt_first_return import ebwt_from_necklaces, lf_and_fl_from_bwt
checked = bad1 = bad2 = 0
for k in (1, 2):
    for n in range(1, 8):
        for w in words(n, k):
            pi, sig, succ = gessel_normalisation(w)
            checked += 1
            if any(sig[pi[a] - 1] != pi[succ[a]] for a in range(n)):
                bad1 += 1
            facs = lyndon_factorisation(w)
            comp = [tuple(k - x for x in u) for u in facs]
            L = ebwt_from_necklaces(comp)
            _, fl, _ = lf_and_fl_from_bwt(L, k + 1)
            if tuple(x + 1 for x in fl) != sig:
                bad2 += 1
say(f"  words of length <= 7 over N_1 and N_2: {checked}; successor identity failures {bad1}; "
    f"differs from eBWT FL-map of complemented Lyndon factors {bad2}")

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_problems.txt"), "w").write("\n".join(OUT) + "\n")
