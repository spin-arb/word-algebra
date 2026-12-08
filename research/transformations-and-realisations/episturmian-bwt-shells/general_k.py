"""Test candidate pattern criteria for perfect clustering of sigma_delta(z), any alphabet size,
against the shell criterion (proved in the record; itself checked against naive BWT in check.py)."""
import itertools, sys
from collections import Counter

def shell_noninc(W, order):
    r = {c: i for i, c in enumerate(order)}
    m = len(W) - 1
    left, right = [], []
    for i in range(m):
        later = W[i + 1:]
        if any(r[c] < r[W[i]] for c in later): left.append(W[i])
        if any(r[c] > r[W[i]] for c in later): right.append(W[i])
    s = left + [W[m]] + right[::-1]
    return all(r[a] >= r[b] for a, b in zip(s, s[1:]))

def crit_C(W, order):
    r = {c: i for i, c in enumerate(order)}
    for i in range(len(W) - 1):
        later = W[i + 1:]
        if any(r[c] < r[W[i]] for c in later) and any(r[c] > r[W[i]] for c in later):
            return False
    return True

bad = Counter(); tot = Counter(); ex = {}
for k, M in ((3, 10), (4, 9), (5, 7)):
    alpha = "abcde"[:k]
    for n in range(1, M + 1):
        for W in itertools.product(alpha, repeat=n):
            W = "".join(W)
            for order in itertools.permutations(alpha):
                tot[k] += 1
                a, b = shell_noninc(W, order), crit_C(W, order)
                if a != b:
                    bad[k] += 1
                    ex.setdefault((k, a, b), (W, "".join(order)))
for k in sorted(tot): print(f"k={k}: {tot[k]} (delta.z, order) pairs, criterion C disagrees on {bad[k]}")
for kk, v in sorted(ex.items()): print("example", kk, v)

# Clustering (one run per occurring letter, BWT order <) versus criterion C, via the merged shell.
def shell_runs(W, order):
    r = {c: i for i, c in enumerate(order)}
    m = len(W) - 1
    left, right = [], []
    for i in range(m):
        later = W[i + 1:]
        if any(r[c] < r[W[i]] for c in later): left.append(W[i])
        if any(r[c] > r[W[i]] for c in later): right.append(W[i])
    s = left + [W[m]] + right[::-1]
    return 1 + sum(1 for a, b in zip(s, s[1:]) if a != b)

bad2 = Counter(); tot2 = Counter(); ex2 = {}
for k, M in ((3, 10), (4, 9), (5, 7)):
    alpha = "abcde"[:k]
    for n in range(1, M + 1):
        for W in itertools.product(alpha, repeat=n):
            W = "".join(W)
            for order in itertools.permutations(alpha):
                tot2[k] += 1
                clus = shell_runs(W, order) == len(set(W))
                if clus != crit_C(W, order):
                    bad2[k] += 1
                    ex2.setdefault(k, (W, "".join(order)))
for k in sorted(tot2): print(f"k={k}: clustering for < versus criterion C disagrees on {bad2[k]} of {tot2[k]}")
print("first disagreements", ex2)
sys.exit(1 if (bad or bad2) else 0)
