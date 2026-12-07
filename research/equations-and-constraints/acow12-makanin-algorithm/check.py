"""Checks H1-H10 of LOG.md.  Run: python3 check.py [H1 H2 ...] from this
directory.  Output is deterministic; runs/ holds the recorded output."""
from __future__ import annotations

import itertools
import sys
import time

from makanin import (EPS, Semigroup, System, abstract_extensions, apply_rule1, apply_rule2,
                     apply_rule3, apply_rule4_steps, check_closed, convex_chain_condition,
                     dual, exp_periodicity, generic_solutions, guided_extension,
                     max_clean_chain_xlength, null_semigroup, reduce_equation, renumber,
                     rule1_candidates, rule2_candidates, rule3_applicable, rule4_setup, scale,
                     shift, solves, solves_embedded, standing_assumptions, step1_restrictions,
                     trivial_semigroup)

OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    OUT.append(s)
    print(s, flush=True)


def words(alpha, n):
    for t in itertools.product(alpha, repeat=n):
        yield "".join(t)


# ---------------------------------------------------------------- H1
def H1():
    x, y = "a", "b"
    ok = True
    for n in range(0, 13):
        e = exp_periodicity(x)
        want = 2 if n >= 2 else 1
        if len(x) != 2 ** n or e != want:
            ok = False
            say("H1 FAIL n=%d len=%d exp=%d" % (n, len(x), e))
        x, y = x + y, y + x
    say("H1 Thue-Morse |x_n| = 2^n and exp = 2 (n >= 2), 1 (n = 0, 1) for n <= 12:", "pass" if ok else "FAIL")
    # printed prefix for n >= 5
    x, y = "a", "b"
    for n in range(5):
        x, y = x + y, y + x
    say("H1 printed 32-letter word equals sigma(x_5):", x == "abbabaabbaababbabaababbaabbabaab")


# ---------------------------------------------------------------- H2
def H2():
    ok = True
    for c in range(2, 6):
        for n in range(1, 7):
            x = "a" * c
            for _ in range(2, n + 1):
                x = x + x
            if x != "a" * (c * 2 ** (n - 1)) or exp_periodicity(x) != c * 2 ** (n - 1):
                ok = False
                say("H2 FAIL", c, n)
    say("H2 Example 12.2.3, sigma(x_n) = a^(c 2^(n-1)) and exp = c 2^(n-1), 2<=c<=5, 1<=n<=6:", "pass" if ok else "FAIL")


# ---------------------------------------------------------------- H3
def S_1225():
    """Concrete model of {a,b}+ / (a^2 = a^3, b = b^2, ab = ba = aab): the
    class of a word is a, a^2 (only a's, by count 1 or >= 2), b (only b's) or
    0 (both letters).  Relations are verified in H3."""
    names = ["a", "a2", "b", "0"]

    def cls(w):
        if "a" in w and "b" in w:
            return 3
        if "b" in w:
            return 2
        return 0 if len(w) == 1 else 1
    reps = ["a", "aa", "b", "ab"]
    table = [[cls(reps[p] + reps[q]) for q in range(4)] for p in range(4)]
    return Semigroup(table, names, {"a": 0, "b": 2}), cls


def H3():
    S, cls = S_1225()
    # (a) table is a semigroup, matches cls on all words <= 8, relations hold
    ok = True
    for p, q, r in itertools.product(range(4), repeat=3):
        if S.mul(S.mul(p, q), r) != S.mul(p, S.mul(q, r)):
            ok = False
    for n in range(1, 9):
        for w in words("ab", n):
            if S.of_word(w) != cls(w):
                ok = False
    rel = all(cls(u) == cls(v) for u, v in [("aa", "aaa"), ("b", "bb"), ("ab", "ba"), ("ab", "aab")])
    zero = all(S.mul(3, s) == 3 and S.mul(s, 3) == 3 for s in range(4))
    say("H3a model is a 4-element semigroup equal to phi on words <= 8:", ok, "| printed relations hold:", rel, "| ab is a zero:", zero)
    # the presentation defines no fewer than 4 classes: cls is constant on
    # relation-congruence classes?  check that each relation application
    # preserves cls on words <= 7 (so the quotient maps onto cls's 4 values)
    pres_ok = True
    rels = [("aa", "aaa"), ("b", "bb"), ("ab", "ba"), ("ba", "aab")]
    for n in range(1, 8):
        for w in words("ab", n):
            for u, v in rels + [(v, u) for u, v in rels]:
                k = w.find(u)
                while k != -1:
                    w2 = w[:k] + v + w[k + len(u):]
                    if cls(w2) != cls(w):
                        pres_ok = False
                    k = w.find(u, k + 1)
    # conversely every word reduces by the relations to one of a, aa, b, ab
    def normal(w):
        seen, frontier = {w}, [w]
        while frontier:
            u = frontier.pop()
            for l, r in rels + [(r, l) for l, r in rels]:
                k = u.find(l)
                while k != -1:
                    u2 = u[:k] + r + u[k + len(l):]
                    if len(u2) <= max(len(w), 4) + 1 and u2 not in seen:
                        seen.add(u2)
                        frontier.append(u2)
                    k = u.find(l, k + 1)
        return seen & {"a", "aa", "b", "ab"}
    reach_ok = all(len(normal(w)) >= 1 for n in range(1, 7) for w in words("ab", n))
    say("H3a relations preserve the 4-valued class (words <= 7):", pres_ok, "| every word <= 6 rewrites to one of a, aa, b, ab:", reach_ok)
    # c(S): t(S), q(S) minimal with s^{t+q} = s^t for all s in S^eps
    def power(s, k):
        r = EPS
        for _ in range(k):
            r = S.mul(r, s)
        return r
    elems = [EPS] + list(range(4))
    tq = None
    for t in range(0, 6):
        for q in range(1, 6):
            if all(power(s, t + q) == power(s, t) for s in elems):
                tq = (t, q)
                break
        if tq:
            break
    t, q = tq
    cS = q
    while cS < max(2, t):
        cS += q
    holds = all(power(s, r + 2) == power(s, r + al * 2) for s in elems for r in range(7) for al in range(1, 5))
    say("H3a t(S), q(S) =", tq, "c(S) =", cS, "(printed 2); s^(r+2) = s^(r+2 alpha) for r<=6, alpha<=4:", holds)
    # (b) constraints are unions of classes
    Lx = lambda w: len(w) >= 2 and set(w) == {"a"}
    Ly = lambda w: "a" in w and "b" in w
    Lz = lambda w: len(w) >= 1
    rec = True
    for L in (Lx, Ly, Lz):
        byc = {}
        for n in range(1, 11):
            for w in words("ab", n):
                byc.setdefault(cls(w), set()).add(L(w))
        rec &= all(len(v) == 1 for v in byc.values())
    say("H3b L_x, L_y, L_z are unions of phi-classes (words <= 10):", rec)
    # (c) sample and family
    def solves_eq(x, y, z):
        return "a" + x + y + z == z + x + "a" + y and Lx(x) and Ly(y) and Lz(z)
    sample = solves_eq("aa", "baa", "aaabaa")
    fam = all(solves_eq("a" * (2 + 2 * al), "b" + "a" * (2 + 2 * be), "a" * (3 + 2 * al) + "b" + "a" * (2 + 2 * be))
              for al in range(9) for be in range(9))
    say("H3c printed sample solves the equation:", sample, "| printed family solves it for alpha, beta <= 8:", fam)
    # (d) a-stable normal forms
    def nf(w, p="a"):
        # maximal runs of p = a (p is a letter): runs of length >= 2
        runs = []
        k = 0
        while k < len(w):
            if w[k] == "a":
                e = k
                while e < len(w) and w[e] == "a":
                    e += 1
                if e - k >= 2:
                    runs.append((k, e))
                k = e
            else:
                k += 1
        if not runs:
            return (w,)
        out = [w[:runs[0][0] + 1]]
        for t, (s0, e0) in enumerate(runs):
            out.append(e0 - s0 - 2)
            nxt = runs[t + 1][0] + 1 if t + 1 < len(runs) else len(w)
            out.append(w[e0 - 1:nxt])
        return tuple(out)
    dok = True
    for al, be, ga, de in itertools.product(range(6), repeat=4):
        u = "a" * (2 * al + 2)
        v = "b" + "a" * (2 * be + 2)
        w = "a" * (2 * ga + 3) + "b" + "a" * (2 * de + 2)
        if nf(u) != ("a", 2 * al, "a") or nf(v) != ("ba", 2 * be, "a") or nf(w) != ("a", 1 + 2 * ga, "aba", 2 * de, "a"):
            dok = False
        L = nf("a" + u + v + w)
        R = nf(w + u + "a" + v)
        if L != ("a", 2 * al + 1, "aba", 2 * be + 2 * ga + 3, "aba", 2 * de, "a"):
            dok = False
        if R != ("a", 2 * ga + 1, "aba", 2 * al + 2 * de + 3, "aba", 2 * be, "a"):
            dok = False
        sysok = (2 * al + 1 == 2 * ga + 1 and 2 * be + 2 * ga + 3 == 2 * al + 2 * de + 3 and 2 * de == 2 * be)
        if sysok != ("a" + u + v + w == w + u + "a" + v):
            dok = False
    say("H3d printed a-stable normal forms (u, v, w, auvw, wuav) and linear system equivalent to auvw = wuav, parameters <= 5:", dok)


# ---------------------------------------------------------------- H4
def H4():
    first = None
    count = 0
    for alpha, N in (("ab", 16), ("abc", 10)):
        for n in range(1, N + 1):
            for v in words(alpha, n):
                count += 1
                if exp_periodicity(v + v) > 2 * exp_periodicity(v):
                    if first is None:
                        first = v
    say("H4 exp(vv) <= 2 exp(v) over %d words:" % count, "pass" if first is None else "FAIL, first counterexample %r: exp(v)=%d exp(vv)=%d" % (first, exp_periodicity(first), exp_periodicity(first + first)))
    # bound that does hold: exp(vv) <= 2 exp(v) + 1 ?
    worst = 0
    for n in range(1, 15):
        for v in words("ab", n):
            worst = max(worst, exp_periodicity(v + v) - 2 * exp_periodicity(v))
    say("H4 (diagnostic, not a frozen hypothesis) max of exp(vv) - 2 exp(v) over binary v, |v| <= 14:", worst)


# ---------------------------------------------------------------- H5
def small_semigroups():
    S1, _ = S_1225()
    Z2 = Semigroup([[0, 1], [1, 0]], ["0", "1"], {"a": 1, "b": 0})
    LZ = Semigroup([[0, 0], [1, 1]], ["e", "f"], {"a": 0, "b": 1})  # left zero: st = s
    return [("S(12.2.5)", S1), ("Z/2", Z2), ("left-zero", LZ)]


def enumerate_extensions_general(S, seq, T, lstar, rstar):
    """Admissible extensions of the standard representation of seq by T at
    [lstar, rstar] over a general S, from the definition: the image of T is
    order-preserving and injective, min -> lstar, max -> rstar; new points
    subdivide gaps of I; values on the refined intervals multiply back to the
    original s_k and T's interval values are preserved.  Counted as distinct
    (shape, values) pairs, i.e. standard representations of the refined
    sequence together with the refinement maps."""
    m = len(seq)
    I = list(range(m + 1))
    k = len(T)
    shapes = []

    def rec(a, last, acc):
        if a == k - 1:
            if (rstar, 0) > last:
                shapes.append(acc + [(rstar, 0)])
            return
        for q in I:
            if (q, 0) > last and q < rstar:
                rec(a + 1, (q, 0), acc + [(q, 0)])
        for q in I:
            if q < last[0] or q >= rstar:
                continue
            s = last[1] + 1 if q == last[0] else 1
            rec(a + 1, (q, s), acc + [(q, s)])
    rec(1, (lstar, 0), [(lstar, 0)])
    count = 0
    for sh in shapes:
        pts = sorted({(i, 0) for i in I} | set(sh))
        # gaps: for each original gap (q, q+1), points (q,0) < (q,1) < ... < (q+1,0)
        gaps = {}
        for p in pts:
            gaps.setdefault(p[0], []).append(p)
        unknown = []  # list of (gap q, number of pieces)
        for q in range(m):
            unknown.append((q, len(gaps[q])))
        # assign values to each refined interval
        piece_lists = []
        for q, npieces in unknown:
            opts = [vals for vals in itertools.product(S.elements, repeat=npieces)
                    if S.prod(vals) == seq[q]]
            piece_lists.append(opts)
        for choice in itertools.product(*piece_lists):
            val = {}
            for (q, npieces), vals in zip(unknown, choice):
                ps = gaps[q] + [(q + 1, 0)]
                for t in range(npieces):
                    val[(ps[t], ps[t + 1])] = vals[t]
            order = pts
            idx = {p: n for n, p in enumerate(order)}

            def phi(p1, p2):
                return S.prod(val[(order[t], order[t + 1])] for t in range(idx[p1], idx[p2]))
            good = True
            for a in range(k - 1):
                if phi(sh[a], sh[a + 1]) != S.prod(seq[T[a]:T[a + 1]]):
                    good = False
                    break
            if good:
                count += 1
    return count


def H5():
    T = [0, 3, 4, 5]
    allok = True
    nonzero = 0
    tested = 0
    for name, S in small_semigroups():
        Se = [EPS] + S.elements
        for seq in itertools.product(S.elements, repeat=6):
            s1, s2, s3, s4, s5, s6 = seq
            m = S.mul
            p123 = S.prod([s1, s2, s3])
            e1 = sum(1 for s in Se if s5 == S.prod([s1, s2, s3, s4, s]) and s5 == m(s, s6))
            e2 = sum(1 for r in S.elements for s in S.elements if s4 == m(r, s) and s5 == S.prod([s1, s2, s3, r]) and s6 == m(s, s5))
            e3 = sum(1 for s in Se if p123 == m(s5, s) and s6 == S.prod([s, s4, s5]))
            got = enumerate_extensions_general(S, list(seq), T, 4, 6)
            tested += 1
            if got != e1 + e2 + e3:
                allok = False
                say("H5 FAIL", name, seq, "enumerated", got, "printed formula", e1 + e2 + e3)
                return
            if S.prod([s1, s2, s3, s4, s5]) != m(s5, s6) and got != 0:
                allok = False
            nonzero += got > 0
    say("H5 Example 12.3.7: enumerated admissible extensions = e1 + e2 + e3 on %d sequences over 3 semigroups (%d with an extension):" % (tested, nonzero), allok)


# ---------------------------------------------------------------- H6
def H6():
    v = "abababa"
    w = v + v
    lhs, rhs = list("xyxyz"), list("zyxyx")
    printed_left = {"x0": 0, "x0bar": 7, "x1": 0, "x1bar": 2, "x2": 1, "x2bar": 3, "x3": 2,
                    "x3bar": 11, "x4": 3, "x4bar": 10, "x5": 4, "x5bar": 7, "x6": 10,
                    "x6bar": 12, "x7": 11, "x7bar": 13}
    printed_B = [("x0", 7, 14), ("x1", 1, 3), ("x2", 2, 4), ("x3", 3, 12), ("x4", 4, 11),
                 ("x5", 7, 10), ("x6", 11, 12), ("x7", 12, 14)]
    # equation check
    say("H6 v = abababa solves xyxyz = zyxyx:", "a" + "b" + "a" + "b" + "aba" == "aba" + "b" + "a" + "b" + "a" == v)
    cuts = [0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 14]
    S = trivial_semigroup()
    sysm, edges = reduce_equation(lhs, rhs, {n: 0 for n in "xyz"}, positions=cuts)
    name_of = sysm.names
    built_left = {name_of[x]: l for x, l in sysm.left.items()}
    say("H6 forest edges (occurrence pairs):", edges)
    say("H6 printed left values equal the reduction's:", built_left == printed_left)
    built_B = sorted((name_of[x], i, j) for (x, i, j) in sysm.B if not name_of[x].endswith("bar"))
    say("H6 reduction's bricks (one per dual pair):", built_B)
    diff = sorted(set(printed_B) ^ set(built_B))
    say("H6 printed brick list differs from the reduction at:", diff)
    for (n, i, j) in printed_B:
        x = [k for k, nm in name_of.items() if nm == n][0]
        a = w[printed_left[n]:i]
        b = w[printed_left[n + "bar"]:j]
        if a != b:
            say("H6 printed brick (%s, %d, %sbar, %d) is not satisfied by w = vv: w(%d,%d) = %r, w(%d,%d) = %r" % (n, i, n, j, printed_left[n], i, a, printed_left[n + "bar"], j, b))
    say("H6 the reduction's system is solved by w = vv:", solves(sysm, S, w))


# ---------------------------------------------------------------- equation family
def equations(max_d, with_constants=True):
    names = "xyz" + ("ab" if with_constants else "")
    seen = set()
    for d in range(2, max_d + 1):
        for g in range(1, d):
            for xs in itertools.product(names, repeat=d):
                lhs, rhs = xs[:g], xs[g:]
                if lhs == rhs:
                    continue
                if (rhs, lhs) in seen:
                    continue
                # canonical renaming of variables: first occurrence order
                ren = {}
                for c in xs:
                    if c in "xyz" and c not in ren:
                        ren[c] = "xyz"[len(ren)]
                can = tuple(ren.get(c, c) for c in xs)
                key = (can[:g], can[g:])
                if key in seen:
                    continue
                seen.add(key)
                yield list(can[:g]), list(can[g:])


def solutions(lhs, rhs, maxvar=4):
    vars_ = sorted({c for c in lhs + rhs if c in "xyz"})
    allw = [w for n in range(1, maxvar + 1) for w in words("ab", n)]
    for vals in itertools.product(allw, repeat=len(vars_)):
        sig = dict(zip(vars_, vals))
        sig["a"], sig["b"] = "a", "b"
        L = "".join(sig[c] for c in lhs)
        R = "".join(sig[c] for c in rhs)
        if L == R:
            yield sig, L


def setup_equation(lhs, rhs, sig, S):
    """Rename constants to fresh variables (p. 353) and build B for psi = phi o sigma."""
    xs = lhs + rhs
    ren = []
    k = 0
    for c in xs:
        if c in "ab":
            ren.append("c%d" % k)
            k += 1
        else:
            ren.append(c)
    psi = {}
    sig2 = {}
    for c, r in zip(xs, ren):
        sig2[r] = sig[c]
        psi[r] = S.of_word(sig[c])
    return ren[:len(lhs)], ren[len(lhs):], psi, sig2


# ---------------------------------------------------------------- H7
def H7(max_d=6, maxv=8, maxmodel=9, p2_max_d=4, budget=300):
    S = null_semigroup("ab")
    n_eq = n_p1 = n_p2 = 0
    fail = None
    t0 = time.time()
    done_d = 1
    cur_d = 2
    for lhs, rhs in equations(max_d):
        dd = len(lhs) + len(rhs)
        if dd != cur_d:
            done_d, cur_d = cur_d, dd
        if time.time() - t0 > budget:
            say("H7 budget of %ds reached during d = %d; d <= %d complete, larger d unknown" % (budget, cur_d, done_d))
            break
        sols = [(sg, v) for sg, v in solutions(lhs, rhs, maxvar=3) if len(v) <= maxv]
        n_eq += 1
        psis_done = set()
        for sg, v in sols:
            L2, R2, psi, sig2 = setup_equation(lhs, rhs, sg, S)
            d = len(L2) + len(R2)
            cuts = [0]
            for c in L2 + R2:
                cuts.append(cuts[-1] + len(sig2[c]))
            sysm, _ = reduce_equation(L2, R2, psi, positions=cuts)
            n_p1 += 1
            if not solves(sysm, S, v + v):
                fail = ("property 1", lhs, rhs, v)
                break
            key = tuple(sorted(psi.items()))
            if key in psis_done or dd > p2_max_d:
                continue
            psis_done.add(key)
            # property 2: every model of the standard system (length <= maxmodel) gives a solution
            std, _ = reduce_equation(L2, R2, psi)
            m = len(std.I) - 1
            for total in range(m, maxmodel + 1):
                for cutsx in itertools.combinations(range(1, total), m - 1):
                    ps = [0] + list(cutsx) + [total]
                    # quick length test for bricks
                    okl = all(ps[i] - ps[std.left[x]] == ps[j] - ps[std.left[dual(x)]] for (x, i, j) in std.B)
                    if not okl:
                        continue
                    for w in words("ab", total):
                        posw = {std.I[a]: ps[a] for a in range(m + 1)}
                        moved = shift_to_positions(std, posw)
                        if solves(moved, S, w):
                            n_p2 += 1
                            g = len(L2)
                            vv = w[ps[0]:ps[g]]
                            sigma = {}
                            good = vv == w[ps[g]:ps[d]]
                            for p, nm in enumerate(L2 + R2, start=1):
                                val = w[ps[p - 1]:ps[p]]
                                if nm in sigma and sigma[nm] != val:
                                    good = False
                                sigma[nm] = val
                                if S.of_word(val) != psi[nm]:
                                    good = False
                            if good:
                                good = "".join(sigma[c] for c in L2) == vv == "".join(sigma[c] for c in R2)
                            if not good:
                                fail = ("property 2", lhs, rhs, w)
                                break
                    if fail:
                        break
                if fail:
                    break
            if fail:
                break
        if fail:
            break
    say("H7 property 2 checked for d <= %d only (frozen family said d <= 6; larger d unknown)" % p2_max_d)
    say("H7 reduction properties: %d equations (d <= %d), %d (equation, solution) pairs for property 1, %d models for property 2 (%.0fs):" % (n_eq, max_d, n_p1, n_p2, time.time() - t0), "pass" if fail is None else "FAIL %r" % (fail,))


def shift_to_positions(std, posw):
    s = std.copy()
    s.I = [posw[i] for i in std.I]
    s.val = {(posw[p], posw[q]): v for (p, q), v in std.val.items()}
    s.left = {x: posw[l] for x, l in std.left.items()}
    s.B = {(x, posw[i], posw[j]) for (x, i, j) in std.B}
    s.F = {posw[i] for i in std.F}
    return s


# ---------------------------------------------------------------- H8, H9
STATS = {}


def bump(k, v=1):
    STATS[k] = STATS.get(k, 0) + v


def guided_run(sysm, S, w, record, check_clean=True):
    """Apply Rules 1-3 exhaustively, then Rule 4 guided by w, until no
    variables remain.  Checks every printed invariant; returns None or a
    failure description."""
    n0 = len(sysm.left) // 2
    steps = 0
    first_rule4 = True
    while sysm.left:
        steps += 1
        if steps > 500:
            return "no termination in 500 steps"
        before = sysm
        Gb, Fb, Ib, betab = len(sysm.left), len(sysm.F), len(sysm.I), sysm.beta()
        r1, r2 = rule1_candidates(sysm), rule2_candidates(sysm)
        if r1:
            rule = 1
            sysm = apply_rule1(sysm, r1[0])
            w2 = w
        elif r2:
            rule = 2
            sysm = apply_rule2(sysm, r2[0])
            w2 = w
        elif rule3_applicable(sysm):
            rule = 3
            sysm = apply_rule3(sysm, S)
            d0 = sysm.I[0]
            sysm = shift(sysm, d0)
            w2 = w[d0:]
        else:
            rule = 4
            st = rule4_setup(sysm)
            if st is None:
                return "Rule 4 not applicable although Rules 1-3 are not"
            if st.ties > 1:
                bump("rule4 x_o ties")
            if not (st.l < st.c <= st.r < st.rstar and st.c <= st.lstar):
                return "ordering l < c <= r < r*, c <= l* fails: %r" % (st,)
            if max(st.T) != st.r or min(st.T) != st.l:
                return "min/max of T: %r" % (st,)
            Istar, valstar, star = guided_extension(sysm, S, w, st)
            if star[max(st.T)] != st.rstar:
                return "induced extension does not end at r*"
            for a in st.T:
                for b in st.T:
                    if a <= b and w[a:b] != w[star[a]:star[b]]:
                        return "induced extension does not copy T"
            msg = step1_restrictions(sysm, st, star)
            if msg:
                return "Step 1 restriction: " + msg
            new, info = apply_rule4_steps(sysm, S, st, Istar, valstar, star)
            # Lemma 12.3.25: after Step 2, convex chain condition w.r.t. F
            if convex_chain_condition(info["after2"], sysm.F):
                return "Lemma 12.3.25 fails"
            # Lemma 12.3.27: after Step 3 (with Step 4's F')
            if convex_chain_condition(info["after3"], info["F4"]):
                return "Lemma 12.3.27 fails"
            if steps != 1 and first_rule4 and record.get("example_12_3_30"):
                bump("H9 first rule is not Rule 4")
            if steps == 1 and record.get("example_12_3_30"):
                ex = record["example_12_3_30"]
                d, g = ex["d"], ex["g"]
                okx = (st.xo == 0 and st.l == 0 and st.c == st.r == st.lstar == ex["cut_g"]
                       and st.rstar == ex["cut_d"] and st.T == ex["cuts"][:g + 1])
                bump("H9 runs")
                if not okx:
                    bump("H9 setup differs")
                    record.setdefault("h9_fail", (st,))
                bump("H9 |I*| > d+g-1", int(len(Istar) > d + g - 1))
                bump("H9 |I*| > d+g", int(len(Istar) > d + g))
                if len(Istar) > d + g - 1 and "h9_witness" not in record:
                    record["h9_witness"] = (len(Istar), d, g)
                bump("H9 |I'| > d", int(len(new.I) > d))
                bump("H9 |I'| = d", int(len(new.I) == d))
                if len(new.I) == d and "h9_eq_witness" not in record:
                    record["h9_eq_witness"] = (len(new.I), d, g)
                xnu = info["xnu"]
                r1n = rule1_candidates(new)
                bump("H9 Rule 1 applies to x_nu", int(xnu in r1n or (xnu + 1) in r1n))
                if xnu in r1n:
                    after = apply_rule1(new, xnu)
                elif xnu + 1 in r1n:
                    after = apply_rule1(new, xnu + 1)
                else:
                    after = None
                if after is not None:
                    bump("H9 |Gamma''| = |B''| <= 2(d-1)", int(len(after.left) == len(after.B) <= 2 * (d - 1)))
                    bump("H9 |I''| <= d - 1 (p. 384)", int(len(after.I) <= d - 1))
            first_rule4 = False
            sysm = new
            c = st.c
            sysm = shift(sysm, c)
            w2 = w[c:]
            # Lemma 12.3.22
            if 2 * len(sysm.I) - sysm.beta() > 2 * Ib - betab:
                return "Lemma 12.3.22 fails"
            # Lemma 12.3.21
            if len(sysm.left) != Gb or len(sysm.F) > Fb:
                return "Lemma 12.3.21 fails"
        # common checks
        bump("rule %d" % rule)
        err = check_closed(sysm)
        if err:
            return "rule %d breaks well-formedness: %s" % (rule, err)
        if not solves(sysm, S, w2):
            return "downward correctness fails after rule %d" % rule
        if not (len(sysm.left) < Gb or len(w2) < len(w)):
            return "no decrease after rule %d" % rule
        if len(sysm.left) + len(sysm.F) > Gb + Fb:
            return "|Gamma| + |F| increased by rule %d" % rule
        if rule in (1, 2) and len(sysm.I) != Ib:
            return "Lemma 12.4.1 table: |I| changed under rule %d" % rule
        if rule == 3 and (len(sysm.I) != Ib - 1 or sysm.beta() != betab):
            return "Lemma 12.4.1 table: rule 3"
        sa = standing_assumptions(sysm, S)
        if sa:
            return "standing assumption %s violated after rule %d" % (sa[0], rule)
        bad = convex_chain_condition(sysm)
        if bad:
            return "convex chain condition fails after rule %d (%d bricks)" % (rule, len(bad))
        if check_clean and sysm.left:
            m, complete = max_clean_chain_xlength(sysm)
            n = len(sysm.left) // 2
            if complete:
                bump("clean chain checks")
                if m > 2 * n * (exp_periodicity(w2) + 1) - 1:
                    return "Proposition 12.3.15 fails: m=%d n=%d exp=%d" % (m, n, exp_periodicity(w2))
                if len(sysm.B) > 2 * n * len(sysm.F) * (2 * m + 1) ** n:
                    return "Lemma 12.3.14 bound fails"
                STATS["max clean x-length seen"] = max(STATS.get("max clean x-length seen", 0), m)
            else:
                bump("clean chain budget exceeded")
        record.setdefault("trace", []).append((rule, len(sysm.I), len(sysm.B), len(sysm.left), len(sysm.F)))
        w = w2
    bump("runs reaching a terminal node")
    STATS["max steps"] = max(STATS.get("max steps", 0), steps)
    return None


def H8(max_d=7, maxv=10, per_eq=6, budget=480):
    S = null_semigroup("ab")
    n_eq = n_runs = 0
    t0 = time.time()
    fail = None
    done_d, cur_d = 1, 2
    for lhs, rhs in equations(max_d):
        dd = len(lhs) + len(rhs)
        if dd != cur_d:
            done_d, cur_d = cur_d, dd
        if time.time() - t0 > budget:
            say("H8 budget of %ds reached during d = %d; d <= %d complete, larger d unknown" % (budget, cur_d, done_d))
            break
        sols = sorted(((sg, v) for sg, v in solutions(lhs, rhs, maxvar=3) if len(v) <= maxv),
                      key=lambda t: (len(t[1]), t[1]))
        if not sols:
            continue
        n_eq += 1
        for sg, v in sols[:per_eq]:
            L2, R2, psi, sig2 = setup_equation(lhs, rhs, sg, S)
            d, g = len(L2) + len(R2), len(L2)
            cuts = [0]
            for c in L2 + R2:
                cuts.append(cuts[-1] + len(sig2[c]))
            sysm, _ = reduce_equation(L2, R2, psi, positions=cuts)
            rec = {"example_12_3_30": {"d": d, "g": g, "cut_g": cuts[g], "cut_d": cuts[d], "cuts": cuts}}
            err = guided_run(sysm, S, v + v, rec)
            n_runs += 1
            for k in ("h9_witness", "h9_eq_witness"):
                if k in rec and k not in STATS:
                    STATS[k] = (lhs, rhs, v, rec[k])
            if "h9_fail" in rec and "h9 fail witness" not in STATS:
                STATS["h9 fail witness"] = (lhs, rhs, v)
            if err:
                fail = (lhs, rhs, v, err)
                break
        if fail:
            break
    say("H8 guided runs: %d equations (d <= %d), %d runs (%.0fs):" % (n_eq, max_d, n_runs, time.time() - t0), "pass" if fail is None else "FAIL %r" % (fail,))
    for k in sorted(STATS):
        say("   ", k, "=", STATS[k])


# ---------------------------------------------------------------- H10
def H10(max_d=5, maxsol=7, maxI=8):
    """Upward correctness of Rule 4 for every abstract Step 1 choice, on
    constant-free equations, trivial S."""
    S = trivial_semigroup()
    systems = 0
    choices = 0
    lifted = 0
    fail = None
    t0 = time.time()
    for lhs, rhs in equations(max_d, with_constants=False):
        sysm, _ = reduce_equation(lhs, rhs, {c: 0 for c in "xyz"})
        # walk the deterministic Rules 1-3 then examine Rule 4 at the start
        # and after one further guided-free abstract step (depth 2)
        frontier = [sysm]
        for depth in range(2):
            nxt = []
            for s0 in frontier:
                s = s0
                while s.left:
                    r1, r2 = rule1_candidates(s), rule2_candidates(s)
                    if r1:
                        s = apply_rule1(s, r1[0])
                    elif r2:
                        s = apply_rule2(s, r2[0])
                    elif rule3_applicable(s):
                        s = apply_rule3(s, S)
                    else:
                        break
                if not s.left:
                    continue
                s, _ = renumber(s)
                if len(s.I) > maxI:
                    continue
                systems += 1
                st = rule4_setup(s)
                sK = scale(s)
                stK = rule4_setup(sK)
                for Istar, valstar, star in abstract_extensions(s, st):
                    starK = {i * 1000: v for i, v in star.items()}
                    if step1_restrictions(sK, stK, starK):
                        continue
                    choices += 1
                    new, info = apply_rule4_steps(sK, S, stK, Istar, valstar, starK)
                    err = check_closed(new)
                    if err:
                        fail = ("malformed", lhs, rhs, err)
                        break
                    newstd, pos = renumber(new)
                    nxt.append(newstd)
                    # every generic solution of B' lifts
                    for posw, word in generic_solutions(newstd, maxsol):
                        # positions of I* that survive, in w'
                        pw = {p: posw[pos[p]] for p in new.I}
                        lstar_w = pw[stK.lstar]
                        cstar_w = pw[starK[stK.c]]
                        v = word[lstar_w:cstar_w]
                        W = v + word
                        # embed I (scaled) into W
                        emb = {}
                        okemb = True
                        for i in sK.I:
                            if i >= stK.c:
                                emb[i] = len(v) + pw[i]
                            else:
                                emb[i] = pw[starK[i]] - lstar_w
                        if not solves_embedded(sK, emb, W):
                            fail = ("lift fails", lhs, rhs)
                            break
                        lifted += 1
                    if fail:
                        break
                if fail:
                    break
            frontier = nxt
            if fail:
                break
        if fail:
            break
    say("H10 upward correctness: %d systems, %d admissible Step 1 choices, %d solutions of B' lifted (%.0fs):" % (systems, choices, lifted, time.time() - t0), "pass" if fail is None else "FAIL %r" % (fail,))


ALL = {"H1": H1, "H2": H2, "H3": H3, "H4": H4, "H5": H5, "H6": H6, "H7": H7, "H8": H8, "H10": H10}

if __name__ == "__main__":
    which = sys.argv[1:] or list(ALL)
    for h in which:
        ALL[h]()
