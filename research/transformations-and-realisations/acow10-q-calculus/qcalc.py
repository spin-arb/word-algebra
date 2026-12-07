"""Exact q-calculus and word statistics for acow ch. 10, sections 10.1-10.4 (and Problem 10.5.1).

Polynomials in q (Laurent allowed) are dicts {exponent: int coefficient}. Everything is exact
integer arithmetic; no floating point. Python 3 standard library only.
"""
from itertools import permutations, product
from functools import lru_cache
from math import comb


# ---------- Laurent polynomials in q ----------
def P(d=None):
    return {k: v for k, v in (d or {}).items() if v}


def padd(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return P(r)


def pneg(p):
    return {k: -v for k, v in p.items()}


def psub(a, b):
    return padd(a, pneg(b))


def pmul(*ps):
    r = {0: 1}
    for p in ps:
        s = {}
        for a, x in r.items():
            for b, y in p.items():
                s[a + b] = s.get(a + b, 0) + x * y
        r = P(s)
    return r


def mono(e, c=1):
    return {e: c} if c else {}


def shift(p, e):
    return {k + e: v for k, v in p.items()}


ONE = {0: 1}
ZERO = {}


def at1(p):
    return sum(p.values())


def qint(n):
    """[n]_q = 1 + q + ... + q^{n-1} (n >= 0)."""
    return {i: 1 for i in range(n)}


def qpoch_q(n):
    """(q;q)_n as a polynomial."""
    r = ONE
    for i in range(1, n + 1):
        r = pmul(r, {0: 1, i: -1})
    return r


def pdivexact(a, b):
    """Exact division of polynomials with nonnegative exponents; raises if not exact."""
    a = dict(a)
    db = max(b)
    lb = b[db]
    q = {}
    while a:
        da = max(a)
        if da < db:
            raise ValueError("not exact")
        c, rem = divmod(a[da], lb)
        if rem:
            raise ValueError("not exact")
        q[da - db] = c
        a = psub(a, shift({k: v * c for k, v in b.items()}, da - db))
    return P(q)


@lru_cache(maxsize=None)
def _gauss(n, k):
    if not (0 <= k <= n):
        return ()
    return tuple(sorted(pdivexact(qpoch_q(n), pmul(qpoch_q(k), qpoch_q(n - k))).items()))


def gauss(n, k):
    """Gaussian binomial by definition (10.1.1): (q;q)_n / ((q;q)_k (q;q)_{n-k}) if 0<=k<=n, else 0."""
    return dict(_gauss(n, k))


def tq_coeff(N, s):
    """Coefficient of t^s in 1/(t;q)_N = prod_{j<N} 1/(1 - t q^j), computed by series product."""
    return dict(_tq_coeff(N, s))


@lru_cache(maxsize=None)
def _tq_coeff(N, s):
    # series in t truncated at s: list of polys
    ser = [ONE] + [ZERO] * s
    for j in range(N):
        new = [ZERO] * (s + 1)
        for a in range(s + 1):
            if not ser[a]:
                continue
            for b in range(0, s + 1 - a):
                new[a + b] = padd(new[a + b], shift(ser[a], j * b))
        ser = new
    return tuple(sorted(ser[s].items()))


# ---------- words ----------
def rearrangements(c):
    """All words in R(c): rearrangements of 1^{c_1} ... r^{c_r}."""
    base = []
    for i, ci in enumerate(c, 1):
        base += [i] * ci
    out = []

    def rec(prefix, counts):
        if len(prefix) == len(base):
            out.append(tuple(prefix))
            return
        for i in range(len(counts)):
            if counts[i]:
                counts[i] -= 1
                prefix.append(i + 1)
                rec(prefix, counts)
                prefix.pop()
                counts[i] += 1

    rec([], list(c))
    return out


def desset(w):
    return [i for i in range(1, len(w)) if w[i - 1] > w[i]]


def des(w):
    return len(desset(w))


def maj(w):
    return sum(desset(w))


def inv(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] > w[j])


@lru_cache(maxsize=None)
def A_desmaj(c):
    """A_c(t,q) as dict s -> q-poly (coefficient of t^s)."""
    r = {}
    for w in rearrangements(c):
        s = des(w)
        r.setdefault(s, {})
        r[s][maj(w)] = r[s].get(maj(w), 0) + 1
    return {s: P(p) for s, p in r.items()}


def tpoly_eq(a, b):
    keys = set(a) | set(b)
    return all(P(a.get(k, {})) == P(b.get(k, {})) for k in keys)


def tpoly_clean(a):
    return {k: P(v) for k, v in a.items() if P(v)}
