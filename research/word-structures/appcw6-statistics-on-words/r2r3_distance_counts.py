"""R2 (distance law, Thms 6.3.1-6.3.2, Remark 6.3.4) and R3 ((6.4.1), p. 271 duality),
appcw-ms pp. 264-272. Exact rationals; independent computation by enumeration."""
from itertools import product
from fractions import Fraction as F
import sympy as sp
from words import periods, occ
from chains import CHAINS

t = sp.symbols('t')
fails, ncase = [], 0
def check(c, msg):
    global ncase
    ncase += 1
    if not c:
        fails.append(msg)

def S_series(ch, a, b):
    """sum_{u>=1} Pi^u(a,b) t^u as an exact rational function."""
    al = ch.alpha
    M = sp.Matrix([[sp.Rational(ch.P[x][y].numerator, ch.P[x][y].denominator) for y in al] for x in al])
    I = sp.eye(len(al))
    R = (I - t * M).inv() - I
    return sp.simplify(R[al.index(a), al.index(b)])

def R(x):
    return sp.Rational(x.numerator, x.denominator)

def f_recursion(ch, w, dmax):
    l, P, mu = len(w), set(periods(w)), ch.prob(w)
    f = {}
    for d in range(1, dmax + 1):
        if d <= l - 1:
            if d not in P:
                f[d] = F(0); continue
            v = mu / ch.prob(w[:l - d])
            v -= sum(f[h] * mu / ch.prob(w[:l - d + h]) for h in range(1, d) if (d - h) in P)
        else:
            v = ch.step(w[-1], w[0], d - l + 1) * mu / ch.prob(w[0])
            v -= sum(f[h] * ch.step(w[-1], w[0], d - l - h + 1) * mu / ch.prob(w[0]) for h in range(1, d - l + 1))
            v -= sum(f[h] * mu / ch.prob(w[:l - d + h]) for h in range(d - l + 1, d) if (d - h) in P)
        f[d] = v
    return f

def f_enum(ch, w, dmax):
    """P(next occurrence ends exactly d later | w ends at i), by enumeration of the d letters after w."""
    l, mu = len(w), ch.prob(w)
    f = {d: F(0) for d in range(1, dmax + 1)}
    for x in product(ch.alpha, repeat=dmax):
        s = w + ''.join(x)
        pr = ch.prob(s) / mu
        ends = [i + l - 1 for i in occ(s, w)]  # 1-based end positions; w ends at l
        nxt = [e - l for e in ends if e > l]
        if nxt:
            f[nxt[0]] += pr
    return f

def Phi_D(ch, w):
    l, P, mu = len(w), periods(w), R(ch.prob(w))
    B = sum(t ** u / R(ch.prob(w[:l - u])) for u in [0] + P)
    S = S_series(ch, w[-1], w[0])
    return sp.together(1 - 1 / (mu * (B + t ** (l - 1) * S / R(ch.prob(w[0])))))

def Phi_T1(ch, w):
    l, P = len(w), periods(w)
    B = sum(t ** u / R(ch.prob(w[:l - u])) for u in [0] + P)
    S = S_series(ch, w[-1], w[0])
    return sp.together(t ** l / (1 - t) / (B + t ** (l - 1) * S / R(ch.prob(w[0]))))

def coeffs(expr, N):
    s = sp.series(expr, t, 0, N + 1).removeO()
    return [F(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for c in [s.coeff(t, k) for k in range(N + 1)]]

for ch in CHAINS:
    lmax = 4 if len(ch.alpha) == 2 else 3
    for l in range(1, lmax + 1):
        for tw in product(ch.alpha, repeat=l):
            w = ''.join(tw)
            dmax = min(3 * l + 2, 12 if len(ch.alpha) == 2 else 8)
            fr, fe = f_recursion(ch, w, dmax), f_enum(ch, w, dmax)
            check(fr == fe, 'Thm 6.3.1 %s %s: %s vs %s' % (ch.name, w, fr, fe))
            Ph = Phi_D(ch, w)
            c = coeffs(Ph, dmax)
            check(c[0] == 0 and all(c[d] == fe[d] for d in range(1, dmax + 1)), 'Thm 6.3.2 coeffs %s %s' % (ch.name, w))
            ED = sp.limit(sp.diff(Ph, t), t, 1)
            check(ED == 1 / R(ch.prob(w)), 'E(D)=1/mu %s %s: %s' % (ch.name, w, ED))
            check(sp.simplify(Ph.subs(t, 1)) == 1, 'Phi_D(1)=1 %s %s' % (ch.name, w))
# aaa example p. 266
for ch in CHAINS:
    f = f_recursion(ch, 'aaa', 3)
    check(f[1] == ch.P['a']['a'] and f[2] == 0, 'aaa example %s' % ch.name)
print('R2: %d cases, %d failures' % (ncase, len(fails)))
for x in fails[:20]: print('  FAIL', x)

# R3: (6.4.1) and duality
f3 = []; n3 = 0
for ch in CHAINS:
    nmax = 11 if len(ch.alpha) == 2 else 7
    lmax = 4 if len(ch.alpha) == 2 else 3
    words = [''.join(x) for l in range(1, lmax + 1) for x in product(ch.alpha, repeat=l)]
    for n in range(1, nmax + 1):
        dist = {w: {} for w in words}
        for s, pr in ch.texts(n):
            for w in words:
                k = len(occ(s, w))
                dist[w][k] = dist[w].get(k, F(0)) + pr
        for w in words:
            l = len(w)
            if l > n: continue
            mu = ch.prob(w)
            EN = sum(k * p for k, p in dist[w].items())
            VN = sum(k * k * p for k, p in dist[w].items()) - EN ** 2
            n3 += 1
            if EN != (n - l + 1) * mu: f3.append('E N %s %s n=%d' % (ch.name, w, n))
            V = EN + 2 * sum((n - l - p + 1) * ch.prob(w[:p] + w) for p in periods(w) if n - l - p + 1 > 0) - EN ** 2
            V += F(2) / ch.prob(w[0]) * mu ** 2 * sum((n - 2 * l + 2 - d) * ch.step(w[-1], w[0], d) for d in range(1, n - 2 * l + 2))
            n3 += 1
            if V != VN: f3.append('(6.4.1) %s %s n=%d: %s vs %s' % (ch.name, w, n, V, VN))
    # duality P(N=j) = sum_{a=l}^n g_j(a) - g_{j+1}(a), on the largest n only
    n = nmax
    for w in words:
        l = len(w)
        T1, D = Phi_T1(ch, w), Phi_D(ch, w)
        jmax = n - l + 1
        g = {}
        for j in range(1, jmax + 2):
            g[j] = coeffs(sp.together(T1 * D ** (j - 1)), n)
        for j in range(1, jmax + 1):
            val = sum(g[j][a] - g[j + 1][a] for a in range(l, n + 1))
            n3 += 1
            if val != dist[w].get(j, F(0)): f3.append('duality %s %s j=%d: %s vs %s' % (ch.name, w, j, val, dist[w].get(j, 0)))
print('R3: %d cases, %d failures' % (n3, len(f3)))
for x in f3[:20]: print('  FAIL', x)
