"""Exact helpers for acow ch. 2 checks (word-structures--acow2-sturmian-words).

Quadratic irrationals are elements p + q*sqrt(D) of Q(sqrt D) with rational p, q;
floor/ceil and comparisons are exact (integer square roots), never floating point.
"""
from fractions import Fraction as Fr
from math import isqrt, gcd
from itertools import product


class Q:
    __slots__ = ("p", "q", "D")

    def __init__(self, p, q=0, D=0):
        self.p, self.q, self.D = Fr(p), Fr(q), D
        if self.q == 0:
            self.D = 0

    def _c(self, o):
        if not isinstance(o, Q):
            o = Q(o)
        D = self.D or o.D
        assert not (self.D and o.D and self.D != o.D)
        return o, D

    def __add__(self, o):
        o, D = self._c(o)
        return Q(self.p + o.p, self.q + o.q, D)
    __radd__ = __add__

    def __neg__(self):
        return Q(-self.p, -self.q, self.D)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Q) else Q(o)))

    def __rsub__(self, o):
        return Q(o) - self

    def __mul__(self, o):
        o, D = self._c(o)
        return Q(self.p * o.p + self.q * o.q * D, self.p * o.q + self.q * o.p, D)
    __rmul__ = __mul__

    def conj(self):
        return Q(self.p, -self.q, self.D)

    def inv(self):
        n = self.p * self.p - self.q * self.q * self.D
        return Q(self.p / n, -self.q / n, self.D)

    def __truediv__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self * o.inv()

    def __rtruediv__(self, o):
        return Q(o) * self.inv()

    def floor(self):
        if self.q == 0:
            return self.p.numerator // self.p.denominator
        # value = (A + B sqrt D)/C, C > 0
        C = self.p.denominator * self.q.denominator // gcd(self.p.denominator, self.q.denominator)
        A = int(self.p * C)
        B = int(self.q * C)
        N = B * B * self.D
        r = isqrt(N)
        assert r * r != N
        fl = A + r if B > 0 else A - r - 1   # floor(A + B sqrt D)
        return fl // C

    def ceil(self):
        return -((-self).floor())

    def sign(self):
        if self.q == 0:
            return (self.p > 0) - (self.p < 0)
        # sign of p + q sqrt D
        sp, sq = (self.p > 0) - (self.p < 0), (self.q > 0) - (self.q < 0)
        if sp == 0:
            return sq
        if sp == sq:
            return sp
        # opposite signs: compare p^2 with q^2 D
        c = self.p * self.p - self.q * self.q * self.D
        return sp if c > 0 else sq

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __le__(self, o):
        return (self - o).sign() <= 0

    def __gt__(self, o):
        return (self - o).sign() > 0

    def __ge__(self, o):
        return (self - o).sign() >= 0

    def __eq__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self.p == o.p and self.q == o.q and (self.D == o.D or self.q == 0)

    def __hash__(self):
        return hash((self.p, self.q, self.D))

    def frac(self):
        return self - self.floor()

    def __repr__(self):
        return f"({self.p}+{self.q}*sqrt{self.D})" if self.q else str(self.p)


def fl(x):
    return x.floor() if isinstance(x, Q) else (Fr(x).numerator // Fr(x).denominator)


def ce(x):
    return x.ceil() if isinstance(x, Q) else -((-Fr(x)).numerator // (-Fr(x)).denominator)


def lower(a, r, N):
    """prefix of length N of the lower mechanical word s_{a,r}"""
    v = [fl(a * n + r) for n in range(N + 1)]
    return "".join(str(v[n + 1] - v[n]) for n in range(N))


def upper(a, r, N):
    v = [ce(a * n + r) for n in range(N + 1)]
    return "".join(str(v[n + 1] - v[n]) for n in range(N))


def characteristic(a, N):
    """c_a: s_{a,a} (lower, intercept a), equal to s'_{a,a} for irrational a"""
    return lower(a, a, N)


# --- words ---------------------------------------------------------------
def h(w):
    return w.count("1")


def rev(w):
    return w[::-1]


def is_pal(w):
    return w == w[::-1]


def factors(w, n, upto=None):
    L = len(w) if upto is None else upto
    return {w[i:i + n] for i in range(0, min(L, len(w) - n + 1))}


def all_factors(w):
    return {w[i:j] for i in range(len(w)) for j in range(i, len(w) + 1)}


def balanced(w):
    n = len(w)
    for L in range(1, n + 1):
        hs = [w[i:i + L].count("1") for i in range(n - L + 1)]
        if max(hs) - min(hs) > 1:
            return False
    return True


def words(n, alph="01"):
    return ("".join(t) for t in product(alph, repeat=n))


def is_primitive(w):
    return (w + w).find(w, 1) == len(w)


def periods(w):
    return [p for p in range(1, len(w) + 1) if all(w[i] == w[i + p] for i in range(len(w) - p))]


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


# --- morphisms -------------------------------------------------------------
def apply(f, w):
    return "".join(f[int(c)] for c in w)


def comp(f, g):
    """f o g"""
    return (apply(f, g[0]), apply(f, g[1]))


E = ("1", "0")
PHI = ("01", "0")
PHIT = ("10", "0")
G = ("0", "01")
GT = ("0", "10")
D_ = ("10", "1")
DT = ("01", "1")
ID = ("0", "1")


# --- continued fractions of quadratic irrationals -------------------------
def from_cf(pre, per):
    """value of [pre[0]; pre[1], ..., overline(per)] as Q"""
    # periodic tail y = [per[0]; per[1], ..., per[-1], y] solves y = (P y + P')/(Qy + Q')
    p0, p1, q0, q1 = 1, 0, 0, 1   # matrix product
    for a in per:
        p0, p1, q0, q1 = a * p0 + p1, p0, a * q0 + q1, q0
    # y = (p0 y + p1)/(q0 y + q1)  ->  q0 y^2 + (q1 - p0) y - p1 = 0, take root > 1
    A, B, C = q0, q1 - p0, -p1
    disc = B * B - 4 * A * C
    y = Q(Fr(-B, 2 * A), Fr(1, 2 * A), disc)
    if isqrt(disc) ** 2 == disc:
        raise ValueError("rational")
    x = y
    for a in reversed(pre):
        x = a + 1 / x if x is not None else Q(a)
    return x


def cf(x, n):
    out = []
    for _ in range(n):
        a = fl(x)
        out.append(a)
        x = x - a
        x = 1 / x
    return out


def balanced_fast(w):
    """same predicate as balanced(), vectorised over window lengths (numpy)"""
    import numpy as np
    a = np.frombuffer(w.encode(), dtype=np.uint8) - 48
    P = np.concatenate(([0], np.cumsum(a)))
    n = len(w)
    for L in range(1, n + 1):
        d = P[L:] - P[:-L]
        if d.max() - d.min() > 1:
            return False
    return True
