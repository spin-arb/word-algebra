"""Finite checks of the printed examples and problems of sec. 1.6 (acow-ms pp. 30-38)."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from unavoidable import *

A = "ab"
srt = lambda X: sorted(X, key=lambda w: (len(w), w))

# Example 1.6.2 and the minimal-subset remark (p. 30)
print("Ex 1.6.2 {a,bb} unavoidable:", ac_unavoidable({"a", "bb"}, A))
print("p.30 {aa,ab,bb} and {aa,ba,bb} minimal unavoidable:",
      minimal_unavoidable({"aa", "ab", "bb"}, A), minimal_unavoidable({"aa", "ba", "bb"}, A))

# Example 1.6.5: X_n = {aa, aba, ..., ab^{n-2}a, b^{n-1}} minimal unavoidable with n elements
res = []
for n in range(2, 13):
    X = {"a" + "b" * i + "a" for i in range(n - 1)} | {"b" * (n - 1)}
    res.append((n, len(X), minimal_unavoidable(X, A)))
print("Ex 1.6.5 binary (n, |X|, minimal unavoidable):", res)
res = []
for n in range(3, 10):
    m = n - 3 + 2  # binary part of size n - k + 2 with k = 3
    X = {"a" + "b" * i + "a" for i in range(m - 1)} | {"b" * (m - 1)}
    X |= {"c"}
    res.append((n, len(X), minimal_unavoidable(X, "abc")))
print("Ex 1.6.5 ternary, X_{n-1} + {c} (n, |X|, minimal unavoidable):", res)

# Example 1.6.9 and 1.6.12: each printed arrow realised by at most two elementary derivations
def reach_within(X, Y, steps):
    cur = {frozenset(X)}
    for _ in range(steps):
        if frozenset(Y) in cur:
            return True
        cur = {T for S in cur for T in elementary_derivations(S, A)} | cur
    return frozenset(Y) in cur

def chain(seq):
    return [(srt(seq[i]), srt(seq[i + 1]),
             min((s for s in (1, 2, 3) if reach_within(seq[i], seq[i + 1], s)), default=None))
            for i in range(len(seq) - 1)]

ex9 = [{"aaa", "b"}, {"aa", "b"}, {"a", "b"}, {"", "b"}, {""}]
ex12 = [{"aaa", "aba", "abb", "bbb"}, {"aaa", "ab", "bbb"}, {"aa", "ab", "bbb"}, {"a", "bbb"},
        {"a", "bb"}, {"a", "b"}, {""}]
print("Ex 1.6.9 steps (from, to, elementary derivations needed):", chain(ex9))
print("Ex 1.6.12 steps (case (iii) counts as up to |A| elementary steps):", chain(ex12))

# Problem 1.5.6 (Rosaz): X unavoidable, and every X - x + xa, X - x + ax avoidable
R = {"aaa", "bbbb", "abbbab", "abbab", "abab", "bbaabb", "baabaab"}
print("Prob 1.5.6 X unavoidable:", ac_unavoidable(R, A), "minimal:", minimal_unavoidable(R, A))
bad = [(x, c, side) for x in R for c in A for side in ("right", "left")
       if ac_unavoidable((R - {x}) | {x + c if side == "right" else c + x}, A)]
print("Prob 1.5.6 extensions that stay unavoidable (expect none):", bad)

# Fine-Wilf bound used in the proof of Thm 1.6.16 (p. 34): primitive non-conjugate u, v
def conj(u, v):
    return len(u) == len(v) and v in u + u
def longest_common(u, v, cap):
    su, sv = u * (cap // len(u) + 2), v * (cap // len(v) + 2)
    best = 0
    for L in range(1, cap + 1):
        if any(su[i:i + L] in sv for i in range(len(u))):
            best = L
        else:
            break
    return best
prims = [w for w in words(A, 7, 1) if is_primitive(w)]
worst = None
slack = {}
for u, v in itertools.combinations(prims, 2):
    if conj(u, v):
        continue
    L = longest_common(u, v, len(u) + len(v) + 2)
    assert L <= len(u) + len(v) - 2, (u, v, L)
    g = __import__('math').gcd(len(u), len(v))
    slack[(L == len(u) + len(v) - 2)] = slack.get(L == len(u) + len(v) - 2, 0) + 1
print("Thm 1.6.16 proof bound |u|+|v|-2 holds for all", len(prims), "primitive binary words of length <= 7 (pairs attaining it vs not):", slack)
