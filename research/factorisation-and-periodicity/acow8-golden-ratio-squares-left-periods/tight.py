"""Exploratory (added after the frozen run; diagnoses G7): is the constant phi^2 of Theorem 8.2.13 tight?
For rational alpha < phi^2, search binary words (first letter fixed) for the shortest word violating statement (i),
p(a_1...a_R) = Q, and report Q_alpha, R_alpha, p(prefix R) on Fibonacci words f_n (f_1 = b, f_2 = a).
Run: python3 -I tight.py > tight.out"""
from fractions import Fraction as Fr
from math import ceil


def has_period(s, q):
    return all(s[t] == s[t + q] for t in range(len(s) - q))


def borders(s):
    n = len(s); b = [0] * (n + 1); b[0] = -1; k = -1
    for i in range(n):
        while k >= 0 and s[k] != s[i]:
            k = b[k]
        k += 1; b[i + 1] = k
    return b


def period(s):
    return len(s) - borders(s)[len(s)]


def ell(pre, alpha):
    i = len(pre)
    for q in range(1, i + 1):
        L = min(i, ceil(alpha * q))
        if has_period(pre[i - L:], q):
            return q


def shortest_violation(alpha, N):
    best = None
    frontier = [('a', 1, [1])]
    for n in range(2, N + 1):
        nxt = []
        for x, Q, K in frontier:
            for ch in 'ab':
                y = x + ch; l = ell(y, alpha)
                if l > Q:
                    Q2, K2 = l, [n]
                elif l == Q:
                    Q2, K2 = Q, K + [n]
                else:
                    Q2, K2 = Q, K
                if period(y[:K2[-1]]) != Q2:
                    return y, Q2, K2, period(y[:K2[-1]])
                nxt.append((y, Q2, K2))
        frontier = nxt
    return None


for alpha in (Fr(2), Fr(9, 4), Fr(12, 5), Fr(5, 2), Fr(13, 5), Fr(21, 8), Fr(34, 13)):
    print(f"alpha={alpha} ({float(alpha):.4f}, {'<' if float(alpha) < 2.6180339887 else '>'} phi^2): shortest binary violation of (i) up to length 18: {shortest_violation(alpha, 18)}", flush=True)

fib = {1: 'b', 2: 'a'}
for n in range(3, 22):
    fib[n] = fib[n - 1] + fib[n - 2]
for alpha in (Fr(5, 2), Fr(13, 5), Fr(55, 21)):
    rows = []
    for n in range(5, 19):
        x = fib[n]; ls = [ell(x[:i], alpha) for i in range(1, len(x) + 1)]
        Q = max(ls); R = max(i + 1 for i, q in enumerate(ls) if q == Q)
        rows.append((n, len(x), Q, R, period(x[:R])))
    print(f"Fibonacci alpha={alpha}: (n, |f_n|, Q, R, p(prefix R)) {rows}", flush=True)
