#!/usr/bin/env python3
"""(1) Cross-check min_division.search against the brute-force H4 counts in runs/main.txt.
(2) Minimal product length m(k, n) of an n-division n-sequence over k letters, small k, n."""
from min_division import search
for alpha, n, L, expect in (("ab", 2, 12, 3858), ("ab", 3, 12, 92), ("abc", 2, 8, 2316), ("abc", 3, 8, 9)):
    got = sum(len(search(alpha, n, m)) for m in range(1, L + 1))
    print(f"cross-check {alpha} n={n} L<={L}: search {got}, brute-force (runs/main.txt) {expect}, agree {got == expect}")
ALPH = "abcdef"
for n in range(2, 6):
    row = []
    for k in range(2, 7):
        alpha = ALPH[:k]
        L = 2 ** n - 1
        while not search(alpha, n, L):
            L += 1
        row.append(L)
    print(f"n={n}: m(k,n) for k=2..6: {row}; 2^n-1 = {2**n-1}; 3*2^(n-1)-n-1 = {3*2**(n-1)-n-1}", flush=True)
