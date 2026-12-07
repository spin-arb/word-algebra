"""S1: finite-word statements of acow ch. 2 sec. 2.1 and Thm 2.2.36 (frozen rule S1, LOG.md)."""
import sys
from fractions import Fraction as Fr
from sturm import *

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
fails = []
cnt = {}

def note(k, ok, info=""):
    cnt[k] = cnt.get(k, 0) + 1
    if not ok:
        fails.append((k, info))

def pal_witness(w):
    F = all_factors(w)
    return any(is_pal(u) and ("0" + u + "0") in F and ("1" + u + "1") in F for u in F)

def slope_ok(w):
    F = [u for u in all_factors(w) if u]
    for x in F:
        for y in F:
            if not abs(Fr(h(x), len(x)) - Fr(h(y), len(y))) < Fr(1, len(x)) + Fr(1, len(y)):
                return False
    return True

def p214(w):
    # w = x a u a y b ~u b z, a != b
    n = len(w)
    for i in range(n):
        a = w[i]
        b = "1" if a == "0" else "0"
        for j in range(i + 1, n):
            if w[j] != a:
                continue
            u = w[i + 1:j]
            pat = b + rev(u) + b
            if w.find(pat, j + 1) >= 0:
                return True
    return False

# mechanical factors of rational slopes
def mech_factors(n):
    S = set()
    for q in range(1, 2 * n + 3):
        for p in range(0, q + 1):
            if gcd(p, q) != 1:
                continue
            a = Fr(p, q)
            for j in range(q):
                r = Fr(j, q)
                for wd in (lower(a, r, n + 2 * q), upper(a, r if r > 0 else Fr(1), n + 2 * q)):
                    S |= factors(wd, n)
    return S

for n in range(0, NMAX + 1):
    bal = set()
    for w in words(n):
        b = balanced(w)
        if b:
            bal.add(w)
        if n <= 12:
            note("Prop 2.1.3", (not b) == pal_witness(w), w)
            note("Problem 2.1.4", (not b) == p214(w), w)
        if n <= 10:
            note("Prop 2.1.7", b == slope_ok(w), w)
        if b and n <= 14:
            F = all_factors(w)
            note("Prop 2.1.2", all(sum(1 for u in F if len(u) == k) <= k + 1 for k in range(n + 1)), w)
    g = 1 + sum((n + 1 - i) * phi(i) for i in range(1, n + 1))
    note("Thm 2.2.36 count", len(bal) == g, (n, len(bal), g))
    R = {w for w in words(n) if balanced("0" + w) and balanced("1" + w)}
    note("Thm 2.2.36 r(n)", len(R) == sum(phi(i) for i in range(1, n + 2)), (n, len(R)))
    if n <= 12:
        M = mech_factors(n)
        note("Prop 2.1.17 (rational mechanical factors)", M == bal, (n, len(M), len(bal)))
    print(f"n={n}: balanced={len(bal)} formula={g} r(n)={len(R)}", flush=True)

for k, v in cnt.items():
    print(f"{k}: {v} cases")
print("FAILURES", len(fails), fails[:20])
