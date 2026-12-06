"""Constructions of acow ch. 11 (manuscript pp. 323-341), implemented from the definitions.

Words are tuples of nonnegative integers; permutations of [n] are tuples of 1..n.
Single-variable polynomials in q are lists of integer coefficients (index = degree).
Multivariate polynomials are dicts {exponent tuple: coefficient}.
"""
from itertools import permutations, product
from functools import lru_cache


# ---------- basic statistics on permutations (p. 325) ----------

def inv(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] > w[j])


def des_set(w):
    return {i + 1 for i in range(len(w) - 1) if w[i] > w[i + 1]}


def maj(w):
    return sum(des_set(w))


def backsteps(sigma):
    """BS sigma: i (1 <= i < n) such that i+1 appears to the left of i (= DES of sigma^-1)."""
    pos = {v: k for k, v in enumerate(sigma)}
    return {i for i in range(1, len(sigma)) if pos[i + 1] < pos[i]}


def imaj(sigma):
    return sum(backsteps(sigma))


def inverse(sigma):
    out = [0] * len(sigma)
    for k, v in enumerate(sigma):
        out[v - 1] = k + 1
    return tuple(out)


# ---------- shapes (pp. 325, 326-327) ----------

def word_shape(w):
    """Lengths of the maximal nonincreasing factors of a word (p. 325)."""
    if not w:
        return ()
    parts, cur = [], 1
    for i in range(1, len(w)):
        if w[i] <= w[i - 1]:
            cur += 1
        else:
            parts.append(cur)
            cur = 1
    parts.append(cur)
    return tuple(parts)


def perm_shape(sigma):
    """Lengths of the maximal increasing runs: a1 is the first index with sigma(a1) > sigma(a1+1),
    with the convention sigma(n+1) = 0 (p. 326-327)."""
    n = len(sigma)
    ext = list(sigma) + [0]
    cuts = [i + 1 for i in range(n) if ext[i] > ext[i + 1]]
    parts, prev = [], 0
    for c in cuts:
        parts.append(c - prev)
        prev = c
    return tuple(parts)


# ---------- standard normalisation phi (p. 327) ----------

def standard_normalisation(w):
    """i < j in the order iff w_i > w_j, or w_i = w_j and i < j; sigma(i) = rank of i."""
    n = len(w)
    order = sorted(range(n), key=lambda i: (-w[i], i))
    sigma = [0] * n
    for r, i in enumerate(order):
        sigma[i] = r + 1
    return tuple(sigma)


def phi(w):
    return standard_normalisation(w), tuple(sorted(w, reverse=True))


def compatible(s, E):
    """s nonincreasing is compatible with E when s_i > s_{i+1} for every i in E (1-based)."""
    return all(s[i - 1] > s[i] for i in E)


# ---------- Lehmer encoding (p. 329-330) ----------

def lehmer(sigma):
    return tuple(sum(1 for j in range(i) if sigma[j] > sigma[i]) for i in range(len(sigma)))


def lehmer_inverse(code):
    """Rebuild sigma from its Lehmer code by inserting from the right."""
    n = len(code)
    remaining = list(range(1, n + 1))
    sigma = [0] * n
    for i in range(n - 1, -1, -1):
        # sigma(i) has exactly code[i] larger values to its left, i.e. among the values not yet
        # placed (those at positions <= i), it is the (code[i]+1)-th largest.
        v = sorted(remaining, reverse=True)[code[i]]
        sigma[i] = v
        remaining.remove(v)
    return tuple(sigma)


# ---------- Lyndon factorisation (Thm 11.5.1, p. 331) ----------

def lyndon_factorisation(w, reverse=False):
    """Duval's algorithm. With reverse=True the letter order is reversed (used for permutations, p. 332).
    Returns the nonincreasing product of Lyndon words as a list of tuples."""
    key = (lambda x: -x) if reverse else (lambda x: x)
    s = [key(x) for x in w]
    n, i, out = len(s), 0, []
    while i < n:
        j, k = i + 1, i
        while j < n and s[k] <= s[j]:
            k = i if s[k] < s[j] else k + 1
            j += 1
        while i <= k:
            out.append(tuple(w[i:i + j - k]))
            i += j - k
    return out


def word_type(w):
    return tuple(sorted((len(u) for u in lyndon_factorisation(w)), reverse=True))


def cycle_type(sigma):
    n, seen, lens = len(sigma), set(), []
    for start in range(1, n + 1):
        if start in seen:
            continue
        L, x = 0, start
        while x not in seen:
            seen.add(x)
            x = sigma[x - 1]
            L += 1
        lens.append(L)
    return tuple(sorted(lens, reverse=True))


def cycles_to_perm(cycles, n):
    sigma = list(range(1, n + 1))
    for c in cycles:
        for k in range(len(c)):
            sigma[c[k] - 1] = c[(k + 1) % len(c)]
    return tuple(sigma)


def tau_to_sigma(tau):
    """Lyndon-factorise tau for the reverse order; each factor is the value sequence of a cycle (p. 332)."""
    return cycles_to_perm(lyndon_factorisation(tau, reverse=True), len(tau))


def first_fundamental(sigma):
    """Foata's first fundamental transformation as described p. 332: write each cycle with its
    greatest value first, concatenate cycles by increasing first element."""
    n, seen, cyc = len(sigma), set(), []
    for start in range(1, n + 1):
        if start in seen:
            continue
        c, x = [], start
        while x not in seen:
            seen.add(x)
            c.append(x)
            x = sigma[x - 1]
        m = c.index(max(c))
        cyc.append(tuple(c[m:] + c[:m]))
    cyc.sort(key=lambda c: c[0])
    return tuple(v for c in cyc for v in c)


# ---------- Gessel normalisation (pp. 332-333) ----------

def gessel_order_key(w):
    """For each index i, p(i) = suffix of its Lyndon factor from i, then that factor repeated forever.
    Comparing such infinite words: p(i) = x y^omega; two ultimately periodic words are equal iff they agree
    on a prefix of length |x1|+|x2|+lcm-bounded length; we compare on length 2*(n + max factor len)^2."""
    facs = lyndon_factorisation(w)
    n = len(w)
    L = 2 * (n + max((len(u) for u in facs), default=1)) ** 2
    ps, succ = [], {}
    pos = 0
    for u in facs:
        for t in range(len(u)):
            suffix = u[t:]
            reps = (L // len(u)) + 2
            ps.append(tuple((suffix + u * reps)[:L]))
            succ[pos + t] = pos + (t + 1) % len(u)
        pos += len(u)
    return ps, succ


def gessel_normalisation(w):
    """Returns (pi, sigma): pi(i) = rank of index i (1-based) in the order (11.5.1)
    [i before j iff p(i) > p(j), or p(i) = p(j) and i < j]; sigma = tau_to_sigma(pi)."""
    n = len(w)
    ps, succ = gessel_order_key(w)
    order = sorted(range(n), key=lambda i: (tuple(-x for x in ps[i]), i))
    pi = [0] * n
    for r, i in enumerate(order):
        pi[i] = r + 1
    pi = tuple(pi)
    return pi, tau_to_sigma(pi), succ


def Phi(w):
    pi, sigma, _ = gessel_normalisation(w)
    return sigma, tuple(sorted(w, reverse=True))


# ---------- polynomials in q ----------

def padd(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def pmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return trim(out)


def pscale(a, c):
    return trim([c * x for x in a])


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def pdiv_exact(a, b):
    """Exact division of integer polynomials (b monic up to sign in our use: (q)_m has constant term 1)."""
    a = list(a)
    b = trim(b)
    assert b and b[0] == 1
    # divide as power series and confirm exactness
    deg = len(a) - len(b)
    if deg < 0:
        assert not trim(a)
        return []
    out = [0] * (deg + 1)
    r = a[:]
    for i in range(deg + 1):
        c = r[i]
        out[i] = c
        for j, y in enumerate(b):
            r[i + j] -= c * y
    assert not trim(r), "inexact division"
    return trim(out)


@lru_cache(maxsize=None)
def qpoch(m):
    """(q)_m = (1-q)(1-q^2)...(1-q^m)."""
    out = [1]
    for i in range(1, m + 1):
        f = [0] * (i + 1)
        f[0], f[i] = 1, -1
        out = pmul(out, f)
    return tuple(out)


def qbinom(n, k):
    if k < 0 or k > n:
        return []
    return pdiv_exact(list(qpoch(n)), pmul(list(qpoch(k)), list(qpoch(n - k))))


def dist(perms, stat):
    out = {}
    for p in perms:
        v = stat(p)
        out[v] = out.get(v, 0) + 1
    m = max(out) if out else -1
    return [out.get(i, 0) for i in range(m + 1)]


def compositions(n):
    if n == 0:
        yield ()
        return
    for first in range(1, n + 1):
        for rest in compositions(n - first):
            yield (first,) + rest


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def all_perms(n):
    return [tuple(p) for p in permutations(range(1, n + 1))]


def words(n, k):
    """All words of length n over N_k = {0..k}."""
    return [tuple(w) for w in product(range(k + 1), repeat=n)]
