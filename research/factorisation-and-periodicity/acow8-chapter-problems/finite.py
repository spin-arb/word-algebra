"""Finite-word Problems of acow ch. 8 (rules Q0-Q8 of LOG.md).

Positions follow the source: w = a_1..a_n, point i (1 <= i < n) between a_i and a_{i+1}.
Run: python3 -I finite.py > finite.out
"""
import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd, ceil
from functools import lru_cache

ALPHAS = [Fr(6, 5), Fr(3, 2), Fr(2), Fr(5, 2), Fr(3)]


def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if all(w[t] == w[t + p] for t in range(n - p)):
            return p
    return n


def half(alpha, p):
    return ceil(alpha * p / 2)


@lru_cache(maxsize=None)
def rhos(w, alpha):
    """tuple of rho_alpha(w, i) for i = 1..n-1 (index i-1)."""
    n = len(w)
    out = []
    for i in range(1, n):
        p = 1
        while True:
            h = half(alpha, p)
            lo = max(1, i - h + 1)
            hi = min(n, i + h)
            if all(w[t - 1] == w[t - 1 + p] for t in range(lo, hi - p + 1)):
                out.append(p)
                break
            p += 1
    return tuple(out)


def words(k, n, fix_first=True):
    letters = 'abc'[:k]
    if n == 0:
        yield ''
        return
    if fix_first:
        for t in product(letters, repeat=n - 1):
            yield 'a' + ''.join(t)
    else:
        for t in product(letters, repeat=n):
            yield ''.join(t)


def report(name, ok, detail=''):
    print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}".rstrip())
    sys.stdout.flush()


# ---------------- Q0 calibration
def q0():
    w = 'abaababaabaaba'
    r2 = rhos(w, Fr(2))
    r16 = rhos(w, Fr(8, 5))
    exp2 = (2, 3, 1, 5, 2, 2, 8, 1, 3, 3, 1, 3, 2)
    exp16 = (2, 3, 1, 5, 2, 2, 5, 1, 3, 3, 1, 3, 2)
    P2, P16 = max(r2), max(r16)
    C2 = [i + 1 for i, v in enumerate(r2) if v == P2]
    C16 = [i + 1 for i, v in enumerate(r16) if v == P16]
    ok = r2 == exp2 and r16 == exp16 and P2 == 8 and C2 == [7] and P16 == 5 and C16 == [4, 7]
    report('Q0 Example 8.2.2 rows, P, C, Z, S', ok, f'rho2={r2} rho1.6={r16} C2={C2} C1.6={C16}')
    return ok


# ---------------- Q1, Q2 graph problems
def graph(p, q, N):
    adj = {i: set() for i in range(1, N + 1)}
    for i in range(1, N + 1):
        for d in (p, q):
            if i + d <= N:
                adj[i].add(i + d)
                adj[i + d].add(i)
    return adj


def connected(adj, drop=None):
    vs = [v for v in adj if v != drop]
    if not vs:
        return True
    seen = {vs[0]}
    st = [vs[0]]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y != drop and y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == len(vs)


def q1_q2():
    bad1, bad2, pairs = [], [], 0
    for q in range(2, 60):
        for p in range(1, q):
            if p + q > 60 or gcd(p, q) != 1:
                continue
            pairs += 1
            N = p + q
            adj = graph(p, q, N)
            cyc = connected(adj) and all(len(adj[v]) == 2 for v in adj)
            allt = all(connected(adj, t) for t in adj)
            if not (cyc and allt):
                bad1.append((p, q))
            if not connected(adj, N):
                bad2.append((p, q))
    adj11 = graph(1, 1, 2)
    report('Q1 Problem 8.1.2 (G cycle, G-t connected), coprime p<q, p+q<=60', not bad1,
           f'pairs={pairs} bad={bad1[:5]}; boundary p=q=1: vertices 2, degrees {[len(adj11[v]) for v in adj11]} (one edge, not a cycle)')
    # brute force for Q2: binary words of length p+q-1 <= 15 with periods p and q are constant
    bf_bad = []
    for q in range(2, 16):
        for p in range(1, q):
            if gcd(p, q) != 1 or p + q - 1 > 15:
                continue
            L = p + q - 1
            for w in words(2, L, fix_first=True):
                if all(w[t] == w[t + p] for t in range(L - p)) and all(w[t] == w[t + q] for t in range(L - q)):
                    if len(set(w)) > 1:
                        bf_bad.append((p, q, w))
    report('Q2 Problem 8.1.3 (G-(p+q) connected; words of length p+q-1 constant)', not bad2 and not bf_bad,
           f'graph bad={bad2[:5]} brute bad={bf_bad[:3]}')


# ---------------- Q3 Problem 8.1.4
def periodic_words(k, n, p):
    letters = 'abc'[:k]
    for base in product(letters, repeat=p):
        yield ''.join(base[t % p] for t in range(n))


def q3():
    fails, checked, tight = [], 0, {}
    for k, nmax in ((2, 16), (3, 10)):
        for n in range(2, nmax + 1):
            for p in range(1, n + 1):
                for q in range(1, n + 1):
                    if p == q or p + q > n + 1:
                        continue
                    Vs = list(periodic_words(k, n, p))
                    Ws = set(periodic_words(k, n, q))
                    for v in Vs:
                        cands = [v] + [v[:t] + c + v[t + 1:] for t in range(n) for c in 'abc'[:k] if c != v[t]]
                        for w in cands:
                            if w in Ws:
                                if p + q <= n:
                                    checked += 1
                                    g = gcd(p, q)
                                    if not (v == w and all(v[t] == v[t + g] for t in range(n - g))):
                                        fails.append((k, n, p, q, v, w))
                                else:  # n = p+q-1: tightness
                                    g = gcd(p, q)
                                    if not (v == w and all(v[t] == v[t + g] for t in range(n - g))):
                                        tight.setdefault((k, p, q), (v, w))
    report('Q3 Problem 8.1.4 (one-position disagreement, p!=q, p+q<=n)', not fails,
           f'pairs checked={checked} fails={fails[:3]}')
    sample = sorted(tight.items())[:6]
    print(f'Q3 tightness n=p+q-1: counterexamples for {len(tight)} (k,p,q) triples; sample {sample}')
    # which (p,q) with n=p+q-1 have NO counterexample (binary)?
    none = [(p, q) for p in range(1, 9) for q in range(1, 9) if p != q and p + q - 1 <= 16 and (2, p, q) not in tight]
    print(f'Q3 tightness: binary (p,q), p,q<=8, p+q-1<=16, with no counterexample at n=p+q-1: {none}')


# ---------------- Q4 Problem 8.1.5
def lcp(x, y):
    m = 0
    while m < len(x) and m < len(y) and x[m] == y[m]:
        m += 1
    return m


def q4():
    fails, maxnc = [], {}
    for k, tot in ((2, 16), (3, 10)):
        for a in range(1, tot):
            for b in range(1, tot - a + 1):
                g = gcd(a, b)
                U = list(words(k, a, fix_first=True))
                V = list(words(k, b, fix_first=False))
                for u in U:
                    for v in V:
                        c = lcp(u + v, v + u)
                        comm = (u + v == v + u)
                        if (c >= a + b - g) != comm:
                            fails.append((u, v))
                        if not comm and k == 2:
                            maxnc[(a, b)] = max(maxnc.get((a, b), -1), c)
    report('Q4 Problem 8.1.5 (lcp(uv,vu) >= |u|+|v|-gcd iff uv=vu)', not fails, f'fails={fails[:3]}')
    off = {ab: m for ab, m in maxnc.items() if m != ab[0] + ab[1] - gcd(*ab) - 1}
    print(f'Q4 tightness (binary): max lcp over non-commuting pairs equals |u|+|v|-gcd-1 for all '
          f'{len(maxnc) - len(off)} of {len(maxnc)} (|u|,|v|); exceptions {sorted(off.items())[:10]}')


# ---------------- Q6-Q8 local periods
def q6():
    fails = {}
    swapped_fails = {}
    count = 0
    for alpha in ALPHAS:
        for k, nmax in ((2, 14), (3, 9)):
            for n in range(2, nmax + 1):
                for w in words(k, n):
                    r = rhos(w, alpha)
                    P = max(r)
                    crit = [i for i in range(1, n) if r[i - 1] == P]
                    for j in crit:
                        for i in range(1, n):
                            if i == j or r[i - 1] == P:
                                continue
                            count += 1
                            h = half(alpha, r[i - 1])
                            left_ext, right_ext = h > i, h > n - i
                            bad = (i > j and left_ext) or (i < j and right_ext)
                            if bad and alpha not in fails:
                                fails[alpha] = (w, j, i, r[i - 1], h)
                            sbad = (i > j and right_ext) or (i < j and left_ext)
                            if sbad and alpha not in swapped_fails:
                                swapped_fails[alpha] = (w, j, i, r[i - 1], h)
    report('Q6 Problem 8.2.1 as printed', not fails,
           f'instances={count} first failures by alpha={ {str(a): v for a, v in fails.items()} }')
    print(f'Q6 swapped variant (i>j: not right external; i<j: not left external): failures by alpha='
          f'{ {str(a): v for a, v in swapped_fails.items()} }')
    return fails


def shortest_fail(pred_fail, ranges):
    for n in range(2, 20):
        for k, nmax in ranges:
            if n > nmax:
                continue
            for w in words(k, n):
                r = pred_fail(w)
                if r:
                    return r
    return None


def q7():
    fails, count = [], 0
    for k, nmax in ((2, 14), (3, 9)):
        for n in range(3, nmax + 1):
            for w in words(k, n):
                r = rhos(w, Fr(2))
                for j in range(2, n):
                    rj = r[j - 1]
                    for i in range(1, j):
                        u = w[i - 1:j]
                        count += 1
                        if not (rj < period(u) or rj >= len(u) + 1):
                            if len(fails) < 3:
                                fails.append((w, i, j, rj, u, period(u)))
    report('Q7 Problem 8.2.2', not fails, f'instances={count} fails={fails}')


def q8():
    fails = {'T': [], 'L': []}
    count = 0
    for k, nmax in ((2, 14), (3, 9)):
        for n in range(3, nmax + 1):
            for w in words(k, n):
                r = rhos(w, Fr(2))
                for h in range(2, n + 1):
                    for kk in range(h + 1, n + 1):
                        v = w[h - 1:kk]
                        pv = period(v)
                        if pv < 2 or period(w[h - 2:kk]) <= pv:
                            continue
                        rv = rhos(v, Fr(2))
                        Z = min(i for i in range(1, len(v)) if rv[i - 1] == max(rv))
                        count += 1
                        pt = h - 1 + Z
                        if not r[pt - 1] > pv and len(fails['T']) < 3:
                            fails['T'].append((w, h, kk, v, Z, pt, r[pt - 1], pv))
                        if Z <= n - 1 and not r[Z - 1] > pv and len(fails['L']) < 3:
                            fails['L'].append((w, h, kk, v, Z, r[Z - 1], pv))
    report('Q8 Problem 8.2.3 reading T (translated point h-1+Z2(v))', not fails['T'], f'instances={count} fails={fails["T"]}')
    report('Q8 Problem 8.2.3 reading L (literal point Z2(v) of w)', not fails['L'], f'fails={fails["L"]}')


if __name__ == '__main__':
    if not q0():
        sys.exit('calibration failed')
    q1_q2()
    q3()
    q4()
    q6()
    q7()
    q8()
