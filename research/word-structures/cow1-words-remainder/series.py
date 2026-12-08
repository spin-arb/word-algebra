"""Truncated noncommutative formal series over Z: dict word -> int, all words of length <= L."""
from collections import defaultdict


def add(s, t):
    r = defaultdict(int)
    for w, c in s.items():
        r[w] += c
    for w, c in t.items():
        r[w] += c
    return {w: c for w, c in r.items() if c}


def neg(s):
    return {w: -c for w, c in s.items()}


def mul(s, t, L):
    r = defaultdict(int)
    for u, c in s.items():
        for v, d in t.items():
            if len(u) + len(v) <= L:
                r[u + v] += c * d
    return {w: c for w, c in r.items() if c}


def char(X, L):
    return {x: 1 for x in X if len(x) <= L}


def star(s, L):
    assert s.get('', 0) == 0
    res = {'': 1}
    p = {'': 1}
    for _ in range(L):
        p = mul(p, s, L)
        if not p:
            break
        res = add(res, p)
    return res


def eq(s, t):
    return add(s, neg(t)) == {}
