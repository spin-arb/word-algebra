"""Bi-ideal sequences, canonical factorisations, n-divisions (acow ch. 4).

Words are Python strings over an ordered alphabet; the order is the
character order unless stated. Lexicographic order is the usual one in
which a proper prefix is smaller (acow-ms p. 123 uses this order; for
words of equal length it is the dictionary order).

Definitions follow acow-ms pp. 120-123 (paraphrased, see LOG.md).
"""
from functools import lru_cache
from itertools import permutations


# ---------------------------------------------------------------- borders
def prefix_function(s):
    pi = [0] * len(s)
    k = 0
    for i in range(1, len(s)):
        while k and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def borders(s):
    """Proper nonempty borders of s, longest first."""
    if not s:
        return []
    pi = prefix_function(s)
    out, k = [], pi[-1]
    while k:
        out.append(s[:k])
        k = pi[k - 1]
    return out


# ------------------------------------------------------- bi-ideal sequences
def bi_ideal_sequences(f, strict=False):
    """All bi-ideal sequences (f_1,...,f_n) with f_n = f.

    f_{i+1} in f_i A* f_i, i.e. f_i is a border of f_{i+1} with
    2|f_i| <= |f_{i+1}| (acow-ms p. 120). strict=True requires
    2|f_i| < |f_{i+1}| (every middle word g_i nonempty), which is the
    image of a Zimin word under a non-erasing morphism.
    """
    return list(_seqs(f, strict))


@lru_cache(maxsize=None)
def _seqs(f, strict):
    out = [(f,)]
    for u in borders(f):
        if 2 * len(u) < len(f) or (not strict and 2 * len(u) == len(f)):
            out.extend(s + (f,) for s in _seqs(u, strict))
    return tuple(out)


@lru_cache(maxsize=None)
def degree(f, strict=False):
    """Maximal order of a bi-ideal sequence ending at f (0 for empty)."""
    if not f:
        return 0
    best = 1
    for u in borders(f):
        if 2 * len(u) < len(f) or (not strict and 2 * len(u) == len(f)):
            best = max(best, 1 + degree(u, strict))
    return best


def middles(seq):
    """g_i with f_{i+1} = f_i g_i f_i."""
    return [b[len(a):len(b) - len(a)] for a, b in zip(seq, seq[1:])]


def is_bi_ideal(seq):
    if not seq or not seq[0]:
        return False
    for a, b in zip(seq, seq[1:]):
        if not (2 * len(a) <= len(b) and b.startswith(a) and b.endswith(a)):
            return False
    return True


# ------------------------------------------------ canonical factorisations
def canonical(seq):
    """(w_1,...,w_n): w_n = f_1, w_{n-i} = f_i g_i (acow-ms p. 121)."""
    n, g = len(seq), middles(seq)
    w = [None] * n
    w[n - 1] = seq[0]
    for i in range(1, n):
        w[n - i - 1] = seq[i - 1] + g[i - 1]
    return tuple(w)


def inverse_canonical(seq):
    """(w'_1,...,w'_n): w'_1 = f_1, w'_{i+1} = g_i f_i (acow-ms p. 122)."""
    g = middles(seq)
    return (seq[0],) + tuple(g[i] + seq[i] for i in range(len(seq) - 1))


def is_n_sequence(w):
    """w_i in w_{i+1}...w_n A* for i < n; all w_i nonempty."""
    if any(not x for x in w):
        return False
    return all(w[i].startswith("".join(w[i + 1:])) for i in range(len(w) - 1))


def is_inverse_n_sequence(w):
    if any(not x for x in w):
        return False
    return all(w[i + 1].endswith("".join(w[:i + 1])) for i in range(len(w) - 1))


def from_n_sequence(w):
    n = len(w)
    return tuple("".join(w[n - i:]) for i in range(1, n + 1))


def from_inverse_n_sequence(w):
    return tuple("".join(w[:i]) for i in range(1, len(w) + 1))


# ------------------------------------------------------------- Zimin words
def zimin(n):
    """Z_n as a tuple of variable indices 1..n."""
    z = (1,)
    for k in range(2, n + 1):
        z = z + (k,) + z
    return z


def zimin_morphism(seq):
    """phi(x_1) = f_1, phi(x_{i+1}) = g_i (acow-ms p. 121). May erase x_{i+1}."""
    g = middles(seq)
    return {1: seq[0], **{i + 2: g[i] for i in range(len(g))}}


def apply_morphism(phi, pattern):
    return "".join(phi[x] for x in pattern)


def from_zimin_morphism(phi, n):
    return tuple(apply_morphism(phi, zimin(k)) for k in range(1, n + 1))


# ---------------------------------------------------------- n-divisions
def is_n_division(u, less=None):
    """Every nontrivial permutation of the blocks gives a strictly smaller word."""
    whole = "".join(u)
    n = len(u)
    ident = tuple(range(n))
    for p in permutations(range(n)):
        if p == ident:
            continue
        if not ("".join(u[i] for i in p) < whole):
            return False
    return True


def is_inverse_n_division(u):
    whole = "".join(u)
    n = len(u)
    ident = tuple(range(n))
    for p in permutations(range(n)):
        if p != ident and not ("".join(u[i] for i in p) > whole):
            return False
    return True


def adjacent_criterion(u):
    """w_{i+1} w_i < w_i w_{i+1} for all i (Prop. 4.2.5, 4.2.6)."""
    return all(u[i + 1] + u[i] < u[i] + u[i + 1] for i in range(len(u) - 1))


def adjacent_criterion_inverse(u):
    return all(u[i + 1] + u[i] > u[i] + u[i + 1] for i in range(len(u) - 1))


def compositions(s, n):
    """All factorisations of s into n nonempty blocks."""
    if n == 1:
        if s:
            yield (s,)
        return
    for i in range(1, len(s) - n + 2):
        for rest in compositions(s[i:], n - 1):
            yield (s[:i],) + rest


def n_divisions(s, n):
    return [u for u in compositions(s, n) if is_n_division(u)]


# ------------------------------------------------------------------ Lyndon
def is_lyndon(w):
    """Strictly smaller than every proper nonempty suffix (Prop. 4.4.1)."""
    return bool(w) and all(w < w[i:] for i in range(1, len(w)))


# -------------------------------------------------------- quasi-powers
@lru_cache(maxsize=None)
def quasi_sequences(w):
    """All quasi-ideal sequences (f_1..f_n) with f_n = w: f_{i+1} in f_i A+ cap A+ f_i.

    Problem 4.1.1 has f_{i+1} in f_i A* cap A* f_i; Problem 4.1.2 defines
    quasi-powers with A+. We use A+ (proper borders), which is the reading
    under which Problem 4.1.3's border statement is meaningful.
    """
    out = [(w,)]
    for u in borders(w):
        out.extend(s + (w,) for s in quasi_sequences(u))
    return tuple(out)


def quasi_degree(w):
    return max(len(s) for s in quasi_sequences(w))
