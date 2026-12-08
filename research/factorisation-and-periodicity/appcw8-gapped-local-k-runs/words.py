"""Brute-force primitives written from the definitions of appcw ch. 8 (pp. 400-401, 408, 410-411,
421-422, 428). Positions are 1-based in all returned tuples, as in the manuscript."""
from itertools import product
from math import gcd


def words(alpha, n):
    for t in product(alpha, repeat=n):
        yield ''.join(t)


def minper(s):
    n = len(s)
    for p in range(1, n + 1):
        if all(s[i] == s[i + p] for i in range(n - p)):
            return p
    return n


def periods(s):
    n = len(s)
    return [p for p in range(1, n + 1) if all(s[i] == s[i + p] for i in range(n - p))]


def primitive(u):
    n = len(u)
    return n > 0 and not any(n % d == 0 and u == u[:d] * (n // d) for d in range(1, n))


def maxreps_literal(w):
    """Maximal repetitions by the definition on p. 401: factor occurrences r = w[i..j] with
    |r| >= 2 p(r), and extending by one letter on either side (where possible) increases the
    minimal period. Returns set of (i, j, p), 1-based inclusive."""
    n = len(w)
    out = set()
    for i in range(n):
        for j in range(i + 1, n):
            r = w[i:j + 1]
            p = minper(r)
            if len(r) < 2 * p:
                continue
            if i > 0 and minper(w[i - 1:j + 1]) == p:
                continue
            if j < n - 1 and minper(w[i:j + 2]) == p:
                continue
            out.add((i + 1, j + 1, p))
    return out


def maxreps_scan(w):
    """Same set, by scanning each p for maximal intervals with w[k] = w[k+p] throughout, of
    length >= 2p, keeping those whose minimal period is p. Faster; cross-checked against
    maxreps_literal."""
    n = len(w)
    out = set()
    for p in range(1, n // 2 + 1):
        k = 0
        while k < n - p:
            if w[k] != w[k + p]:
                k += 1
                continue
            a = k
            while k < n - p and w[k] == w[k + p]:
                k += 1
            # equalities hold for k' in [a, k-1]; factor is w[a .. k-1+p]
            i, j = a, k - 1 + p
            if j - i + 1 >= 2 * p and minper(w[i:j + 1]) == p:
                out.add((i + 1, j + 1, p))
    return out


def fib(n):
    f = ['0', '1']
    while len(f) <= n:
        f.append(f[-1] + f[-2])
    return f[n]


def square_occurrences(w, primitive_root=True):
    n = len(w)
    c = 0
    for i in range(n):
        for p in range(1, (n - i) // 2 + 1):
            if w[i:i + p] == w[i + p:i + 2 * p] and (not primitive_root or primitive(w[i:i + p])):
                c += 1
    return c


def LP_brute(v):
    """LP_v(i), i = 1..n+1 (p. 408)."""
    n = len(v)
    out = []
    for i in range(1, n + 2):
        l = 0
        while i - 1 + l < n and v[l] == v[i - 1 + l]:
            l += 1
        out.append(l)
    return out


def LS_brute(v):
    """LS_v(i), i = 1..n: longest factor ending at i that is a suffix of v (p. 410)."""
    n = len(v)
    out = []
    for i in range(1, n + 1):
        l = 0
        while l < i and v[i - 1 - l] == v[n - 1 - l]:
            l += 1
        out.append(l)
    return out


def occurs_before(w, start, length, overlap_ok):
    """Does w[start:start+length] (0-based) occur at some earlier position q < start, either
    anywhere with q < start (overlap_ok: 'occurs in f1..fi other than as a suffix') or wholly
    inside w[:start] (non-overlapping)."""
    x = w[start:start + length]
    for q in range(start):
        if w[q:q + length] == x and (overlap_ok or q + length <= start):
            return True
    return False


def s_factorisation(w, overlap_ok=True):
    """p. 410: f1 = first letter; a fresh letter is its own factor; otherwise f_i is the longest
    factor starting here with an earlier occurrence (overlapping allowed or not)."""
    out, pos, n = [], 0, len(w)
    while pos < n:
        if w[pos] not in w[:pos]:
            out.append(w[pos]); pos += 1; continue
        L = 1
        while pos + L < n and occurs_before(w, pos, L + 1, overlap_ok):
            L += 1
        out.append(w[pos:pos + L]); pos += L
    return out


def lz_factorisation(w, overlap_ok=True):
    """p. 411: f1 = first letter; f_i the shortest factor starting here with no earlier
    occurrence (overlapping allowed or not); the last factor may be cut by the end of w."""
    out, pos, n = [], 0, len(w)
    while pos < n:
        if pos == 0:
            out.append(w[0]); pos = 1; continue
        L = 1
        while pos + L <= n and occurs_before(w, pos, L, overlap_ok):
            L += 1
        L = min(L, n - pos)
        out.append(w[pos:pos + L]); pos += L
    return out


def hamming(u, v):
    return sum(a != b for a, b in zip(u, v))
