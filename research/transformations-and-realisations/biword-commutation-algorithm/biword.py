"""Biword commutations, the main algorithm T and its inverse (acow ch. 10, sections 10.5-10.11).

Independent implementation written from the definitions in the pinned manuscript
(sources/representations.tsv: acow-ms, manuscript pp. 301-313).  Words are tuples of
positive integers over X = {1..r}.  No source text is reproduced here.
"""
from __future__ import annotations

from typing import Callable, List, Sequence, Tuple

Word = Tuple[int, ...]
Biword = Tuple[Word, Word]  # (top h, bottom b)
Q = Callable[[int, int, int, int], bool]


# ---------------------------------------------------------------- cyclic intervals
def in_cyclic(a: int, u: int, v, r: int) -> bool:
    """a in ]u, v] read counterclockwise on 1..r; v may be INF (then ]u, INF] = {a > u})."""
    if v is INF:
        return a > u
    if u < v:
        return u < a <= v
    if u > v:
        return a > u or a <= v
    return False  # ]x, x] is empty


def in_cyclic_formula(a: int, u: int, v: int) -> int:
    """Indicator identity used in the proofs: [a in ]u,v]] = [a<=v] - [a<=u] + [u>v]."""
    return int(a <= v) - int(a <= u) + int(u > v)


class _Inf:
    def __repr__(self):
        return "INF"


INF = _Inf()


# ---------------------------------------------------------------- the two Boolean functions
def Q_CF(x, y, z, t) -> bool:
    return x == y


def Q_H(x, y, z, t) -> bool:
    # x+ = x + 1/2; work with doubled integers to stay exact.
    X2, Y2, Z2, T2 = 2 * x + 1, 2 * y + 1, 2 * z, 2 * t
    return (Z2 - X2) * (Z2 - Y2) * (T2 - X2) * (T2 - Y2) > 0


def Q_true(x, y, z, t) -> bool:
    return True


def Q_false(x, y, z, t) -> bool:
    return False


# ---------------------------------------------------------------- commutation and SORTB
def com(h: Word, b: Word, i: int, q: Q) -> Biword:
    """Commutation at 1-based place i (1 <= i <= m-1), conditions (C0)-(C3)."""
    h, b = list(h), list(b)
    k = i - 1
    keep = q(h[k], h[k + 1], b[k], b[k + 1])
    h[k], h[k + 1] = h[k + 1], h[k]
    if not keep:
        b[k], b[k + 1] = b[k + 1], b[k]
    return tuple(h), tuple(b)


def sortb(h: Word, b: Word, q: Q, trace: list | None = None) -> Biword:
    """Algorithm SORTB: repeatedly commute at the smallest descent of the top word."""
    while True:
        j = next((j for j in range(len(h) - 1) if h[j] > h[j + 1]), None)
        if j is None:
            return h, b
        if trace is not None:
            trace.append(j + 1)
        h, b = com(h, b, j + 1, q)


# ---------------------------------------------------------------- circuits
def standard_circuit(b: Word) -> Biword:
    """Gamma(b) = (sorted(b), b)."""
    return tuple(sorted(b)), tuple(b)


def is_dominated(u: Sequence[int]) -> bool:
    return len(u) >= 1 and all(u[0] > x for x in u[1:])


def increasing_factorisation(b: Word) -> List[Word]:
    """Unique factorisation into dominated words with nondecreasing first letters.

    Construction: a new factor starts at each left-to-right weak maximum
    (b_k >= every earlier letter)."""
    factors: List[List[int]] = []
    best = None
    for x in b:
        if best is None or x >= best:
            factors.append([x])
            best = x
        else:
            factors[-1].append(x)
    return [tuple(f) for f in factors]


def well_factorised_circuit(b: Word) -> Biword:
    """Delta(b): each dominated factor u becomes the cycle (delta u over u), delta = left rotation."""
    top: List[int] = []
    for u in increasing_factorisation(b):
        top.extend(u[1:] + u[:1])
    return tuple(top), tuple(b)


# ---------------------------------------------------------------- main algorithm and inverse
def T(b: Word, q: Q, trace: list | None = None, full: bool = False):
    """Main algorithm T(b, Com) of section 10.8 (1-based places as in the source)."""
    m = len(b)
    h, c = standard_circuit(b)
    h, c = list(h), list(c)
    covered = 0  # places m-covered+1..m belong to alpha
    while covered < m:  # (2a)
        D = m - covered  # (2b) greatest place not in alpha
        M = h[D - 1]  # (2c)
        start = D
        while True:
            B = c[D - 1]  # (3a)
            if B == M:  # (3b) close the cycle spanning places D..start
                covered += start - D + 1
                break
            # (3c) greatest place j <= D-1 with h_j = B
            j = max(p for p in range(1, D) if h[p - 1] == B)
            for p in range(j, D - 1):  # commutations at j, j+1, ..., D-2
                if trace is not None:
                    trace.append(p)
                hh, cc = com(tuple(h), tuple(c), p, q)
                h, c = list(hh), list(cc)
            assert h[D - 2] == B
            D -= 1  # (3d)
    if full:
        return tuple(h), tuple(c)
    return tuple(c)


def T_inv(beta: Word, q: Q) -> Word:
    """Algorithm T^{-1} of section 10.9: build Delta(beta), then SORTB."""
    m = len(beta)
    if m == 0:
        return ()
    h = [0] * m
    S = beta[0]
    for i in range(1, m + 1):  # 1-based i
        if i == m:
            h[i - 1] = S
            break
        B = beta[i]  # beta_{i+1}
        if B >= S:
            h[i - 1] = S
            S = B
        else:
            h[i - 1] = B
    _, b = sortb(tuple(h), tuple(beta), q)
    return b


def T_inv_top(beta: Word) -> Word:
    """Top word built by T^{-1} before sorting (should equal the top of Delta(beta))."""
    m = len(beta)
    if m == 0:
        return ()
    h, S = [], beta[0]
    for i in range(1, m + 1):
        if i == m:
            h.append(S)
            break
        B = beta[i]
        if B >= S:
            h.append(S)
            S = B
        else:
            h.append(B)
    return tuple(h)


def phi(b: Word) -> Word:
    return T(b, Q_CF)


def Psi(b: Word) -> Word:
    return T(b, Q_H)


# ---------------------------------------------------------------- statistics
def des(w: Word) -> int:
    return sum(1 for i in range(len(w) - 1) if w[i] > w[i + 1])


def maj_classical(w: Word) -> int:
    return sum(i + 1 for i in range(len(w) - 1) if w[i] > w[i + 1])


def maj_coding(b: Word, r: int) -> List[int]:
    """q_i = #{j < i : x_j in ]x_i, x_{i+1}]}, with x_{m+1} = INF."""
    m = len(b)
    xs = list(b) + [INF]
    return [sum(1 for j in range(i) if in_cyclic(b[j], b[i], xs[i + 1], r)) for i in range(m)]


def maj_circuit(b: Word, r: int) -> int:
    return sum(maj_coding(b, r))


def exc_circuit(h: Word, b: Word) -> int:
    return sum(1 for x, y in zip(b, h) if x > y)


def den_coding(h: Word, b: Word, r: int) -> List[int]:
    """p_i = #{j < i : x_j in ]x_i, y_i]} (x = bottom, y = top)."""
    return [sum(1 for j in range(i) if in_cyclic(b[j], b[i], h[i], r)) for i in range(len(b))]


def den_circuit(h: Word, b: Word, r: int) -> int:
    return sum(den_coding(h, b, r))


def exc(w: Word) -> int:
    h, b = standard_circuit(w)
    return exc_circuit(h, b)


def den_via_circuit(w: Word, r: int) -> int:
    h, b = standard_circuit(w)
    return den_circuit(h, b, r)


def inv(w: Sequence[int]) -> int:
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] > w[j])


def imv(w: Sequence[int]) -> int:
    """Weak inversions #{i < j : x_i >= x_j}, (10.11.2) as rendered on manuscript p. 312."""
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] >= w[j])


def den_closed(w: Word) -> int:
    """(10.11.3): exc index + imv(Ex w) + inv(Nex w)."""
    y = sorted(w)
    E = [i for i in range(len(w)) if w[i] > y[i]]
    Es = set(E)
    ex_index = sum(i + 1 for i in E)
    Ex = [w[i] for i in E]
    Nex = [w[i] for i in range(len(w)) if i not in Es]
    return ex_index + imv(Ex) + inv(Nex)
