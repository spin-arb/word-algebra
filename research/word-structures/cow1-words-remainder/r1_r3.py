"""R1 (sec. 1.1), R2 (necklaces, Moebius), R3 (Example 1.3.6)."""
import random, sys
from math import gcd
from itertools import product
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from words import *

fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print('FAIL', msg)

# ---- R1 equidivisibility and comparability
cnt = 0
for x in words_upto('ab', 10):
    for i in range(len(x) + 1):
        for j in range(len(x) + 1):
            v, w, v2, w2 = x[:i], x[i:], x[:j], x[j:]
            cnt += 1
            if i >= j:
                s = v[j:]
                check(v == v2 + s and s + w == w2, (v, w, v2, w2))
            else:
                t = v2[i:]
                check(v2 == v + t and w == t + w2, (v, w, v2, w2))
            check(v2.startswith(v) or v.startswith(v2), 'comparability')
print(f'R1 equidivisibility: {cnt} factorisation pairs vw = v\'w\' of binary words |x| <= 10, fails so far {fails}')

# universal property into finite monoids
def matmul(a, b, m=5):
    return ((a[0]*b[0]+a[1]*b[2]) % m, (a[0]*b[1]+a[1]*b[3]) % m, (a[2]*b[0]+a[3]*b[2]) % m, (a[2]*b[1]+a[3]*b[3]) % m)
I2 = (1, 0, 0, 1)
def tcomp(a, b):  # apply a then b
    return tuple(b[a[x]] for x in range(3))
IT = (0, 1, 2)
random.seed(1)
nmaps = 0
for mon, unit, rnd in ((matmul, I2, lambda: tuple(random.randrange(5) for _ in range(4))),
                       (tcomp, IT, lambda: tuple(random.randrange(3) for _ in range(3)))):
    for alpha in ('ab', 'abc'):
        for _ in range(20):
            img = {a: rnd() for a in alpha}
            def ext(w):
                r = unit
                for a in w:
                    r = mon(r, img[a])
                return r
            ws = list(words_upto(alpha, 6 if alpha == 'ab' else 4))
            for u in ws[:200]:
                for v in ws[:200]:
                    check(ext(u + v) == mon(ext(u), ext(v)), 'morphism')
            nmaps += 1
print(f'R1 universal property: {nmaps} random letter maps into M_2(Z/5) and T_3, extension multiplicative on 200x200 word pairs each; fails so far {fails}')
check(len('') == 0, 'length of empty word')

# ---- R2 necklaces
rows = []
for k in range(1, 5):
    alpha = 'abcd'[:k]
    n = 1
    while k ** n <= 300000 and n <= 18:
        classes = set()
        tot = 0
        for w in words(alpha, n):
            q = n // len(primitive_root(w))
            d = n // q
            check(len(conj_class(w)) == d, ('conjugates', w))
            if is_primitive(w):
                classes.add(conj_class(w))
        psi = len(classes)
        formula = sum(mobius(d) * k ** (n // d) for d in range(1, n + 1) if n % d == 0)
        check(formula % n == 0 and formula // n == psi, ('1.3.7', k, n))
        # 1.3.6 uses psi_k(d) for d | n; recompute from formula
        s = sum(d * (sum(mobius(e) * k ** (d // e) for e in range(1, d + 1) if d % e == 0) // d) for d in range(1, n + 1) if n % d == 0)
        check(s == k ** n, ('1.3.6', k, n))
        rows.append((k, n, psi))
        n += 1
print('R2 psi_k(n) by enumeration (k, n, psi):', rows)
print(f'R2 fails so far {fails}')
for _ in range(200):
    phi = {n: random.randint(-50, 50) for n in range(1, 61)}
    Psi = {n: sum(phi[d] for d in range(1, n + 1) if n % d == 0) for n in range(1, 61)}
    back = {n: sum(mobius(d) * Psi[n // d] for d in range(1, n + 1) if n % d == 0) for n in range(1, 61)}
    check(back == phi, 'moebius forward')
    Psi2 = {n: random.randint(-50, 50) for n in range(1, 61)}
    phi2 = {n: sum(mobius(d) * Psi2[n // d] for d in range(1, n + 1) if n % d == 0) for n in range(1, 61)}
    check(all(sum(phi2[d] for d in range(1, n + 1) if n % d == 0) == Psi2[n] for n in range(1, 61)), 'moebius back')
check(all(sum(mobius(d) for d in range(1, n + 1) if n % d == 0) == (1 if n == 1 else 0) for n in range(1, 500)), 'sum mu')
print(f'R2 Moebius: 200 random pairs each way on 1..60, sum_{{d|n}} mu(d) on n < 500; fails so far {fails}')

# ---- R3 Example 1.3.6
f = fib_words(34)
lam = {n: len(f[n]) for n in f}
g = {n: f[n][:lam[n] - 2] for n in f if n >= 3}
holds_from = []
for n in range(3, 31):
    i_ = g[n + 1] == f[n - 1] * 2 + g[n - 2] if n - 2 >= 3 else None
    holds_from.append((n, i_))
    if n >= 5:
        check(i_, ('g recursion', n))
    if n >= 3:
        check(f[n] * 2 + 'x' and f[n + 1] == (f[n] * 2)[:lam[n + 1]], ('f_{n+1} <= f_n^2', n))
        check(g[n + 1] == (f[n - 1] * 3)[:len(g[n + 1])], ('g_{n+1} <= f_{n-1}^3', n))
        L = lcp(f[n] * 2, f[n - 1] * 3)
        Linf = lcp(f[n] * 10, f[n - 1] * 20)
        check(L == lam[n] + lam[n - 1] - 2 and Linf == L, ('lcp', n, L, Linf))
        check(gcd(lam[n], lam[n + 1]) == 1, ('coprime', n))
        check(is_primitive(f[n]) and is_primitive(f[n - 1]) or n == 3, ('primitive', n))
print('R3 g_{n+1} = f_{n-1}^2 g_{n-2} for n = 5..8 and smaller n where defined:', holds_from[:6])
print('R3 g_7 =', g[7], 'f_6 =', f[6], 'f_5 =', f[5], 'f_5 f_5 prefix:', g[7].startswith(f[5] * 2), 'f_6 prefix:', g[7].startswith(f[6]))
print('R3 lengths lambda_1..12:', [lam[n] for n in range(1, 13)])
print(f'R3 checked n = 3..30 (f_n^2 vs f_(n-1)^3 common left factor = lambda_n + lambda_(n-1) - 2, also for infinite powers); fails so far {fails}')
print('TOTAL FAILS', fails)
