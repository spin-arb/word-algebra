"""Cross-check the four deciders of unavoidable.py on every subset of binary words
of length <= 3 (frozen family 1 in LOG.md) and record the shortest disagreements."""
import itertools, sys, time
sys.path.insert(0, __import__('os').path.dirname(__file__))
from unavoidable import *

A = "ab"
W = words(A, 3)
t0 = time.time()
n = unav = 0
mis = {"G-literal": [], "G-reach": [], "D": [], "P": []}
maxlen_avoid = {}
for r in range(len(W) + 1):
    for X in itertools.combinations(W, r):
        X = set(X)
        n += 1
        L = ac_longest_avoider(X, A)
        t = L is not None
        unav += t
        if t:
            m = max((len(x) for x in X), default=0)
            maxlen_avoid[m] = max(maxlen_avoid.get(m, -1), L)
        for name, f in (("G-literal", g_unavoidable), ("G-reach", g_reach_unavoidable),
                        ("D", d_unavoidable), ("P", p_unavoidable)):
            if f(X, A) != t:
                mis[name].append(sorted(X, key=lambda w: (len(w), w)))
key = lambda X: (sum(map(len, X)), len(X), X)
print(f"family: all {n} subsets of binary words of length <= 3; unavoidable {unav}")
for k, v in mis.items():
    v.sort(key=key)
    print(f"{k}: {len(v)} disagreements with D-AC; shortest: {v[:3]}")
print("Problem 1.5.1 (k=2): longest avoider by max length n of X, vs bound k^n+n-2:",
      {m: (L, 2 ** m + m - 2) for m, L in sorted(maxlen_avoid.items())})
print(f"time {time.time()-t0:.1f}s")
