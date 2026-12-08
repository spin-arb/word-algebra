"""Finite checks for the episturmian BWT run-count hypotheses R1-R5 (LOG.md).
Naive reference: materialise sigma_delta(z) = mu_{x_1} ... mu_{x_m}(z) and sort its rotations
(primitive by episturmian-bwt-shells S1). Orders are strings listing letters smallest first.
Run: python3 -I check.py > check.out
"""
import itertools
import sys
from collections import Counter
from fractions import Fraction


def mu(x, w):
    return "".join(c if c == x else x + c for c in w)


def materialise(delta, z):
    w = z
    for x in reversed(delta):
        w = mu(x, w)
    return w


def bwt(w, order):
    tr = str.maketrans(order, "".join(chr(97 + i) for i in range(len(order))))
    t = w.translate(tr)
    d = t + t
    n = len(t)
    rots = sorted(range(n), key=lambda i: d[i:i + n])
    return "".join(w[i - 1] for i in rots)


def runs(s):
    return 0 if not s else 1 + sum(1 for a, b in zip(s, s[1:]) if a != b)


def ch(v):
    return sum(1 for a, b in zip(v, v[1:]) if a != b)


def chc(v):
    return 0 if not v else ch(v) + (v[-1] != v[0])


def r_formula(delta, z, order):
    """R1: r = runs(Lw z Rw), Lw = x_i with x_i > lo_i ascending, Rw = x_i with x_i < hi_i descending."""
    rk = {c: i for i, c in enumerate(order)}
    W = delta + z
    Lw, Rw = [], []
    lo = hi = rk[z]
    for i in range(len(delta) - 1, -1, -1):  # scan right to left, lo/hi of the suffix after i
        x = rk[delta[i]]
        if x > lo:
            Lw.append(delta[i])
        if x < hi:
            Rw.append(delta[i])
        lo, hi = min(lo, x), max(hi, x)
    Lw.reverse()  # ascending i
    # Rw collected for descending i already
    return runs("".join(Lw) + z + "".join(Rw))


def collapse(delta):
    return "".join(k for k, _ in itertools.groupby(delta))


