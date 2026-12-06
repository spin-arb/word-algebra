"""Bi-ideal sequences, canonical factorisations, n-divisions (acow ch. 4).

Words are Python strings over an ordered alphabet (character order).
Frozen rules: LOG.md R1-R4.
"""
from functools import lru_cache
from itertools import permutations


def borders(w):
    """Proper nonempty borders of w, shortest first."""
    return [w[:l] for l in range(1, len(w)) if w[:l] == w[len(w) - l:]]


@lru_cache(maxsize=None)
def degree(w, strict=False):
    """Max order of a bi-ideal sequence ending at w.

    strict=False: gaps in A* (source definition, 2|u| <= |w|).
    strict=True : gaps in A+ (nonerasing Zimin image, 2|u| < |w|).
    """
    best = 0
    for u in borders(w):
        if 2 * len(u) < len(w) or (not strict and 2 * len(u) == len(w)):
            best = max(best, degree(u, strict))
    return 1 + best


def biideal_sequences(w, n, strict=False):
    """All bi-ideal sequences (f_1,...,f_n) with f_n = w."""
    if n == 1:
        return [(w,)]
    out = []
    for u in borders(w):
        if 2 * len(u) < len(w) or (not strict and 2 * len(u) == len(w)):
            for seq in biideal_sequences(u, n - 1, strict):
                out.append(seq + (w,))
    return out


def gaps(seq):
    return [f2[len(f1):len(f2) - len(f1)] for f1, f2 in zip(seq, seq[1:])]


def canonical(seq):
    """Canonical factorisation (w_1..w_n): w_n = f_1, w_{n-i} = f_i g_i."""
    n = len(seq)
    g = gaps(seq)
    w = [None] * n
    w[n - 1] = seq[0]
    for i in range(1, n):
        w[n - 1 - i] = seq[i - 1] + g[i - 1]
    return tuple(w)


def inverse_canonical(seq):
    """Inverse canonical factorisation: w'_1 = f_1, w'_{i+1} = g_i f_i."""
    g = gaps(seq)
    return (seq[0],) + tuple(g[i - 1] + seq[i - 1] for i in range(1, len(seq)))


def is_nseq(ws):
    for i in range(len(ws) - 1):
        if not ws[i].startswith("".join(ws[i + 1:])):
            return False
    return all(ws)


def is_inverse_nseq(ws):
    for i in range(1, len(ws)):
        if not ws[i].endswith("".join(ws[:i])):
            return False
    return all(ws)


def is_ndivision(us, rel=lambda x, y: x < y):
    """u_sigma < u_1..u_n for every nontrivial sigma (rel=> for inverse)."""
    target = "".join(us)
    n = len(us)
    for perm in permutations(range(n)):
        if perm == tuple(range(n)):
            continue
        if not rel("".join(us[i] for i in perm), target):
            return False
    return True


def compositions(w, n):
    """All factorisations of w into n nonempty blocks."""
    if n == 1:
        yield (w,)
        return
    for i in range(1, len(w) - n + 2):
        for rest in compositions(w[i:], n - 1):
            yield (w[:i],) + rest


def ndivisions(w, n, rel=lambda x, y: x < y):
    return [c for c in compositions(w, n) if is_ndivision(c, rel)]


def is_lyndon(w):
    return bool(w) and all(w < w[i:] for i in range(1, len(w)))


def has_power(w, p):
    """Does w have a suffix u^p (u nonempty)?  (used incrementally)"""
    L = len(w)
    for l in range(1, L // p + 1):
        u = w[L - l:]
        if w[L - p * l:] == u * p:
            return True
    return False
