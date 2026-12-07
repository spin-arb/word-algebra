#!/usr/bin/env python3
"""Executable witnesses for appcw ch. 3 (symbolic natural language processing).

Standard library only.  Run: python3 -I slp.py > slp.out
Every check compares a construction against a definition-level brute force
over an exhaustively enumerated or seeded-random finite range stated in the
output.  Finite checks are computational evidence, not proofs.
"""
import itertools
import math
import random
import sys

random.seed(20261207)

def words(alpha, maxlen):
    for n in range(maxlen + 1):
        for t in itertools.product(alpha, repeat=n):
            yield "".join(t)

# ---------------------------------------------------------------------------
# (a) Input-wise synchronous transducers with set-valued initial and terminal
#     outputs.  A transducer is (init, I, edges, T): init a state, I a set of
#     strings, edges a set of (p, a, u, q), T a dict state -> set of strings
#     (terminal iff present).  Realised relation on inputs of length <= n.
# ---------------------------------------------------------------------------

def relation(tr, maxlen):
    init, I, edges, T = tr
    out = {}
    by = {}
    for (p, a, u, q) in edges:
        by.setdefault((p, a), []).append((u, q))
    frontier = {("", init): set(I)}
    for n in range(maxlen + 1):
        nxt = {}
        for (w, p), outs in frontier.items():
            if p in T:
                s = out.setdefault(w, set())
                for x in outs:
                    for t in T[p]:
                        s.add(x + t)
            if n == maxlen:
                continue
            for (pp, a), lst in by.items():
                if pp != p:
                    continue
                for (u, q) in lst:
                    s = nxt.setdefault((w + a, q), set())
                    for x in outs:
                        s.add(x + u)
        frontier = nxt
    return {w: frozenset(s) for w, s in out.items() if s}

def is_gst(tr):
    _, _, edges, _ = tr
    ends = {}
    for (p, a, u, q) in edges:
        ends.setdefault((p, a), set()).add(q)
    return all(len(v) == 1 for v in ends.values())

def lcp(strs):
    strs = list(strs)
    if not strs:
        return ""
    s = min(strs)
    t = max(strs)
    i = 0
    while i < len(s) and s[i] == t[i]:
        i += 1
    return s[:i]

def shift_to_gst(tr, strategy="lcp", reading="copy", max_new=200):
    """Output-shifting construction of appcw-ms pp. 171-172.

    reading = 'copy': new state r receives copies of the out-edges of each q_e
    (the q_e and their other in-edges are untouched).
    reading = 'replace': the out-edges of each q_e are removed ('replacing
    each edge (q_e, b:w, s)'), and terminal outputs of q_e are removed too.
    Returns (transducer, new_states_created, terminated).
    """
    init, I, edges, T = tr
    edges = set(edges)
    T = {q: set(v) for q, v in T.items()}
    nxt_state = 1 + max([init] + [p for (p, _, _, _) in edges] + [q for (_, _, _, q) in edges] + list(T))
    created = 0
    while True:
        groups = {}
        for e in edges:
            groups.setdefault((e[0], e[1]), []).append(e)
        bad = [k for k, v in groups.items() if len({e[3] for e in v}) > 1]
        if not bad:
            return (init, I, edges, T), created, True
        if created >= max_new:
            return (init, I, edges, T), created, False
        p, a = min(bad)
        Epa = groups[(p, a)]
        L = {(u, q) for (_, _, u, q) in Epa}
        if strategy == "eps":
            c = ""
        else:
            c = lcp(u for (u, _) in L)
        M = {c}
        N = {(u[len(c):], q) for (u, q) in L}
        r = nxt_state
        nxt_state += 1
        created += 1
        for e in Epa:
            edges.discard(e)
        for v in M:
            edges.add((p, a, v, r))
        qs = {q for (_, q) in N}
        for (x, q) in N:
            for (pp, b, w, s) in list(edges):
                if pp == q:
                    edges.add((r, b, x + w, s))
            if q in T:
                T.setdefault(r, set()).update(x + t for t in T[q])
        if reading == "replace":
            for q in qs:
                for e in [e for e in edges if e[0] == q]:
                    edges.discard(e)
                T.pop(q, None)

def random_acyclic(nstates, alpha, outalpha, nedges, maxout=2, nterm=2):
    edges = set()
    for _ in range(nedges):
        p = random.randrange(nstates - 1)
        q = random.randrange(p + 1, nstates)
        a = random.choice(alpha)
        u = "".join(random.choice(outalpha) for _ in range(random.randint(0, maxout)))
        edges.add((p, a, u, q))
    T = {}
    for q in random.sample(range(1, nstates), min(nterm, nstates - 1)):
        T[q] = {"".join(random.choice(outalpha) for _ in range(random.randint(0, 1)))}
    return (0, {""}, edges, T)

def section_a():
    print("== (a) output-shifting construction (pp. 171-172) ==")
    stats = {}
    first_bad = {}
    trials = 3000
    for t in range(trials):
        n = random.randint(3, 7)
        tr = random_acyclic(n, "ab", "xy", random.randint(2, 12))
        ref = relation(tr, n)
        for strategy in ("eps", "lcp"):
            for reading in ("copy", "replace"):
                g, made, ok = shift_to_gst(tr, strategy, reading)
                key = (strategy, reading)
                st = stats.setdefault(key, [0, 0, 0, 0])
                st[0] += 1
                st[1] += ok
                st[2] += ok and is_gst(g)
                same = relation(g, n) == ref
                st[3] += same
                if not same and key not in first_bad:
                    first_bad[key] = (tr, ref, relation(g, n))
    for key, st in sorted(stats.items()):
        print("strategy=%s reading=%s: instances %d, terminated %d, GST %d, relation preserved %d"
              % (key + tuple(st)))
    for key, (tr, ref, got) in sorted(first_bad.items()):
        # find a small witness: shrink by trying fewer edges
        print("first disagreement for", key, ":", sorted(tr[2]), "T", tr[3])
        diff = {w for w in set(ref) | set(got) if ref.get(w) != got.get(w)}
        w = min(diff, key=lambda s: (len(s), s))
        print("   input", repr(w), "expected", sorted(ref.get(w, ())), "got", sorted(got.get(w, ())))
    # minimal hand witness for the replacing reading: q has a second in-edge
    tr = (0, {""}, {(0, "a", "x", 1), (0, "a", "y", 2), (0, "b", "", 1), (1, "a", "", 3), (2, "a", "", 3)}, {3: {""}})
    ref = relation(tr, 3)
    g, _, _ = shift_to_gst(tr, "lcp", "replace")
    g2, _, _ = shift_to_gst(tr, "lcp", "copy")
    print("hand witness (state 1 also entered on b):", "reference", sorted((w, sorted(v)) for w, v in ref.items()))
    print("   replacing reading", sorted((w, sorted(v)) for w, v in relation(g, 3).items()))
    print("   copying reading  ", sorted((w, sorted(v)) for w, v in relation(g2, 3).items()), "GST", is_gst(g2))
    # non-termination on an infinite transduction a^n -> {b^n, c^n}
    tr = (0, {""}, {(0, "a", "b", 1), (1, "a", "b", 1), (0, "a", "c", 2), (2, "a", "c", 2)}, {1: {""}, 2: {""}})
    for cap in (10, 50, 200):
        g, made, ok = shift_to_gst(tr, "lcp", "copy", max_new=cap)
        print("cyclic a^n -> {b^n, c^n}: cap %d new states, terminated %s, created %d" % (cap, ok, made))

# ---------------------------------------------------------------------------
# (b) GST = sequential transduction followed by a finite substitution (p. 171)
# ---------------------------------------------------------------------------

def gst_to_seq_subst(tr):
    """Sequential transducer over fresh output symbols + finite substitution."""
    init, I, edges, T = tr
    sym = {}
    def name(S):
        S = frozenset(S)
        if S not in sym:
            sym[S] = "<%d>" % len(sym)
        return sym[S]
    seq_edges = {}
    outsets = {}
    for (p, a, u, q) in edges:
        outsets.setdefault((p, a, q), set()).add(u)
    for (p, a, q), S in outsets.items():
        seq_edges[(p, a)] = (name(S), q)
    seq = (init, name(I), seq_edges, {q: name(S) for q, S in T.items()})
    subst = {v: set(k) for k, v in sym.items()}
    return seq, subst

def run_seq_subst(seq, subst, w):
    init, iout, E, T = seq
    p = init
    toks = [iout]
    for a in w:
        if (p, a) not in E:
            return frozenset()
        o, p = E[(p, a)]
        toks.append(o)
    if p not in T:
        return frozenset()
    toks.append(T[p])
    res = {""}
    for tk in toks:
        res = {x + y for x in res for y in subst[tk]}
    return frozenset(res)

def seq_subst_to_gst(seq, subst):
    init, iout, E, T = seq
    edges = set()
    for (p, a), (o, q) in E.items():
        for u in subst[o]:
            edges.add((p, a, u, q))
    return (init, set(subst[iout]), edges, {q: set(subst[o]) for q, o in T.items()})

def random_gst(nstates, alpha, outalpha):
    edges = set()
    for p in range(nstates):
        for a in alpha:
            if random.random() < 0.7:
                q = random.randrange(nstates)
                for _ in range(random.randint(1, 2)):
                    u = "".join(random.choice(outalpha) for _ in range(random.randint(0, 2)))
                    edges.add((p, a, u, q))
    T = {}
    for q in range(nstates):
        if random.random() < 0.5:
            T[q] = {"".join(random.choice(outalpha) for _ in range(random.randint(0, 1))) for _ in range(random.randint(1, 2))}
    I = {"".join(random.choice(outalpha) for _ in range(random.randint(0, 1))) for _ in range(random.randint(1, 2))}
    return (0, I, edges, T)

def section_b():
    print("== (b) GST <-> sequential then finite substitution (p. 171) ==")
    ok1 = ok2 = n = 0
    for _ in range(500):
        tr = random_gst(random.randint(1, 4), "ab", "xy")
        assert is_gst(tr)
        ref = relation(tr, 6)
        seq, subst = gst_to_seq_subst(tr)
        got = {w: run_seq_subst(seq, subst, w) for w in words("ab", 6)}
        got = {w: s for w, s in got.items() if s}
        ok1 += got == ref
        back = seq_subst_to_gst(seq, subst)
        ok2 += is_gst(back) and relation(back, 6) == ref
        n += 1
    print("random GSTs %d (<= 4 states, inputs over {a,b} of length <= 6): GST -> seq o subst agrees %d; back to GST agrees %d" % (n, ok1, ok2))

# ---------------------------------------------------------------------------
# (c) Bimachines (pp. 181-184)
# ---------------------------------------------------------------------------

class Bimachine:
    """Left DFA (l0, ld), right DFA (r0, rd) over A, partial; gamma partial."""
    def __init__(self, l0, ld, r0, rd, gamma):
        self.l0, self.ld, self.r0, self.rd, self.gamma = l0, ld, r0, rd, gamma

    def contexts(self, u):
        n = len(u)
        L = [self.l0]
        for a in u:
            nx = self.ld.get((L[-1], a))
            if nx is None:
                return None
            L.append(nx)
        R = [None] * (n + 1)
        R[n] = self.r0
        for i in range(n, 0, -1):
            nx = self.rd.get((R[i], u[i - 1]))
            if nx is None:
                return None
            R[i - 1] = nx
        return L, R

    def run(self, u):
        c = self.contexts(u)
        if c is None:
            return None
        L, R = c
        out = []
        for i in range(1, len(u) + 1):
            g = self.gamma.get((L[i - 1], u[i - 1], R[i]))
            if g is None:
                return None
            out.append(g)
        return "".join(out)

    def applies(self, u):
        """Positions (1-based) where the bimachine applies (gamma undefined or != letter)."""
        c = self.contexts(u)
        if c is None:
            return None
        L, R = c
        return {i for i in range(1, len(u) + 1)
                if self.gamma.get((L[i - 1], u[i - 1], R[i])) != u[i - 1]}

def suffix_dfa(alpha, pats):
    """Complete DFA recognising A* pats (subset construction over a trie-NFA)."""
    pats = set(pats)
    pref = {""}
    for p in pats:
        for i in range(len(p) + 1):
            pref.add(p[:i])
    # NFA states = prefixes; state set = set of prefixes active (including "")
    start = frozenset({""})
    trans = {}
    todo = [start]
    seen = {start}
    while todo:
        S = todo.pop()
        for a in alpha:
            T = {""}
            for s in S:
                if s + a in pref:
                    T.add(s + a)
            T = frozenset(T)
            trans[(S, a)] = T
            if T not in seen:
                seen.add(T)
                todo.append(T)
    final = {S for S in seen if any(s in pats for s in S)}
    return start, trans, final

def rule(alpha, Lpats, Rpats_mirror, mapping):
    """Bimachine with the conventions of p. 183: contexts A*L and A*R (R given
    mirrored, read right to left), table depends only on terminal-ness."""
    l0, ld, lf = suffix_dfa(alpha, Lpats)
    r0, rd, rf = suffix_dfa(alpha, Rpats_mirror)
    lstates = {l0} | set(ld.values())
    rstates = {r0} | set(rd.values())
    gamma = {}
    for p in lstates:
        for a in alpha:
            for q in rstates:
                if p in lf and q in rf and a in mapping:
                    gamma[(p, a, q)] = mapping[a]
                else:
                    gamma[(p, a, q)] = a
    bm = Bimachine(l0, ld, r0, rd, gamma)
    bm.I = set(mapping)
    bm.Lp, bm.Rp = set(Lpats), set(Rpats_mirror)
    return bm

def product(b1, b2, alpha):
    """Commutative product: automata by the product construction, gamma from
    whichever factor applies, copy if neither does.  Returns None if some
    reachable context makes both apply."""
    l0 = (b1.l0, b2.l0)
    ld = {}
    todo, seen = [l0], {l0}
    while todo:
        s = todo.pop()
        for a in alpha:
            x, y = b1.ld.get((s[0], a)), b2.ld.get((s[1], a))
            if x is None or y is None:
                continue
            t = (x, y)
            ld[(s, a)] = t
            if t not in seen:
                seen.add(t); todo.append(t)
    lst = seen
    r0 = (b1.r0, b2.r0)
    rd = {}
    todo, seen = [r0], {r0}
    while todo:
        s = todo.pop()
        for a in alpha:
            x, y = b1.rd.get((s[0], a)), b2.rd.get((s[1], a))
            if x is None or y is None:
                continue
            t = (x, y)
            rd[(s, a)] = t
            if t not in seen:
                seen.add(t); todo.append(t)
    rst = seen
    gamma = {}
    for p in lst:
        for a in alpha:
            for q in rst:
                g1 = b1.gamma.get((p[0], a, q[0]))
                g2 = b2.gamma.get((p[1], a, q[1]))
                ap1, ap2 = g1 != a, g2 != a
                if ap1 and ap2:
                    return None
                gamma[(p, a, q)] = g1 if ap1 else (g2 if ap2 else a)
    return Bimachine(l0, ld, r0, rd, gamma)

def identity_bimachine(alpha):
    return Bimachine(0, {(0, a): 0 for a in alpha}, 0, {(0, a): 0 for a in alpha},
                     {(0, a, 0): a for a in alpha})

def compile_bimachine(bm, alpha):
    """Transducer on pairs (left state, right state): unambiguous, input
    synchronous.  Returns (inits, edges, finals) with edges (s, a, out, t)."""
    lst = {bm.l0} | set(bm.ld.values()) | {k[0] for k in bm.ld}
    rst = {bm.r0} | set(bm.rd.values()) | {k[0] for k in bm.rd}
    edges = set()
    for p in lst:
        for a in alpha:
            p2 = bm.ld.get((p, a))
            if p2 is None:
                continue
            for r in rst:  # r = right state at the boundary after this letter
                r_prev = bm.rd.get((r, a))
                if r_prev is None:
                    continue
                g = bm.gamma.get((p, a, r))
                if g is None:
                    continue
                edges.add(((p, r_prev), a, g, (p2, r)))
    inits = {(bm.l0, r) for r in rst}
    finals = {(p, bm.r0) for p in lst}
    return inits, edges, finals

def run_nfa_transducer(tdr, u):
    inits, edges, finals = tdr
    by = {}
    for (s, a, o, t) in edges:
        by.setdefault((s, a), []).append((o, t))
    cur = [(s, "") for s in inits]
    for a in u:
        cur = [(t, x + o) for (s, x) in cur for (o, t) in by.get((s, a), [])]
    res = [x for (s, x) in cur if s in finals]
    return res

def random_rule(alpha, outs):
    Lp = {"".join(random.choice(alpha) for _ in range(random.randint(1, 2))) for _ in range(random.randint(1, 2))}
    Rp = {"".join(random.choice(alpha) for _ in range(random.randint(1, 2))) for _ in range(random.randint(1, 2))}
    I = random.sample(alpha, random.randint(1, 2))
    mapping = {a: random.choice([o for o in outs if o != a]) for a in I}
    return rule(alpha, Lp, Rp, mapping)

def suffix_comparable(P, Q):
    return any(p.endswith(q) or q.endswith(p) for p in P for q in Q)

def section_c():
    print("== (c) bimachines: product, criterion, compilation (pp. 181-184) ==")
    alpha = "abc"
    outs = ["a", "b", "c", "", "aa", "x"]
    maxlen = 7
    allw = list(words(alpha, maxlen))
    n_pairs = crit_ok = prod_ok = comm_ok = assoc_n = assoc_ok = ident_ok = comp_ok = 0
    defined = 0
    shortest_conflict = None
    rules = [random_rule(alpha, outs) for _ in range(60)]
    for b1, b2 in itertools.combinations(rules, 2):
        n_pairs += 1
        conflict = None
        for u in allw:
            a1, a2 = b1.applies(u), b2.applies(u)
            if a1 & a2:
                conflict = u
                break
        # criterion of p. 183-184 and its suffix-comparability reduction
        crit_conflict = (suffix_comparable(b1.Lp, b2.Lp) and suffix_comparable(b1.Rp, b2.Rp)
                         and bool(b1.I & b2.I))
        crit_ok += (conflict is not None) == crit_conflict
        if conflict is not None and (shortest_conflict is None or len(conflict) < len(shortest_conflict[0])):
            shortest_conflict = (conflict, sorted(b1.Lp), sorted(b1.Rp), sorted(b1.I), sorted(b2.Lp), sorted(b2.Rp), sorted(b2.I))
        p12 = product(b1, b2, alpha)
        p21 = product(b2, b1, alpha)
        if conflict is None:
            defined += 1
            good = p12 is not None and p21 is not None
            if good:
                for u in allw:
                    o1, o2 = b1.run(u), b2.run(u)
                    ap1, ap2 = b1.applies(u), b2.applies(u)
                    # expected: letterwise output of whichever applies
                    exp = []
                    c1, c2 = b1.contexts(u), b2.contexts(u)
                    for i in range(1, len(u) + 1):
                        if i in ap1:
                            exp.append(b1.gamma[(c1[0][i - 1], u[i - 1], c1[1][i])])
                        elif i in ap2:
                            exp.append(b2.gamma[(c2[0][i - 1], u[i - 1], c2[1][i])])
                        else:
                            exp.append(u[i - 1])
                    exp = "".join(exp)
                    if p12.run(u) != exp:
                        good = False
                        break
                    if p21.run(u) != exp:
                        good = False
                        break
            prod_ok += good
            comm_ok += good and all(p12.run(u) == p21.run(u) for u in allw)
            idp = product(p12, identity_bimachine(alpha), alpha)
            ident_ok += idp is not None and all(idp.run(u) == p12.run(u) for u in allw)
    print("rule pairs %d (random rules over {a,b,c}, contexts of length <= 2), conflict search over all %d inputs of length <= %d"
          % (n_pairs, len(allw), maxlen))
    print("criterion (contexts suffix-comparable on both sides and I1 n I2 nonempty) agrees with brute-force conflict search: %d / %d" % (crit_ok, n_pairs))
    print("pairs with a defined product: %d; product equals position-wise 'whichever applies': %d; commutative: %d; identity neutral: %d"
          % (defined, prod_ok, comm_ok, ident_ok))
    if shortest_conflict:
        print("shortest conflict found:", shortest_conflict)
    # associativity on defined triples
    trip = 0
    for b1, b2, b3 in itertools.combinations(rules[:30], 3):
        p12 = product(b1, b2, alpha)
        p23 = product(b2, b3, alpha)
        if p12 is None or p23 is None or product(b1, b3, alpha) is None:
            continue
        x = product(p12, b3, alpha)
        y = product(b1, p23, alpha)
        trip += 1
        assoc_ok += x is not None and y is not None and all(x.run(u) == y.run(u) for u in allw if len(u) <= 6)
    print("pairwise-defined triples %d; (b1.b2).b3 and b1.(b2.b3) both defined and equal on all inputs of length <= 6: %d" % (trip, assoc_ok))
    # compilation to a transducer on the Cartesian product of states
    nb = 0
    for bm in rules[:20] + [p for p in (product(x, y, alpha) for x, y in itertools.combinations(rules[:20], 2)) if p is not None][:20]:
        tdr = compile_bimachine(bm, alpha)
        ok = True
        for u in allw:
            res = run_nfa_transducer(tdr, u)
            ref = bm.run(u)
            if (ref is None and res) or (ref is not None and res != [ref]):
                ok = False
                break
        comp_ok += ok
        nb += 1
    print("compiled bimachines %d: transducer on (left state, right state) has exactly one successful path per input, with the bimachine's output, on all inputs of length <= %d: %d" % (nb, maxlen, comp_ok))

# ---------------------------------------------------------------------------
# (d) aligned intersection vs relational intersection (p. 180)
# ---------------------------------------------------------------------------

def section_d():
    print("== (d) intersection over X* vs intersection of relations (p. 180) ==")
    # two one-path transducers over X = {(a:eps), (eps:b)}
    t1 = [("a", ""), ("", "b")]
    t2 = [("", "b"), ("a", "")]
    rel = lambda t: ("".join(x for x, _ in t), "".join(y for _, y in t))
    print("T1 path", t1, "realises", rel(t1), "; T2 path", t2, "realises", rel(t2))
    print("relations intersect in", {rel(t1)} & {rel(t2)}, "; X*-languages intersect in", {tuple(t1)} & {tuple(t2)})
    # R1 = {(a^n b^m, c^n)}, R2 = {(a^n b^m, c^m)}; both rational; intersection domain a^n b^n
    K = 8
    R1 = {("a" * n + "b" * m, "c" * n) for n in range(K) for m in range(K)}
    R2 = {("a" * n + "b" * m, "c" * m) for n in range(K) for m in range(K)}
    dom = sorted({x for x, _ in R1 & R2}, key=len)
    print("R1 n R2 domain (n, m < %d):" % K, dom == ["a" * n + "b" * n for n in range(K)])

# ---------------------------------------------------------------------------
# (e) Zipf derivations (pp. 160-161)
# ---------------------------------------------------------------------------

def section_e():
    print("== (e) Zipf law consequences (pp. 160-161) ==")
    n1 = 10 ** 6
    for a in (0.8, 1.0, 1.25):
        # tokens with count in [n, n+1): ranks r with n <= n1 / r^a < n+1
        for n in (1, 10, 100):
            exact = sum(1 for r in range(1, int((n1 / n) ** (1 / a)) + 2) if n <= n1 / r ** a < n + 1)
            formula = (n1 / n) ** (1 / a) - (n1 / (n + 1)) ** (1 / a)
            print("a=%.2f n=%d: ranks with n <= n_r < n+1: %d; (3.1.2): %.1f; n1/n^2: %.1f"
                  % (a, n, exact, formula, n1 / n ** 2))
    for R in (10 ** 3, 10 ** 5):
        H = sum(1 / r for r in range(1, R + 1))
        print("a=1, R=%d: N/n1 = H_R = %.4f; ln R = %.4f; ln R + Euler gamma = %.4f" % (R, H, math.log(R), math.log(R) + 0.5772156649))

# ---------------------------------------------------------------------------
# (f) lemma-difference codes and output-aware minimisation (pp. 164-165)
# ---------------------------------------------------------------------------

DICT = """walk walk V:inf
walks walk V:3s
walked walk V:past
walking walk V:G
talk talk V:inf
talks talk V:3s
talked talk V:past
talking talk V:G
bake bake V:inf
bakes bake V:3s
baked bake V:past
baking bake V:G
rake rake V:inf
rake rake N:s
rakes rake V:3s
rakes rake N:p
raked rake V:past
raking rake V:G
stop stop V:inf
stops stop V:3s
stopped stop V:past
stopping stop V:G
stop stop N:s
shop shop V:inf
shop shop N:s
shopping shop V:G
shopped shop V:past
dim dim A
dimmer dim A:C
slim slim A
slimmer slim A:C
grim grim A
grimmer grim A:C""".split("\n")

def code(form, lemma, tag):
    k = 0
    while k < min(len(form), len(lemma)) and form[k] == lemma[k]:
        k += 1
    return "%d%s.%s" % (len(form) - k, lemma[k:], tag)

def decode(form, c):
    i = 0
    while c[i].isdigit():
        i += 1
    k = int(c[:i])
    rest, tag = c[i:].split(".", 1)
    return form[:len(form) - k] + rest, tag

def minimise(states, trans, final_out, alpha):
    """Moore partition refinement; initial classes by terminal output."""
    cls = {s: final_out.get(s) for s in states}
    while True:
        sig = {s: (cls[s], tuple(cls.get(trans.get((s, a))) if (s, a) in trans else None for a in alpha)) for s in states}
        ids = {}
        new = {s: ids.setdefault(sig[s], len(ids)) for s in states}
        if len(set(new.values())) == len(set(cls.values())):
            return new
        cls = new

def section_f():
    print("== (f) lemma-difference output code and output-aware DAWG minimisation (pp. 164-165) ==")
    entries = [l.split(" ", 2) for l in DICT]
    forms = {}
    for f, lem, tag in entries:
        forms.setdefault(f, set()).add(code(f, lem, tag))
    # decoding recovers every entry
    ok = all((lem, tag) == decode(f, code(f, lem, tag)) for f, lem, tag in entries)
    print("invented dictionary: %d entries, %d forms; code decodes to (lemma, tag) for every entry: %s" % (len(entries), len(forms), ok))
    outs = {f: "|".join(sorted(c)) for f, c in forms.items()}
    print("distinct (lemma, tag) outputs: %d; distinct terminal output strings under the code: %d"
          % (len({(l, t) for _, l, t in entries}), len(set(outs.values()))))
    # trie
    alpha = sorted({ch for f in forms for ch in f})
    trans, states, fin = {}, {""}, {}
    for f in forms:
        for i in range(len(f)):
            trans[(f[:i], f[i])] = f[:i + 1]
            states.add(f[:i + 1])
        fin[f] = outs[f]
    m = minimise(states, trans, fin, alpha)
    print("trie states %d; minimal automaton with terminal outputs: %d states" % (len(states), len(set(m.values()))))
    # lookup through the quotient automaton
    qtrans = {(m[s], a): m[t] for (s, a), t in trans.items()}
    qfin = {m[s]: o for s, o in fin.items()}
    ok = True
    for f in forms:
        s = m[""]
        for ch in f:
            s = qtrans[(s, ch)]
        got = {decode(f, c) for c in qfin[s].split("|")}
        ok &= got == {(l, t) for g, l, t in entries if g == f}
    print("lookup through the minimal automaton returns exactly the dictionary's (lemma, tag) set for every form: %s" % ok)
    # ignoring outputs when merging terminals is unsound
    blind = minimise(states, trans, {s: True for s in fin}, alpha)
    qtrans = {(blind[s], a): blind[t] for (s, a), t in trans.items()}
    clash = {}
    for f in forms:
        s = blind[""]
        for ch in f:
            s = qtrans[(s, ch)]
        clash.setdefault(s, set()).add(outs[f])
    bad = sum(1 for v in clash.values() if len(v) > 1)
    print("output-blind minimisation: %d states; terminal states forced to carry >1 distinct output: %d" % (len(set(blind.values())), bad))
    # the same with lemmas spelled out in full (no code)
    full = {f: "|".join(sorted(l + "." + t for g, l, t in entries if g == f)) for f in forms}
    mf = minimise(states, trans, full, alpha)
    print("same trie with full lemma.tag outputs: %d distinct outputs, %d states after minimisation" % (len(set(full.values())), len(set(mf.values()))))

# ---------------------------------------------------------------------------
# (g) tokenizer automaton of Fig. 3.2 (pp. 159-160)
# ---------------------------------------------------------------------------

def section_g():
    print("== (g) two-state tokenizer (pp. 159-160) ==")
    A, D = "ab", " ."
    def tokens_def(t):
        out, cur = [], ""
        for ch in t:
            if ch in A:
                cur += ch
            else:
                if cur:
                    out.append(cur)
                cur = ""
        if cur:
            out.append(cur)
        return out
    def tokens_aut(t, flush):
        out, state, cur = [], 0, ""
        for ch in t:
            if ch in A:
                state, cur = 1, cur + ch
            else:
                if state == 1:
                    out.append(cur)
                state, cur = 0, ""
        if flush and state == 1:
            out.append(cur)
        return out
    tot = dis = dis_flush = 0
    first = None
    only_end = True
    for t in words(A + D, 8):
        tot += 1
        d = tokens_def(t)
        if tokens_aut(t, False) != d:
            dis += 1
            only_end &= bool(t) and t[-1] in A
            if first is None:
                first = t
        dis_flush += tokens_aut(t, True) != d
    print("texts over {a,b,' ','.'} of length <= 8: %d; register-on-1->0 disagrees with maximal letter factors on %d (shortest %r); all of them end in a letter: %s; with an end-of-text flush: %d disagreements"
          % (tot, dis, first, only_end, dis_flush))

if __name__ == "__main__":
    for f in (section_a, section_b, section_c, section_d, section_e, section_f, section_g):
        f()
        sys.stdout.flush()
