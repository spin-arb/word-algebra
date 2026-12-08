"""Sturmian bispecial thresholds: T1, T2, T3 as frozen in LOG.md.

Pure brute force on string prefixes; no Sturmian theory is used to compute anything
(bispecial factors, periods, returns and R(n) are read off the prefix), so the checks
can refute the laws they test.
"""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, "../../factorisation-and-periodicity/acow8-infinite-words-local-periods")
from lp import central  # the window criterion used by K1 (Prop 8.3.2)

def standard(ds, L):
    prev, cur, k = "b", "a", 0
    while len(cur) < L:
        d = ds[k] if k < len(ds) else ds[-1]
        prev, cur = cur, cur * d + prev
        k += 1
    return cur[:L]

SLOPES = [
    ("S1 [1,1,1,...]", [1]),
    ("S2 [2,1,1,...]", [2, 1]),
    ("S3 [1,2,1,2,...]", [1, 2] * 30),
    ("S4 [3,3,3,...]", [3]),
    ("S5 [1,1,2,3,1,4,1,1,...]", [1, 1, 2, 3, 1, 4, 1]),
    ("S6 [2,2,2,...]", [2]),
    ("S7 [5,1,5,1,...]", [5, 1] * 30),
]
L = 60000

def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if w[p:] == w[:n - p]:
            return p
    return n

def periods(w):
    n = len(w)
    return [p for p in range(1, n + 1) if w[p:] == w[:n - p]]

class _Occ(dict):
    def __init__(self, x):
        super().__init__(); self.x = x
    def __missing__(self, n):
        d = {}
        x = self.x
        for i in range(len(x) - n + 1):
            d.setdefault(x[i:i + n], []).append(i)
        self[n] = d
        return d
    def get(self, n, default=None):
        return self[n]

class Lang:
    """Factors of length n of a saturated prefix, with occurrences."""
    def __init__(self, x):
        self.x = x
        self.occ = _Occ(x)
    def facs(self, n):
        return self.occ[n]
    def saturated(self, n):
        return len(self.occ[n]) == n + 1
    def rs(self, u):
        n = len(u)
        return sum((u + c) in self.occ[n + 1] for c in "ab") == 2
    def ls(self, u):
        n = len(u)
        return sum((c + u) in self.occ[n + 1] for c in "ab") == 2
    def bispecial(self, n):
        return [u for u in self.occ[n] if self.rs(u) and self.ls(u)]
    def returns(self, u):
        """gap lengths between consecutive occurrences, excluding the last occurrence
        if a later one could be missing (gaps are exact between listed occurrences)."""
        pos = self.occ[len(u)][u]
        return sorted(set(b - a for a, b in zip(pos, pos[1:])))
    def closure(self, u):
        """extend u on the right while not right special, on the left while not left
        special (unique extensions), until bispecial."""
        while True:
            changed = False
            if not self.rs(u):
                ext = [u + c for c in "ab" if (u + c) in self.occ.get(len(u) + 1, {})]
                if len(ext) == 1 and True:
                    u = ext[0]; changed = True
                else:
                    return None
            if not self.ls(u):
                ext = [c + u for c in "ab" if (c + u) in self.occ.get(len(u) + 1, {})]
                if len(ext) == 1 and True:
                    u = ext[0]; changed = True
                else:
                    return None
            if not changed:
                return u
