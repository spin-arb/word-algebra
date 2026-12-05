#!/usr/bin/env python3
"""Exhaustive coincidence-graph check of the three-period Fine-Wilf bound.

For a finite set P of periods and a length n, join positions i and i+p
(0 <= i < i+p < n, p in P, p > 0).  A word of length n has every period in P
iff it is constant on the connected components ("classes").  Every class lies
in one residue class mod d = gcd(P), so the generic word (one letter per
class) has period d iff the number of classes equals min(n, d); and then
every word with periods P has period d.  Merging letters never destroys a
period, so a word with periods P and without period d exists iff
classes > min(n, d), and then a two-letter one exists.
"""
import sys
from math import gcd
from functools import reduce


def classes(n, periods):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for p in periods:
        if p <= 0:
            continue
        for i in range(n - p):
            a, b = find(i), find(i + p)
            if a != b:
                parent[a] = b
    comp = {}
    lab = []
    for i in range(n):
        r = find(i)
        comp.setdefault(r, len(comp))
        lab.append(comp[r])
    return len(comp), lab


def O(t):
    return tuple(sorted(t))


def R(t):
    p1, p2, p3 = t
    return (p1, p2 - p1, p3 - p1) if p1 != 0 else (0, p2, p3 - p2)


def S(t):
    return O(R(t))


def h(t):
    """h(p) = |p^(m(p))|, m(p) = min{k : p1^(k) = 0}, per ACoW ms p.240."""
    t = O(t)
    while t[0] != 0:
        t = S(t)
    return sum(t)


def g(t):
    return reduce(gcd, t)


def f(t):
    num = sum(t) - 2 * g(t) + h(t)
    return num  # caller halves; parity is checked


def threshold(t, strict):
    """Largest n with a word of length n having periods t but not gcd(t).
    strict: periods must satisfy p <= n (ACoW Probl 8.1.1 convention);
    otherwise a period p >= n is vacuous.  Returns 0 if none."""
    d = g(t)
    top = sum(t) + 2
    worst = 0
    fails = []
    for n in range(1, top + 1):
        if strict and max(t) > n:
            continue
        c, _ = classes(n, t)
        if c > min(n, d):
            worst = n
            fails.append(n)
    return worst, fails


if __name__ == "__main__":
    B = int(sys.argv[1])
    out = sys.stdout
    out.write("p1\tp2\tp3\tgcd\th\tf\tN_vacuous\tN_strict\tclasses_at_f_minus_1\ttight\n")
    for p1 in range(0, B + 1):
        for p2 in range(max(p1, 1), B + 1):
            for p3 in range(p2, B + 1):
                t = (p1, p2, p3)
                F2 = f(t)
                assert F2 % 2 == 0, ("odd", t)
                F = F2 // 2
                nv, fv = threshold(t, False)
                ns, fs = threshold(t, True)
                c = classes(F - 1, t)[0] if F >= 2 else 0
                out.write(f"{p1}\t{p2}\t{p3}\t{g(t)}\t{h(t)}\t{F}\t{nv}\t{ns}\t{c}\t{int(ns == F - 1)}\n")
