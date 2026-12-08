"""Shared definitions for the cow ch. 1 remainder checks (brute force from definitions)."""
from itertools import product


def words(alpha, n):
    for t in product(alpha, repeat=n):
        yield ''.join(t)


def words_upto(alpha, n, start=0):
    for m in range(start, n + 1):
        yield from words(alpha, m)


def border(w):
    """Longest proper border (left and right factor), brute force."""
    for b in range(len(w) - 1, 0, -1):
        if w[:b] == w[-b:]:
            return b
    return 0


def is_primitive(w):
    n = len(w)
    if n == 0:
        return False
    return all(not (n % d == 0 and w[:d] * (n // d) == w) for d in range(1, n))


def primitive_root(w):
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w[:d] * (n // d) == w:
            return w[:d]


def conj_class(w):
    return frozenset(w[i:] + w[:i] for i in range(max(1, len(w))))


def mobius(n):
    res, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    if m > 1:
        res = -res
    return res


def fib_words(N):
    f = {1: 'b', 2: 'a'}
    for n in range(2, N):
        f[n + 1] = f[n] + f[n - 1]
    return f


def lcp(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]:
        i += 1
    return i


def sardinas_patterson(X):
    """True iff the finite set X of nonempty words is a code."""
    X = set(X)
    def quot(U, V):  # U^{-1} V
        return {v[len(u):] for u in U for v in V if v.startswith(u)}
    S = quot(X, X) - {''}
    seen = set()
    while True:
        if '' in S:
            return False
        key = frozenset(S)
        if key in seen or not S:
            return True
        seen.add(key)
        S = quot(X, S) | quot(S, X)
