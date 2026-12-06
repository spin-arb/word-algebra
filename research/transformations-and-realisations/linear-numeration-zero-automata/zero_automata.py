"""Zero automata and normalisers for integer linear numeration systems.

Pure-Python exact reference (integers only).  Notation follows the log:

  U = (u_n) strictly increasing, u_0 = 1, with u_n = a_1 u_{n-1} + ... + a_m u_{n-m}
  for every n >= m (the recurrence `a` need not be minimal).
  pi_U(d_k ... d_0) = sum d_i u_i   (most significant digit first).
  Z(U, g) = { f over {-g..g} : pi_U(f) = 0 }.

Carry-vector state of a prefix f: v(f) = (pi_U(f 0^n))_{0 <= n < m}.
Reading a digit d:  v(fd)_n = v(f)_{n+1} + d u_n  (n < m-1),
                    v(fd)_{m-1} = sum_i a_i v(f)_{m-i} + d u_{m-1}.
The word f is accepted iff v(f)_0 = 0.  Two prefixes with the same carry vector
have the same residual: for n >= m the sequence (pi_U(f0^n))_n obeys the
recurrence of U, so the first m values determine pi_U(f0^n) for every n, and
fh is in Z iff pi_U(f0^|h|) + pi_U(h) = 0.  The reachable carry vectors thus form
a deterministic (possibly infinite) automaton for Z(U, g).
"""
from __future__ import annotations

from collections import deque
from itertools import product


class System:
    def __init__(self, a, init, name=""):
        self.a = list(a)            # recurrence coefficients a_1..a_m
        self.m = len(a)
        self.init = list(init)      # u_0..u_{m-1}
        assert len(self.init) == self.m and self.init[0] == 1
        self.name = name
        self._u = list(init)

    def u(self, n):
        while len(self._u) <= n:
            k = len(self._u)
            self._u.append(sum(ai * self._u[k - 1 - i] for i, ai in enumerate(self.a)))
        return self._u[n]

    def value(self, word):
        k = len(word)
        return sum(d * self.u(k - 1 - i) for i, d in enumerate(word))

    def step(self, v, d):
        m = self.m
        nxt = sum(ai * v[m - 1 - i] for i, ai in enumerate(self.a))  # pi(f 0^m)
        w = list(v[1:]) + [nxt]
        return tuple(w[n] + d * self.u(n) for n in range(m))

    def greedy(self, N):
        """Normal (greedy) U-representation, empty word for 0."""
        if N == 0:
            return ()
        k = 0
        while self.u(k + 1) <= N:
            k += 1
        out, r = [], N
        for i in range(k, -1, -1):
            q, r = divmod(r, self.u(i))
            out.append(q)
        return tuple(out)


def canonical(t, name=""):
    """Canonical (Bertrand) system for a finite Parry expansion d_beta(1) = t_1..t_m:
    u_i = t_1 u_{i-1} + ... + t_i u_0 + 1 (i < m), u_n = sum t_i u_{n-i} (n >= m)."""
    m = len(t)
    init = []
    for i in range(m):
        init.append(sum(t[j] * init[i - 1 - j] for j in range(i)) + 1)
    return System(t, init, name or "canonical" + "".join(map(str, t)))


def bounded_zero_graph(S, g, B):
    """Reachable carry vectors with all |coords| <= B, transitions, and the
    trim part (states that also reach an accepting state inside the box)."""
    start = tuple([0] * S.m)
    digits = range(-g, g + 1)
    seen = {start}
    trans = {}
    dq = deque([start])
    while dq:
        v = dq.popleft()
        for d in digits:
            w = S.step(v, d)
            if max(abs(x) for x in w) > B:
                continue
            trans[(v, d)] = w
            if w not in seen:
                seen.add(w)
                dq.append(w)
    # co-reachability
    rev = {}
    for (v, d), w in trans.items():
        rev.setdefault(w, []).append(v)
    good = {v for v in seen if v[0] == 0}
    dq = deque(good)
    while dq:
        w = dq.popleft()
        for v in rev.get(w, []):
            if v not in good:
                good.add(v)
                dq.append(v)
    trim_trans = {(v, d): w for (v, d), w in trans.items() if v in good and w in good}
    return start, good, trim_trans


def minimise(states, trans, digits, accepting):
    """Moore partition refinement of a partial DFA (missing = dead)."""
    states = list(states)
    block = {s: (1 if accepting(s) else 0) for s in states}
    while True:
        sig = {s: (block[s],) + tuple(block.get(trans.get((s, d)), -1) if (s, d) in trans else -1
                                      for d in digits) for s in states}
        ids = {}
        newb = {s: ids.setdefault(sig[s], len(ids)) for s in states}
        if len(ids) == len(set(block.values())):
            return len(ids), newb
        block = newb


def trim_minimal_size(S, g, B):
    start, good, tt = bounded_zero_graph(S, g, B)
    if start not in good:
        return 0, good, tt
    n, _ = minimise(good, tt, range(-g, g + 1), lambda v: v[0] == 0)
    return n, good, tt


def brute_zero_words(S, g, L):
    """All words of length exactly L over {-g..g} with value 0 (leading zeros allowed)."""
    return {w for w in product(range(-g, g + 1), repeat=L) if S.value(w) == 0}


def accepts(S, tt, start, word):
    v = start
    for d in word:
        if (v, d) not in tt:
            return False
        v = tt[(v, d)]
    return v[0] == 0


# ---------------------------------------------------------------- normaliser
def greedy_padded(S, N, L):
    w = S.greedy(N)
    assert len(w) <= L
    return (0,) * (L - len(w)) + w


def lu_automaton_from_quasi_greedy(pre, per):
    """DFA for L(U_beta) with leading zeros allowed: words all of whose suffixes are
    radix-below the relevant prefixes of d*_beta(1) = pre (per)^omega, read MSB-first.
    State = length of the current match with d*; standard beta-shift automaton."""
    d = list(pre) + list(per)
    N = len(pre)

    def nxt(i):
        return i + 1 if i + 1 < len(d) else N

    def delta(i, a):
        if a < d[i]:
            return 0
        if a == d[i]:
            return nxt(i)
        return None
    return delta, 0


def normaliser(S, Zg, lu_delta, lu_start, C, A):
    """Letter-to-letter normaliser as the product Z(U, g) x L(U): reading input digit c
    and emitting output digit a, the zero automaton reads c - a.  Returns a function
    computing the unique output of the same length (None if none)."""
    start, good, tt = Zg

    def run(word):
        frontier = {(start, lu_start): ()}
        for c in word:
            new = {}
            for (zs, ls), out in frontier.items():
                for a in A:
                    if (zs, c - a) not in tt:
                        continue
                    l2 = lu_delta(ls, a)
                    if l2 is None:
                        continue
                    key = (tt[(zs, c - a)], l2)
                    if key in new and new[key] != out + (a,):
                        raise AssertionError("two outputs reach one product state")
                    new[key] = out + (a,)
            frontier = new
        outs = {out for (zs, ls), out in frontier.items() if zs[0] == 0}
        assert len(outs) <= 1, outs
        return outs.pop() if outs else None
    return run
