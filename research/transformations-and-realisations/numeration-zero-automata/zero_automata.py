"""Exact reference constructions for zero automata of linear numeration systems.

Standard library only. Words are tuples of integer digits, most significant digit first,
as in acow ch. 7: w = d_k ... d_0 has value U(w) = sum_i d_i u_i.

Main objects
------------
LinearSystem(coeffs, init)   u_n = a_1 u_{n-1} + ... + a_m u_{n-m} (n >= m), u_0..u_{m-1} = init
carry_state(U, w)            s(w) = (U(w), U(w0), ..., U(w0^{m-1}))
step(U, s, a)                s(wa) from s(w): companion shift plus a * (u_0, ..., u_{m-1})
carry_automaton(U, d, prune) trimmed carry automaton C(U, d) for Z(U, d) (accessible and
                             co-accessible states only), exact transitions; `prune` is a
                             proven-safe sufficient condition for non-co-accessibility
minimise(dfa)                Moore partition refinement on the completed DFA
"""
from fractions import Fraction
from itertools import product
import math


class LinearSystem:
    def __init__(self, coeffs, init, name=""):
        self.a = tuple(coeffs)  # a_1..a_m
        self.m = len(self.a)
        assert len(init) == self.m
        self.u = list(init)
        self.name = name

    def term(self, n):
        while len(self.u) <= n:
            k = len(self.u)
            self.u.append(sum(self.a[i] * self.u[k - 1 - i] for i in range(self.m)))
        return self.u[n]

    def value(self, w):
        k = len(w)
        return sum(d * self.term(k - 1 - i) for i, d in enumerate(w))

    def greedy(self, N):
        """Normal (greedy) representation <N>_U, msd first; <0> = empty word."""
        assert N >= 0
        if N == 0:
            return ()
        k = 0
        while self.term(k + 1) <= N:
            k += 1
        out = []
        r = N
        for i in range(k, -1, -1):
            q, r = divmod(r, self.term(i))
            out.append(q)
        return tuple(out)


def initial_state(U):
    return (0,) * U.m


def step(U, s, a):
    """s = (U(f), U(f0), ..., U(f0^{m-1})) -> s(fa).

    U(fa0^j) = U(f0^{j+1}) + a u_j; for j = m-1 use U(f0^m) = sum_i a_i U(f0^{m-i})
    (valid because u_{j+n} = sum_i a_i u_{j+n-i} whenever j + n >= m)."""
    m = U.m
    shifted = list(s[1:]) + [sum(U.a[i] * s[m - 1 - i] for i in range(m))]
    return tuple(shifted[j] + a * U.term(j) for j in range(m))


def carry_state(U, w):
    s = initial_state(U)
    for a in w:
        s = step(U, s, a)
    return s


def explore(U, d, prune, max_states=2_000_000):
    """Breadth-first exploration from 0 over digits -d..d, dropping states for which
    prune(s) is True.  Returns (states, transitions dict)."""
    digits = range(-d, d + 1)
    s0 = initial_state(U)
    seen = {s0}
    order = [s0]
    trans = {}
    i = 0
    while i < len(order):
        s = order[i]
        i += 1
        for a in digits:
            t = step(U, s, a)
            if prune(t):
                continue
            trans[(s, a)] = t
            if t not in seen:
                seen.add(t)
                order.append(t)
                if len(order) > max_states:
                    raise RuntimeError("state budget exceeded")
    return order, trans


def trim(states, trans, accepting):
    """Keep states that can reach an accepting state (all explored states are accessible)."""
    rev = {}
    for (s, a), t in trans.items():
        rev.setdefault(t, []).append(s)
    good = {s for s in states if accepting(s)}
    stack = list(good)
    while stack:
        t = stack.pop()
        for s in rev.get(t, ()):
            if s not in good:
                good.add(s)
                stack.append(s)
    st = [s for s in states if s in good]
    tr = {(s, a): t for (s, a), t in trans.items() if s in good and t in good}
    return st, tr


class DFA:
    def __init__(self, states, trans, start, accept, alphabet):
        self.states = states
        self.trans = trans
        self.start = start
        self.accept = set(accept)
        self.alphabet = tuple(alphabet)

    def accepts(self, w):
        s = self.start
        for a in w:
            s = self.trans.get((s, a))
            if s is None:
                return False
        return s in self.accept


def carry_automaton(U, d, prune):
    states, trans = explore(U, d, prune)
    acc = lambda s: s[0] == 0
    st, tr = trim(states, trans, acc)
    return DFA(st, tr, initial_state(U), [s for s in st if acc(s)], range(-d, d + 1))


def minimise(dfa):
    """Moore refinement on the completion of dfa (a sink is added if needed).
    Returns number of classes among the original (trimmed) states, and whether a sink class
    was needed."""
    SINK = ("SINK",)
    states = list(dfa.states) + [SINK]

    def delta(s, a):
        if s == SINK:
            return SINK
        return dfa.trans.get((s, a), SINK)

    part = {s: (1 if s in dfa.accept else 0) for s in states}
    while True:
        sig = {s: (part[s],) + tuple(part[delta(s, a)] for a in dfa.alphabet) for s in states}
        ids = {}
        new = {}
        for s in states:
            new[s] = ids.setdefault(sig[s], len(ids))
        if len(ids) == len(set(part.values())):
            part = new
            break
        part = new
    classes_trim = len({part[s] for s in dfa.states})
    sink_merged = any(part[s] == part[SINK] for s in dfa.states)
    return classes_trim, sink_merged, part


# ---------------------------------------------------------------- explicit bounds

def dominant_data(U):
    """Roots of X^m - a_1 X^{m-1} - ... - a_m (numerically) via companion iteration-free
    approach: numpy-free Durand-Kerner."""
    m = U.m
    coeffs = [1] + [-c for c in U.a]  # monic
    roots = [complex(0.4, 0.9) ** k for k in range(m)]
    for _ in range(2000):
        new = []
        for i, r in enumerate(roots):
            num = 0
            for c in coeffs:
                num = num * r + c
            den = 1
            for j, q in enumerate(roots):
                if j != i:
                    den *= (r - q)
            new.append(r - num / den)
        roots = new
    roots.sort(key=lambda z: -abs(z))
    return roots


def fibonacci_prune_factory(d, slack=1.0):
    """Proven-safe pruning for F (u0 = 1, u1 = 2).  Write t_n = U(f0^n) = A beta^n + B beta'^n.
    For an accessible state B = kappa' pi'(f) with |pi'(f)| < d/(1-|beta'|), so |B| <= Bmax.
    If fh is in Z with |h| = n then |t_n| = |U(h)| <= d (u_{n+1} - 2) <= d kappa beta^{n+1},
    hence |A| <= Bmax + d kappa beta.  States beyond that bound (plus slack) are not
    co-accessible, and neither are their successors, so pruning them loses no trim state."""
    beta = (1 + 5 ** 0.5) / 2
    betap = (1 - 5 ** 0.5) / 2
    # u_n = kappa beta^n + kappa' beta'^n with u0 = 1, u1 = 2
    kappa = (2 - betap) / (beta - betap)
    kappap = 1 - kappa
    # reachable conjugate part: B(s(f)) = kappa' * sum f_j beta'^j; |.| <= |kappa'| d/(1-|beta'|)
    Bmax = abs(kappap) * d / (1 - abs(betap))
    # u_{n+1}-2 <= kappa beta^{n+1} + |kappa'| - 2 <= kappa beta^{n+1}
    Amax = Bmax + d * kappa * beta + slack

    def prune(s):
        x, y = s
        A = (y - betap * x) / (beta - betap)
        return abs(A) > Amax
    return prune


def generic_prune_factory(U, d, slack=2.0):
    """Safe pruning for a linear U whose characteristic polynomial has distinct roots, a real
    dominant root beta > 1 and all other roots of modulus < 1 (Pisot, minimal polynomial).
    State s determines t_n = sum_i c_i(s) beta_i^n.  c_i are obtained by solving the Vandermonde
    system.  For accessible s, |c_i(s)| <= |kappa_i| d/(1-|beta_i|) for i >= 2 (kappa_i the
    coefficients of u); co-accessibility forces |c_1(s)| <= sum_{i>=2} |c_i| + sum_{i>=2}
    |kappa_i| d /(1-|beta_i|) + d*kappa_1*beta/(beta-1)."""
    roots = dominant_data(U)
    m = U.m
    beta = roots[0].real
    assert abs(roots[0].imag) < 1e-9 and beta > 1
    assert all(abs(r) < 1 for r in roots[1:]), "not Pisot"
    # solve V c = vec for c given t_0..t_{m-1}
    V = [[roots[i] ** n for i in range(m)] for n in range(m)]

    def solve(vec):
        A = [row[:] + [complex(v)] for row, v in zip(V, vec)]
        for col in range(m):
            piv = max(range(col, m), key=lambda r: abs(A[r][col]))
            A[col], A[piv] = A[piv], A[col]
            for r in range(m):
                if r != col:
                    f = A[r][col] / A[col][col]
                    A[r] = [x - f * y for x, y in zip(A[r], A[col])]
        return [A[i][m] / A[i][i] for i in range(m)]

    kappa = solve([U.term(n) for n in range(m)])
    conj = sum(abs(kappa[i]) * d / (1 - abs(roots[i])) for i in range(1, m))
    Amax = 2 * conj + d * abs(kappa[0]) * beta / (beta - 1) + slack

    def prune(s):
        c = solve(list(s))
        return abs(c[0]) > Amax
    return prune


# ---------------------------------------------------------------- brute force

def brute_zero_words(U, d, L):
    """All words over -d..d of length exactly L with value 0."""
    return {w for w in product(range(-d, d + 1), repeat=L) if U.value(w) == 0}


FIB = LinearSystem((1, 1), (1, 2), "Fibonacci")


# ---------------------------------------------------------------- Z[beta] coordinates (Fibonacci)

PHI = (1 + 5 ** 0.5) / 2
PHIC = (1 - 5 ** 0.5) / 2


def fib_window(d):
    """S_d = {(x, y) in Z^2 : |y - beta x| < d and |y - beta' x| < beta^3 d} (Fibonacci F)."""
    out = set()
    R = int(3 * d + 3)
    for x in range(-R, R + 1):
        for y in range(-2 * R, 2 * R + 1):
            if abs(y - PHI * x) < d and abs(y - PHIC * x) < PHI ** 3 * d:
                out.add((x, y))
    return out


def zb(s):
    """(x, y) -> (z, z') with z = pi(f) = sum f_j beta^j and z' its conjugate:
    y - beta' x = beta^2 z  and  y - beta x = beta'^2 z'."""
    x, y = s
    return (y - PHIC * x) / PHI ** 2, (y - PHI * x) / PHIC ** 2


# ---------------------------------------------------------------- representation counts

def count_matrices(U, dfa, c, out_digits):
    """Linear representation of r_c(N) = #{w in {0..c}^* without leading zero : U(w) = N}
    as a function of g = <N>_U.  M_b[s][t] = #{a in 0..c : delta(s, a - b) = t}.
    Returns (index, init vector, dict b -> matrix, final vector)."""
    idx = {s: i for i, s in enumerate(dfa.states)}
    n = len(idx)
    mats = {}
    for b in out_digits:
        M = [[0] * n for _ in range(n)]
        for s in dfa.states:
            for a in range(0, c + 1):
                t = dfa.trans.get((s, a - b))
                if t is not None:
                    M[idx[s]][idx[t]] += 1
        mats[b] = M
    init = [0] * n
    init[idx[dfa.start]] = 1
    fin = [1 if s in dfa.accept else 0 for s in dfa.states]
    return idx, init, mats, fin


def eval_series(init, mats, fin, g):
    v = init[:]
    for b in g:
        M = mats[b]
        v = [sum(v[i] * M[i][j] for i in range(len(v))) for j in range(len(v))]
    return sum(x * y for x, y in zip(v, fin))


def brute_rep_counts(U, c, Nmax):
    """r_c(N) for 0 <= N <= Nmax by enumerating words without leading zero."""
    cnt = [0] * (Nmax + 1)
    cnt[0] = 1  # empty word
    # lengths: a word of length L with leading digit >= 1 has value >= u_{L-1}
    L = 1
    while U.term(L - 1) <= Nmax:
        for first in range(1, c + 1):
            for rest in product(range(0, c + 1), repeat=L - 1):
                v = U.value((first,) + rest)
                if v <= Nmax:
                    cnt[v] += 1
        L += 1
    return cnt


def reduce_representation(init, mats, fin, alphabet):
    """Schutzenberger reduction over Q: returns the dimension of a minimal linear
    representation of the series w -> init * M_w * fin over the given alphabet."""
    def span_basis(vectors_from, apply):
        basis = []  # row-echelon rows of Fractions
        pivots = []
        queue = [list(map(Fraction, v)) for v in vectors_from]
        kept = []
        while queue:
            v = queue.pop(0)
            w = v[:]
            for (p, row) in zip(pivots, basis):
                if w[p] != 0:
                    f = w[p] / row[p]
                    w = [a - f * b for a, b in zip(w, row)]
            nz = next((i for i, a in enumerate(w) if a != 0), None)
            if nz is None:
                continue
            basis.append(w)
            pivots.append(nz)
            kept.append(v)
            for b in alphabet:
                queue.append(apply(v, b))
        return kept

    n = len(init)
    right = lambda v, b: [sum(Fraction(v[i]) * mats[b][i][j] for i in range(n)) for j in range(n)]
    left_basis = span_basis([init], right)          # reachable row space
    colapply = lambda v, b: [sum(mats[b][i][j] * Fraction(v[j]) for j in range(n)) for i in range(n)]
    right_basis = span_basis([fin], colapply)       # observable column space
    # minimal dimension = rank of Hankel block  left_basis x right_basis
    H = [[sum(a * b for a, b in zip(l, r)) for r in right_basis] for l in left_basis]
    return rank(H), len(left_basis), len(right_basis)


def rank(M):
    M = [list(map(Fraction, row)) for row in M]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


# ---------------------------------------------------------------- normalisation transducer

def fib_L_automaton():
    """Words over {0,1} without factor 11 (leading zeros allowed): state = last digit."""
    return {(0, 0): 0, (0, 1): 1, (1, 0): 0}


def normalise_fib(w, c, dfa):
    """Normalisation on {0..c}^* in F via the product of C(F, c') (c' = max(c,1)) with
    the no-11 automaton: find the unique g in {0,1}^{L+t}, no factor 11, with
    0^t w - g in Z(F, c').  Implemented as a forward search over product states with
    backward pruning (useful states), then reading off the unique path."""
    t = 0
    while FIB.term(len(w) + t) <= c * (FIB.term(len(w) + 1)):
        t += 1
    padded = (0,) * t + tuple(w)
    Lt = fib_L_automaton()
    # forward layers
    layers = [{(dfa.start, 0): None}]
    for a in padded:
        nxt = {}
        for (s, q) in layers[-1]:
            for b in (0, 1):
                q2 = Lt.get((q, b))
                s2 = dfa.trans.get((s, a - b))
                if q2 is None or s2 is None:
                    continue
                nxt.setdefault((s2, q2), []).append(((s, q), b))
        layers.append(nxt)
    finals = [st for st in layers[-1] if st[0] in dfa.accept]
    assert len(finals) >= 1
    # read back all paths; check uniqueness
    paths = set()

    def back(i, st, suffix):
        if i == 0:
            paths.add(tuple(suffix))
            return
        for (prev, b) in layers[i][st]:
            back(i - 1, prev, [b] + suffix)
    for f in finals:
        back(len(padded), f, [])
    assert len(paths) == 1, paths
    g = next(iter(paths))
    # strip leading zeros
    i = 0
    while i < len(g) and g[i] == 0:
        i += 1
    return g[i:], t
