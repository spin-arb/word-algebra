#!/usr/bin/env python3
"""Exact finite computations for Lothaire II sec. 4.5 (acow-ms pp. 131-142).

Frozen rule: LOG.md, "Frozen computation rule".  Run: python3 finiteness.py [part ...]
Parts: enum, iter, perm, groups, band, green, ideals, canon, bicyclic (default: all).
Every semigroup is a multiplication table t (tuple of tuples) on 0..n-1.
"""
import itertools
import math
import sys
from collections import Counter
from functools import lru_cache

sys.setrecursionlimit(100000)

# ---------------------------------------------------------------- basics


class Semigroup:
    def __init__(self, table, name=""):
        self.t = tuple(tuple(r) for r in table)
        self.n = len(self.t)
        self.name = name
        n = self.n
        ident = [e for e in range(n) if all(self.t[e][x] == x and self.t[x][e] == x for x in range(n))]
        if ident:
            # S is a monoid: S^1 = S (p. 131)
            self.one = ident[0]
            self.m = [list(r) for r in self.t]
        else:
            self.one = n
            self.m = [list(self.t[x]) + [x] for x in range(n)] + [list(range(n)) + [n]]
        self.idem = {x for x in range(n) if self.t[x][x] == x}

    def mul(self, a, b):  # on S^1
        return self.m[a][b]

    def power(self, w, k):
        r = self.one
        for _ in range(k):
            r = self.mul(r, w)
        return r

    def index_period(self, s):
        seen = {}
        x, k = s, 1
        while x not in seen:
            seen[x] = k
            x, k = self.t[x][s], k + 1
        i = seen[x]
        return i, k - i

    def is_assoc(self):
        t, r = self.t, range(self.n)
        return all(t[t[a][b]][c] == t[a][t[b][c]] for a in r for b in r for c in r)


def table_from_maps(elems, compose):
    idx = {e: i for i, e in enumerate(elems)}
    return [[idx[compose(a, b)] for b in elems] for a in elems]


# ---------------------------------------------------------------- F1 enumeration


def enumerate_semigroups(n):
    """All associative tables on {0..n-1} (labelled), by cell backtracking."""
    cells = [(a, b) for a in range(n) for b in range(n)]
    t = [[None] * n for _ in range(n)]
    out = []

    def ok():
        for a in range(n):
            for b in range(n):
                ab = t[a][b]
                if ab is None:
                    continue
                for c in range(n):
                    bc = t[b][c]
                    if bc is None:
                        continue
                    l, r = t[ab][c], t[a][bc]
                    if l is not None and r is not None and l != r:
                        return False
        return True

    def rec(k):
        if k == len(cells):
            out.append(tuple(tuple(r) for r in t))
            return
        a, b = cells[k]
        for v in range(n):
            t[a][b] = v
            if ok():
                rec(k + 1)
        t[a][b] = None

    rec(0)
    return out


def canon(table):
    n = len(table)
    best = None
    for p in itertools.permutations(range(n)):
        inv = [0] * n
        for i, x in enumerate(p):
            inv[x] = i
        # relabel x -> inv[x]
        nt = tuple(tuple(inv[table[p[i]][p[j]]] for j in range(n)) for i in range(n))
        if best is None or nt < best:
            best = nt
    return best


def relabellings(table):
    n = len(table)
    for p in itertools.permutations(range(n)):
        inv = [0] * n
        for i, x in enumerate(p):
            inv[x] = i
        yield tuple(tuple(inv[table[p[i]][p[j]]] for j in range(n)) for i in range(n))


def iso_classes(n):
    lab = enumerate_semigroups(n)
    if n <= 4:
        classes = {}
        for tb in lab:
            classes.setdefault(canon(tb), tb)
        return lab, sorted(classes)
    seen, reps = set(), []
    for tb in lab:
        if tb in seen:
            continue
        reps.append(min(relabellings(tb)))
        seen.update(relabellings(tb))
    return lab, sorted(reps)


# ---------------------------------------------------------------- iteration invariants


class Cycle(Exception):
    pass


def longest_bad(S, start, step, bad):
    """Longest sequence s_1..s_k (elements of S) whose every prefix state is bad.
    start: initial state (k = 0). step(state, s) -> state at k+1. bad(state) -> bool.
    Returns (length, witness)."""
    memo, onstack = {}, set()

    def f(st):
        if st in memo:
            return memo[st]
        if st in onstack:
            raise Cycle(st)
        onstack.add(st)
        best = (0, ())
        for s in range(S.n):
            nx = step(st, s)
            if bad(nx):
                L, w = f(nx)
                if L + 1 > best[0]:
                    best = (L + 1, (s,) + w)
        onstack.discard(st)
        memo[st] = best
        return best

    return f(start)


def c_inv(S, n):
    """Least m with C(n, m): every m-sequence n-iterable (4.5.3), i <= j."""
    one = S.one

    # state: (P, closed X-set, open windows {(L, W)}) after closing windows at k
    def step(st, s):
        P, closed, opn = st
        P2 = S.mul(P, s)
        closed2 = {S.mul(X, s) for X in closed}
        opn2 = {(L, S.mul(W, s)) for (L, W) in opn} | {(P, s)}
        for (L, W) in opn2:  # windows ending at k+1
            closed2.add(S.mul(L, S.power(W, n)))
        return (P2, frozenset(closed2), frozenset(opn2))

    def bad(st):
        P, closed, _ = st
        return P not in closed

    L, w = longest_bad(S, (one, frozenset(), frozenset()), step, bad)
    return L + 1, w


def d_inv(S, n):
    """Least m with D(n, m): s_1..s_j = s_1..s_{i-1}(s_i..s_j)^n, 1 <= i <= j <= m."""
    one = S.one

    def step(st, s):
        P, opn = st
        return (S.mul(P, s), frozenset({(L, S.mul(W, s)) for (L, W) in opn} | {(P, s)}))

    def bad(st):
        P, opn = st
        return all(S.mul(L, S.power(W, n)) != P for (L, W) in opn)

    L, w = longest_bad(S, (one, frozenset()), step, bad)
    return L + 1, w


def sp_inv(S):
    """Least m such that S is strongly m-periodic (p. 137)."""

    def step(st, s):
        return frozenset({S.mul(x, s) for x in st} | {s})

    def bad(st):
        return not (st & S.idem)

    L, w = longest_bad(S, frozenset(), step, bad)
    return L + 1, w


# ---------------------------------------------------------------- permutability


def prod(S, seq):
    r = S.one
    for x in seq:
        r = S.mul(r, x)
    return r


def permutable(S, seq):
    if len(set(seq)) < len(seq):
        return True  # swapping two equal entries is a nontrivial permutation
    P = prod(S, seq)
    ident = tuple(range(len(seq)))
    for p in itertools.permutations(range(len(seq))):
        if p != ident and prod(S, [seq[i] for i in p]) == P:
            return True
    return False


def right_ideal_sets(S):
    return [frozenset({x} | {S.t[x][y] for y in range(S.n)}) for x in range(S.n)]


def is_nseq(S, seq, rid):
    # t_i in t_{i+1} ... t_n S^1 for i = 1..n-1  (4.5.1)
    k = len(seq)
    for i in range(k - 1):
        if seq[i] not in rid[prod(S, seq[i + 1:])]:
            return False
    return True


def pi_inv(S, cap, only_nseq=False):
    """Least n >= 2 with every n-sequence (or every sequence) permutable; None if > cap.
    Sequences with a repeated element are permutable, so n = |S| + 1 always works."""
    rid = right_ideal_sets(S)
    for n in range(2, cap + 1):
        if n > S.n:
            return n, None
        bad = None
        for seq in itertools.permutations(range(S.n), n):
            if only_nseq and not is_nseq(S, seq, rid):
                continue
            if not permutable(S, seq):
                bad = seq
                break
        if bad is None:
            return n, None
    return None, None


# ---------------------------------------------------------------- named semigroups


def monogenic(i, p):
    # <a | a^{i+p} = a^i>, elements a^1..a^{i+p-1} as 0..i+p-2
    N = i + p - 1

    def red(e):
        while e >= i + p:
            e -= p
        return e

    return Semigroup([[red(a + b + 2) - 1 for b in range(N)] for a in range(N)], f"mono({i},{p})")


def kq_r(q, r):
    """K(q, r): cyclic group Z_q = {g^0 = e, .., g^{q-1}} (indices 0..q-1) and a nilpotent chain
    a^1..a^r (indices q..q+r-1); a^i a^j = a^{i+j} if i+j <= r else e; a^i g = g a^i = g."""
    N = q + r

    def m(x, y):
        if x < q and y < q:
            return (x + y) % q
        if x < q:
            return x
        if y < q:
            return y
        d = (x - q + 1) + (y - q + 1)
        return q + d - 1 if d <= r else 0

    return Semigroup([[m(x, y) for y in range(N)] for x in range(N)], f"K({q},{r})")


def full_transformation(k):
    elems = list(itertools.product(range(k), repeat=k))
    # composition: first a then b (right action, x.(ab) = (x.a).b)
    return Semigroup(table_from_maps(elems, lambda a, b: tuple(b[a[x]] for x in range(k))), f"T_{k}"), elems


def perm_group(gens, name):
    k = len(gens[0])
    elems = {tuple(range(k))}
    frontier = list(elems)
    while frontier:
        nxt = []
        for a in frontier:
            for g in gens:
                c = tuple(g[a[x]] for x in range(k))
                if c not in elems:
                    elems.add(c)
                    nxt.append(c)
        frontier = nxt
    elems = sorted(elems)
    return Semigroup(table_from_maps(elems, lambda a, b: tuple(b[a[x]] for x in range(k))), name)


def quaternion():
    # elements (sign, unit) with unit in 1,i,j,k
    mult = {('1', u): (1, u) for u in '1ijk'}
    mult.update({(u, '1'): (1, u) for u in '1ijk'})
    mult.update({('i', 'i'): (-1, '1'), ('j', 'j'): (-1, '1'), ('k', 'k'): (-1, '1'),
                 ('i', 'j'): (1, 'k'), ('j', 'k'): (1, 'i'), ('k', 'i'): (1, 'j'),
                 ('j', 'i'): (-1, 'k'), ('k', 'j'): (-1, 'i'), ('i', 'k'): (-1, 'j')})
    elems = [(s, u) for s in (1, -1) for u in '1ijk']

    def comp(a, b):
        s, u = mult[(a[1], b[1])]
        return (a[0] * b[0] * s, u)

    return Semigroup(table_from_maps(elems, comp), "Q_8")


# ---------------------------------------------------------------- free bands (Problem 4.5.4)


def band_key(w):
    """Green-Rees invariant: u = v in the free band iff keys agree."""
    @lru_cache(maxsize=None)
    def key(w):
        if not w:
            return ()
        c = frozenset(w)
        seen = set()
        for i, a in enumerate(w):
            seen.add(a)
            if len(seen) == len(c):
                pre, last0 = w[:i], a
                break
        seen = set()
        for i in range(len(w) - 1, -1, -1):
            seen.add(w[i])
            if len(seen) == len(c):
                suf, first1 = w[i + 1:], w[i]
                break
        return (c, key(pre), last0, first1, key(suf))

    return key(w)


def free_band(k):
    gens = [(a,) for a in range(k)]
    reps = {}
    frontier = []
    for g in gens:
        kk = band_key(g)
        if kk not in reps:
            reps[kk] = g
            frontier.append(g)
    while frontier:
        nxt = []
        for u in frontier:
            for g in gens:
                v = u + g
                kv = band_key(v)
                if kv not in reps:
                    reps[kv] = v
                    nxt.append(v)
        frontier = nxt
    keys = sorted(reps, key=lambda q: (len(reps[q]), reps[q]))
    idx = {q: i for i, q in enumerate(keys)}
    table = [[idx[band_key(reps[a] + reps[b])] for b in keys] for a in keys]
    return Semigroup(table, f"FB({k})"), [reps[q] for q in keys], idx


def free_band_formula(k):
    return sum(math.comb(k, i) * math.prod((i - j + 1) ** (2 ** j) for j in range(1, i + 1)) for i in range(1, k + 1))


# ---------------------------------------------------------------- Green's relations (Problem 4.5.5)


def green(S):
    n = S.n
    R = [frozenset({x} | {S.t[x][y] for y in range(n)}) for x in range(n)]
    L = [frozenset({x} | {S.t[y][x] for y in range(n)}) for x in range(n)]
    Rrel = {(a, b) for a in range(n) for b in range(n) if R[a] == R[b]}
    Lrel = {(a, b) for a in range(n) for b in range(n) if L[a] == L[b]}
    RL = {(a, c) for (a, b) in Rrel for (b2, c) in Lrel if b == b2}
    LR = {(a, c) for (a, b) in Lrel for (b2, c) in Rrel if b == b2}
    return R, L, Rrel, Lrel, RL, LR


def check_green(S):
    n = S.n
    R, L, Rrel, Lrel, RL, LR = green(S)
    fails = []
    if RL != LR:
        fails.append("RL != LR")
    D = RL
    Dcls = {}
    for a in range(n):
        Dcls.setdefault(frozenset(b for b in range(n) if (a, b) in D), None)
    for Dc in Dcls:
        Hs = {}
        for a in Dc:
            Hs.setdefault(frozenset(b for b in Dc if R[a] == R[b] and L[a] == L[b]), None)
        sizes = {len(h) for h in Hs}
        if len(sizes) != 1:
            fails.append(f"H sizes {sizes} in D {sorted(Dc)}")
        reg = [a for a in Dc if any(S.t[S.t[a][x]][a] == a for x in range(n))]
        idem = [a for a in Dc if a in S.idem]
        isreg = len(reg) == len(Dc)
        if isreg != bool(reg) or isreg != bool(idem):
            fails.append(f"regularity mismatch in D {sorted(Dc)}")
        groups = []
        for h in Hs:
            es = [e for e in h if e in S.idem]
            if not es:
                continue
            e = es[0]
            closed = all(S.t[a][b] in h for a in h for b in h)
            unit = all(S.t[e][a] == a == S.t[a][e] for a in h)
            inv = all(any(S.t[a][b] == e == S.t[b][a] for b in h) for a in h)
            if not (closed and unit and inv):
                fails.append(f"H-class of idempotent {e} is not a group")
            orders = Counter()
            for a in h:
                x, k = a, 1
                while x != e:
                    x, k = S.t[x][a], k + 1
                orders[k] += 1
            groups.append((len(h), tuple(sorted(orders.items()))))
        if len(set(groups)) > 1:
            fails.append(f"maximal subgroups differ in D {sorted(Dc)}: {groups}")
    return fails


# ---------------------------------------------------------------- ideals (Problem 4.5.7)


def check_ideals(S):
    n = S.n
    U = range(n)
    subsets = [frozenset(c) for r in range(1, n + 1) for c in itertools.combinations(U, r)]
    full = frozenset(U)

    def mulset(A, B):
        return frozenset(S.t[a][b] for a in A for b in B)

    rights = [A for A in subsets if mulset(A, full) <= A]
    lefts = [A for A in subsets if mulset(full, A) <= A]
    bis = [B for B in subsets if mulset(B, B) <= B and mulset(mulset(B, full), B) <= B]
    quasis = [Q for Q in subsets if (mulset(Q, full) & mulset(full, Q)) <= Q]
    fails = []
    if not set(quasis) <= set(bis):
        fails.append("quasi-ideal not bi-ideal")
    inter = {r & l for r in rights for l in lefts if r & l}
    if set(quasis) != inter:
        fails.append("quasi-ideals != nonempty R cap L")
    one = [e for e in U if all(S.t[e][x] == x == S.t[x][e] for x in U)]
    isgroup = bool(one) and all(any(S.t[a][b] == one[0] == S.t[b][a] for b in U) for a in U)
    nob = all(B == full for B in bis)
    noq = all(Q == full for Q in quasis)
    if not (isgroup == nob == noq):
        fails.append(f"group {isgroup} / no proper bi {nob} / no proper quasi {noq}")
    return fails, isgroup


# ---------------------------------------------------------------- canonical representatives (Lemma 4.5.1)


def canonical_reps(S, gens):
    """Radix-least word over gens (indices into gens, order = list order) for each element."""
    rep = {}
    level = [((g,), x) for g, x in enumerate(gens)]
    while len(rep) < S.n and level:
        nxt = []
        for w, x in level:  # level is in lexicographic order
            if x not in rep:
                rep[x] = w
                nxt.append((w, x))
        # only canonical words can extend to canonical words (Lemma 4.5.1 with T = S);
        # this pruning is itself checked below by a brute-force pass when small
        level = [(w + (g,), S.t[x][gens[g]]) for w, x in nxt for g in range(len(gens))]
    return rep


def canonical_reps_brute(S, gens, maxlen):
    rep = {}
    for L in range(1, maxlen + 1):
        for w in itertools.product(range(len(gens)), repeat=L):
            x = gens[w[0]]
            for g in w[1:]:
                x = S.t[x][gens[g]]
            if x not in rep:
                rep[x] = w
    return rep


def check_canon(S, gens):
    rep = canonical_reps(S, gens)
    if len(rep) != S.n:
        return ["gens do not generate"], rep
    fails = []
    n = S.n
    full = frozenset(range(n))
    ideals = [frozenset()]
    for r in range(1, n + 1):
        for c in itertools.combinations(range(n), r):
            I = frozenset(c)
            if all(S.t[a][x] in I and S.t[x][a] in I for a in I for x in range(n)):
                ideals.append(I)
    canonwords = {w: x for x, w in rep.items()}
    for I in ideals:
        T = full - I
        for t in T:
            w = rep[t]
            for i in range(len(w)):
                for j in range(i + 1, len(w) + 1):
                    u = w[i:j]
                    if u not in canonwords or canonwords[u] in I:
                        fails.append((sorted(I), w, u))
    return fails, rep


# ---------------------------------------------------------------- bicyclic monoid (Theorem 4.5.10 necessity)


def bic(a, b):
    # elements (i, j) = c^i b^j in <b, c | bc = 1>
    (i, j), (k, l) = a, b
    M = max(j, k)
    return (i - j + M, l - k + M)


# ---------------------------------------------------------------- drivers


RAMSEY = {0: 3, 1: 6, 2: 17}  # R(3;p+1): one colour 3, R(3,3) = 6, R(3,3,3) = 17


def invariants(S, ns=(0, 2, 3), cap_pi=None):
    res = {}
    for nn in ns:
        res[f"c{nn}"], res[f"c{nn}w"] = c_inv(S, nn)
        res[f"d{nn}"], res[f"d{nn}w"] = d_inv(S, nn)
    res["sp"], res["spw"] = sp_inv(S)
    cap = cap_pi if cap_pi is not None else S.n + 1
    res["pi"], _ = pi_inv(S, cap)
    res["pis"], _ = pi_inv(S, cap, only_nseq=True)
    return res


def tests(S, r):
    f = []
    N = S.n
    for nn in (0, 2, 3):
        if r[f"c{nn}"] > N + 1:
            f.append(f"T1 c{nn}={r[f'c{nn}']} > |S|+1")
        if r[f"d{nn}"] > N + 1:
            f.append(f"T1 d{nn}={r[f'd{nn}']} > |S|+1")
        if r[f"d{nn}"] < r[f"c{nn}"]:
            f.append(f"T2 d{nn} < c{nn}")
    if r["c2"] > r["sp"] or r["d2"] > r["sp"]:
        f.append("T2 c2/d2 > sp")
    for s in range(N):
        i, p = S.index_period(s)
        if i > r["sp"] or p > r["sp"]:
            f.append(f"T2 index/period of {s} = {i},{p} > sp {r['sp']}")
    p = N - len(S.idem)
    if p in RAMSEY and r["sp"] > RAMSEY[p] - 1:
        f.append(f"T3 sp {r['sp']} > Ramsey bound {RAMSEY[p] - 1}")
    if r["pi"] is None:
        f.append("T4 pi not found")
    return f


def part_enum(maxorder=4):
    expect_lab = {1: 1, 2: 8, 3: 113, 4: 3492, 5: 183732}
    expect_iso = {1: 1, 2: 5, 3: 24, 4: 188, 5: 1915}
    allc = {}
    for n in range(1, maxorder + 1):
        lab, cls = iso_classes(n)
        print(f"order {n}: labelled {len(lab)} (A023814 {expect_lab[n]}), iso classes {len(cls)} (A027851 {expect_iso[n]})",
              "OK" if (len(lab), len(cls)) == (expect_lab[n], expect_iso[n]) else "FAIL")
        allc[n] = cls
    return allc


def part_iter(allc):
    print("\n# T1-T4 on every semigroup of order 1-4 (isomorphism classes)")
    agg = Counter()
    failures = []
    attain = Counter()
    rows = []
    for n, cls in allc.items():
        for tb in cls:
            S = Semigroup(tb)
            r = invariants(S)
            fl = tests(S, r)
            failures += [(tb, x) for x in fl]
            key = (n, r["c0"], r["c2"], r["c3"], r["d0"], r["d2"], r["d3"], r["sp"], r["pi"], r["pis"])
            agg[key] += 1
            for nn in (0, 2, 3):
                if r[f"c{nn}"] == n + 1:
                    attain[(n, f"c{nn}")] += 1
                if r[f"d{nn}"] == n + 1:
                    attain[(n, f"d{nn}")] += 1
            if r["pis"] < r["pi"]:
                attain[(n, "pis<pi")] += 1
            rows.append((tb, r))
    print("maxima per order (invariant: max, one table attaining it)")
    for n in allc:
        sub = [(tb, r) for tb, r in rows if len(tb) == n]
        for inv in ("c0", "c2", "c3", "d0", "d2", "d3", "sp", "pi", "pis"):
            tb, r = max(sub, key=lambda x: x[1][inv])
            print(f"  order {n} {inv}: {r[inv]}  {tb}")
    print("order c0 c2 c3 d0 d2 d3 sp pi pi_seq : count")
    for k in sorted(agg):
        print(" ".join(map(str, k)), ":", agg[k])
    print("bound |S|+1 attained (order, invariant): count")
    for k in sorted(attain):
        print(k, attain[k])
    print("failures:", len(failures))
    for x in failures[:20]:
        print("  ", x)
    return rows


def show(S, r):
    print(f"{S.name}: |S|={S.n} |E|={len(S.idem)} c0={r['c0']} c2={r['c2']} c3={r['c3']} d0={r['d0']} d2={r['d2']} d3={r['d3']} "
          f"sp={r['sp']} pi={r['pi']} pi_seq={r['pis']}  tests: {tests(S, r) or 'pass'}")


def part_named():
    print("\n# T1-T4 on named semigroups")
    for i in range(1, 7):
        for p in range(1, 8 - i):
            S = monogenic(i, p)
            if S.n == 0:
                continue
            assert S.is_assoc()
            show(S, invariants(S))
    for q in range(1, 8):
        for r in range(0, 9 - q):
            S = kq_r(q, r)
            assert S.is_assoc()
            got, w = sp_inv(S)
            print(f"{S.name}: |S|={S.n} sp={got} predicted q(r+1)={q * (r + 1)}", "OK" if got == q * (r + 1) else "FAIL",
                  "bound floor((|S|+1)^2/4) =", (S.n + 1) ** 2 // 4)
    T2, _ = full_transformation(2)
    show(T2, invariants(T2))
    import signal

    def alarm(*_):
        raise TimeoutError

    signal.signal(signal.SIGALRM, alarm)
    T3, _ = full_transformation(3)
    for name, fn in (("sp", lambda: sp_inv(T3)), ("d2", lambda: d_inv(T3, 2)), ("c2", lambda: c_inv(T3, 2))):
        signal.alarm(300)
        try:
            v, w = fn()
            print(f"T_3 {name} = {v} witness of length {len(w)}: {w}")
        except TimeoutError:
            print(f"T_3 {name}: unknown (300 s limit)")
        finally:
            signal.alarm(0)


def part_groups():
    print("\n# T5 (Problem 4.5.2) groups: pi vs 2m, m = index of an abelian subgroup")
    S3 = perm_group([(1, 0, 2), (1, 2, 0)], "S_3")
    D4 = perm_group([(1, 2, 3, 0), (3, 2, 1, 0)], "D_4")
    Q8 = quaternion()
    A4 = perm_group([(1, 2, 0, 3), (1, 0, 3, 2)], "A_4")
    for G, m in ((S3, 2), (D4, 2), (Q8, 2), (A4, 3)):
        assert G.is_assoc()
        pi, _ = pi_inv(G, 5)
        pis, _ = pi_inv(G, 5, only_nseq=True)
        print(f"{G.name}: |G|={G.n} pi={pi} pi_seq={pis} bound 2m={2 * m}", "OK" if pi is not None and pi <= 2 * m else "CHECK")


def part_band():
    print("\n# T6 (Problem 4.5.4) free bands")
    for k in (1, 2, 3):
        B, reps, idx = free_band(k)
        ok_assoc = B.is_assoc()
        ok_idem = len(B.idem) == B.n
        # representative independence: every word up to length Lmax has a key in the set,
        # and products of two such words agree with the table
        Lmax = {1: 6, 2: 7, 3: 5}[k]
        words = [w for L in range(1, Lmax + 1) for w in itertools.product(range(k), repeat=L)]
        keyidx = {}
        bad = 0
        for w in words:
            q = band_key(w)
            if q not in idx:
                bad += 1
            keyidx[w] = idx.get(q)
        sample = words[:: max(1, len(words) // 400)]
        mism = sum(1 for u in sample for v in sample
                   if idx.get(band_key(u + v)) != B.t[keyidx[u]][keyidx[v]])
        longest = max(len(w) for w in reps)
        print(f"FB({k}): size {B.n} formula {free_band_formula(k)} assoc {ok_assoc} idempotent {ok_idem} "
              f"words<= {Lmax} outside {bad} product mismatches {mism} longest canonical rep {longest}")
        if k == 2:
            show(B, invariants(B))


def part_green(allc):
    print("\n# T7 (Problem 4.5.5) Green's relations")
    nf = 0
    for n, cls in allc.items():
        for tb in cls:
            f = check_green(Semigroup(tb))
            nf += len(f)
    T3, _ = full_transformation(3)
    f3 = check_green(T3)
    print(f"orders 1-4: {sum(len(c) for c in allc.values())} classes, failures {nf}; T_3: failures {len(f3)} {f3[:3]}")


def part_ideals(allc):
    print("\n# T8 (Problem 4.5.7) quasi-ideals and bi-ideals")
    nf, ng = 0, 0
    for n, cls in allc.items():
        for tb in cls:
            f, g = check_ideals(Semigroup(tb))
            nf += len(f)
            ng += g
    print(f"orders 1-4: failures {nf}; groups among classes {ng}")


def part_canon(allc):
    print("\n# T9 (Lemma 4.5.1) canonical representatives of S minus an ideal are factor-closed")
    nf = 0
    tot = 0
    for n, cls in allc.items():
        for tb in cls:
            S = Semigroup(tb)
            f, rep = check_canon(S, list(range(S.n)))
            if n <= 3:
                br = canonical_reps_brute(S, list(range(S.n)), max(len(w) for w in rep.values()))
                if br != rep:
                    f.append("pruned BFS != brute force")
            nf += len(f)
            tot += 1
    T3, elems = full_transformation(3)
    gens = [elems.index((1, 2, 0)), elems.index((1, 0, 2)), elems.index((1, 1, 2))]
    f3, rep3 = check_canon(T3, gens)
    br3 = canonical_reps_brute(T3, gens, max(len(w) for w in rep3.values()))
    print(f"orders 1-4 (all elements as generators): {tot} classes, failures {nf}")
    print(f"T_3 with generators cycle, transposition, collapse: {len(rep3)} reps, max length "
          f"{max(len(w) for w in rep3.values())}, failures {len(f3)}, brute force agrees {br3 == rep3}")


def part_bicyclic():
    print("\n# Theorem 4.5.10 necessity: bicyclic monoid (sanity check of the hand argument)")
    K = 12
    box = [(i, j) for i in range(K) for j in range(K)]
    # associativity on the box
    assoc = all(bic(bic(x, y), z) == bic(x, bic(y, z)) for x in box[:60] for y in box[:60] for z in box[:60])
    ok = True
    for i in range(6):
        e = (i, i)
        got = {bic(bic(e, x), e) for x in box}
        want = {(a, b) for (a, b) in got if a >= i and b >= i}
        inbox = {(a, b) for a in range(i, K) for b in range(i, K)}
        if got != want or not inbox <= got:
            ok = False
    print(f"associative on sample {assoc}; e_i B e_i = {{c^a b^b : a,b >= i}} on the box for i < 6: {ok}")


def main(argv):
    parts = argv or ["enum", "iter", "named", "groups", "band", "green", "ideals", "canon", "bicyclic"]
    allc = None
    maxorder = 5 if "order5" in parts else 4
    if any(p in parts for p in ("enum", "iter", "green", "ideals", "canon")):
        allc = part_enum(maxorder)
    if "iter" in parts:
        part_iter(allc)
    if "named" in parts:
        part_named()
    if "groups" in parts:
        part_groups()
    if "band" in parts:
        part_band()
    if "green" in parts:
        part_green(allc)
    if "ideals" in parts:
        part_ideals(allc)
    if "canon" in parts:
        part_canon(allc)
    if "bicyclic" in parts:
        part_bicyclic()


if __name__ == "__main__":
    main(sys.argv[1:])
