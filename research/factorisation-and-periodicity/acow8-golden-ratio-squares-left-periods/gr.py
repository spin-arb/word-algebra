"""Executable checks for acow secs. 8.1.4, 8.1.5, 8.2.2 (acow-ms pp. 245-258, Problems pp. 270-271).

Run from this directory: python3 -I gr.py > gr.out   (conventions and frozen rules: LOG.md)
Optional argument: 'quick' shrinks the exhaustive ranges (development only).
"""
import sys
from math import isqrt, ceil
from fractions import Fraction as Fr
from itertools import product

QUICK = len(sys.argv) > 1 and sys.argv[1] == 'quick'
FAIL = []


def report(name, ok, detail=""):
    print(f"{name}\t{'PASS' if ok else 'FAIL'}\t{detail}", flush=True)
    if not ok:
        FAIL.append(name)


def borders(s):
    n = len(s); b = [0] * (n + 1); b[0] = -1; k = -1
    for i in range(n):
        while k >= 0 and s[k] != s[i]:
            k = b[k]
        k += 1; b[i + 1] = k
    return b


def period(s):
    return len(s) - borders(s)[len(s)]


def periods(s):
    b = borders(s); n = len(s); out = []; k = b[n]
    while k > 0:
        out.append(n - k); k = b[k]
    return out + [n]


def primitive(u):
    n = len(u); p = period(u)
    return not (p < n and n % p == 0)


def ge_phi2(m, p):  # m >= phi^2 p  (m, p positive integers; never equal)
    d = 2 * (m - p) - p
    return d >= 0 and d * d > 5 * p * p


def gt_phi(m, p):  # m > phi p
    d = 2 * m - p
    return d >= 0 and d * d > 5 * p * p


def need(alpha, q):
    if alpha == 'phi2':
        return (q * q * 5 and (3 * q + isqrt(5 * q * q)) // 2) + 1  # floor(phi^2 q) + 1
    return ceil(alpha * q)


def has_period(s, q):
    return all(s[t] == s[t + q] for t in range(len(s) - q))


def ell(w, i, alpha):
    """left local period at point i (1-indexed) of w, and whether minimal repetition is proper."""
    pre = w[:i]
    for q in range(1, i + 1):
        m = need(alpha, q)
        L = min(i, m)
        if has_period(pre[i - L:], q):
            return q, m <= i
    raise AssertionError


def left_data(w, alpha):
    ls = [None] + [ell(w, i, alpha) for i in range(1, len(w) + 1)]
    Q = max(l[0] for l in ls[1:])
    K = [i for i in range(1, len(w) + 1) if ls[i][0] == Q]
    return ls, Q, K


# ---------------- G0 calibration ----------------
w = 'abaababaabaaba'
ls2, Q2, K2 = left_data(w, 2)
ls265, Q265, K265 = left_data(w, Fr(265, 100))
ok = ([l[0] for l in ls2[1:]] == [1, 2, 2, 1, 3, 3, 2, 2, 1, 5, 3, 1, 3, 3]
      and [l[0] for l in ls265[1:]] == [1, 2, 2, 3, 3, 3, 5, 5, 5, 5, 5, 8, 3, 3]
      and (Q2, K2, Q265, K265) == (5, [10], 8, [12]))
report('G0 Example 8.2.10', ok, f"l2={[l[0] for l in ls2[1:]]} l2.65={[l[0] for l in ls265[1:]]} Q2={Q2} K2={K2} Q2.65={Q265} K2.65={K265}")
w2 = 'a' + w
l, Q, K = left_data(w2, 2)
ok = [x[0] for x in l[1:]] == [1, 2, 3, 3, 1, 3, 3, 2, 2, 1, 5, 3, 1, 3, 3] and Q == 5 and max(K) == 11 and period(w2[:11]) == 8
report("G0 w' = a w table (ms p. 256)", ok, f"l2={[x[0] for x in l[1:]]} Q={Q} R={max(K)} p(prefix R)={period(w2[:max(K)])}")
bad = []; badc = []
for alpha in (2, Fr(5, 2), 3, 'phi2'):
    k = 3 if alpha == 'phi2' else ceil(alpha)
    for t in range(k + 1, k + 7):
        x = 'b' + 'a' * t
        got = [ell(x, i, alpha)[0] for i in range(1, t + 2)]
        printed = list(range(1, k)) + [1] * (t + 2 - k)      # page image ms p. 255: 1..k-1, then 1 from i = k
        corrected = list(range(1, k + 1)) + [1] * (t + 1 - k)  # 1..k, then 1 from i = k+1
        if got != printed:
            bad.append((str(alpha), t, got, printed))
        if got != corrected:
            badc.append((str(alpha), t, got))
report('G0 Example 8.2.11 left row as printed', not bad, f"first mismatch (alpha, t, computed, printed) {bad[:1]}")
report('G0+ Example 8.2.11 left row 1..k then 1 (added after diagnosis)', not badc, f"{badc[:1]}")
bad = []; badc = []
for alpha in (2, Fr(5, 2), 3, 'phi2'):
    k = 3 if alpha == 'phi2' else ceil(alpha)
    for t in range(k + 1, k + 7):
        x = 'b' + 'a' * t
        _, Q, K = left_data(x, alpha)
        if not (Q == k - 1 and max(K) == k - 1 and period(x[:k - 1]) == k - 1):
            bad.append((str(alpha), t, Q, K))
        if not (Q == k and K == [k] and period(x[:k]) == k and k < t + 1 == period(x)):
            badc.append((str(alpha), t, Q, K))
report('G0 Example 8.2.11 Q = R = k-1 as printed (ms p. 256)', not bad, f"first mismatch (alpha, t, Q, K) {bad[:1]}")
report('G0+ Example 8.2.11 Q = R = k, p(b a^(k-1)) = k < p(w) = t+1 (added)', not badc, f"{badc[:1]}")
rows = []
for alpha in (2, Fr(5, 2), 3, 4, 5):
    k = ceil(alpha); t = k + 5; x = 'b' + 'a' * t
    c = []
    for i in range(1, t + 1):
        for p in range(1, t + 2):
            h = ceil(Fr(alpha) * p / 2)
            lo, hi = max(0, i - h), min(len(x), i + h)
            if has_period(x[lo:hi], p):
                c.append(p); break
    rows.append((str(alpha), k, c.index(1) + 1, ceil(Fr(alpha) / 2) + 1))
print(f"G0+ info central row of Example 8.2.11 (alpha, k, first point with c = 1, ceil(alpha/2)+1): {rows}")


def s_i(x):
    n = len(x); out = []
    for i in range(n):
        c = 0
        for h in range(1, (n - i) // 2 + 1):
            sq = x[i:i + 2 * h]
            if sq[:h] == sq[h:] and x.find(sq, i + 1) == -1:
                c += 1
        out.append(c)
    return out


report('G0 s_3(abaababaababa) = 1 (ms p. 248)', s_i('abaababaababa')[2] == 1, f"s = {s_i('abaababaababa')}")

# ---------------- G2 Fibonacci ----------------
fib = {1: 'b', 2: 'a'}
for n in range(3, 30):
    fib[n] = fib[n - 1] + fib[n - 2]
F = {n: len(fib[n]) for n in fib}
bad = []
for n in range(1, 21):
    v = fib[n + 2][:F[n + 2] - 2]
    if not (has_period(v, F[n]) and has_period(v, F[n + 1])):
        bad.append(('periods', n))
    if fib[n + 2][-2] == fib[n + 2][-1]:
        bad.append(('xy distinct', n))
    if n >= 2 and len(v) > 0:
        a_n, a_n1 = Fr(len(v), F[n]), Fr(len(v), F[n + 1])
        # alpha'_n = |v|/F_{n+1} < phi ; alpha_n = |v|/F_n
        if gt_phi(len(v), F[n + 1]):
            bad.append(('alpha_prime >= phi', n, str(a_n1)))
report("G2 Remark 8.1.13: v_{n+2} has periods F_n, F_{n+1}; alpha'_n < phi (n=1..20)", not bad, f"{bad[:3]}")
rows = []
for n in range(2, 21):
    v = fib[n + 2][:F[n + 2] - 2]
    rows.append((n, len(v), F[n], F[n + 1], gt_phi(len(v), F[n + 1]), gt_phi(len(v), F[n])))
print('G2 info: (n, |v|, F_n, F_n+1, alpha\'_n>phi, alpha_n>phi) ' + ' '.join(map(str, rows[:8])))
first = [r[0] for r in rows if r[5]]
print(f"G2 info: alpha_n > phi for n in {first}; hypothesis phi < alpha' < alpha of Thm 8.1.12 holds for v_(n+2) only if alpha'_n > phi")


def max_order_prefix_suffix(x):
    b = borders(x); r = borders(x[::-1])  # prefix periods m - b[m]; suffix periods via the reversal
    pre = any(ge_phi2(m, m - b[m]) for m in range(1, len(x) + 1))
    suf = any(ge_phi2(m, m - r[m]) for m in range(1, len(x) + 1))
    return pre, suf


bad = []
for n in range(1, 25 if not QUICK else 16):
    for x, name in ((fib[n], 'f'), (fib[n + 2][:F[n + 2] - 2] if n + 2 in fib else '', 'v')):
        if not x:
            continue
        pre, suf = max_order_prefix_suffix(x)
        if pre or suf:
            bad.append((name, n, pre, suf))
report('G2 Problem 8.2.6: no prefix/suffix of order >= phi+1 in f_n, v_(n+2)', not bad, f"witnesses (word, n, prefix?, suffix?) {bad}")
for n in (7, 9):
    x = fib[n]; m = max(m for m in range(1, len(x) + 1) if ge_phi2(m, period(x[len(x) - m:])))
    print(f'G2 info: f_{n} = {x}: suffix of length {m} = {x[-m:]}, period {period(x[-m:])}')
x = 'a' * 6 + 'b' + 'a' * 6
ok = 7 in periods(x) and 8 in periods(x) and gt_phi(13, 8) and not ge_phi2(13, period(x)) and max_order_prefix_suffix(x) == (True, True)
report('G2 sharpness a^6ba^6 (ms p. 247)', ok, f"periods={periods(x)} p(w)={period(x)}")


# ---------------- G1 Theorem 8.1.12 ----------------
def g1(alph, N):
    cnt = 0; bad = None
    for n in range(2, N + 1):
        for t in product(alph, repeat=n):
            if t[0] != alph[0]:
                continue
            x = ''.join(t)
            ps = periods(x)[:-1]
            cand = [(q, p) for i, q in enumerate(ps) for p in ps[i + 1:] if gt_phi(n, p)]
            if not cand:
                continue
            cnt += 1
            pre, suf = max_order_prefix_suffix(x)
            if not (pre and suf):
                return cnt, (x, cand[0], pre, suf)
            # proof route: beta < alpha + 1 case, suffix of length n - q has period p - q and order > alpha + 1
            for q, p in cand:
                if n * p < q * (n + p):  # beta < alpha + 1  <=> n/q < n/p + 1
                    v = x[q:]
                    if not (has_period(v, p - q) and Fr(len(v), p - q) > Fr(n, p) + 1):
                        return cnt, ('proof', x, q, p)
    return cnt, bad


for alph, N in (('ab', 18 if not QUICK else 12), ('abc', 11 if not QUICK else 8)):
    cnt, bad = g1(alph, N)
    report(f"G1 Theorem 8.1.12 on |A|={len(alph)}, length <= {N}", bad is None, f"{cnt} words with two periods q < p, |w| > phi p; first failure {bad}")


# ---------------- DFS: G3, G4, G5, G6 ----------------
def dfs(alph, N, alphas):
    stats = dict(nodes=0, g3_triples=0, g3_eq=0, g4_max=0, sq_excess={}, g5=0)
    fails = {}

    def fail(key, wit):
        if key not in fails:
            fails[key] = wit

    # state along the path: word, distinct square set count, left data per alpha
    def rec(x, sqcount, L):
        n = len(x)
        stats['nodes'] += 1
        # suffix squares of x (reverse view of prefix squares / last occurrences)
        halves = [h for h in range(1, n // 2 + 1) if x[n - 2 * h:n - h] == x[n - h:]]
        new = [h for h in halves if x.find(x[n - 2 * h:], 0, n - 1) == -1]
        if len(new) > 2:
            fail('G4 s_i <= 2', x[::-1])
        stats['g4_max'] = max(stats['g4_max'], len(new))
        sqcount += len(new)
        if n >= 1 and sqcount > 2 * n - 2:
            fail('G4 SQ <= 2n-2', x)
        e = stats['sq_excess']; e[n] = max(e.get(n, -99), sqcount - n)
        # G3: triples among suffix squares (= prefix squares of the reversal)
        for a in range(len(halves)):
            u = halves[a]
            uu = x[n - u:]
            if not primitive(uu):
                continue
            for b in range(a + 1, len(halves)):
                v = halves[b]
                vv = x[n - v:]
                if v % u == 0 and vv == uu * (v // u):
                    continue
                for c in range(b + 1, len(halves)):
                    wl = halves[c]
                    stats['g3_triples'] += 1
                    if u + v > wl:
                        fail('G3 Lemma 8.1.14', (x[::-1], u, v, wl))
                    elif u + v == wl:
                        stats['g3_eq'] += 1
        if n == N:
            return
        for ch in alph:
            y = x + ch
            L2 = {}
            for al, (ls, Q, K) in L.items():
                li = ell(y, n + 1, al)
                ls2 = ls + [li]
                if li[0] > Q:
                    Q2, K2 = li[0], [n + 1]
                elif li[0] == Q:
                    Q2, K2 = Q, K + [n + 1]
                else:
                    Q2, K2 = Q, K
                L2[al] = (ls2, Q2, K2)
                check_left(y, al, ls2, Q2, K2, fail, stats)
            rec(y, sqcount, L2)

    for ch in alph[:1]:  # letter renaming symmetry: words starting with the first letter
        y = ch
        L = {al: ([None, (1, False)], 1, [1]) for al in alphas}
        for al in alphas:
            check_left(y, al, *L[al], fail, stats)
        rec(y, 0, L)
    return stats, fails


def check_left(y, al, ls, Q, K, fail, stats):
    n = len(y)
    T, R = K[0], K[-1]
    if al == 'phi2':
        stats['g5'] += 1
        if period(y[:R]) != Q:
            fail('G5 Thm 8.2.13(i)', y)
        gaps = [s - r for r, s in zip(K, K[1:])]
        if any(g > Q for g in gaps):
            fail('G5 Thm 8.2.13(ii)', y)
        if any(g > max(1, Q - 2) for g in gaps):
            fail('G5 Problem 8.2.10 gap <= max(1,Q-2)', (y, K, Q))
        if not (T < Q or not ge_phi2(T, Q)):  # T < phi^2 Q  <=> not (T >= phi^2 Q)
            fail('G5 Thm 8.2.13(iii)', y)
        i = n
        q, proper = ls[i]
        if proper and ls[i - q][0] < q:
            fail('G5 Lemma 8.2.12', (y, i))
    else:
        if (al != 'phi2') and Fr(1) * 0 == 0:
            pass
    k = 3 if al == 'phi2' else ceil(al)
    if period(y) <= k and len(K) != n:
        fail(f'G6 Problem 8.2.5 alpha={al}', y)
    if period(y) <= k and K != list(range(period(y), n + 1)):
        fail(f'G6+ Problem 8.2.5 variant K = [p(w), n] alpha={al}', (y, K))
    if period(y) <= k and not (Q == period(y) and K[-1] == n):
        fail(f'G6++ exploratory: p(w) <= k implies Q = p(w) and n critical, alpha={al}', (y, K, Q))
    # Problem 8.2.8 at the new last point i = n (non-critical after a critical one)
    # evaluated for every prefix: point i with T < i, i not in K, must be proper (w.r.t. this prefix)
    i = n
    if T < i and ls[i][0] != Q and not ls[i][1]:
        fail(f'G6 Problem 8.2.8 alpha={al}', (y, i))


ALPHAS = ['phi2', 2, Fr(5, 2), 3]
for alph, N in (('ab', 20 if not QUICK else 12), ('abc', 12 if not QUICK else 8)):
    stats, fails = dfs(alph, N, ALPHAS)
    names = ['G3 Lemma 8.1.14', 'G4 s_i <= 2', 'G4 SQ <= 2n-2', 'G5 Thm 8.2.13(i)', 'G5 Thm 8.2.13(ii)', 'G5 Thm 8.2.13(iii)', 'G5 Lemma 8.2.12',
             'G5 Problem 8.2.10 gap <= max(1,Q-2)'] + [f'G6 Problem 8.2.5 alpha={a}' for a in ALPHAS] + [f'G6 Problem 8.2.8 alpha={a}' for a in ALPHAS] + [f'G6+ Problem 8.2.5 variant K = [p(w), n] alpha={a}' for a in ALPHAS] + [f'G6++ exploratory: p(w) <= k implies Q = p(w) and n critical, alpha={a}' for a in ALPHAS]
    for nm in names:
        report(f"{nm} [|A|={len(alph)}, length <= {N}, first letter fixed]", nm not in fails, f"first witness {fails.get(nm)}")
    print(f"info |A|={len(alph)} N={N}: nodes={stats['nodes']} G3 triples={stats['g3_triples']} equality={stats['g3_eq']} max new squares per step={stats['g4_max']} max(SQ-n) by n={stats['sq_excess']}")

# Remark 8.1.15
u, v, ww = 'abbab', 'abbababb', 'abbababbabbab'
ok = (len(u), len(v), len(ww)) == (5, 8, 13) and all(map(primitive, (u, v, ww))) and (v + v).startswith(u + u) and (ww + ww).startswith(v + v) and len(u + u) < len(v + v) < len(ww + ww)
report('G3 Remark 8.1.15 example', ok, '')
sch = [0, 0]
for lp in range(1, 7):
    for p in map(''.join, product('ab', repeat=lp)):
        for lr in range(1, lp):
            r = p[:lr]
            U, V, W = p + r, p + r + p, p + r + p + p + r
            valid = primitive(U) and not (len(V) % len(U) == 0 and V == U * (len(V) // len(U))) and (V + V).startswith(U + U) and (W + W).startswith(V + V)
            sch[0] += 1; sch[1] += valid
print(f"G3 info: scheme u=pr, v=prp, w=prppr (r proper prefix of p, |p|<=6, binary): {sch[1]} of {sch[0]} instances valid equality triples")

# Remark 8.2.14
bad = []
for m in range(4, 31):
    x = 'a' * (m - 1) + 'b' + 'a' * m + 'b' + 'a' * m + 'b'
    _, Q, K = left_data(x, 'phi2')
    if not (K[0] == 2 * m + 1 and Q == m + 1 and K[-2:] == [2 * m + 3, 3 * m + 2]):
        bad.append((m, Q, K))
report('G5 Remark 8.2.14 a^(m-1)ba^mba^mb, m=4..30', not bad, f"first mismatch (m, Q, K) {bad[:1]}")
x = 'a' * 3 + 'b' + 'a' * 4 + 'b' + 'a' * 4 + 'b'
print(f"G5 info m=4: K = {left_data(x, 'phi2')[2]}, Q = {left_data(x, 'phi2')[1]}")

# ---------------- G7 Remark 8.2.15 ----------------
for eps in (Fr(1, 10), Fr(1, 20)):
    # alpha = phi^2 - eps: need = smallest m with m >= (phi^2 - eps) q
    def need_e(q, eps=eps):
        m = 1
        # m >= phi^2 q - eps q  <=> m + eps q >= phi^2 q ; exact: 2(m + eps q) - 3q >= sqrt5 q
        lo = max(1, int(2.6 * q) - 3)
        for m in range(lo, 3 * q + 3):
            d = 2 * (m + eps * q) - 3 * q
            if d >= 0 and d * d >= 5 * q * q:
                return m
    rows = []
    for n in range(6, 20 if not QUICK else 14):
        x = fib[n]
        ls = []
        for i in range(1, len(x) + 1):
            for q in range(1, i + 1):
                L = min(i, need_e(q))
                if has_period(x[i - L:i], q):
                    ls.append(q); break
        Q = max(ls); R = max(i + 1 for i, q in enumerate(ls) if q == Q)
        rows.append((n, len(x), Q, R, period(x[:R])))
    holds_i = all(r[2] == r[4] for r in rows)
    print(f"G7 info eps={eps}: (n, |f_n|, Q, R, p(prefix R)) {rows}; statement (i) holds on all: {holds_i}")

# ---------------- G8 Problem 8.2.13 ----------------
def unbordered(s):
    return borders(s)[len(s)] == 0


def g8(alph, n):
    out = []; cnt = [0]

    def ext(v):
        if len(v) == 2 * n:
            cnt[0] += 1
            if v[:n] != v[n:]:
                out.append(v)
            return
        for ch in alph:
            y = v + ch
            if any(unbordered(y[len(y) - L:]) for L in range(n + 1, len(y) + 1)):
                continue
            ext(y)

    def pref(u):
        if len(u) == n:
            if unbordered(u) and all(not unbordered(u[a:b]) or b - a <= n for a in range(n) for b in range(a + 1, n + 1)):
                ext(u)
            return
        for ch in alph:
            pref(u + ch)
    for ch in alph[:1]:
        pref(ch)
    return cnt[0], out


for alph, N in (('ab', 12 if not QUICK else 8), ('abc', 7 if not QUICK else 5)):
    tot = 0; bad = []
    for n in range(1, N + 1):
        c, o = g8(alph, n); tot += c; bad += o
    report(f"G8 Problem 8.2.13 [|A|={len(alph)}, n <= {N}, first letter fixed]", not bad, f"{tot} words v satisfy the hypotheses; non-squares {bad[:3]}")

print('SUMMARY', 'FAILURES: ' + ', '.join(FAIL) if FAIL else 'all PASS')
