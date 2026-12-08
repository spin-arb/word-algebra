"""Shared definitions for synthesis-b9716c (pointwise against collective evaluation).

Words are tuples of positive integers. Permutations are tuples over 1..n (one-line notation).
Everything here is written from the definitions; no source text is reproduced.
"""
import itertools, sys, os
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
TR = os.path.join(ROOT, "research", "transformations-and-realisations")


def _load(name, path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lib():
    rearr = _load("rearr", os.path.join(TR, "cow10-rearrangements", "rearr.py"))
    biword = _load("biword", os.path.join(TR, "biword-commutation-algorithm", "biword.py"))
    bbwt = _load("bbwt", os.path.join(TR, "bijective-bwt-lyndon-composition", "bbwt.py"))
    return rearr, biword, bbwt


# ---------- standardisation ----------

def std(w, tie="left"):
    """sigma_i = rank of position i, positions ordered by (letter, position); tie='right' is mutant m1."""
    n = len(w)
    if tie == "left":
        order = sorted(range(n), key=lambda i: (w[i], i))
    else:
        order = sorted(range(n), key=lambda i: (w[i], -i))
    s = [0] * n
    for r, i in enumerate(order, 1):
        s[i] = r
    return tuple(s)


def inverse(s):
    t = [0] * len(s)
    for i, v in enumerate(s, 1):
        t[v - 1] = i
    return tuple(t)


def Des(s):
    return frozenset(i for i in range(1, len(s)) if s[i - 1] > s[i])


def iDes(s):
    return Des(inverse(s))


def content_vector(w):
    c = Counter(w)
    return tuple(c[a] for a in sorted(c))


def partial_sums(c):
    out, t = set(), 0
    for x in c[:-1]:
        t += x
        out.add(t)
    return frozenset(out)


def destd(sigma, letters_sorted):
    """letters_sorted: the nondecreasing rearrangement y of the target content; w_i = y[sigma_i - 1]."""
    return tuple(letters_sorted[v - 1] for v in sigma)


def compositions(n, maxparts=None):
    for k in range(1, n + 1):
        if maxparts and k > maxparts:
            break
        for cuts in itertools.combinations(range(1, n), k - 1):
            b = (0,) + cuts + (n,)
            yield tuple(b[i + 1] - b[i] for i in range(k))


def comp_word(c):
    """the nondecreasing word 1^{c1} 2^{c2} ..."""
    return tuple(a for a, m in enumerate(c, 1) for _ in range(m))


def rearrangements(c):
    base = comp_word(c)
    return sorted(set(itertools.permutations(base)))


def perms(n):
    return list(itertools.permutations(range(1, n + 1)))


def W():
    for n in range(0, 8):
        for w in itertools.product((1, 2, 3), repeat=n):
            yield w
    for n in range(0, 7):
        for w in itertools.product((1, 2, 3, 4), repeat=n):
            if 4 in w:
                yield w


# ---------- statistics ----------

def des(w):
    return sum(1 for i in range(len(w) - 1) if w[i] > w[i + 1])


def maj(w):
    return sum(i for i in range(1, len(w)) if w[i - 1] > w[i])


def inv(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] > w[j])


def imv(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] >= w[j])


def exc(w):
    y = sorted(w)
    return sum(1 for a, b in zip(w, y) if a > b)


# ---------- Schensted ----------

def rsk(w):
    P, Q = [], []
    for t, x in enumerate(w, 1):
        r = 0
        while True:
            if r == len(P):
                P.append([x]); Q.append([t]); break
            row = P[r]
            j = next((k for k, y in enumerate(row) if y > x), None)
            if j is None:
                row.append(x); Q[r].append(t); break
            row[j], x = x, row[j]
            r += 1
    return tuple(map(tuple, P)), tuple(map(tuple, Q))


def reading(P):
    out = ()
    for row in reversed(P):
        out += row
    return out


def shape(P):
    return tuple(len(r) for r in P)


def maj_syt(Q, strict_lower=True):
    n = sum(len(r) for r in Q)
    row = {}
    for i, r in enumerate(Q):
        for v in r:
            row[v] = i
    if strict_lower:
        return sum(i for i in range(1, n) if row[i + 1] > row[i])
    return sum(i for i in range(1, n) if row[i + 1] < row[i])  # mutant m3


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def syts(lam):
    """all standard Young tableaux of shape lam, as row tuples."""
    n = sum(lam)
    if n == 0:
        return [tuple(() for _ in lam)]
    out = []
    for i in range(len(lam)):
        if lam[i] > 0 and (i + 1 == len(lam) or lam[i + 1] < lam[i]):
            mu = list(lam); mu[i] -= 1
            for T in syts(tuple(mu)):
                T = [list(r) for r in T]
                T[i].append(n)
                out.append(tuple(map(tuple, T)))
    return out


def ssyt_count(lam, c):
    """brute: fill shape lam with content c; rows weakly increasing, columns strictly."""
    cells = [(i, j) for i, l in enumerate(lam) for j in range(l)]
    k = len(c)
    rem = list(c)
    fill = {}

    def rec(idx):
        if idx == len(cells):
            return 1
        i, j = cells[idx]
        tot = 0
        for a in range(1, k + 1):
            if rem[a - 1] == 0:
                continue
            if j > 0 and fill[(i, j - 1)] > a:
                continue
            if i > 0 and fill[(i - 1, j)] >= a:
                continue
            fill[(i, j)] = a; rem[a - 1] -= 1
            tot += rec(idx + 1)
            rem[a - 1] += 1; del fill[(i, j)]
        return tot
    return rec(0)


def cycle_type(s):
    n = len(s); seen = [False] * n; out = []
    for i in range(n):
        if not seen[i]:
            L = 0; j = i
            while not seen[j]:
                seen[j] = True; j = s[j] - 1; L += 1
            out.append(L)
    return tuple(sorted(out, reverse=True))


def is_primitive(w):
    n = len(w)
    return all(w[i:] + w[:i] != w for i in range(1, n))
