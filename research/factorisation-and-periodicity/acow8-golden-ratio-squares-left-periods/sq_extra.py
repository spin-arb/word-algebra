"""Exploratory (added after the frozen rules, not a verdict on the source): distinct squares SQ(w) against
n - sigma (sigma = number of distinct letters), the bound announced by Brlek and Li (pointer only, not read).
Run: python3 -I sq_extra.py > sq_extra.out"""
import sys


def run(alph, N):
    worst = {}

    def rec(x, sq, letters):
        n = len(x)
        new = 0
        for h in range(1, n // 2 + 1):
            if x[n - 2 * h:n - h] == x[n - h:] and x.find(x[n - 2 * h:], 0, n - 1) == -1:
                new += 1
        sq += new
        d = sq - (n - len(letters))
        if n not in worst or d > worst[n][0]:
            worst[n] = (d, x)
        if n < N:
            for ch in alph:
                rec(x + ch, sq, letters | {ch})
    rec(alph[0], 0, {alph[0]})
    return worst


for alph, N in (('ab', 20), ('abc', 12)):
    w = run(alph, N)
    m = max(v[0] for v in w.values())
    print(f"|A|={len(alph)} lengths 1..{N}: max over words of SQ(w) - (n - sigma) = {m}; per length (max, a witness): {w}")
