"""Executable witnesses for Lothaire III (appcw-ms) ch. 4, weighted transducers.

Standard library only, exact arithmetic. Run: python3 -I wfst.py > wfst.out
Every brute force below sums path weights straight from equation 4.1.1
(manuscript p. 201) or composes relations straight from 4.2.1 (p. 202).
Labels: '' is epsilon. A machine is a dict with keys init {q: w},
final {q: w}, edges [(p, i, o, w, n)]. Automata use i == o.
"""
import itertools
import math
import random
from collections import defaultdict, deque
from fractions import Fraction

INF = float("inf")


class SR:
    def __init__(self, name, plus, times, zero, one, ldiv=None):
        self.name, self.plus, self.times, self.zero, self.one = name, plus, times, zero, one
        self.ldiv = ldiv  # ldiv(x, y) = x^{-1} (x) y

    def sum(self, xs):
        acc = self.zero
        for x in xs:
            acc = self.plus(acc, x)
        return acc


COUNT = SR("counting", lambda a, b: a + b, lambda a, b: a * b, 0, 1)
PROB = SR("probability", lambda a, b: a + b, lambda a, b: a * b, Fraction(0), Fraction(1),
          lambda x, y: y / x)
TROP = SR("tropical", min, lambda a, b: a + b, INF, 0, lambda x, y: y - x)
MAXT = SR("max-times", max, lambda a, b: a * b, Fraction(0), Fraction(1), lambda x, y: y / x)


# ---------------------------------------------------------------- relations
def relation(T, sr, maxlen=None):
    """(x, y) -> weight by enumerating accepting paths (4.1.1).
    maxlen bounds the number of transitions (needed only for cyclic machines)."""
    out = defaultdict(lambda: sr.zero)
    adj = defaultdict(list)
    for e in T["edges"]:
        adj[e[0]].append(e)
    stack = [(q, "", "", w, 0) for q, w in T["init"].items()]
    while stack:
        q, x, y, w, k = stack.pop()
        if q in T["final"]:
            out[(x, y)] = sr.plus(out[(x, y)], sr.times(w, T["final"][q]))
        if maxlen is not None and k >= maxlen:
            continue
        for (_, i, o, we, n) in adj[q]:
            stack.append((n, x + i, y + o, sr.times(w, we), k + 1))
    return {k: v for k, v in out.items() if v != sr.zero}


def compose_def(R1, R2, sr):
    """4.2.1 on finite relations."""
    by_z = defaultdict(list)
    for (z, y), w in R2.items():
        by_z[z].append((y, w))
    out = defaultdict(lambda: sr.zero)
    for (x, z), w1 in R1.items():
        for y, w2 in by_z.get(z, []):
            out[(x, y)] = sr.plus(out[(x, y)], sr.times(w1, w2))
    return {k: v for k, v in out.items() if v != sr.zero}


def compose_free(T1, T2, sr):
    """Weighted-Composition, epsilon-free pseudo-code of p. 202 (labels are matched
    literally, so it can also be applied to relabelled machines)."""
    Q = set()
    S = deque()
    for q1 in T1["init"]:
        for q2 in T2["init"]:
            Q.add((q1, q2)); S.append((q1, q2))
    E1, E2 = defaultdict(list), defaultdict(list)
    for e in T1["edges"]:
        E1[e[0]].append(e)
    for e in T2["edges"]:
        E2[e[0]].append(e)
    init, final, edges = {}, {}, []
    while S:
        q1, q2 = S.popleft()
        if q1 in T1["init"] and q2 in T2["init"]:
            init[(q1, q2)] = sr.times(T1["init"][q1], T2["init"][q2])
        if q1 in T1["final"] and q2 in T2["final"]:
            final[(q1, q2)] = sr.times(T1["final"][q1], T2["final"][q2])
        for e1 in E1[q1]:
            for e2 in E2[q2]:
                if e1[2] == e2[1]:
                    nxt = (e1[4], e2[4])
                    if nxt not in Q:
                        Q.add(nxt); S.append(nxt)
                    edges.append(((q1, q2), e1[1], e2[2], sr.times(e1[3], e2[3]), nxt))
    return {"init": init, "final": final, "edges": edges}


def compose_naive(T1, T2, sr):
    """The 'straightforward generalisation' of p. 203-204: each machine may move
    alone on an epsilon (T1 on an epsilon output, T2 on an epsilon input), or
    both jointly when the labels match (including epsilon = epsilon)."""
    E1, E2 = defaultdict(list), defaultdict(list)
    for e in T1["edges"]:
        E1[e[0]].append(e)
    for e in T2["edges"]:
        E2[e[0]].append(e)
    Q = set((a, b) for a in T1["init"] for b in T2["init"])
    S = deque(Q)
    init = {(a, b): sr.times(T1["init"][a], T2["init"][b]) for (a, b) in Q}
    final, edges = {}, []
    while S:
        q1, q2 = S.popleft()
        if q1 in T1["final"] and q2 in T2["final"]:
            final[(q1, q2)] = sr.times(T1["final"][q1], T2["final"][q2])
        moves = []
        for e1 in E1[q1]:
            for e2 in E2[q2]:
                if e1[2] == e2[1]:
                    moves.append((e1[1], e2[2], sr.times(e1[3], e2[3]), (e1[4], e2[4])))
        for e1 in E1[q1]:
            if e1[2] == "":
                moves.append((e1[1], "", e1[3], (e1[4], q2)))
        for e2 in E2[q2]:
            if e2[1] == "":
                moves.append(("", e2[2], e2[3], (q1, e2[4])))
        for (i, o, w, nxt) in moves:
            if nxt not in Q:
                Q.add(nxt); S.append(nxt)
            edges.append(((q1, q2), i, o, w, nxt))
    return {"init": init, "final": final, "edges": edges}


def filter_machine(symbols, sr):
    """Figure 4.3 (p. 205) as rendered: states 0, 1, 2, all final with weight 1."""
    one = sr.one
    E = [(0, "E2", "E1", one, 0), (0, "E1", "E1", one, 1), (1, "E1", "E1", one, 1),
         (0, "E2", "E2", one, 2), (2, "E2", "E2", one, 2)]
    for x in symbols:
        E += [(0, x, x, one, 0), (1, x, x, one, 0), (2, x, x, one, 0)]
    return {"init": {0: one}, "final": {0: one, 1: one, 2: one}, "edges": E}


def relabel(T1, T2, sr, self_loops):
    S1 = {"init": T1["init"], "final": T1["final"],
          "edges": [(p, i, o if o else "E2", w, n) for (p, i, o, w, n) in T1["edges"]]}
    S2 = {"init": T2["init"], "final": T2["final"],
          "edges": [(p, i if i else "E1", o, w, n) for (p, i, o, w, n) in T2["edges"]]}
    if self_loops:
        st1 = states(T1)
        st2 = states(T2)
        S1["edges"] = S1["edges"] + [(q, "", "E1", sr.one, q) for q in st1]
        S2["edges"] = S2["edges"] + [(q, "E2", "", sr.one, q) for q in st2]
    return S1, S2


def states(T):
    s = set(T["init"]) | set(T["final"])
    for (p, _, _, _, n) in T["edges"]:
        s.add(p); s.add(n)
    return s


def compose_filtered(T1, T2, sr, symbols, self_loops):
    S1, S2 = relabel(T1, T2, sr, self_loops)
    return compose_free(compose_free(S1, filter_machine(symbols, sr), sr), S2, sr)


def rand_transducer(rng, n, m, alph, eps, acyclic, wmax=3):
    edges = set()
    labels = alph + ([""] if eps else [])
    tries = 0
    while len(edges) < m and tries < 50 * m:
        tries += 1
        p = rng.randrange(n)
        q = rng.randrange(p + 1, n + 1) if acyclic else rng.randrange(n)
        if acyclic and q >= n:
            continue
        edges.add((p, rng.choice(labels), rng.choice(labels), rng.randint(1, wmax), q))
    fin = {q: rng.randint(1, wmax) for q in rng.sample(range(n), rng.randint(1, n))}
    return {"init": {0: rng.randint(1, wmax)}, "final": fin, "edges": sorted(edges)}


# ---------------------------------------------------------------- (a), (b)
def part_a(rng):
    print("== (a) epsilon-free composition, pseudo-code p. 202 vs definition 4.2.1")
    F = Fraction
    T1 = {"init": {0: F(1)}, "final": {3: F(7, 10)}, "edges": [
        (0, "a", "b", F(1, 10), 1), (1, "a", "b", F(2, 10), 0), (1, "b", "b", F(3, 10), 2),
        (2, "a", "b", F(5, 10), 3), (1, "b", "b", F(4, 10), 3), (3, "a", "a", F(6, 10), 3)]}
    T2 = {"init": {0: F(1)}, "final": {3: F(6, 10)}, "edges": [
        (0, "b", "b", F(1, 10), 1), (1, "b", "a", F(2, 10), 1), (1, "a", "b", F(3, 10), 2),
        (2, "b", "a", F(5, 10), 3), (1, "a", "b", F(4, 10), 3)]}
    C = compose_free(T1, T2, PROB)
    printed = {((0, 0), "a", "b", F(1, 100), (1, 1)), ((1, 1), "a", "a", F(4, 100), (0, 1)),
               ((0, 1), "a", "a", F(2, 100), (1, 1)), ((1, 1), "b", "a", F(6, 100), (2, 1)),
               ((1, 1), "b", "a", F(8, 100), (3, 1)), ((2, 1), "a", "a", F(1, 10), (3, 1)),
               ((3, 1), "a", "b", F(18, 100), (3, 2)), ((3, 1), "a", "b", F(24, 100), (3, 3))}
    print("Figure 4.1(c): computed edges == rendered edges:", set(C["edges"]) == printed,
          "| final", C["final"] == {(3, 3): F(42, 100)}, "| states", len(states(C)))
    L = 7
    ok = all(relation(C, PROB, L)[k] == v
             for k, v in compose_def(relation(T1, PROB, L), relation(T2, PROB, L), PROB).items())
    print("Figure 4.1: composite relation == 4.2.1 on all inputs of length <=", L, ":", ok)
    bad = n_inst = 0
    for _ in range(3000):
        A = rand_transducer(rng, rng.randint(1, 4), rng.randint(1, 8), ["a", "b"], False, False)
        B = rand_transducer(rng, rng.randint(1, 4), rng.randint(1, 8), ["a", "b"], False, False)
        L = 5
        want = compose_def(relation(A, COUNT, L), relation(B, COUNT, L), COUNT)
        got = relation(compose_free(A, B, COUNT), COUNT, L)
        n_inst += 1
        if want != got:
            bad += 1
    print(f"random cyclic epsilon-free transducers, counting semiring, |x| <= 5: "
          f"{bad} disagreements in {n_inst} instances")


def part_b(rng):
    print("== (b) composition with epsilons: naive, filter as printed, filter with self-loops")
    one = 1
    T1 = {"init": {0: one}, "final": {4: one}, "edges": [
        (0, "a", "a", one, 1), (1, "b", "", one, 2), (2, "c", "", one, 3), (3, "d", "d", one, 4)]}
    T2 = {"init": {0: one}, "final": {3: one}, "edges": [
        (0, "a", "d", one, 1), (1, "", "e", one, 2), (2, "d", "a", one, 3)]}
    want = compose_def(relation(T1, COUNT), relation(T2, COUNT), COUNT)
    print("Figure 4.2 machines (fourth/fifth states of the upper machine read as 3, 4):")
    print("  definition 4.2.1:", want)
    print("  naive generalisation:", relation(compose_naive(T1, T2, COUNT), COUNT))
    print("  filter, printed relabelling only:", relation(compose_filtered(T1, T2, COUNT, "abcde", False), COUNT))
    print("  filter with epsilon self-loops:", relation(compose_filtered(T1, T2, COUNT, "abcde", True), COUNT))
    # paths (1,1) -> (3,2) in the naive machine
    N = compose_naive(T1, T2, COUNT)
    adj = defaultdict(list)
    for e in N["edges"]:
        adj[e[0]].append(e[4])

    def npaths(s, t):
        return 1 if s == t else sum(npaths(n, t) for n in adj[s])
    print("  naive epsilon paths (1,1)->(3,2):", npaths((1, 1), (3, 2)))
    stats = {"naive": 0, "printed": 0, "loops": 0}
    shortest = {}
    n_inst = 0
    for _ in range(4000):
        A = rand_transducer(rng, rng.randint(2, 4), rng.randint(1, 6), ["a", "b"], True, True)
        B = rand_transducer(rng, rng.randint(2, 4), rng.randint(1, 6), ["a", "b"], True, True)
        n_inst += 1
        want = compose_def(relation(A, COUNT), relation(B, COUNT), COUNT)
        for key, C in (("naive", compose_naive(A, B, COUNT)),
                       ("printed", compose_filtered(A, B, COUNT, "ab", False)),
                       ("loops", compose_filtered(A, B, COUNT, "ab", True))):
            if relation(C, COUNT) != want:
                stats[key] += 1
                size = len(A["edges"]) + len(B["edges"])
                if key not in shortest or size < shortest[key][0]:
                    shortest[key] = (size, A, B)
    print(f"random acyclic transducers with epsilons, counting semiring, {n_inst} instances; "
          f"instances whose relation differs from 4.2.1: {stats}")
    for key, (size, A, B) in sorted(shortest.items()):
        print(f"  smallest {key} failure ({size} edges): T1={A['edges']} I={A['init']} F={A['final']};"
              f" T2={B['edges']} I={B['init']} F={B['final']}")
    # minimal hand instance for the printed construction
    A = {"init": {0: 1}, "final": {1: 1}, "edges": [(0, "a", "", 1, 1)]}
    B = {"init": {0: 1}, "final": {0: 1}, "edges": []}
    print("  T1 = one edge a:eps, T2 = identity on the empty word: definition",
          compose_def(relation(A, COUNT), relation(B, COUNT), COUNT),
          "| printed", relation(compose_filtered(A, B, COUNT, "a", False), COUNT),
          "| with loops", relation(compose_filtered(A, B, COUNT, "a", True), COUNT))


# ---------------------------------------------------------------- (c)
def part_c():
    print("== (c) Proposition 4.2.1 as an interchange (Eckmann-Hilton) law")
    for n in (2, 3):
        S = range(n)
        ops = []
        for u in S:
            free = [(x, y) for x in S for y in S if x != u and y != u]
            for vals in itertools.product(S, repeat=len(free)):
                t = {}
                for x in S:
                    t[(u, x)] = x; t[(x, u)] = x
                t.update(dict(zip(free, vals)))
                ops.append((u, t))
        quads = list(itertools.product(S, repeat=4))
        pairs = coincide = comm = assoc = 0
        for (one, ot) in ops:
            for (e, xt) in ops:
                if all(ot[(xt[(x, u)], xt[(y, v)])] == xt[(ot[(x, y)], ot[(u, v)])] for (x, y, u, v) in quads):
                    pairs += 1
                    coincide += (ot == xt and one == e)
                    comm += all(ot[(x, y)] == ot[(y, x)] for x in S for y in S)
                    assoc += all(ot[(ot[(x, y)], z)] == ot[(x, ot[(y, z)])] for x in S for y in S for z in S)
        print(f"  |K|={n}: {len(ops)} unital operations, {pairs} ordered pairs satisfy 4.2.4; "
              f"equal with equal units {coincide}, commutative {comm}, associative {assoc}")


# ---------------------------------------------------------------- (d)
def determinize(A, sr, cap):
    """Weighted-Determinization (p. 206), automata as transducers with i == o."""
    E = defaultdict(list)
    for e in A["edges"]:
        E[e[0]].append(e)
    i0 = frozenset((q, w) for q, w in A["init"].items())
    Q = {i0: 0}
    S = deque([i0])
    edges, final = [], {}
    if any(q in A["final"] for q, _ in i0):
        final[0] = sr.sum(sr.times(v, A["final"][q]) for q, v in i0 if q in A["final"])
    while S:
        p = S.popleft()
        labels = sorted({e[1] for q, _ in p for e in E[q]})
        for x in labels:
            contrib = [(v, e) for (q, v) in p for e in E[q] if e[1] == x]
            wp = sr.sum(sr.times(v, e[3]) for v, e in contrib)
            res = defaultdict(lambda: sr.zero)
            for v, e in contrib:
                res[e[4]] = sr.plus(res[e[4]], sr.ldiv(wp, sr.times(v, e[3])))
            qn = frozenset(res.items())
            if qn not in Q:
                if len(Q) >= cap:
                    return None
                Q[qn] = len(Q)
                S.append(qn)
                if any(q in A["final"] for q, _ in qn):
                    final[Q[qn]] = sr.sum(sr.times(v, A["final"][q]) for q, v in qn if q in A["final"])
            edges.append((Q[p], x, x, wp, Q[qn]))
    return {"init": {0: sr.one}, "final": final, "edges": edges}, Q


def accessible_pairs(A):
    E = defaultdict(list)
    for e in A["edges"]:
        E[e[0]].append(e)
    start = [(p, q) for p in A["init"] for q in A["init"]]
    seen = set(start)
    S = list(start)
    pedges = []
    while S:
        p, q = S.pop()
        for e in E[p]:
            for f in E[q]:
                if e[1] == f[1]:
                    t = (e[4], f[4])
                    pedges.append(((p, q), e[3] - f[3], t))
                    if t not in seen:
                        seen.add(t); S.append(t)
    return seen, pedges


def coaccessible_pairs(A, pedges):
    rev = defaultdict(list)
    for s, _, t in pedges:
        rev[t].append(s)
    good = set((p, q) for p in A["final"] for q in A["final"])
    S = list(good)
    while S:
        t = S.pop()
        for s in rev[t]:
            if s not in good:
                good.add(s); S.append(s)
    return good


def trim(A):
    E = A["edges"]
    acc = set(A["init"]); S = list(acc)
    while S:
        p = S.pop()
        for e in E:
            if e[0] == p and e[4] not in acc:
                acc.add(e[4]); S.append(e[4])
    co = set(A["final"]); S = list(co)
    while S:
        q = S.pop()
        for e in E:
            if e[4] == q and e[0] not in co:
                co.add(e[0]); S.append(e[0])
    keep = acc & co
    return {"init": {q: w for q, w in A["init"].items() if q in keep},
            "final": {q: w for q, w in A["final"].items() if q in keep},
            "edges": [e for e in E if e[0] in keep and e[4] in keep]}


def unambiguous(A):
    seen, pedges = accessible_pairs(A)
    co = coaccessible_pairs(A, pedges)
    return all(p == q for (p, q) in seen & co)


def twins(A):
    """Product-graph test: every cycle among accessible pairs has weight difference 0."""
    seen, pedges = accessible_pairs(A)
    adj = defaultdict(list)
    for s, d, t in pedges:
        adj[s].append((t, d))
    # strongly connected components (iterative Tarjan-free: Kosaraju)
    order, vis = [], set()
    for v in seen:
        if v in vis:
            continue
        stack = [(v, iter(adj[v]))]; vis.add(v)
        while stack:
            u, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                order.append(u); stack.pop()
            elif nxt[0] not in vis:
                vis.add(nxt[0]); stack.append((nxt[0], iter(adj[nxt[0]])))
    radj = defaultdict(list)
    for s, d, t in pedges:
        radj[t].append(s)
    comp = {}
    for v in reversed(order):
        if v in comp:
            continue
        S = [v]; comp[v] = v
        while S:
            u = S.pop()
            for w in radj[u]:
                if w not in comp:
                    comp[w] = v; S.append(w)
    pot = {}
    for v in seen:
        if v in pot:
            continue
        pot[v] = 0; S = [v]
        while S:
            u = S.pop()
            for (t, d) in adj[u]:
                if comp[t] != comp[u]:
                    continue
                if t not in pot:
                    pot[t] = pot[u] + d; S.append(t)
                elif pot[t] != pot[u] + d:
                    return False
    # undirected propagation within an SCC can miss reverse edges; check all intra-SCC edges
    for s, d, t in pedges:
        if comp[s] == comp[t] and pot[t] != pot[s] + d:
            return False
    return True


def rand_automaton(rng, n, m, alph, wmax):
    edges = {}
    for _ in range(m):
        p, a, q = rng.randrange(n), rng.choice(alph), rng.randrange(n)
        edges[(p, a, q)] = rng.randint(0, wmax)
    fin = {q: rng.randint(0, wmax) for q in rng.sample(range(n), rng.randint(1, n))}
    return {"init": {0: 0}, "final": fin,
            "edges": [(p, a, a, w, q) for (p, a, q), w in sorted(edges.items())]}


def lang(A, sr, L):
    return {x: w for (x, _), w in relation(A, sr, L).items()}


def part_d(rng):
    print("== (d) weighted determinization over the tropical semiring")
    A = {"init": {0: 0}, "final": {3: 0}, "edges": [
        (0, "a", "a", 1, 1), (0, "a", "a", 2, 2), (1, "b", "b", 3, 1), (2, "b", "b", 3, 2),
        (1, "c", "c", 5, 3), (2, "d", "d", 6, 3)]}
    B, Q = determinize(A, TROP, 50)
    names = {v: sorted(k) for k, v in Q.items()}
    print("Figure 4.4(a)->(b): subsets", names)
    print("  edges", sorted(B["edges"]), "final", B["final"])
    C = {"init": {0: 0}, "final": {3: 0}, "edges": [
        (0, "a", "a", 1, 1), (0, "a", "a", 2, 2), (1, "b", "b", 3, 1), (2, "b", "b", 4, 2),
        (1, "c", "c", 5, 3), (2, "d", "d", 6, 3)]}
    print("Figure 4.4(c): twins", twins(C), "unambiguous", unambiguous(C),
          "| determinization with cap 40 halted:", determinize(C, TROP, 40) is not None)
    table = defaultdict(int)
    bad_eq = 0
    examples = {}
    for _ in range(6000):
        A = trim(rand_automaton(rng, rng.randint(2, 4), rng.randint(2, 8), ["a", "b"], 3))
        if not A["init"] or not unambiguous(A):
            continue
        tw = twins(A)
        R = determinize(A, TROP, 80)
        halted = R is not None
        table[(tw, halted)] += 1
        if (tw, halted) not in examples:
            examples[(tw, halted)] = A
        if halted and lang(R[0], TROP, 6) != lang(A, TROP, 6):
            bad_eq += 1
    print("random trim unambiguous automata (<=4 states, {a,b}, weights 0..3), cap 80 subsets:")
    for k in sorted(table):
        print(f"  twins={k[0]!s:5} halted={k[1]!s:5}: {table[k]}")
    print("  halted outputs not equivalent to input on strings of length <= 6:", bad_eq)
    for k, A in sorted(examples.items()):
        print(f"  example twins={k[0]} halted={k[1]}: {A['edges']} final={A['final']}")


# ---------------------------------------------------------------- (e), (f)
def shortest_distance(A, sr):
    """d[q] of 4.2.6: tropical by Bellman-Ford iteration, probability on acyclic machines
    by memoised recursion."""
    Q = states(A)
    if sr is TROP:
        d = {q: A["final"].get(q, INF) for q in Q}
        for _ in range(len(Q) + 1):
            for (p, _, _, w, n) in A["edges"]:
                if w + d[n] < d[p]:
                    d[p] = w + d[n]
        return d
    memo = {}

    def go(q):
        if q not in memo:
            memo[q] = sr.plus(A["final"].get(q, sr.zero),
                              sr.sum(sr.times(e[3], go(e[4])) for e in A["edges"] if e[0] == q))
        return memo[q]
    return {q: go(q) for q in Q}


def push(A, sr):
    d = shortest_distance(A, sr)
    E = [(p, i, o, sr.times(sr.ldiv(d[p], w), d[n]) if d[p] != sr.zero else w, n)
         for (p, i, o, w, n) in A["edges"]]
    lam = {q: sr.times(w, d[q]) for q, w in A["init"].items()}
    rho = {q: (sr.ldiv(d[q], w) if d[q] != sr.zero else w) for q, w in A["final"].items()}
    return {"init": lam, "final": rho, "edges": E}, d


def stochastic_report(B, sr):
    out_only = with_final = 0
    for q in states(B):
        s = sr.sum(e[3] for e in B["edges"] if e[0] == q)
        out_only += (s != sr.one)
        with_final += (sr.plus(s, B["final"].get(q, sr.zero)) != sr.one)
    return out_only, with_final


def paths_preserved(A, B, sr, L):
    """Same topology: compare weights path by path (edge index sequences)."""
    adj = defaultdict(list)
    for k, e in enumerate(A["edges"]):
        adj[e[0]].append(k)
    stack = [(q, q, (), 0) for q in A["init"]]
    while stack:
        s0, q, path, k = stack.pop()
        if q in A["final"]:
            wa, wb = A["init"][s0], B["init"][s0]
            for j in path:
                wa = sr.times(wa, A["edges"][j][3]); wb = sr.times(wb, B["edges"][j][3])
            if sr.times(wa, A["final"][q]) != sr.times(wb, B["final"][q]):
                return False
        if k < L:
            for j in adj[q]:
                stack.append((s0, A["edges"][j][4], path + (j,), k + 1))
    return True


def fig45(weights_one):
    E = [(0, "a", "a", 0, 1), (0, "b", "b", 1, 1), (0, "c", "c", 5, 1), (0, "d", "d", 0, 2),
         (0, "e", "e", 1, 2), (1, "e", "e", 0, 3), (1, "f", "f", 1, 3), (2, "e", "e", 4, 3),
         (2, "f", "f", 5, 3)]
    return E


def part_e(rng):
    print("== (e) weight pushing")
    A = {"init": {0: 0}, "final": {3: 0}, "edges": fig45(0)}
    B, d = push(A, TROP)
    print("Figure 4.5(a)->(b) tropical: d =", d, "| edges", [(p, i, w, n) for (p, i, _, w, n) in B["edges"]],
          "| init", B["init"], "final", B["final"])
    Ap = {"init": {0: Fraction(1)}, "final": {3: Fraction(1)},
          "edges": [(p, i, o, Fraction(w), n) for (p, i, o, w, n) in fig45(1)]}
    Cp, d = push(Ap, PROB)
    print("Figure 4.5(a)->(c) probability: d =", {k: str(v) for k, v in d.items()}, "| edges",
          [(p, i, str(w), n) for (p, i, _, w, n) in Cp["edges"]], "| init", {k: str(v) for k, v in Cp["init"].items()},
          "final", {k: str(v) for k, v in Cp["final"].items()})
    print("  Figure 4.5(c): states whose outgoing weights do not sum to 1 / with final weight included:",
          stochastic_report(Cp, PROB))
    F = Fraction
    A6 = {"init": {0: F(1)}, "final": {3: F(1)}, "edges": [
        (0, "a", "a", F(1), 1), (0, "b", "b", F(2), 1), (0, "c", "c", F(3), 1), (0, "d", "d", F(4), 2),
        (0, "e", "e", F(5), 2), (1, "e", "e", F(8, 10), 3), (1, "f", "f", F(1), 3), (2, "e", "e", F(4), 3),
        (2, "f", "f", F(5), 3)]}
    for sr in (PROB, MAXT):
        P6, d = push(A6, sr)
        print(f"Figure 4.6(a) pushed in {sr.name}: init", {k: str(v) for k, v in P6["init"].items()},
              "edges", [(p, i, str(w), n) for (p, i, _, w, n) in P6["edges"]])
    # one-state counterexample to Proposition 4.2.4(2) as printed
    A1 = {"init": {0: F(1)}, "final": {0: F(1)}, "edges": [(0, "a", "a", F(1, 2), 0)]}
    d0 = F(1) / (1 - F(1, 2))  # closed-form star in the probability semiring
    print(f"one state, final weight 1, loop a/(1/2): d = {d0}; pushed loop weight = "
          f"{F(1)/d0 * F(1, 2) * d0}, pushed final weight = {F(1)/d0}; outgoing sum = {F(1, 2)}")
    viol = {"trop": [0, 0, 0, 0], "prob": [0, 0, 0, 0]}
    for _ in range(3000):
        A = trim(rand_automaton(rng, rng.randint(1, 5), rng.randint(1, 9), ["a", "b"], 4))
        if not A["init"]:
            continue
        B, _ = push(A, TROP)
        v = viol["trop"]
        v[0] += 1
        v[1] += not paths_preserved(A, B, TROP, 6)
        o, f = stochastic_report(B, TROP)
        v[2] += o > 0
        v[3] += f > 0
    for _ in range(3000):
        A = rand_automaton(rng, rng.randint(1, 5), rng.randint(1, 9), ["a", "b"], 4)
        A["edges"] = [e for e in A["edges"] if e[0] < e[4]]
        A = trim(A)
        if not A["init"]:
            continue
        A = {"init": {q: Fraction(w + 1) for q, w in A["init"].items()},
             "final": {q: Fraction(w + 1) for q, w in A["final"].items()},
             "edges": [(p, i, o, Fraction(w + 1), n) for (p, i, o, w, n) in A["edges"]]}
        B, _ = push(A, PROB)
        v = viol["prob"]
        v[0] += 1
        v[1] += not paths_preserved(A, B, PROB, 6)
        o, f = stochastic_report(B, PROB)
        v[2] += o > 0
        v[3] += f > 0
    for k, v in viol.items():
        print(f"random trim automata ({k}{'; acyclic' if k == 'prob' else '; cyclic'}): {v[0]} instances; "
              f"path weight changed {v[1]}; some state with outgoing sum != 1: {v[2]}; "
              f"some state with outgoing (+) final != 1: {v[3]}")


def minimize(A, sr, do_push=True):
    """Theorem 4.2.5: push, then classical minimization on (label, weight) letters."""
    B = push(A, sr)[0] if do_push else A
    Q = sorted(states(B))
    delta = {(p, i): (w, n) for (p, i, _, w, n) in B["edges"]}
    labels = sorted({i for (_, i, _, _, _) in B["edges"]})
    block = {q: B["final"].get(q, None) for q in Q}
    while True:
        sig = {q: (block[q],) + tuple((delta[(q, a)][0], block[delta[(q, a)][1]]) if (q, a) in delta else None
                                      for a in labels) for q in Q}
        ids = {}
        new = {q: ids.setdefault(sig[q], len(ids)) for q in Q}
        if len(set(new.values())) == len(set(block.values())):
            block = new
            break
        block = new
    edges = {(block[p], i, i, w, block[n]) for (p, i, _, w, n) in B["edges"]}
    return {"init": {block[q]: w for q, w in B["init"].items()},
            "final": {block[q]: w for q, w in B["final"].items()}, "edges": sorted(edges)}


def rand_det(rng, n, alph, wmax):
    edges = []
    for p in range(n):
        for a in alph:
            if rng.random() < 0.6:
                edges.append((p, a, a, rng.randint(0, wmax), rng.randrange(n)))
    fin = {q: rng.randint(0, wmax) for q in rng.sample(range(n), rng.randint(1, n))}
    return {"init": {0: rng.randint(0, wmax)}, "final": fin, "edges": edges}


def part_f(rng):
    print("== (f) weighted minimization")
    A = {"init": {0: 0}, "final": {3: 0}, "edges": fig45(0)}
    M = minimize(A, TROP)
    print("Figure 4.5(a) minimized (tropical):", len(states(M)), "states;", M["edges"], "init", M["init"],
          "final", M["final"])
    print("  without pushing:", len(states(minimize(A, TROP, False))), "states")
    printed_d = {"init": {0: 0}, "final": {3: 0}, "edges": [
        (0, "a", "a", 0, 1), (0, "b", "b", 1, 1), (0, "c", "c", 5, 1), (1, "e", "e", 0, 3), (1, "f", "f", 1, 3)]}
    la, lp = lang(A, TROP, 3), lang(printed_d, TROP, 3)
    print("  Figure 4.5(d) as rendered equivalent to 4.5(a):", la == lp,
          "| strings of A missing from the rendered (d):", sorted(set(la) - set(lp)))
    F = Fraction
    A6 = {"init": {0: F(1)}, "final": {3: F(1)}, "edges": [
        (0, "a", "a", F(1), 1), (0, "b", "b", F(2), 1), (0, "c", "c", F(3), 1), (0, "d", "d", F(4), 2),
        (0, "e", "e", F(5), 2), (1, "e", "e", F(8, 10), 3), (1, "f", "f", F(1), 3), (2, "e", "e", F(4), 3),
        (2, "f", "f", F(5), 3)]}
    for sr in (PROB, MAXT):
        M6 = minimize(A6, sr)
        print(f"Figure 4.6(a) minimized via pushing in {sr.name}: {len(states(M6))} states, "
              f"{len(M6['edges'])} edges; equivalent over probability on |x|<=3:",
              lang(M6, PROB, 3) == lang(A6, PROB, 3))
    n_inst = bad_eq = bad_inv = smaller_with_push = 0
    for _ in range(3000):
        A = trim(rand_det(rng, rng.randint(1, 6), ["a", "b", "c"], 4))
        if not A["init"]:
            continue
        n_inst += 1
        M = minimize(A, TROP)
        if lang(M, TROP, 6) != lang(A, TROP, 6):
            bad_eq += 1
        phi = {q: rng.randint(-5, 5) for q in states(A)}
        A2 = {"init": {q: w + phi[q] for q, w in A["init"].items()},
              "final": {q: w - phi[q] for q, w in A["final"].items()},
              "edges": [(p, i, o, w - phi[p] + phi[n], n) for (p, i, o, w, n) in A["edges"]]}
        M2 = minimize(A2, TROP)
        if len(states(M2)) != len(states(M)) or len(M2["edges"]) != len(M["edges"]):
            bad_inv += 1
        smaller_with_push += len(states(M)) < len(states(minimize(A, TROP, False)))
    print(f"random trim deterministic tropical automata: {n_inst}; minimized not equivalent (|x|<=6): {bad_eq}; "
          f"minimal size changed by a random redistribution of weights: {bad_inv}; "
          f"pushing strictly reduced the minimal size: {smaller_with_push}")
    S = {"init": {0: 0}, "final": {1: 0, 2: 0}, "edges": [(0, "a", "a", 0, 1), (0, "b", "b", 0, 2)]}
    M = minimize(S, TROP)
    print("Proposition 4.2.6 proof, merging two equivalent final sinks:",
          f"{len(states(S))} states/{len(S['edges'])} edges -> {len(states(M))} states/{len(M['edges'])} edges")


# ---------------------------------------------------------------- (g)
def part_g():
    print("== (g) context-dependency transducer (pp. 218-219), P = {p, q}")
    P = ["p", "q"]
    E = []
    for r in P + [""]:
        for q in P:
            E.append((("", "C"), ("", q, r), q, 0, (q, r)))
    for p in P:
        for q in P:
            for r in P + [""]:
                E.append(((p, q), (p, q, r), q, 0, (q, r)))
    Q = {("", "C")} | {(p, q) for p in P for q in P + [""]}
    F = {(p, "") for p in P}
    print("  states", len(Q), "transitions", len(E))
    adj = defaultdict(list)
    for e in E:
        adj[e[0]].append(e)
    bad = 0
    total = 0
    for n in range(0, 8):
        for x in itertools.product(P, repeat=n):
            total += 1
            found = []
            stack = [(("", "C"), 0, ())]
            while stack:
                s, k, c = stack.pop()
                if k == n:
                    if s in F:
                        found.append(c)
                    continue
                for e in adj[s]:
                    if e[2] == x[k]:
                        stack.append((e[4], k + 1, c + (e[1],)))
            expect = [tuple(((x[i - 1] if i else ""), x[i], (x[i + 1] if i + 1 < n else "")) for i in range(n))]
            if n == 0:
                expect = []
            if found != expect:
                bad += 1
    print(f"  phone strings of length 0..7: {total}; inverse image differs from the unique "
          f"expected triphone sequence (none for the empty string): {bad}")
    outs = defaultdict(int)
    for e in adj[("", "C")]:
        outs[e[2]] += 1
    print("  inverse at the initial state: transitions per input phone", dict(outs))


def part_katz():
    print("== Figure 4.7(b), back-off state 2")
    w = {"bye": 0.693, "hello": 1.386, "final": 1.386}
    print("  -ln(2/4), -ln(1/4):", round(-math.log(2 / 4), 3), round(-math.log(1 / 4), 3),
          "| sum of exp(-w) including the final weight:", round(sum(math.exp(-v) for v in w.values()), 4))


if __name__ == "__main__":
    rng = random.Random(20261207)
    part_a(rng)
    part_b(rng)
    part_c()
    part_d(rng)
    part_e(rng)
    part_f(rng)
    part_g()
    part_katz()
