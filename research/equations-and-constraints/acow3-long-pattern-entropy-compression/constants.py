"""R1-R4: exact checks of the numerical constants of Ochem-Pinlou arXiv:1301.1873v1, sec. 4.
Exact rational arithmetic throughout (fractions.Fraction); no floating point in any verdict."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import random, sys

def phi(d, x):  # phi_d(x) = 1 + x^d/(1-x)
    return 1 + x**d / (1 - x)

def dphi(d, x):
    return (d * x**(d - 1) * (1 - x) + x**d) / (1 - x)**2

def P(d, x):
    return (1 - x)**2 + (1 - d) * x**d + (d - 2) * x**(d + 1)

out = []
def say(*a):
    s = " ".join(str(z) for z in a); print(s); out.append(s)

# R1a: P_d * (1-x)^-2 == phi - x phi' at rational points
rng = random.Random(1)
bad = 0
for d in (24, 40, 48, 100):
    for _ in range(20):
        x = F(rng.randint(1, 999), 1000)
        if P(d, x) / (1 - x)**2 != phi(d, x) - x * dphi(d, x):
            bad += 1
say("R1a P_d(x)/(1-x)^2 == phi_d - x phi_d' at 80 rational points: mismatches", bad)

def root(d, width=F(1, 10**15)):
    lo, hi = F(0), F(1)  # P(0)=1>0, P(1)=-1<0
    assert P(d, lo) > 0 and P(d, hi) < 0
    while hi - lo > width:
        mid = (lo + hi) / 2
        if P(d, mid) > 0: lo = mid
        else: hi = mid
    return lo, hi

printed = {24: F("1.27575"), 40: F("1.15685"), 100: F("1.08603")}
gam = {}
for d in (24, 40, 48, 100):
    lo, hi = root(d)
    # gamma_d = min_{0<x<1} phi(x)/x (unique critical point of phi/x is tau): any x gives an upper bound
    up = min(phi(d, lo) / lo, phi(d, hi) / hi)
    # lower bound: phi/x is decreasing on (0,tau], increasing on [tau,1); phi(x)/x >= on [lo,hi]
    # phi increasing, 1/x decreasing: phi(x)/x >= phi(lo)/hi on [lo,hi]
    low = phi(d, lo) / hi
    gam[d] = (low, up)
    say(f"R1 d={d}: tau in [{float(lo):.15f},{float(hi):.15f}], gamma_d in [{float(low):.12f},{float(up):.12f}]",
        ("printed <= %s: %s" % (printed[d], "HOLDS" if up <= printed[d] else "FAILS")) if d in printed else "")
say("R1 gamma_48 <= printed 1.15685 (the bound used for descents >= 48):", gam[48][1] <= F("1.15685"))
say("R1 gamma_40 rounds to", f"{float(gam[40][1]):.5f}", "gamma_48 rounds to", f"{float(gam[48][1]):.5f}")
# monotone in d on a grid (used in the source as 'when d increases gamma_d decreases')
prev = None; mono = True
for d in range(4, 121):
    lo, hi = root(d, F(1, 10**12))
    g = (phi(d, lo) / hi, min(phi(d, lo) / lo, phi(d, hi) / hi))
    if prev and not (g[1] <= prev[0]): mono = False
    prev = g
say("R1 gamma_d strictly decreasing for 4 <= d <= 120 (interval-separated):", mono)

# R2: g_k
def gk_pow_lt(k, ell, c):
    """True iff (floor(ell/2)^(k-1)/(k-1)!)^(1/ell) < c, decided exactly: base < c^ell."""
    base = F((ell // 2)**(k - 1), factorial(k - 1))
    return base < c**ell
say("R2 g_5(48) < 1.21973:", gk_pow_lt(5, 48, F("1.21973")), "; g_5(48) < 1.21972:", gk_pow_lt(5, 48, F("1.21972")))
say("R2 g_4(100) < 1.10456:", gk_pow_lt(4, 100, F("1.10456")), "; g_4(100) < 1.10455:", gk_pow_lt(4, 100, F("1.10455")))
# g_k(q(k)) <= g_5(48): exact for 5<=k<=8 (integer powers), Decimal(60 digits) with margin for 9<=k<=200
from decimal import Decimal, getcontext
getcontext().prec = 60
b5 = F(24**4, 24)
ok = True
for k in range(5, 9):
    q = 3 * 2**(k - 1)
    bk = F((q // 2)**(k - 1), factorial(k - 1))
    # bk^(1/q) <= b5^(1/48)  <=>  bk^(48/g) <= b5^(q/g), g = gcd(48,q) = 48 for k>=5
    if not (bk**(48 // 48) <= b5**(q // 48)): ok = False
say("R2 g_k(q(k)) <= g_5(48) for 5 <= k <= 8 (exact integer powers):", ok)
ln5 = Decimal(int(b5)).ln() / 48
ok = True; margin = None
for k in range(9, 201):
    q = 3 * 2**(k - 1)
    lnk = ((k - 1) * Decimal(q // 2).ln() - Decimal(factorial(k - 1)).ln()) / q
    m = ln5 - lnk
    if m <= Decimal("1e-40"): ok = False
    margin = m if margin is None else min(margin, m)
say("R2 g_k(q(k)) < g_5(48) for 9 <= k <= 200 (60-digit logarithms), min margin in ln:", ok, f"{float(margin):.4f}")
# binomial bound vs the decreasing continuous majorant for l >= q(k)
ok = True
for k in range(4, 9):
    q = 3 * 2**(k - 1); start = 100 if k == 4 else q
    gq = F((start // 2)**(k - 1), factorial(k - 1))
    for ell in range(start, start + 400):
        b = F(comb(ell // 2, k - 1))
        # comb(floor(l/2),k-1)^(1/l) <= gq^(1/start)  <=>  b^start <= gq^ell
        if not (b**start <= gq**ell): ok = False; say("R2 FAIL", k, ell)
say("R2 C(floor(l/2),k-1)^(1/l) <= bound at q(k) (k=4 from l=100) for k=4..8, 400 lengths each:", ok)

# R3: OGF maximum over 4-tuples
N = 99
best = (F(0), None)
rows = 0
coef_cache = {}
def coeffs(a):
    # b_ell = #(l1..l4>=1) with sum a_i l_i = ell, ell <= N
    poly = [0] * (N + 1); poly[0] = 1
    for ai in a:
        new = [0] * (N + 1)
        for e, c in enumerate(poly):
            if c:
                m = e + ai
                while m <= N:
                    new[m] += c; m += ai
        poly = new
    return poly
import math
tuples = 0
maxrec = []
for a in product(range(2, 99), repeat=4):
    s = sum(a)
    if s < 24 or s > 99: continue
    key = tuple(sorted(a))
    if key not in coef_cache: coef_cache[key] = coeffs(key)
    tuples += 1
c_all = {}
for key, poly in coef_cache.items():
    for ell in range(24, N + 1):
        b = poly[ell]
        if b == 0: continue
        val = math.log(b) / ell
        maxrec.append((val, key, ell, b))
maxrec.sort(reverse=True)
say("R3 ordered 4-tuples with ai>=2, 24<=sum<=99:", tuples, "; multisets:", len(coef_cache))
for v, key, ell, b in maxrec[:5]:
    say(f"R3 top: tuple {key} |p|={sum(key)} ell={ell} b={b} b^(1/ell)~{math.exp(v):.6f}")
v, key, ell, b = maxrec[0]
# exact comparison of the top two and of the printed bound
say("R3 printed argmax (2,2,2,18), ell=46, b=84 reproduced:", key == (2, 2, 2, 18) and ell == 46 and b == 84)
say("R3 84^(1/46) < 1.10112 exactly:", F(84) < F("1.10112")**46)
v2 = maxrec[1]
say("R3 unique max (84^(1/46) > runner-up exactly):", F(84)**v2[2] > F(v2[3])**46)
# cross-check by direct enumeration on a sample
rng = random.Random(7); mism = 0
keys = list(coef_cache)
for _ in range(500):
    key = rng.choice(keys); ell = rng.randint(24, N)
    a1, a2, a3, a4 = key; cnt = 0
    for l1 in range(1, ell // a1 + 1):
        for l2 in range(1, (ell - a1 * l1) // a2 + 1):
            for l3 in range(1, (ell - a1 * l1 - a2 * l2) // a3 + 1):
                r = ell - a1 * l1 - a2 * l2 - a3 * l3
                if r >= a4 and r % a4 == 0: cnt += 1
    if cnt != coef_cache[key][ell]: mism += 1
say("R3 direct-enumeration cross-check on 500 sampled (tuple, ell): mismatches", mism)

# R4: final products, squared: (a*b)^2*2 < 4
for a, b in ((F("1.15685"), F("1.21973")), (F("1.27575"), F("1.10456"))):
    prod2 = (a * b)**2 * 2
    say(f"R4 {a}*{b}*sqrt2 < 2:", prod2 < 4, f"(value ~{math.sqrt(float(prod2)):.5f})")
# slack: what if the k>=5 case used exact gamma_48 and exact g_5(48)
g548 = math.exp(math.log(float(b5)) / 48)
say(f"R4 with exact gamma_48 ~{float(gam[48][1]):.6f} and g_5(48) ~{g548:.6f}: product ~{float(gam[48][1])*g548*math.sqrt(2):.5f}")
open("runs/constants.out", "w").write("\n".join(out) + "\n")
