"""R3b: reading P of Problem 8.2.12 on structured and random families (see LOG.md)."""
import random
from fractions import Fraction
from itertools import product
from rp import prefix_periods, phi2_len, least_period


def cP_all(w):
    """C_P of every prefix of w: list over n = 1..|w|."""
    pp = prefix_periods(w)
    adm = []
    out = []
    for i in range(1, len(w) + 1):
        sp = prefix_periods(w[:i][::-1])
        per = {sp[m] for m in range(1, i + 1) if m >= phi2_len(sp[m])}
        if len(per) <= 1:
            adm.append((i, pp[i]))
        out.append(min(Fraction(i - j, pj) for j, pj in adm))
    return out


def tm(n):
    return "".join("ab"[bin(i).count("1") % 2] for i in range(n))


def fib(n):
    s = "a"
    while len(s) < n:
        s = "".join("ab" if c == "a" else "a" for c in s)
    return s[:n]


best = (Fraction(0), None)
fam = {}
for L in range(1, 11):
    for t in product("ab", repeat=L):
        x = "".join(t)
        if x[0] != "a" or least_period(x) != L or L % least_period(x):
            continue
        # primitive check
        if any(L % d == 0 and x == x[:d] * (L // d) for d in range(1, L)):
            continue
        w = (x * (120 // L + 2))[:120]
        cs = cP_all(w)
        m = max(cs)
        n = cs.index(m) + 1
        fam[x] = (m, n)
        if m > best[0]:
            best = (m, w[:n])
top = sorted(fam.items(), key=lambda kv: -kv[1][0])[:12]
print("periodic families (|x| <= 10, prefixes <= 120): max C_P =", best[0], float(best[0]), "at", best[1])
for x, (m, n) in top:
    print("  x =", x, "max", m, float(m), "at length", n)
for name, w in (("fibonacci", fib(300)), ("thue-morse", tm(300))):
    cs = cP_all(w)
    m = max(cs)
    print(name, "max C_P over prefixes <= 300:", m, float(m), "at length", cs.index(m) + 1)
random.seed(1)
rb = (Fraction(0), None)
for _ in range(20000):
    w = "".join(random.choice("ab") for _ in range(60))
    m = cP_all(w)[-1]
    if m > rb[0]:
        rb = (m, w)
print("random (20000 words, length 60): max C_P =", rb[0], float(rb[0]), rb[1])
