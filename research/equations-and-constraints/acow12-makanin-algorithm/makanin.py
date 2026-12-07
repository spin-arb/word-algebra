"""Executable realisation of boundary equations and Makanin's transformation
rules (Lothaire II, ch. 12, secs. 12.3-12.4, acow-ms pp. 359-384).

Everything is implemented from the definitions (pp. 361, 363-365, 367-369,
373-376), not from the lemmas that the checks in check.py test.

Conventions
-----------
* A finite semigroup S is a multiplication table on 0..k-1; EPS (-1) is the
  adjoined unit of S^eps.  phi maps letters to S.
* A system of boundary equations is a `System`:
    I      sorted list of integer positions (a linear order),
    val    dict (p, q) -> S element for consecutive p < q in I (phi_I on
           elementary intervals; phi_I(i, j) is the product),
    left   dict variable -> position; the dual of variable x is x ^ 1,
    B      set of bricks (x, i, j), read (x, i, xbar, j); closed under duals,
    F      set of final indices.
* A solution is a word w with I read as positions of w (the convention of
  p. 361): every elementary interval has the right phi-image and every brick
  satisfies w[left(x):i] == w[left(xbar):j].
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field

EPS = -1


# ---------------------------------------------------------------- semigroups
@dataclass
class Semigroup:
    table: list          # table[a][b]
    names: list
    phi: dict            # letter -> element

    def mul(self, a, b):
        if a == EPS:
            return b
        if b == EPS:
            return a
        return self.table[a][b]

    def prod(self, seq):
        r = EPS
        for s in seq:
            r = self.mul(r, s)
        return r

    def of_word(self, w):
        return self.prod(self.phi[c] for c in w)

    @property
    def elements(self):
        return list(range(len(self.table)))


def trivial_semigroup(letters="ab"):
    return Semigroup([[0]], ["s"], {c: 0 for c in letters})


def null_semigroup(letters="ab"):
    """Letters are distinct elements, every product is the zero z.  Recognises
    each singleton {a}: phi^{-1}(a) = {a}."""
    k = len(letters) + 1
    z = len(letters)
    table = [[z] * k for _ in range(k)]
    return Semigroup(table, list(letters) + ["z"], {c: i for i, c in enumerate(letters)})


# ---------------------------------------------------------------- words
def exp_periodicity(w):
    """exp(w) = max{e : w = r p^e s, p nonempty}; 0 for the empty word."""
    n = len(w)
    best = 0 if n == 0 else 1
    for L in range(1, n // 2 + 1):
        run = 0  # length of the current maximal factor with period L, minus L
        for i in range(L, n):
            if w[i] == w[i - L]:
                run += 1
                best = max(best, (run + L) // L)
            else:
                run = 0
    return best


# ---------------------------------------------------------------- systems
@dataclass
class System:
    I: list
    val: dict
    left: dict
    B: set
    F: set
    next_var: int = 0
    names: dict = field(default_factory=dict)

    def copy(self):
        return System(list(self.I), dict(self.val), dict(self.left), set(self.B),
                      set(self.F), self.next_var, dict(self.names))

    # phi_I(i, j) for i <= j in I
    def phiI(self, S, i, j):
        k0, k1 = self.I.index(i), self.I.index(j)
        return S.prod(self.val[(self.I[k], self.I[k + 1])] for k in range(k0, k1))

    @property
    def gamma(self):
        return set(self.left)

    def right(self, x):
        return max(i for (y, i, j) in self.B if y == x)

    def beta(self):
        return sum(1 for (x, i, j) in self.B if self.left[x] < i)


def dual(x):
    return x ^ 1


def check_closed(sysm):
    """B closed under duals, every variable has a brick, bricks name only
    existing variables and positions; left(x) <= i."""
    Iset = set(sysm.I)
    for (x, i, j) in sysm.B:
        if (dual(x), j, i) not in sysm.B:
            return "not closed under duals"
        if x not in sysm.left or i not in Iset or j not in Iset:
            return "dangling brick"
        if not (sysm.left[x] <= i and sysm.left[dual(x)] <= j):
            return "brick left of its label"
    for x in sysm.left:
        if dual(x) not in sysm.left:
            return "variable without dual"
        if not any(y == x for (y, _, _) in sysm.B):
            return "variable without brick"
        if sysm.left[x] not in Iset:
            return "left outside I"
    if not sysm.F <= Iset:
        return "F outside I"
    return None


def standing_assumptions(sysm, S):
    """The four necessary conditions of p. 367-368; returns a violation or None."""
    for (x, i, j) in sysm.B:
        lx, lxb = sysm.left[x], sysm.left[dual(x)]
        if (lx <= lxb) != (i <= j):
            return ("A1", (x, i, j))
        if sysm.phiI(S, lx, i) != sysm.phiI(S, lxb, j):
            return ("A2", (x, i, j))
    byij = {}
    for (x, i, j) in sysm.B:
        byij.setdefault((i, j), []).append(x)
    for (i, j), xs in byij.items():
        for x in xs:
            for y in xs:
                if (sysm.left[x] <= sysm.left[y]) != (sysm.left[dual(x)] <= sysm.left[dual(y)]):
                    return ("A3", (x, y, i, j))
    bylab = {}
    for (x, i, j) in sysm.B:
        bylab.setdefault(x, []).append((i, j))
    for x, l in bylab.items():
        for (i, j) in l:
            for (i2, j2) in l:
                if (i <= i2) != (j <= j2):
                    return ("A4", (x, i, j, i2, j2))
    return None


def solves(sysm, S, w):
    """w solves the system with I read as positions of w (p. 361 convention)."""
    if sysm.I and (sysm.I[0] < 0 or sysm.I[-1] > len(w)):
        return False
    for k in range(len(sysm.I) - 1):
        p, q = sysm.I[k], sysm.I[k + 1]
        if p >= q or S.of_word(w[p:q]) != sysm.val[(p, q)]:
            return False
    for (x, i, j) in sysm.B:
        if w[sysm.left[x]:i] != w[sysm.left[dual(x)]:j]:
            return False
    return True


def shift(sysm, d):
    s = sysm.copy()
    s.I = [i - d for i in sysm.I]
    s.val = {(p - d, q - d): v for (p, q), v in sysm.val.items()}
    s.left = {x: l - d for x, l in sysm.left.items()}
    s.B = {(x, i - d, j - d) for (x, i, j) in sysm.B}
    s.F = {i - d for i in sysm.F}
    return s


def restrict_I(sysm, S, newI):
    """Induced sub-order on newI (subset of I)."""
    s = sysm.copy()
    newI = sorted(newI)
    s.val = {(newI[k], newI[k + 1]): sysm.phiI(S, newI[k], newI[k + 1])
             for k in range(len(newI) - 1)}
    s.I = newI
    s.F = s.F & set(newI)
    return s


# ---------------------------------------------------------------- reduction
def reduce_equation(lhs, rhs, psi, positions=None):
    """Sec. 12.3.2 (pp. 363-365).  lhs, rhs: lists of variable names; psi:
    name -> S element.  positions: optional list i_0 < ... < i_d (default
    0..d).  Spanning forest: consecutive occurrences of each name (as in
    Example 12.3.9).  Variables: 0, 1 = x_0, x0bar; forest edges (p, q),
    p < q, numbered by p, get ids 2k, 2k + 1 for (p, q) and (q, p)."""
    xs = list(lhs) + list(rhs)
    d, g = len(xs), len(lhs)
    ip = positions if positions is not None else list(range(d + 1))
    occ = {}
    for p, name in enumerate(xs, start=1):
        occ.setdefault(name, []).append(p)
    edges = []
    for name, ps in occ.items():
        for a, b in zip(ps, ps[1:]):
            edges.append((a, b))
    edges.sort()
    left, B, names = {}, set(), {}
    right = {}
    left[0], right[0] = ip[0], ip[g]
    left[1], right[1] = ip[g], ip[d]
    names[0], names[1] = "x0", "x0bar"
    for k, (p, q) in enumerate(edges, start=1):
        a, b = 2 * k, 2 * k + 1
        left[a], right[a] = ip[p - 1], ip[p]
        left[b], right[b] = ip[q - 1], ip[q]
        names[a], names[b] = "x%d" % k, "x%dbar" % k
    for x in left:
        B.add((x, right[x], right[dual(x)]))
    val = {(ip[k], ip[k + 1]): psi[xs[k]] for k in range(d)}
    s = System(list(ip), val, left, B, set(ip), 2 * (len(edges) + 1), names)
    return s, edges


# ---------------------------------------------------------------- chains
def successors(sysm):
    byi = {}
    for b in sysm.B:
        byi.setdefault(b[1], []).append(b)
    return byi


def convex_chain_condition(sysm, F=None):
    """Every brick linked by a convex chain to a basis (brick (x,i,xbar,j),
    j in F).  Convex: left of the labels first non-increasing, then
    non-decreasing, where step p compares left(xbar_p) with left(x_{p+1})
    (p. 368; the text layer drops the bar, the page image shows it).  Returns the list of bricks that are not linked."""
    F = sysm.F if F is None else F
    byi = successors(sysm)
    L = sysm.left
    bad = []
    for b0 in sysm.B:
        seen = {(b0, 0)}
        stack = [(b0, 0)]
        ok = False
        while stack:
            b, ph = stack.pop()
            if b[2] in F:
                ok = True
                break
            for nb in byi.get(b[2], []):
                # convexity compares left(xbar_p) with left(x_{p+1}) (p. 368)
                lb, lnb = L[dual(b[0])], L[nb[0]]
                states = []
                if ph == 0:
                    if lnb <= lb:
                        states.append((nb, 0))
                    if lnb >= lb:
                        states.append((nb, 1))
                elif lnb >= lb:
                    states.append((nb, 1))
                for st in states:
                    if st not in seen:
                        seen.add(st)
                        stack.append(st)
        if not ok:
            bad.append(b0)
    return bad


def max_clean_chain_xlength(sysm, budget=300000):
    """max over clean convex chains C (pairwise distinct bricks) and labels x
    of |C|_x.  Returns (value, complete?)."""
    byi = successors(sysm)
    L = sysm.left
    best = 0
    steps = 0
    complete = True

    def dfs(b, ph, used, counts):
        nonlocal best, steps, complete
        steps += 1
        if steps > budget:
            complete = False
            return
        m = max(counts.values())
        if m > best:
            best = m
        for nb in byi.get(b[2], []):
            if nb in used:
                continue
            lb, lnb = L[dual(b[0])], L[nb[0]]
            phs = []
            if ph == 0:
                if lnb <= lb:
                    phs.append(0)
                if lnb >= lb:
                    phs.append(1)
            elif lnb >= lb:
                phs.append(1)
            for p2 in phs:
                used.add(nb)
                counts[nb[0]] = counts.get(nb[0], 0) + 1
                dfs(nb, p2, used, counts)
                counts[nb[0]] -= 1
                used.discard(nb)
                if not complete:
                    return

    for b0 in sorted(sysm.B):
        dfs(b0, 0, {b0}, {b0[0]: 1})
        if not complete:
            break
    return best, complete


# ---------------------------------------------------------------- rules 1-3
def rule1_candidates(sysm):
    return sorted(x for x in sysm.left if sysm.left[x] == sysm.right(x))


def apply_rule1(sysm, x):
    s = sysm.copy()
    xb = dual(x)
    s.B = {b for b in s.B if b[0] not in (x, xb)}
    s.F = s.F | {sysm.left[x], sysm.left[xb]}
    del s.left[x]
    del s.left[xb]
    return s


def rule2_candidates(sysm):
    return sorted(x for x in sysm.left if sysm.left[x] == sysm.left[dual(x)])


def apply_rule2(sysm, x):
    s = sysm.copy()
    xb = dual(x)
    s.B = {b for b in s.B if b[0] not in (x, xb)}
    del s.left[x]
    del s.left[xb]
    return s


def rule3_applicable(sysm):
    return bool(sysm.I) and sysm.I[0] not in set(sysm.left.values())


def apply_rule3(sysm, S):
    return restrict_I(sysm, S, sysm.I[1:])


# ---------------------------------------------------------------- rule 4
@dataclass
class Rule4Setup:
    l: int
    r: int
    xo: int
    lstar: int
    rstar: int
    c: int
    T: list
    ties: int


def rule4_setup(sysm, choose_xo=None):
    """Notation of Rule 4 (p. 375).  choose_xo picks among the candidates."""
    l = sysm.I[0]
    lefts = [x for x in sysm.left if sysm.left[x] == l]
    if not lefts:
        return None
    r = max(sysm.right(x) for x in lefts)
    cands = sorted(x for x in lefts if sysm.right(x) == r)
    xo = cands[0] if choose_xo is None else choose_xo(cands)
    lstar = sysm.left[dual(xo)]
    rstar = sysm.right(dual(xo))
    cprime = [sysm.left[x] for x in sysm.left if r < sysm.right(x)]
    c = min(min(cprime), r) if cprime else r
    T = sorted({i for i in sysm.I if i <= c} |
               {i for (x, i, j) in sysm.B if sysm.left[x] < c})
    return Rule4Setup(l, r, xo, lstar, rstar, c, T, len(cands))


def step1_restrictions(sysm, st, star):
    """The extra conditions of Step 1 (pp. 375-376) for a map star: T -> I*."""
    for i in st.T:
        if not i < star[i]:
            return "i < i* fails at %d" % i
    for (x, i, j) in sysm.B:
        if sysm.left[x] < st.c:
            lxs = star[sysm.left[x]]
            lxb = sysm.left[dual(x)]
            if (lxs == lxb) != (star[i] == j):
                return "equality clause fails at brick %r" % ((x, i, j),)
            if (lxs < lxb) != (star[i] < j):
                return "order clause fails at brick %r" % ((x, i, j),)
    return None


def apply_rule4_steps(sysm, S, st, Istar, valstar, star):
    """Steps 2-6 (p. 376) on an admissible extension (Istar, valstar) with
    star: T -> Istar.  Returns (new system, info)."""
    c = st.c
    s = sysm.copy()
    s.I, s.val = list(Istar), dict(valstar)
    # Step 2
    xnu = s.next_var
    s.next_var += 2
    s.names[xnu], s.names[xnu + 1] = "xnu%d" % xnu, "xnu%dbar" % xnu
    new_left = dict(s.left)
    new_left[xnu] = c
    new_left[xnu + 1] = star[c]
    newB = set(s.B)
    step2_positions = sorted({i for (x, i, j) in sysm.B if sysm.left[x] < c <= i})
    for i in step2_positions:
        newB.add((xnu, i, star[i]))
        newB.add((xnu + 1, star[i], i))
    after2 = System(list(Istar), dict(valstar), dict(new_left), set(newB), set(sysm.F),
                    s.next_var, dict(s.names))
    # Step 3: transport the left ends < c
    moved = {x for x in sysm.left if sysm.left[x] < c}
    B3 = set()
    for (x, i, j) in newB:
        i2 = star[i] if x in moved else i
        j2 = star[j] if dual(x) in moved else j
        B3.add((x, i2, j2))
    left3 = dict(new_left)
    for x in moved:
        left3[x] = star[sysm.left[x]]
    after3 = System(list(Istar), dict(valstar), dict(left3), set(B3), set(sysm.F),
                    s.next_var, dict(s.names))
    # Step 4
    F4 = {star[i] for i in sysm.F if i < c} | {i for i in sysm.F if c <= i}
    # Step 5
    xo, xob = st.xo, dual(st.xo)
    B5 = {b for b in B3 if b[0] not in (xo, xob)}
    left5 = {x: v for x, v in left3.items() if x not in (xo, xob)}
    # Step 6
    newI = [i for i in Istar if c <= i]
    out = System(list(Istar), dict(valstar), left5, B5, set(F4), s.next_var, dict(s.names))
    out = restrict_I(out, S, newI)
    out.F = set(F4) & set(newI)
    info = {"xnu": xnu, "after2": after2, "after3": after3, "F4": F4,
            "step2_positions": step2_positions, "lost_F": set(F4) - set(newI)}
    return out, info


def guided_extension(sysm, S, w, st):
    """Step 1 choice induced by a solution w (proof of Lemma 12.3.23):
    i* = i + (l* - l), I* = I u T*, values read from w."""
    delta = st.lstar - st.l
    star = {i: i + delta for i in st.T}
    Istar = sorted(set(sysm.I) | set(star.values()))
    valstar = {(Istar[k], Istar[k + 1]): S.of_word(w[Istar[k]:Istar[k + 1]])
               for k in range(len(Istar) - 1)}
    return Istar, valstar, star


def abstract_extensions(sysm, st):
    """All admissible extensions of (I, phi_I) by T at [l*, r*] for the
    TRIVIAL semigroup (every nonempty interval has the same image), from the
    definition on p. 361: an injective order-preserving image of T inside
    [l*, r*] with min -> l*, max -> r*, new points allowed in the gaps of I.
    Positions are encoded as p * K + s (s = 0 existing, s >= 1 new in the gap
    after p).  Yields (Istar, valstar, star)."""
    K = 1000
    I = sysm.I
    T = st.T
    k = len(T)
    nxt = {I[a]: I[a + 1] for a in range(len(I) - 1)}
    lo, hi = (st.lstar, 0), (st.rstar, 0)

    def rec(a, last, acc):
        if a == k - 1:
            if hi > last:
                yield acc + [hi]
            return
        # existing points strictly between last and hi
        for q in I:
            if (q, 0) > last and (q, 0) < hi:
                yield from rec(a + 1, (q, 0), acc + [(q, 0)])
        # new points in gaps after q, q >= last point, gap ends <= rstar
        for q in I:
            if q < last[0] or q not in nxt or nxt[q] > st.rstar:
                continue
            sidx = last[1] + 1 if q == last[0] else 1
            cand = (q, sidx)
            if cand > last and cand < hi:
                yield from rec(a + 1, cand, acc + [cand])

    if k == 1:
        return
    for imgs in rec(1, lo, [lo]):
        star = {T[a]: imgs[a][0] * K + imgs[a][1] for a in range(k)}
        Istar = sorted({i * K for i in I} | set(star.values()))
        valstar = {(Istar[t], Istar[t + 1]): 0 for t in range(len(Istar) - 1)}
        yield Istar, valstar, star


def scale(sysm, K=1000):
    s = sysm.copy()
    s.I = [i * K for i in sysm.I]
    s.val = {(p * K, q * K): v for (p, q), v in sysm.val.items()}
    s.left = {x: l * K for x, l in sysm.left.items()}
    s.B = {(x, i * K, j * K) for (x, i, j) in sysm.B}
    s.F = {i * K for i in sysm.F}
    return s


def renumber(sysm):
    pos = {p: k for k, p in enumerate(sysm.I)}
    s = sysm.copy()
    s.I = list(range(len(sysm.I)))
    s.val = {(pos[p], pos[q]): v for (p, q), v in sysm.val.items()}
    s.left = {x: pos[l] for x, l in sysm.left.items()}
    s.B = {(x, pos[i], pos[j]) for (x, i, j) in sysm.B}
    s.F = {pos[i] for i in sysm.F}
    return s, pos


# ---------------------------------------------------------------- solving small systems
def generic_solutions(sysm, maxlen):
    """All 'most general' solutions over the trivial semigroup with I
    starting at the first position of w and ending at its last: for each
    choice of elementary interval lengths (each >= 1, total <= maxlen) the
    letter equalities forced by the bricks, solved by union-find; returns a
    list of (positions map, word as class ids)."""
    I = sysm.I
    m = len(I) - 1
    out = []
    if m == 0:
        return [({I[0]: 0}, [])]
    for total in range(m, maxlen + 1):
        for cuts in itertools.combinations(range(1, total), m - 1):
            ps = [0] + list(cuts) + [total]
            pos = {I[a]: ps[a] for a in range(m + 1)}
            parent = list(range(total))

            def find(a):
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                return a
            ok = True
            for (x, i, j) in sysm.B:
                a0, a1 = pos[sysm.left[x]], pos[i]
                b0, b1 = pos[sysm.left[dual(x)]], pos[j]
                if a1 - a0 != b1 - b0:
                    ok = False
                    break
                for t in range(a1 - a0):
                    ra, rb = find(a0 + t), find(b0 + t)
                    if ra != rb:
                        parent[ra] = rb
            if ok:
                out.append((pos, [find(t) for t in range(total)]))
    return out


def solves_embedded(sysm, pos, w):
    for (x, i, j) in sysm.B:
        if w[pos[sysm.left[x]]:pos[i]] != w[pos[sysm.left[dual(x)]]:pos[j]]:
            return False
    I = sysm.I
    for a in range(len(I) - 1):
        if not pos[I[a]] < pos[I[a + 1]]:
            return False
    return True
