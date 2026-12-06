#!/usr/bin/env python3
"""Probe: in an n-sequence that is an n-division, write w_i = (w_{i+1}..w_n) x_i and x_n = w_n.
Test the local claim |x_i| >= |x_{i+1}| + 1 (i <= n-1) and the weaker |x_i| >= n - i + [i == n]... on every
n-division n-sequence of product length <= L. Run: python3 xgrowth.py ALPHABET N L"""
import sys
from min_division import search

alpha, n, L = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
tot = local_bad = weak_bad = 0
first_local = first_weak = None
for m in range(1, L + 1):
    for c in search(alpha, n, m):
        tot += 1
        xs = []
        for i in range(n):
            tail = "".join(c[i + 1:])
            xs.append(c[i][len(tail):] if i < n - 1 else c[i])
        lens = [len(x) for x in xs]
        if any(lens[i] < lens[i + 1] + 1 for i in range(n - 2)) or lens[n - 2] < 1:
            local_bad += 1
            first_local = first_local or (c, lens)
        if any(lens[i] < n - 1 - i for i in range(n - 1)):  # 0-based: x_i has index i+1, bound n-(i+1)
            weak_bad += 1
            first_weak = first_weak or (c, lens)
print(f"alphabet {alpha} n={n} product length <= {L}: n-division n-sequences {tot}; "
      f"local |x_i|>=|x_(i+1)|+1 fails {local_bad} (first {first_local}); |x_i|>=n-i fails {weak_bad} (first {first_weak})")
