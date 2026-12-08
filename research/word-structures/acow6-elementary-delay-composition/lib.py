"""Decision procedures frozen in LOG.md: decoding delay (D1 graph, D2 brute force),
combinatorial rank, composition decompositions and the minimal number of prefix/suffix
factors of a prefix-suffix composed code.

Code and omega-code tests are imported read-only from the omega-codes investigation.
"""
import os
import sys
from functools import lru_cache
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "factorisation-and-periodicity",
                                "acow6-omega-codes-schutzenberger"))
import codes  # noqa: E402

INF = float("inf")


def is_code(X):
    return codes.is_code(X)


def is_omega_code(X):
    return codes.is_omega_code(X)


def is_prefix(X):
    X = list(X)
    return not any(x != y and y.startswith(x) for x in X for y in X)


def is_suffix(X):
    return is_prefix([x[::-1] for x in X])


def alph(X):
    return frozenset("".join(X))


def Lg(X):
    return sum(len(x) for x in X)


# ------------------------------------------------------------------ delay, D1 (graph)
def _cover(X, s):
    """Lower side must cover a nonempty overhang s of the upper side.
    Returns the set of residuals r (lower ahead by r, r may be empty) reachable by
    appending lower words."""
    out, stack, seen = set(), [s], set()
    while stack:
        s = stack.pop()
        if s in seen:
            continue
        seen.add(s)
        for x in X:
            if s.startswith(x):
                t = s[len(x):]
                if t:
                    stack.append(t)
                else:
                    out.add("")
            elif x.startswith(s):
                out.add(x[len(s):])
    return out


def delay_graph(X):
    """Decoding delay of a code X by method D1. Returns int or INF.
    Raises ValueError if an exact double factorisation is reached (X not a code)."""
    X = sorted(set(X))
    starts = set()
    for x in X:
        for xp in X:
            if x == xp:
                continue
            if xp.startswith(x):
                starts.add(xp[len(x):])          # lower x' ahead of upper x
            elif x.startswith(xp):
                starts |= _cover(X, x[len(xp):])  # upper ahead: extend lower
    if not starts:
        return 0
    if "" in starts:
        raise ValueError("not a code")

    def step(r):
        nxt = set()
        for y in X:
            if r.startswith(y):
                nxt.add(r[len(y):])
            elif y.startswith(r):
                nxt |= _cover(X, y[len(r):])
        return nxt
    # states reachable; longest path counted in upper words
    graph, stack, seen = {}, list(starts), set()
    while stack:
        r = stack.pop()
        if r in seen:
            continue
        seen.add(r)
        n = step(r)
        if r == "" or "" in n and False:
            pass
        graph[r] = n
        stack.extend(n)
    # an empty residual after >=1 upper word: x y1..yk = x' z exactly -> not a code
    if "" in seen:
        raise ValueError("not a code")
    # longest path (in edges) from starts; cycle -> INF
    WHITE, GREY, BLACK = 0, 1, 2
    colour, best = {}, {}

    def dfs(u):
        colour[u] = GREY
        b = 0
        for v in graph[u]:
            c = colour.get(v, WHITE)
            if c == GREY:
                return INF
            if c == WHITE:
                if dfs(v) == INF:
                    return INF
            b = max(b, 1 + best[v])
        colour[u] = BLACK
        best[u] = b
        return b
    sys.setrecursionlimit(100000)
    m = 0
    for s in starts:
        if colour.get(s, WHITE) == WHITE:
            if dfs(s) == INF:
                return INF
        m = max(m, best[s])
    return 1 + m


# ------------------------------------------------------------------ delay, D2 (brute)
def in_pref_star(w, xp, X):
    """Is w a prefix of some word of xp X* ?"""
    if len(w) <= len(xp):
        return xp.startswith(w)
    if not w.startswith(xp):
        return False
    rest, stack, seen = w[len(xp):], [len(xp)], set()
    while stack:
        i = stack.pop()
        if i in seen:
            continue
        seen.add(i)
        for x in X:
            seg = w[i:i + len(x)]
            if len(seg) < len(x):
                if x.startswith(seg):
                    return True
            elif seg == x:
                if i + len(x) == len(w):
                    return True
                stack.append(i + len(x))
    return False


def delay_fails_brute(X, d):
    X = sorted(set(X))
    for x in X:
        for xp in X:
            if x == xp:
                continue
            for ys in product(X, repeat=d):
                if in_pref_star(x + "".join(ys), xp, X):
                    return True
    return False


def delay_brute(X, dmax):
    """Least d <= dmax with no witness, or None if every d <= dmax fails."""
    for d in range(dmax + 1):
        if not delay_fails_brute(X, d):
            return d
    return None


# ------------------------------------------------------------------ factorisations
def factor_choices(x, pieces=None):
    """All factorisations of x into nonempty pieces (tuples)."""
    n = len(x)
    res = []
    for mask in range(1 << (n - 1)):
        cuts = [0] + [i + 1 for i in range(n - 1) if mask >> i & 1] + [n]
        res.append(tuple(x[cuts[i]:cuts[i + 1]] for i in range(len(cuts) - 1)))
    return res


def rank(X):
    """Combinatorial rank r(X) = min Card Y with X subset Y*, by exhaustive search."""
    X = sorted(set(X))
    best = [len(alph(X))]
    best[0] = min(best[0], len(X))
    choices = [factor_choices(x) for x in X]

    def rec(i, Y):
        if len(Y) >= best[0]:
            return
        if i == len(X):
            best[0] = len(Y)
            return
        for f in choices[i]:
            Z = Y | set(f)
            if len(Z) < best[0]:
                rec(i + 1, Z)
    rec(0, frozenset())
    return best[0]


def is_elementary(X):
    return rank(X) == len(set(X))


def unique_factorisation(x, Y):
    """Factorisation of x over code Y (unique), or None."""
    Y = list(Y)
    memo = {}

    def go(i):
        if i == len(x):
            return ()
        if i in memo:
            return memo[i]
        for y in Y:
            if x.startswith(y, i):
                r = go(i + len(y))
                if r is not None:
                    memo[i] = (y,) + r
                    return memo[i]
        memo[i] = None
        return None
    return go(0)


LETTERS = "abcdefghijklmnopqrstuvwxyz"


def decompose(X, Y):
    """If Y is a code with X subset Y* and Alph_Y(X) = Y, return Z (over letters
    indexing sorted(Y)) with X = Y o Z; else None."""
    Y = sorted(Y)
    idx = {y: LETTERS[i] for i, y in enumerate(Y)}
    Z, used = [], set()
    for x in sorted(X):
        f = unique_factorisation(x, Y)
        if f is None:
            return None
        used |= set(f)
        Z.append("".join(idx[y] for y in f))
    if used != set(Y):
        return None
    return frozenset(Z)


def compose(Y, Z):
    """Y o Z with phi(letter i) = sorted(Y)[i]."""
    Y = sorted(Y)
    return frozenset("".join(Y[LETTERS.index(c)] for c in z) for z in Z)


def candidate_Ys(X):
    """All sets Y of pieces arising from a factorisation of each x in X, with Y a code,
    Y != X, Lg(Y) < Lg(X)."""
    X = sorted(set(X))
    out = set()
    for combo in product(*[factor_choices(x) for x in X]):
        Y = frozenset(p for f in combo for p in f)
        if Y == frozenset(X) or Lg(Y) >= Lg(X):
            continue
        out.add(Y)
    return [Y for Y in out if is_code(Y)]


def is_letters(X):
    return all(len(x) == 1 for x in X)


@lru_cache(maxsize=None)
def ps_min(X):
    """Minimal number of nontrivial prefix/suffix factors; INF if not PS-composed."""
    X = frozenset(X)
    if is_letters(X):
        return 0
    if not is_code(X):
        return INF
    if is_prefix(X) or is_suffix(X):
        return 1
    best = INF
    for Y in candidate_Ys(X):
        Z = decompose(X, Y)
        if Z is None:
            continue
        if not (is_prefix(Z) or is_suffix(Z)):
            continue
        m = ps_min(Y)
        if m + 1 < best:
            best = m + 1
    return best


def ps_witness(X):
    """A minimal decomposition [X_1, ..., X_k] (outermost first) or None."""
    X = frozenset(X)
    m = ps_min(X)
    if m == INF:
        return None
    if m == 0:
        return []
    if is_prefix(X) or is_suffix(X):
        return [X]
    for Y in candidate_Ys(X):
        Z = decompose(X, Y)
        if Z is None or not (is_prefix(Z) or is_suffix(Z)):
            continue
        if ps_min(Y) + 1 == m:
            return ps_witness(Y) + [Z]
    raise AssertionError


def sets_by_total_length(A, card, L):
    """All sets of `card` distinct nonempty words over A with total length exactly L,
    canonical up to nothing (raw)."""
    words_by_len = {n: ["".join(p) for p in product(A, repeat=n)] for n in range(1, L + 1)}
    res = []

    def rec(k, remaining, minw, acc):
        if k == 0:
            if remaining == 0:
                res.append(frozenset(acc))
            return
        for n in range(1, remaining - (k - 1) + 1):
            for w in words_by_len[n]:
                if (n, w) <= minw:
                    continue
                rec(k - 1, remaining - n, (n, w), acc + [w])
    rec(card, L, (0, ""), [])
    return res
