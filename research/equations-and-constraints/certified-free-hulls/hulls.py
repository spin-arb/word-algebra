"""Certified hulls of finite sets of words (free, omega-free, zeta-free, right-unitary).

Standard library only.  Words are Python strings over any alphabet; a set of words is any
iterable of nonempty strings.  See log.md for the frozen question and rules, and
library/constructions/certified-free-hull.md for the mathematics.

Infinite words occurring in witnesses are ultimately periodic and are represented as a pair
(stem, cycle) of lists of set elements: the factorisation stem + cycle^omega.
"""
from __future__ import annotations

from collections import deque
from itertools import combinations
from math import gcd

# ---------------------------------------------------------------------------------------------
# Dangling-suffix ("domino") graph with sides, used for code / omega-code tests and witnesses.
#
# State (s, P): two partial factorisations of a common prefix, side P in {0, 1} is ahead by the
# nonempty word s.  The side behind appends z in X:
#   z == s               -> the two factorisations meet (finite relation found)
#   z proper prefix of s -> state (z^{-1}s, P)
#   s proper prefix of z -> state (s^{-1}z, 1 - P)
# Start states: x != y in X, y a proper prefix of x: side 0 = [x], side 1 = [y], state (y^{-1}x, 0).
# ---------------------------------------------------------------------------------------------

END = ("", -1)


def _succ(X, state):
    s, p = state
    out = []
    for z in X:
        if z == s:
            out.append((z, END))
        elif s.startswith(z):
            out.append((z, (s[len(z):], p)))
        elif z.startswith(s):
            out.append((z, (z[len(s):], 1 - p)))
    return out


def _starts(X):
    X = sorted(set(X))
    res = []
    for x in X:
        for y in X:
            if x != y and x.startswith(y):
                res.append(((x, y), (x[len(y):], 0)))
    return res


def _replay(start_pair, moves):
    """Rebuild the two factorisations from a start pair and the list of (state_before, z)."""
    sides = [[start_pair[0]], [start_pair[1]]]
    for (s, p), z in moves:
        sides[1 - p].append(z)
    return sides[0], sides[1]


def finite_witness(X):
    """Return None if X is a code, else (F0, F1): two X-factorisations of one word, F0[0] != F1[0],
    |F1[0]| < |F0[0]|.  Breadth-first, so the witness is shortest in number of appended factors."""
    X = sorted(set(X))
    parent = {}
    q = deque()
    for pair, st in _starts(X):
        if st not in parent:
            parent[st] = (None, pair, None)
            q.append(st)
    while q:
        st = q.popleft()
        for z, nx in _succ(X, st):
            if nx == END:
                moves = [(st, z)]
                cur = st
                while parent[cur][0] is not None:
                    prev, _, zz = parent[cur]
                    moves.append((prev, zz))
                    cur = prev
                moves.reverse()
                return _replay(parent[cur][1], moves)
            if nx not in parent:
                parent[nx] = (st, None, z)
                q.append(nx)
    return None


def omega_witness(X):
    """For a code X: None if X is an omega-code, else ((stem0, cyc0), (stem1, cyc1)): two distinct
    X-factorisations stem0 cyc0^w = stem1 cyc1^w of one infinite word, stem0[0] != stem1[0].
    Raises ValueError if X is not a code (use finite_witness first)."""
    X = sorted(set(X))
    if finite_witness(X) is not None:
        raise ValueError("not a code")
    color = {}  # 1 = on the current DFS stack, 2 = finished
    for pair, st0 in _starts(X):
        if st0 in color:
            continue
        color[st0] = 1
        stack = [(st0, iter(_succ(X, st0)))]
        moves = []  # moves[i] = (stack state i, z): the edge from stack[i] to stack[i+1]
        while stack:
            st, it = stack[-1]
            for z, nx in it:
                if nx == END:
                    continue
                c = color.get(nx)
                if c == 1:
                    i = [e[0] for e in stack].index(nx)
                    s0, s1 = _replay(pair, moves[:i])
                    cyc = [[], []]
                    for (_, p), zz in moves[i:] + [(st, z)]:
                        cyc[1 - p].append(zz)
                    return (s0, cyc[0]), (s1, cyc[1])
                if c is None:
                    color[nx] = 1
                    moves.append((st, z))
                    stack.append((nx, iter(_succ(X, nx))))
                    break
            else:
                color[st] = 2
                stack.pop()
                if moves:
                    moves.pop()
    return None


def is_code(X):
    return finite_witness(X) is None


def is_omega_code(X):
    return is_code(X) and omega_witness(X) is None


def is_prefix_code(X):
    X = set(X)
    return all(not (x != y and x.startswith(y)) for x in X for y in X)


def rev(w):
    return w[::-1]


def is_zeta_code(X):
    return is_omega_code(X) and is_omega_code([rev(x) for x in X])


# ---------------------------------------------------------------------------------------------
# Independent checks
# ---------------------------------------------------------------------------------------------

def sp_is_code(X):
    """Classical Sardinas-Patterson: U1 = X^{-1}X minus eps, U_{n+1} = X^{-1}U_n u U_n^{-1}X;
    X is a code iff eps never occurs.  Implemented on sets, independently of the graph above."""
    X = set(X)

    def quot(L, R):  # L^{-1} R
        return {r[len(l):] for l in L for r in R if r.startswith(l)}

    U = quot(X, X) - {""}
    seen = set()
    while True:
        key = frozenset(U)
        if key in seen:
            return True
        seen.add(key)
        N = quot(X, U) | quot(U, X)
        if "" in N:
            return False
        U = N


def sp_is_omega_code(X):
    """Independent omega-code test on classical Sardinas-Patterson sets: X is an omega-code iff
    eps never occurs and U_n is eventually empty (Koenig: finitely branching, so U_n != {} for all n
    iff an infinite dangling-suffix path exists).  The set sequence is eventually periodic."""
    X = set(X)

    def quot(L, R):
        return {r[len(l):] for l in L for r in R if r.startswith(l)}

    U = quot(X, X) - {""}
    seen = set()
    while U:
        key = frozenset(U)
        if key in seen:
            return False
        seen.add(key)
        N = quot(X, U) | quot(U, X)
        if "" in N:
            return False
        U = N
    return True


def delay_ambiguous(X, d):
    """True iff there exist x != x' in X, y1..yd in X with x y1..yd prefix-comparable... precisely:
    x y1...yd is a prefix of some word of x' X*.  Brute-force enumeration (no graph)."""
    X = sorted(set(X))
    maxlen = max(map(len, X))

    def extends(target, start):
        # is target a prefix of some word in start X*?  (target finite)
        frontier = {start}
        while frontier:
            nf = set()
            for w in frontier:
                if len(w) >= len(target):
                    if w.startswith(target):
                        return True
                    continue
                if not target.startswith(w):
                    continue
                for z in X:
                    nf.add(w + z)
            frontier = nf
        return False

    for x in X:
        for xp in X:
            if x == xp:
                continue
            seqs = [x]
            for _ in range(d):
                seqs = [s + z for s in seqs for z in X]
            for s in seqs:
                if extends(s, xp):
                    return True
    return False


def factorisations(w, X, limit=2):
    """Up to `limit` X-factorisations of the finite word w (DP, independent of graphs)."""
    X = sorted(set(X))
    res = []

    def go(i, acc):
        if len(res) >= limit:
            return
        if i == len(w):
            res.append(list(acc))
            return
        for z in X:
            if w.startswith(z, i):
                acc.append(z)
                go(i + len(z), acc)
                acc.pop()

    go(0, [])
    return res


def in_star(w, X):
    return bool(factorisations(w, X, 1))


def up_equal(u, v, u2, v2):
    """Equality of ultimately periodic words u v^w and u2 v2^w (v, v2 nonempty)."""
    n = max(len(u), len(u2)) + (len(v) * len(v2)) // gcd(len(v), len(v2))
    a = (u + v * (n // len(v) + 2))[:n]
    b = (u2 + v2 * (n // len(v2) + 2))[:n]
    return a == b


# ---------------------------------------------------------------------------------------------
# Hull rewriting with certificates
# ---------------------------------------------------------------------------------------------

def _step_from_finite(S, wit):
    F0, F1 = wit
    x, y = F0[0], F1[0]
    w = x[len(y):]
    return {"kind": "stab-finite", "x": x, "u": y, "w": w, "v": F0[1:], "wv": F1[1:]}


def _step_from_infinite(S, wit):
    (s0, c0), (s1, c1) = wit
    x, y = s0[0], s1[0]
    w = x[len(y):]
    return {"kind": "stab-infinite", "x": x, "u": y, "w": w,
            "v": (s0[1:], c0), "wv": (s1[1:], c1)}


def hull_step(S, mode):
    """One rewriting step for the given hull mode, or None if S already has the required type."""
    S = sorted(set(S))
    if mode == "ru":
        for x in S:
            for y in S:
                if x != y and x.startswith(y):
                    return {"kind": "unitary", "x": x, "u": y, "w": x[len(y):]}
        return None
    fw = finite_witness(S)
    if fw is not None:
        return _step_from_finite(S, fw)
    if mode == "free":
        return None
    ow = omega_witness(S)
    if ow is not None:
        return _step_from_infinite(S, ow)
    if mode == "omega":
        return None
    assert mode == "zeta"
    R = [rev(s) for s in S]
    ow = omega_witness(R)  # R is a code because S is
    if ow is not None:
        st = _step_from_infinite(R, ow)
        return {"kind": "mirror", "x": rev(st["x"]), "u": rev(st["u"]), "w": rev(st["w"]),
                "mirror_step": st}
    return None


def hull(X, mode="free", choose=None):
    """Rewrite X to the base of its `mode` hull.  Returns (Y, steps).  `choose` (optional) lets a
    caller pick among steps; by default the canonical first witness is used."""
    S = set(X)
    steps = []
    while True:
        st = hull_step(S, mode) if choose is None else choose(S, mode)
        if st is None:
            return sorted(S), steps
        steps.append(st)
        S.discard(st["x"])
        S.add(st["w"])


def check_certificate(X, mode, steps, Y):
    """Independent checker.  Returns (ok, message).  Uses only: explicit concatenation checks over
    the current set, sp_is_code / up_equal / factorisations, and the type test of Y."""
    S = set(X)
    for i, st in enumerate(steps):
        x, u, w = st["x"], st["u"], st["w"]
        if x not in S:
            return False, f"step {i}: x not in current set"
        if not w or (u + w != x if st["kind"] != "mirror" else w + u != x):
            return False, f"step {i}: x != u w (w u for mirror) or w empty"
        if not in_star(u, S):
            return False, f"step {i}: u not in S*"
        k = st["kind"]
        if k == "unitary":
            if mode != "ru":
                return False, f"step {i}: unitary step outside ru mode"
        elif k == "stab-finite":
            if any(z not in S for z in st["v"] + st["wv"]):
                return False, f"step {i}: v or wv not over S"
            if w + "".join(st["v"]) != "".join(st["wv"]):
                return False, f"step {i}: w v != (wv)"
            if mode == "ru":
                return False, "stability step in ru mode"
        elif k in ("stab-infinite", "mirror"):
            if mode not in ("omega", "zeta"):
                return False, f"step {i}: infinite step in mode {mode}"
            sub = st if k == "stab-infinite" else st["mirror_step"]
            T = S if k == "stab-infinite" else {rev(s) for s in S}
            if k == "mirror" and mode != "zeta":
                return False, "mirror step outside zeta"
            if k == "mirror" and (rev(sub["x"]) != x or rev(sub["u"]) != u or rev(sub["w"]) != w):
                return False, f"step {i}: mirror mismatch"
            (vs, vc), (ws, wc) = sub["v"], sub["wv"]
            if not vc or not wc or any(z not in T for z in vs + vc + ws + wc):
                return False, f"step {i}: infinite factorisation not over the set"
            if sub["u"] not in T or sub["x"] not in T:
                return False, f"step {i}: u or x not in set"
            if not up_equal(sub["w"] + "".join(vs), "".join(vc), "".join(ws), "".join(wc)):
                return False, f"step {i}: w v != (wv) as infinite words"
        else:
            return False, f"step {i}: unknown kind"
        S.discard(x)
        S.add(w)
    if sorted(S) != sorted(set(Y)):
        return False, "final set differs from Y"
    if mode == "ru" and not is_prefix_code(Y):
        return False, "Y not prefix"
    if mode in ("free", "omega", "zeta") and not sp_is_code(Y):
        return False, "Y not a code (SP)"
    if mode in ("omega", "zeta") and not sp_is_omega_code(Y):
        return False, "Y not an omega-code (SP sets)"
    if mode == "zeta" and not sp_is_omega_code([rev(y) for y in Y]):
        return False, "rev Y not an omega-code (SP sets)"
    for x in X:
        f = factorisations(x, Y, 2)
        if len(f) != 1:
            return False, f"{x}: {len(f)} Y-factorisations"
    return True, "ok"


def _all_states(X):
    X = sorted(set(X))
    seen = set()
    q = deque(st for _, st in _starts(X))
    seen.update(q)
    while q:
        st = q.popleft()
        for _, nx in _succ(X, st):
            if nx != END and nx not in seen:
                seen.add(nx)
                q.append(nx)
    return seen


# ---------------------------------------------------------------------------------------------
# Brute-force oracle (no rewriting) and ranks
# ---------------------------------------------------------------------------------------------

def factors(X):
    return sorted({x[i:j] for x in X for i in range(len(x)) for j in range(i + 1, len(x) + 1)})


def _typed(W, mode):
    if mode == "ru":
        return is_prefix_code(W)
    if not sp_is_code(W):
        return False
    if mode == "free":
        return True
    if not sp_is_omega_code(W):
        return False
    if mode == "omega":
        return True
    return sp_is_omega_code([rev(z) for z in W])


def oracle_hull(X, mode, maxcard=None):
    """Base of the hull by exhaustive search over W subset Fact+(X), Card(W) <= Card(X)."""
    X = sorted(set(X))
    F = factors(X)
    k = maxcard or len(X)
    cands = []
    for n in range(1, k + 1):
        for W in combinations(F, n):
            if all(in_star(x, W) for x in X) and _typed(W, mode):
                cands.append(W)
    best = [W for W in cands if all(all(in_star(y, V) for y in W) for V in cands)]
    if len(best) != 1:
        raise AssertionError(f"oracle: {len(best)} minimal candidates for {X} {mode}")
    return sorted(best[0])


def comb_rank(X):
    X = sorted(set(X))
    F = factors(X)
    for n in range(1, len(X) + 1):
        for W in combinations(F, n):
            if all(in_star(x, W) for x in X):
                return n
    return len(X)


def ranks(X):
    return (comb_rank(X), len(hull(X, "ru")[0]), len(hull(X, "omega")[0]),
            len(hull(X, "free")[0]), len(set(X)))
