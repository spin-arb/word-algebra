"""Targeted experiments recorded in log.md section 2: Prop. 6.2.3 tightness, two-word Euclid
(H4), conjugacy-equation triples, zeta defect examples (acow Problem 6.3.2), and Problem 6.2.4(c)."""
from itertools import combinations, product
from math import gcd
from hulls import hull, is_code, is_omega_code, rev, check_certificate
from verify_all import dep_components

W3 = ["".join(p) for n in range(1, 4) for p in product("ab", repeat=n)]
W4 = ["".join(p) for n in range(1, 5) for p in product("ab", repeat=n)]

# E1: shortest non-codes with r_f < c(X) (Prop. 6.2.3 strict)
best = None
for k in (2, 3, 4):
    for X in combinations(W3, k):
        X = list(X)
        if is_code(X):
            continue
        c = dep_components(X)
        rf = len(hull(X, "free")[0])
        if rf < c:
            lg = sum(map(len, X))
            if best is None or (k, lg) < best[0]:
                best = ((k, lg), X, rf, c, hull(X, "free")[0])
print("E1 shortest strict Prop 6.2.3:", best)

# E2: two words x = z^m, y = z^n: steps == subtractive-Euclid steps on (m, n)
def sub_euclid_steps(m, n):
    s = 0
    while m != n:
        if m > n:
            m -= n
        else:
            n -= m
        s += 1
    return s
bad = 0
for z in ["ab", "aab", "abb"]:
    for m in range(1, 13):
        for n in range(1, 13):
            if m == n:
                continue
            Y, st = hull([z * m, z * n], "free")
            g = gcd(m, n)
            if Y != [z * g] or len(st) != sub_euclid_steps(m, n):
                bad += 1
print("E2 Euclid mismatches (m,n<=12, three primitive z):", bad)
# E2b: any non-code pair {x, y}: hull = primitive root, via Euclid on lengths
bad = 0
for x, y in combinations(W4, 2):
    if not is_code([x, y]):
        Y, st = hull([x, y], "free")
        if len(Y) != 1 or x.replace(Y[0], "") or y.replace(Y[0], ""):
            bad += 1
print("E2b non-code pairs over {a,b}^{<=4} with hull not a common root:", bad)

# E3: conjugacy-equation triples x = uv, y = vu, z = (uv)^k u with uv != vu
bad = n = 0
for u, v in product(W3, W3):
    if u + v == v + u:
        continue
    for k in range(0, 3):
        X = [u + v, v + u, (u + v) * k + u]
        Y = hull(X, "free")[0]
        n += 1
        if sorted(Y) != sorted(hull([u, v], "free")[0]) or sorted(Y) != sorted({u, v}):
            bad += 1
print(f"E3 conjugacy triples checked {n}; free hull != {{u, v}}: {bad}")

# E4: acow Problem 6.3.2 - non-codes X with Card(Y_zeta) <= Card(X) - 3, and == Card(X) - 2
ex3 = ex2 = None
for k in (3, 4):
    for X in combinations(W3, k):
        X = list(X)
        if is_code(X):
            continue
        rz = len(hull(X, "zeta")[0])
        lg = sum(map(len, X))
        if rz <= k - 3 and (ex3 is None or (k, lg) < ex3[0]):
            ex3 = ((k, lg), X, hull(X, "zeta")[0])
        if rz == k - 2 and (ex2 is None or (k, lg) < ex2[0]):
            ex2 = ((k, lg), X, hull(X, "zeta")[0])
print("E4 Problem 6.3.2(a) shortest:", ex3)
print("E4 Problem 6.3.2(b) shortest:", ex2)
# E4b: codes with neither X nor rev X omega: shortest, and their zeta defect
best = None
for k in (3, 4):
    for X in combinations(W4, k):
        X = list(X)
        if is_code(X) and not is_omega_code(X) and not is_omega_code([rev(x) for x in X]):
            lg = sum(map(len, X))
            if best is None or (k, lg) < best[0]:
                best = ((k, lg), X, hull(X, "zeta")[0])
print("E4b shortest code with neither X nor rev(X) omega:", best)

# E5: acow Problem 6.2.4(c): Card(Y_ru) == Card(X) with X not prefix
ex = None
for k in (2, 3):
    for X in combinations(W3, k):
        X = list(X)
        Y = hull(X, "ru")[0]
        if len(Y) == k and sorted(Y) != sorted(X):
            ex = ex or (X, Y)
print("E5 ru hull with no cardinality drop, X not prefix:", ex)

# E6: zeta rank vs right-unitary rank are incomparable: shortest witness each way
from verify_all import words
lo = hi = None
for k in (2, 3, 4):
    for X in combinations(W3, k):
        X = list(X)
        rz, ru = len(hull(X, "zeta")[0]), len(hull(X, "ru")[0])
        lg = (k, sum(map(len, X)))
        if rz < ru and (lo is None or lg < lo[0]):
            lo = (lg, X, rz, ru)
        if rz > ru and (hi is None or lg < hi[0]):
            hi = (lg, X, rz, ru)
print("E6 r_zeta < r_u shortest:", lo)
print("E6 r_zeta > r_u shortest:", hi)

# E7: additivity of all ranks over disjoint alphabets (X1 over {a,b}, X2 over {c,d})
from hulls import comb_rank
def rk(X):
    return (comb_rank(X),) + tuple(len(hull(X, m)[0]) for m in ("ru", "zeta", "omega", "free"))
P = [list(X) for k in (1, 2, 3) for X in combinations(["a", "b", "ab", "ba", "aa", "bb", "aab", "abb"], k)]
bad = n = 0
for X1 in P[::7]:
    for X2 in P[::11]:
        X2c = [x.replace("a", "c").replace("b", "d") for x in X2]
        n += 1
        if rk(X1 + X2c) != tuple(p + q for p, q in zip(rk(X1), rk(X2c))):
            bad += 1
print(f"E7 disjoint-alphabet additivity: {n} unions, {bad} failures")
