#!/usr/bin/env python3
"""Complete enumeration of reducible patterns by inverse reduction.

R[n] = set of reducible normal-form patterns with exactly n variables.
Inverse step: p reducible with variable set V, free set F, q = delete(p,F) in R[n-|F|].
Letters of F are pairwise non-adjacent and non-repeated-adjacent (proved in the law record),
so p is q with the |F| new letters inserted into pairwise distinct gaps of q (gap = one of |q|+1 positions),
each new letter using a nonempty set of gaps.  Freeness of F in p is then checked with free_sets.
Cross-check: every generated pattern is tested with reducible() (independent recursive search), and for
n <= 3 the set is compared with brute-force filtering of all patterns up to length 2^n - 1 ... 12.
"""
import itertools, sys
from zimin import normalise, reducible, free_sets, patterns

def insertions(q, m):
    g = len(q) + 1
    # assign each gap one of m+1 states: 0 = empty, 1..m = which new letter
    for assign in itertools.product(range(m + 1), repeat=g):
        used = set(assign) - {0}
        if len(used) < m:
            continue
        out = []
        for i in range(g):
            if assign[i]:
                out.append(('n', assign[i]))
            if i < len(q):
                out.append(('o', q[i]))
        yield out

def build(N):
    R = {0: {()}}
    for n in range(1, N + 1):
        S = set()
        for m in range(1, n + 1):
            for q in R[n - m]:
                for word in insertions(q, m):
                    p = tuple(('o', x) if False else (x[1] + 1000 if x[0] == 'n' else x[1]) for x in word)
                    F = tuple(sorted({x[1] + 1000 for x in word if x[0] == 'n'}))
                    pn = normalise(p)
                    # recompute F in normalised names: variable at first occurrence index
                    mp = {}
                    for x in p:
                        if x not in mp:
                            mp[x] = len(mp)
                    Fn = tuple(sorted(mp[x] for x in F))
                    if Fn in free_sets(pn):
                        S.add(pn)
        R[n] = S
    return R

if __name__ == "__main__":
    N = int(sys.argv[1])
    R = build(N)
    for n in range(N + 1):
        by_len = {}
        for p in R[n]:
            by_len[len(p)] = by_len.get(len(p), 0) + 1
        bad = sum(1 for p in R[n] if not reducible(p))
        print(f"n={n} reducible_patterns={len(R[n])} max_len={max((len(p) for p in R[n]), default=0)} by_length={dict(sorted(by_len.items()))} recursive_search_disagreements={bad}")
    # compare with brute force for n<=3
    for n, L in ((1, 6), (2, 10), (3, 12)):
        bf = {p for p in patterns(n, L) if p and max(p) + 1 == n and reducible(p)}
        print(f"n={n}: brute-force set (len<={L}) equals enumerated set: {bf == R[n]}")
