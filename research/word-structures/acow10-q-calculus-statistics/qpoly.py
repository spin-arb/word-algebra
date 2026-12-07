"""Exact Laurent polynomials in q (and bivariate in t, q) with integer coefficients.

Standard library only. A q-polynomial is a dict {exponent: coefficient}; a (t, q)-polynomial
is a dict {(t_exponent, q_exponent): coefficient}. Zero coefficients are dropped.
"""
from functools import lru_cache
from itertools import permutations


def norm(p):
    return {k: v for k, v in p.items() if v}


def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return norm(out)


def scale(p, c):
    return norm({k: c * v for k, v in p.items()})


def neg(p):
    return scale(p, -1)


def mul(p, r):
    out = {}
    for a, x in p.items():
        for b, y in r.items():
            k = tuple(i + j for i, j in zip(a, b)) if isinstance(a, tuple) else a + b
            out[k] = out.get(k, 0) + x * y
    return norm(out)


def prod(ps, one):
    out = one
    for p in ps:
        out = mul(out, p)
    return out


ONE = {0: 1}


def qmono(e, c=1):
    return {e: c} if c else {}


def qint(n):
    """[n]_q = (1 - q^n)/(1 - q) for every integer n (Laurent for n < 0)."""
    if n >= 0:
        return {i: 1 for i in range(n)}
    return {-i: -1 for i in range(1, -n + 1)}


def qpoch(a_exp, n, a_coeff=1):
    """(a; q)_n with a = a_coeff * q^a_exp, as a q-polynomial."""
    out = dict(ONE)
    for i in range(n):
        out = mul(out, add(ONE, qmono(a_exp + i, -a_coeff)))
    return out


@lru_cache(maxsize=None)
def _qbinom(n, k):
    if k < 0 or k > n or n < 0:
        return ()
    if k == 0 or k == n:
        return ((0, 1),)
    # (10.1.3): [n,k] = [n-1,k] + q^{n-k} [n-1,k-1]
    p = add(dict(_qbinom(n - 1, k)), mul(qmono(n - k), dict(_qbinom(n - 1, k - 1))))
    return tuple(sorted(p.items()))


def qbinom(n, k):
    return dict(_qbinom(n, k))


def qmultinom(c):
    out = dict(ONE)
    total = 0
    for ci in c:
        total += ci
        out = mul(out, qbinom(total, ci))
    return out


def qdiv_exact(p, d):
    """Exact division of q-polynomials (nonnegative exponents); raises if not exact."""
    p = dict(p)
    out = {}
    dmax = max(d)
    lead = d[dmax]
    while p:
        pmax = max(p)
        if pmax < dmax:
            raise ValueError("not exact")
        c, r = divmod(p[pmax], lead)
        if r:
            raise ValueError("not exact")
        e = pmax - dmax
        out[e] = c
        p = add(p, scale(mul(qmono(e), d), -c))
    return out


# ----- words, classes, statistics -----

def rearrangements(c):
    """All words of R(c): rearrangements of 1^{c1} 2^{c2} ... r^{cr}, as tuples."""
    base = [i + 1 for i, ci in enumerate(c) for _ in range(ci)]
    return sorted(set(permutations(base))) if len(base) <= 8 else list(_multiset_perms(base))


def _multiset_perms(base):
    counts = {}
    for x in base:
        counts[x] = counts.get(x, 0) + 1
    letters = sorted(counts)
    n = len(base)
    word = []

    def rec():
        if len(word) == n:
            yield tuple(word)
            return
        for x in letters:
            if counts[x]:
                counts[x] -= 1
                word.append(x)
                yield from rec()
                word.pop()
                counts[x] += 1
    yield from rec()


def descents(w):
    return [i + 1 for i in range(len(w) - 1) if w[i] > w[i + 1]]


def des(w):
    return len(descents(w))


def maj(w):
    return sum(descents(w))


def A(c, stat=None):
    """A_c(t, q) = sum over R(c) of t^{des} q^{maj} (or a supplied (t, q)-exponent statistic)."""
    stat = stat or (lambda w: (des(w), maj(w)))
    out = {}
    for w in _multiset_perms([i + 1 for i, ci in enumerate(c) for _ in range(ci)]):
        k = stat(w)
        out[k] = out.get(k, 0) + 1
    return out


def t_coeff(P, s):
    """Coefficient of t^s of a (t, q)-polynomial, as a q-polynomial."""
    return norm({e: v for (ts, e), v in P.items() if ts == s})


def compositions(total, r, positive=False):
    """All r-tuples of nonnegative (or positive) integers summing to total."""
    lo = 1 if positive else 0
    if r == 0:
        if total == 0:
            yield ()
        return
    for first in range(lo, total - lo * (r - 1) + 1):
        for rest in compositions(total - first, r - 1, positive):
            yield (first,) + rest


def vectors_upto(n, r):
    for tot in range(n + 1):
        yield from compositions(tot, r)
