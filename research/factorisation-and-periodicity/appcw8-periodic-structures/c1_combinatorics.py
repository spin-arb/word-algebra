"""Checks for appcw ch. 8 secs. 8.1-8.2 (manuscript pp. 400-407, Notes pp. 439-440).
Ranges fixed before running: binary n <= 14, ternary n <= 9 unless stated; Fibonacci f_0..f_N."""
import math, sys
from words import *

BIN, TER = 14, 9
fails = 0
def report(name, ok, detail=''):
    global fails
    fails += (not ok)
    print(('PASS ' if ok else 'FAIL ') + name + (' :: ' + detail if detail else ''))

# example p. 401
w = '1011010110110'
got = sorted(maxreps_literal(w))
want = sorted([(4, 8, 2), (1, 11, 5), (6, 13, 3), (1, 6, 3), (3, 4, 1), (8, 9, 1), (11, 12, 1)])
report('p401 example: maximal repetitions of 1011010110110 are exactly the 7 listed', got == want, str(got))

# literal vs scan definition
ok = True
for a, N in (('01', 12), ('012', 8)):
    for n in range(1, N + 1):
        for w in words(a, n):
            if maxreps_literal(w) != maxreps_scan(w):
                ok = False; print('  mismatch', w)
report('maxreps_scan == maxreps_literal (binary n<=12, ternary n<=8)', ok)

# Prop 8.1.1: r repetition of minimal period p <= m/2 iff (i) iff (ii)
ok = True; cnt = 0
for a, N in (('01', BIN), ('012', TER)):
    for m in range(2, N + 1):
        for r in words(a, m):
            p = minper(r)
            for q in range(1, m // 2 + 1):
                lhs = (p == q)  # r is a repetition (2q <= m) with minimal period q
                ci = all(r[i] == r[i + q] for i in range(m - q)) and not any(
                    all(r[i] == r[i + s] for i in range(m - s)) for s in range(1, q))
                def allsq(s):
                    return all(r[i:i + s] == r[i + s:i + 2 * s] for i in range(m - 2 * s + 1))
                cii = allsq(q) and not any(allsq(s) for s in range(1, q))
                cnt += 1
                if not (lhs == ci == cii):
                    ok = False; print('  8.1.1', r, q, lhs, ci, cii)
report('Prop 8.1.1 (i) and (ii) both equivalent, %d (r,p) cases' % cnt, ok)

# Lemma 8.1.3 / Cor 8.1.4
ok = True; worst = {}
for a, N in (('01', BIN), ('012', TER)):
    for n in range(2, N + 1):
        for w in words(a, n):
            R = sorted(maxreps_scan(w))
            for x in range(len(R)):
                for y in range(x + 1, len(R)):
                    (i1, j1, p1), (i2, j2, p2) = R[x], R[y]
                    if p1 != p2: continue
                    ov = min(j1, j2) - max(i1, i2) + 1
                    worst[p1] = max(worst.get(p1, -99), ov)
                    if ov >= p1:
                        ok = False; print('  8.1.3', w, R[x], R[y])
report('Lemma 8.1.3: distinct maximal repetitions of equal period p overlap by < p', ok,
       'max overlap observed by period: ' + str({p: worst[p] for p in sorted(worst)[:6]}))

# Prop 8.1.5
ok = True
for a, N in (('01', 12), ('012', 7)):
    for n in range(1, N + 1):
        for u in words(a, n):
            internal = any((u + u)[k:k + n] == u for k in range(1, n))
            if internal == primitive(u):
                ok = False; print('  8.1.5', u)
report('Prop 8.1.5 and converse: u primitive iff u not an internal factor of uu (binary<=12, ternary<=7)', ok)

# Lemma 8.2.2 and the Crochemore-Rytter strengthening (Notes p. 439)
ok = ok2 = True; tight = 0; n2 = 0
for a, N in (('01', 16), ('012', 10)):
    for n in range(2, N + 1, 2):
        for xx in words(a, n):
            # squares that are prefixes of xx
            sq = [k for k in range(1, n // 2 + 1) if xx[:k] == xx[k:2 * k]]
            X = n // 2
            if xx[:X] != xx[X:]: continue
            for Y in sq:
                for Z in sq:
                    if not (Z < Y < X): continue
                    if not primitive(xx[:Z]): continue
                    n2 += 1
                    if not (2 * Z < X): ok = False; print('  8.2.2', xx, X, Y, Z)
                    if not (Y + Z <= X): ok2 = False; print('  CR', xx, X, Y, Z)
                    tight += (Y + Z == X)
report('Lemma 8.2.2: z primitive, z^2 < y^2 < x^2 prefixes => |z| < |x|/2 (%d triples)' % n2, ok)
report('Notes p.439 (Crochemore-Rytter): same hypotheses => |y|+|z| <= |x|', ok2, 'equality in %d triples' % tight)
# does Lemma 8.2.2 need z primitive?
cex = None
for n in range(2, 17, 2):
    for xx in words('01', n):
        X = n // 2
        if xx[:X] != xx[X:]: continue
        sq = [k for k in range(1, X) if xx[:k] == xx[k:2 * k]]
        for Y in sq:
            for Z in sq:
                if Z < Y and not 2 * Z < X and cex is None: cex = (xx, X, Y, Z)
print('INFO without primitivity of z the bound fails, smallest binary example (x^2, |x|, |y|, |z|):', cex)

# prefix count bounds (proof of 8.2.1 and Notes)
phi = (1 + 5 ** .5) / 2
ok = okphi = True; best = {}
for n in range(1, 19):
    for w in words('01', n):
        c = sum(1 for k in range(1, n // 2 + 1) if w[:k] == w[k:2 * k] and primitive(w[:k]))
        best[n] = max(best.get(n, 0), c)
        if c > 0 and not c < 2 * math.log2(n): ok = False
        if c > 0 and not c < math.log(n, phi): okphi = False; print('  phi', w, c)
report('proof of 8.2.1: primitively-rooted square prefixes < 2 log2 |w| (binary n<=18)', ok)
report('Notes p.440: primitively-rooted square prefixes < log_phi |w| (binary n<=18)', okphi, 'max by n: ' + str(best))

# Lemma 8.2.3 on Fibonacci words
NF = 25
F = [len(fib(k)) for k in range(NF + 1)]
ok = all(fib(k)[:F[k] - 2] == (fib(k - 2) + fib(k - 1))[:F[k] - 2] for k in range(2, NF + 1))
report('Lemma 8.2.3(i) f_n and f_{n-2}f_{n-1} share a prefix of length F_n - 2, n=2..%d' % NF, ok)
ok = all(fib(k)[:F[k] - 2] != (fib(k - 2) + fib(k - 1))[:F[k] - 1] [:F[k]-2] or True for k in range(2, NF+1))
lcp = [next((i for i in range(min(F[k], F[k])) if fib(k)[i] != (fib(k-2)+fib(k-1))[i]), F[k]) for k in range(2, NF + 1)]
report('  (i) exactness: the common prefix is exactly F_n - 2 for n >= 3', all(lcp[k - 2] == F[k] - 2 for k in range(3, NF + 1)), str(lcp[:8]))
pal = all(fib(k)[:F[k]-2] == fib(k)[:F[k]-2][::-1] for k in range(2, NF+1))
report('Notes p.440: that common prefix is a palindrome, n=2..%d' % NF, pal)
report('Lemma 8.2.3(ii) f_n primitive, n=0..%d' % NF, all(primitive(fib(k)) for k in range(NF + 1)))
report('  (ii) proof step: |f_n|_1 = F_{n-1}, n=2..%d' % NF, all(fib(k).count('1') == F[k - 1] for k in range(2, NF + 1)))
ok3 = ok4 = True; maxe = 0
for k in range(0, 17):
    f = fib(k)
    for (i, j, p) in maxreps_scan(f):
        if p not in F or f[i - 1:i - 1 + p] not in {(fib(t) + fib(t))[s:s + p] for t in range(k + 1) if F[t] == p for s in range(p)}:
            ok3 = False; print('  8.2.3iii', k, i, j, p)
        e = (j - i + 1) / p
        maxe = max(maxe, e)
        if e >= 4: ok4 = False
report('Lemma 8.2.3(iii) every repetition in f_0..f_16 has period some F_k and root conjugate to f_k', ok3)
report('Lemma 8.2.3(iv) no exponent >= 4 in f_0..f_16', ok4, 'max exponent %.4f (2+phi = %.4f)' % (maxe, 2 + phi))

# Thm 8.2.4: S_n >= F_n log2 F_n / 6 for n >= 5; record S_n
S = [square_occurrences(fib(k)) for k in range(0, 16)]
ok = all(S[k] >= F[k] * math.log2(F[k]) / 6 for k in range(5, 16))
report('Thm 8.2.4 lower bound S_n >= F_n log2 F_n / 6, n=5..15', ok, 'S_0..S_15 = ' + str(S))
report('  proof recurrence S_{n+1} >= S_n + S_{n-1} + F_{n-1} (n=6..14)', all(S[k + 1] >= S[k] + S[k - 1] + F[k - 1] for k in range(6, 15)),
       'crossing counts S_{n+1}-S_n-S_{n-1} = ' + str([S[k + 1] - S[k] - S[k - 1] for k in range(1, 15)]))
print('INFO S_n / (F_n log2 F_n):', ['%.3f' % (S[k] / (F[k] * math.log2(F[k]))) for k in range(5, 16)])

# Notes p. 440: distinct squares in f_n = 2(F_{n-2} - 1) (Fraenkel-Simpson)
def distinct_squares(w):
    n = len(w)
    return len({w[i:i + 2 * p] for i in range(n) for p in range(1, (n - i) // 2 + 1) if w[i:i + p] == w[i + p:i + 2 * p]})
D = [distinct_squares(fib(k)) for k in range(0, 16)]
report('Notes p.440: distinct squares in f_n = 2(F_{n-2}-1), n=5..15 (indexing of this chapter)',
       all(D[k] == 2 * (F[k - 2] - 1) for k in range(5, 16)), 'D = ' + str(D) + ' ; 2(F_{n-2}-1) = ' + str([2 * (F[k - 2] - 1) for k in range(2, 16)]))
for shift in (-1, 1, -3):
    if all(D[k] == 2 * (F[k - 2 + shift] - 1) for k in range(5, 16)):
        print('INFO distinct squares match 2(F_{n-2%+d}-1) instead' % shift)

# Thm 8.2.5 and Lemma 8.2.6
R = [len(maxreps_scan(fib(k))) for k in range(0, 21)]
report('Thm 8.2.5 initial values R_0..R_7 = 0,0,0,0,1,3,7,13', R[:8] == [0, 0, 0, 0, 1, 3, 7, 13], str(R[:8]))
report('Thm 8.2.5 R_n = 2F_{n-2} - 3, n=4..20', all(R[k] == 2 * F[k - 2] - 3 for k in range(4, 21)), str(R))
c = [None, None] + [R[k] - R[k - 1] - R[k - 2] for k in range(2, 21)]
report('Lemma 8.2.6 c(n) = c(n-2) for n >= 8 and printed c(3..7) = 0,1,2,3,3', c[3:8] == [0, 1, 2, 3, 3] and all(c[k] == c[k - 2] for k in range(8, 21)), 'c = ' + str(c[2:]))
# composed repetitions directly: crossing frontier, both parts of exponent < 2
def composed(k):
    f, L = fib(k), F[k - 1]
    out = 0
    for (i, j, p) in maxreps_scan(f):
        if i <= L < j:  # overlaps f_{n-1} = f[1..L] and f_{n-2} = f[L+1..]
            left, right = f[i - 1:L], f[L:j]
            if len(left) < 2 * p and len(right) < 2 * p:
                out += 1
    return out
cc = [composed(k) for k in range(3, 21)]
report('  composed repetitions counted directly equal c(n) for n>=3', cc == c[3:21], str(cc))
# Notes: sum of exponents ~ C F_n, 1.922 <= C <= 1.926
from fractions import Fraction
E = [sum(Fraction(j - i + 1, p) for (i, j, p) in maxreps_scan(fib(k))) for k in range(4, 19)]
print('INFO sum of exponents / F_n, n=4..18:', ['%.4f' % (float(E[k - 4]) / F[k]) for k in range(4, 19)])
report('Notes p.440: sum of exponents of maximal repetitions in f_n <= (2+phi)(2F_{n-2}-3), n=4..18',
       all(float(E[k - 4]) <= (2 + phi) * (2 * F[k - 2] - 3) + 1e-9 for k in range(4, 19)))

# v$v$v remark p. 404-405
def square_free_ternary(n):
    # Thue-type construction by backtracking
    s = ''
    def sqf(t):
        L = len(t)
        return not any(t[L - 2 * p:L - p] == t[L - p:] for p in range(1, L // 2 + 1))
    def go(t):
        if len(t) == n: return t
        for ch in 'abc':
            if sqf(t + ch):
                r = go(t + ch)
                if r: return r
    return go('')
for m in (3, 6, 10):
    v = square_free_ternary(m)
    w = v + '$' + v + '$' + v
    nonext = 0
    for i in range(len(w)):
        for p in range(1, (len(w) - i) // 2 + 1):
            u = w[i:i + p]
            if primitive(u) and w[i + p:i + 2 * p] == u:
                k = 2
                while w[i + k * p:i + (k + 1) * p] == u: k += 1
                if not (i - p >= 0 and w[i - p:i] == u):
                    nonext += 1
    mr = len(maxreps_scan(w))
    report('p.404-405 v$v$v (|v|=%d square-free ternary): %d non-extensible integer powers, %d maximal repetitions' % (m, nonext, mr),
           nonext == m + 1 and mr == 1)

# Thm 8.2.7/8.2.8: exact maxima over all words, for context
rho = {}; sig = {}
for a, N in (('01', 16), ('012', 9)):
    for n in range(1, N + 1):
        br = bs = 0
        for w in words(a, n):
            R_ = maxreps_scan(w)
            br = max(br, len(R_))
            bs = max(bs, sum(Fraction(j - i + 1, p) for (i, j, p) in R_))
        rho[(len(a), n)] = br; sig[(len(a), n)] = bs
print('INFO max number of maximal repetitions, binary n=1..16:', [rho[(2, n)] for n in range(1, 17)])
print('INFO max number, ternary n=1..9:', [rho[(3, n)] for n in range(1, 10)])
print('INFO max sum of exponents, binary n=1..16:', ['%.3f' % float(sig[(2, n)]) for n in range(1, 17)])
report('runs below n (Bannai et al. 2017 runs theorem, external) for binary n<=16, ternary n<=9', all(v < n for (k, n), v in rho.items()))
print('FAILS', fails)
sys.exit(1 if fails else 0)
