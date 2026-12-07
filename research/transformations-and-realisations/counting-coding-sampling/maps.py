"""Executable checks for appcw ch. 9, sec. 9.3 (coding trees and maps).

Maps are combinatorial maps on darts: sigma (rotation around vertices), alpha (fixed-point-
free involution pairing the two darts of an edge); faces are the cycles of phi = sigma.alpha;
genus 0 iff V - E + F = 2 for a transitive pair. A rooted map is a map with a distinguished
dart; rooted maps are compared through a canonical relabelling by breadth-first search from
the root, which is a complete invariant for transitive maps.

Independent counts (brute force over all alpha for fixed sigma, or all sigma for fixed alpha)
are compared with the closed forms of the source and with the images of the source's
constructions (closure of balanced blossoming trees, edge-map). Bounds fixed here.
Exit status 0 iff every check passes.
"""
from itertools import permutations
from math import comb, factorial
from fractions import Fraction
import sys

FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    if not ok:
        FAIL.append(name)


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def maps4_formula(n):
    return Fraction(2 * 3 ** n * catalan(n), n + 2)


# ------------------------------------------------------------- map utilities
def cycles(perm):
    seen, out = [False] * len(perm), 0
    for i in range(len(perm)):
        if not seen[i]:
            out += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
    return out


def transitive(sigma, alpha):
    D = len(sigma)
    seen = {0}
    stack = [0]
    while stack:
        d = stack.pop()
        for e in (sigma[d], alpha[d]):
            if e not in seen:
                seen.add(e)
                stack.append(e)
    return len(seen) == D


def genus0(sigma, alpha):
    D = len(sigma)
    phi = [sigma[alpha[d]] for d in range(D)]
    return cycles(sigma) - D // 2 + cycles(phi) == 2


def canonical(sigma, alpha, root):
    lab = {root: 0}
    order = [root]
    i = 0
    while i < len(order):
        d = order[i]
        for e in (sigma[d], alpha[d]):
            if e not in lab:
                lab[e] = len(order)
                order.append(e)
        i += 1
    return tuple((lab[sigma[d]], lab[alpha[d]]) for d in order)


def involutions(D):
    """All fixed-point-free involutions on range(D), as lists."""
    a = [None] * D

    def rec():
        try:
            i = a.index(None)
        except ValueError:
            yield list(a)
            return
        for j in range(i + 1, D):
            if a[j] is None:
                a[i], a[j] = j, i
                yield from rec()
                a[i] = a[j] = None

    yield from rec()


# --------------------------------------------------- brute-force map counts
def rooted_4valent(n, want_set=True):
    D = 4 * n
    sigma = [4 * (d // 4) + (d + 1) % 4 for d in range(D)]
    valid = 0
    reps = set()
    for alpha in involutions(D):
        if transitive(sigma, alpha) and genus0(sigma, alpha):
            valid += 1
            if want_set:
                for r in range(D):
                    reps.add(canonical(sigma, alpha, r))
    by_formula = Fraction(valid * D, 4 ** n * factorial(n))
    return valid, by_formula, reps


def rooted_planar(m, want_set=True):
    D = 2 * m
    alpha = [d ^ 1 for d in range(D)]
    valid = 0
    reps = {}
    for sigma in permutations(range(D)):
        sigma = list(sigma)
        if transitive(sigma, alpha) and genus0(sigma, alpha):
            valid += 1
            if want_set:
                for r in range(D):
                    c = canonical(sigma, alpha, r)
                    if c not in reps:
                        reps[c] = (sigma, alpha, r)
    by_formula = Fraction(valid * D, 2 ** m * factorial(m))
    return valid, by_formula, reps


# ------------------------------------------------------- blossoming trees
def dyck_lukasiewicz(n):
    """Words of length 2n+1 over {u, d} with the Lukasiewicz property (delta u = 1, d = -1)."""
    out = []

    def rec(w, h, nu, nd):
        if len(w) == 2 * n + 1:
            out.append(w)
            return
        if nu < n:
            rec(w + "u", h + 1, nu + 1, nd)
        if nd < n + 1 and (h - 1 >= 0 or len(w) == 2 * n):
            rec(w + "d", h - 1, nu, nd + 1)

    rec("", 0, 0, 0)
    return out


def blossoming_from(word, buds):
    """Build the blossoming tree planted on a leaf from the prefix code `word` of a binary tree
    and a bud position in {0, 1, 2} for each node (in preorder). Returns (sigma, alpha, stem, root)
    where nodes own darts 4i..4i+3 in rotation order (dart 4i points to the parent), alpha[d] is
    the partner dart for inner edges and None for stems, stem[d] in {'b', 'l'} for stems, and root
    is the dart of the first node that carries the root leaf."""
    n = word.count("u")
    sigma = [4 * (d // 4) + (d + 1) % 4 for d in range(4 * n)]
    alpha = [None] * (4 * n)
    stem = {}
    pos = [0]
    count = [0]

    def parse():
        # returns ('leaf', None) or ('node', i)
        c = word[pos[0]]
        pos[0] += 1
        if c == "d":
            return None
        i = count[0]
        count[0] += 1
        slots = [1, 2, 3]
        bslot = slots[buds[i]]
        stem[4 * i + bslot] = "b"
        for s in slots:
            if s == bslot:
                continue
            child = parse()
            d = 4 * i + s
            if child is None:
                stem[d] = "l"
            else:
                alpha[d] = 4 * child
                alpha[4 * child] = d
        return i

    # the root leaf is attached to the first node's parent dart
    top = parse()
    assert top == 0 and pos[0] == len(word)
    stem[0] = "l"
    return sigma, alpha, stem, 0


def border(sigma, alpha, stem, root):
    """Stems met by the contour traversal after the root, root last."""
    seq = []
    d = sigma[root]  # leaving the root stem
    while True:
        # d is a dart out of its vertex; walk along it
        if alpha[d] is None:
            seq.append(d)
            if d == root:
                break
            d = sigma[d]
        else:
            d = sigma[alpha[d]]
    return seq


def is_luk(w):
    s, tot = 0, sum(1 if c == "b" else -1 for c in w)
    for c in w[:-1]:
        s += 1 if c == "b" else -1
        if s <= tot:
            return False
    return 0 > tot


def closure_printed(sigma, alpha, stem, root, seq):
    """Closure(T) as printed on p. 472, on the cyclic list of stems in contour order."""
    alpha = list(alpha)
    free = list(seq)  # cyclic order, root last
    nleaves = sum(1 for d in seq if stem[d] == "l")
    vertex = root
    l1 = l2 = vertex
    stack = []
    fused = set()

    def next_free(v):
        i = free.index(v)
        k = len(free)
        for t in range(1, k + 1):
            e = free[(i + t) % k]
            if e not in fused:
                return e
        return None

    while nleaves > 2:
        vertex = next_free(vertex)
        if stem[vertex] == "b":
            stack.append(vertex)
        elif not stack:
            l1, l2 = l2, vertex
        else:
            b = stack.pop()
            alpha[b], alpha[vertex] = vertex, b
            fused.add(b)
            fused.add(vertex)
            nleaves -= 1
    if l1 == l2:
        l2 = next_free(vertex)
    return alpha, l1, l2


def all_B1(n):
    trees = []
    for w in dyck_lukasiewicz(n):
        for code in range(3 ** n):
            buds = [(code // 3 ** i) % 3 for i in range(n)]
            trees.append(blossoming_from(w, buds))
    return trees


def check_trees_and_closure(nmax=6, nmax_maps=4):
    ok_count = ok_balanced = ok_reroot = ok_closure_planar = True
    results = {}
    for n in range(1, nmax + 1):
        trees = all_B1(n)
        if len(trees) != 3 ** n * catalan(n):
            ok_count = False
        balanced = []
        for T in trees:
            sigma, alpha, stem, root = T
            seq = border(sigma, alpha, stem, root)
            w = "".join(stem[d] for d in seq)
            if w.count("l") - w.count("b") != 2 or len(w) != 2 * n + 2:
                ok_count = False
            # Lemma 9.3.4 (bis) / k-fold cycle lemma: exactly 2 leaf positions give balanced rerootings
            good = sum(1 for t in range(len(w)) if w[t] == "l" and is_luk(w[t + 1:] + w[: t + 1]))
            if good != 2:
                ok_reroot = False
            if is_luk(w):
                balanced.append((T, seq))
        if len(balanced) != maps4_formula(n):
            ok_balanced = False
        # closure of balanced trees -> rooted 4-valent maps
        images = set()
        for (sigma, alpha, stem, root), seq in balanced:
            a2, l1, l2 = closure_printed(sigma, alpha, stem, root, seq)
            if root not in (l1, l2) or l1 == l2:
                ok_closure_planar = False
                continue
            a2[l1], a2[l2] = l2, l1
            if any(x is None for x in a2) or not transitive(sigma, a2) or not genus0(sigma, a2):
                ok_closure_planar = False
                continue
            images.add(canonical(sigma, a2, root))
        results[n] = (len(balanced), len(images))
    check("Lemma 9.3.2 / 9.3.3: blossoming trees planted on a leaf, n nodes = 3^n C_n; border words have n+2 leaves, n buds", ok_count, f"n <= {nmax}")
    check("Lemma 9.3.4: balanced blossoming trees with n nodes = 2 3^n C_n/(n+2)", ok_balanced, f"n <= {nmax}; counts {[results[n][0] for n in results]}")
    check("Lemma 9.3.4 (bis): every blossoming tree has exactly 2 balanced leaf rerootings (positions)", ok_reroot, f"n <= {nmax}")
    check("Lemma 9.3.5 / Closure (printed algorithm): balanced tree -> root among the 2 remaining leaves; complete closure is a transitive genus-0 4-valent map", ok_closure_planar, f"n <= {nmax}")
    inj = all(results[n][0] == results[n][1] for n in results)
    check("Theorem 9.3.7 (injectivity): complete closure is injective on balanced blossoming trees (distinct rooted maps)", inj, f"n <= {nmax}; images {[results[n][1] for n in results]}")
    return results


def check_4valent_counts(results, nmax=4):
    ok = True
    rows = []
    for n in range(1, nmax + 1):
        valid, byf, reps = rooted_4valent(n, want_set=(n <= 3))
        rows.append((n, valid, byf, len(reps) if n <= 3 else None))
        if byf != maps4_formula(n) or (n <= 3 and len(reps) != byf):
            ok = False
        if n in results and results[n][1] != byf:
            ok = False
    check("Theorem 9.3.7 (count): rooted 4-valent planar maps with n vertices, brute force over all alpha = 2 3^n C_n/(n+2) = closure images", ok,
          f"n <= {nmax}; (n, valid alpha for fixed sigma, rooted count, canonical reps) {rows}")


def check_randmap(nmax=4):
    """Corollary 9.3.8: run RandMap(n) over all of its choices: every tree of B'_n (the
    Florentine-rejection + PrefixDecode + AddBud stage produces each uniformly) and both root
    orientations; every rooted map must be produced equally often."""
    ok = True
    rows = []
    for n in range(1, nmax + 1):
        hist = {}
        for sigma, alpha, stem, root in all_B1(n):
            seq = border(sigma, alpha, stem, root)
            a2, l1, l2 = closure_printed(sigma, alpha, stem, root, seq)
            a2[l1], a2[l2] = l2, l1
            if not (transitive(sigma, a2) and genus0(sigma, a2)):
                ok = False
                continue
            for r in (l1, l2):
                c = canonical(sigma, a2, r)
                hist[c] = hist.get(c, 0) + 1
        vals = set(hist.values())
        rows.append((n, len(hist), sorted(vals)))
        if len(hist) != maps4_formula(n) or vals != {n + 2}:
            ok = False
    check("Cor 9.3.8 RandMap: over all choices every rooted 4-valent map is output exactly n+2 times (uniform)", ok, f"n <= {nmax}; (n, maps hit, multiplicities) {rows}")


def check_bud_planted(nmax=12):
    """Lemma 9.3.3 second formula, by a generating function independent of the double counting:
    a non-root node has its bud in one of 3 slots and two other slots each a leaf or a node;
    a tree planted on a bud has its first node's 3 slots each a leaf or a node."""
    N = nmax
    B = [0] * (N + 1)  # B[k]: subtrees rooted at a non-root node with k nodes
    for _ in range(N + 1):
        one_plus = [1] + B[1:]
        sq = [sum(one_plus[i] * one_plus[k - i] for i in range(k + 1)) for k in range(N + 1)]
        B = [0] + [3 * sq[k - 1] for k in range(1, N + 1)]
    one_plus = [1] + B[1:]
    cube = [sum(one_plus[i] * one_plus[j] * one_plus[k - i - j] for i in range(k + 1) for j in range(k + 1 - i)) for k in range(N + 1)]
    planted_bud = [0] + [cube[k - 1] for k in range(1, N + 1)]
    planted_leaf = [0] + [B[k] for k in range(1, N + 1)]
    ok = all(planted_bud[n] * (n + 2) == 3 ** n * comb(2 * n, n - 1) for n in range(1, N + 1))
    ok2 = all(planted_leaf[n] == 3 ** n * catalan(n) for n in range(1, N + 1))
    check("Lemma 9.3.3: planted on a leaf 3^n C_n and planted on a bud 3^n C(2n,n-1)/(n+2) (independent recursive count)", ok and ok2, f"n <= {N}")


# ---------------------------------------------------------------- edge-map
def medial(sigma, alpha, root):
    """Edge-map of a map with darts 0..D-1. New darts: 2d for the corner (d, sigma d) at d's
    side, 2d+1 for the corner (sigma^-1 d, d) at d's side. Around the new vertex of edge
    {d, d'}: (d',-) -> (d,+) -> (d,-) -> (d',+) -> (d',-). Corner (d, sigma d) joins (d,+) to
    (sigma d, -)."""
    D = len(sigma)
    S = [None] * (2 * D)
    A = [None] * (2 * D)
    for d in range(D):
        dp = alpha[d]
        P, M = 2 * d, 2 * d + 1
        Pp, Mp = 2 * dp, 2 * dp + 1
        S[Mp] = P
        S[P] = M
        S[M] = Pp
        S[Pp] = Mp
        A[P] = 2 * sigma[d] + 1
        A[2 * sigma[d] + 1] = P
    return S, A, 2 * root


def check_edge_map(mmax=4):
    ok = True
    rows = []
    for m in range(1, mmax + 1):
        valid, byf, reps = rooted_planar(m, want_set=True)
        imgs = set()
        for sigma, alpha, r in reps.values():
            S, A, R = medial(sigma, alpha, r)
            vdeg_ok = all(cyc == 4 for cyc in [len(_cycle(S, d)) for d in range(len(S))])
            if not (vdeg_ok and transitive(S, A) and genus0(S, A) and cycles(S) == m):
                ok = False
                continue
            imgs.add(canonical(S, A, R))
        rows.append((m, valid, byf, len(reps), len(imgs)))
        if not (byf == len(reps) == len(imgs) == maps4_formula(m)):
            ok = False
    check("Prop 9.3.14: rooted planar maps with m edges (brute force over all sigma) = 2 3^m C_m/(m+2); edge-map injective into rooted 4-valent maps with m vertices, image of full size", ok,
          f"m <= {mmax}; (m, valid sigma, rooted by formula, canonical reps, edge-map images) {rows}")


def _cycle(perm, d):
    c = [d]
    e = perm[d]
    while e != d:
        c.append(e)
        e = perm[e]
    return c


# ---------------------------------------------------------- Theorem 9.3.15
def check_code_length(nmax=60):
    """EncodeMap: a word in {a,b}^{2m} and one in {0,1,2}^m. Bits used: 2m + m log2 3; entropy
    log2 of the number of rooted planar maps with m edges; the difference is
    log2((m+1)(m+2)/2) + log2(4^m / C(2m,m)) = O(log m)."""
    import math
    rows = []
    ok = True
    for m in (1, 10, 100, 1000):
        bits = 2 * m + m * math.log2(3)
        ent = math.log2(2) + m * math.log2(3) + math.log2(catalan(m)) - math.log2(m + 2)
        diff = bits - ent
        rows.append((m, round(diff, 3), round(2.5 * math.log2(m + 1) + 1, 3)))
        if diff < 0 or diff > 2.5 * math.log2(m + 1) + 1:
            ok = False
    check("Theorem 9.3.15 bookkeeping: code length minus log2(number of maps) is between 0 and 2.5 log2(m+1) + 1", ok, f"(m, excess bits, bound) {rows}")


# ------------------------------------- Lemma 9.3.9, Proposition 9.3.11 (structure)
def faces_of(sigma, alpha):
    D = len(sigma)
    face = [None] * D
    f = 0
    for d in range(D):
        if face[d] is None:
            e = d
            while face[e] is None:
                face[e] = f
                e = sigma[alpha[e]]
            f += 1
    return face, f


def check_opening_structure(nmax=5):
    """For every balanced blossoming tree T (n <= nmax) with complete closure M: E1 = the inner
    edges of T, E2 = the fused bud-leaf edges and the root edge. Check (Lemma 9.3.9 instance)
    that E1 spans M and E2* spans M*, and (the breadth-first part of Proposition 9.3.11) that
    E2* is a geodesic tree of M* from one of the two faces at the root edge: tree distance =
    dual distance for every face, and each tree edge joins faces whose distances differ by 1.
    The 'leftmost' tie-breaking of the proposition is not checked."""
    ok_span = ok_bfs = True
    root_face_side = {}
    for n in range(1, nmax + 1):
        for T in all_B1(n):
            sigma, alpha, stem, root = T
            seq = border(sigma, alpha, stem, root)
            w = "".join(stem[d] for d in seq)
            if not is_luk(w):
                continue
            a2, l1, l2 = closure_printed(sigma, alpha, stem, root, seq)
            a2[l1], a2[l2] = l2, l1
            face, F = faces_of(sigma, a2)
            E1 = {(min(d, alpha[d]), max(d, alpha[d])) for d in range(4 * n) if alpha[d] is not None}
            E2 = {(min(d, a2[d]), max(d, a2[d])) for d in range(4 * n) if alpha[d] is None}
            # E1 spanning tree of M: n vertices, n-1 edges, connected
            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x
            for a, b in E1:
                parent[find(a // 4)] = find(b // 4)
            if len(E1) != n - 1 or len({find(v) for v in range(n)}) != 1:
                ok_span = False
            # E2* spanning tree of M*
            adj_all = {f: set() for f in range(F)}
            adj_t = {f: set() for f in range(F)}
            for d in range(4 * n):
                adj_all[face[d]].add(face[a2[d]])
            for a, b in E2:
                adj_t[face[a]].add(face[b])
                adj_t[face[b]].add(face[a])
            def bfs(adj, src):
                dist = {src: 0}
                q = [src]
                for x in q:
                    for y in adj[x]:
                        if y not in dist:
                            dist[y] = dist[x] + 1
                            q.append(y)
                return dist
            if len(E2) != F - 1 or len(bfs(adj_t, 0)) != F:
                ok_span = False
            sides = []
            for side, f0 in (("right of root dart", face[a2[root]]), ("left of root dart", face[root])):
                dall, dt = bfs(adj_all, f0), bfs(adj_t, f0)
                if dall == dt:
                    sides.append(side)
            if not sides:
                ok_bfs = False
            for sd in sides:
                root_face_side[sd] = root_face_side.get(sd, 0) + 1
    check("Lemma 9.3.9 instance: for closures of balanced trees, E1 spans M and E2* spans the dual", ok_span, f"n <= {nmax}")
    check("Prop 9.3.11 (breadth-first part): E2* is a geodesic spanning tree of M* from a face at the root edge", ok_bfs, f"n <= {nmax}; source face found on: {root_face_side}")


# ------------------------------------------------------------- Lemma 9.3.12
def check_lemma_9_3_12(nmax=4):
    """All plane trees planted on a leaf with n nodes of degree 4 whose 2n+1 other degree-1
    vertices are labelled with n buds and n+2 leaves in total (root included). Blossoming
    (each node adjacent to exactly one bud) iff every inner edge leaves one more leaf than
    buds on each side."""
    from itertools import combinations
    ok = True
    tot = bl = 0
    for n in range(1, nmax + 1):
        # ternary shapes: preorder words over {N, s} (node with 3 slots, stem)
        shapes = []

        def rec(w, need, nodes):
            if need == 0:
                if nodes == n:
                    shapes.append(w)
                return
            if nodes < n:
                rec(w + "N", need + 2, nodes + 1)
            rec(w + "s", need - 1, nodes)

        rec("N", 3, 1)
        for sh in shapes:
            # build: node list with children; stems indexed in preorder
            pos = [0]
            nodes = []
            stems = []

            def build(parent):
                c = sh[pos[0]]
                pos[0] += 1
                if c == "s":
                    stems.append(parent)
                    return ("s", len(stems) - 1)
                i = len(nodes)
                nodes.append({"parent": parent, "kids": []})
                for _ in range(3):
                    nodes[i]["kids"].append(build(i))
                return ("N", i)

            build(None)
            m = len(stems)
            for buds in combinations(range(m), n):
                bs = set(buds)
                tot += 1
                blossoming = all(sum(1 for k in nd["kids"] if k[0] == "s" and k[1] in bs) == 1 for nd in nodes)
                # subtree bud/leaf counts; the root leaf sits above node 0
                def counts(kind_idx):
                    k, i = kind_idx
                    if k == "s":
                        return (1, 0) if i in bs else (0, 1)
                    b = l = 0
                    for ch in nodes[i]["kids"]:
                        x, y = counts(ch)
                        b, l = b + x, l + y
                    return (b, l)
                cond = True
                for i in range(1, len(nodes)):
                    b, l = counts(("N", i))
                    # component below the edge (parent(i), i) and the rest (including the root leaf)
                    if l - b != 1 or ((n - b) - (n + 2 - l)) != -1:
                        cond = False
                if blossoming:
                    bl += 1
                if blossoming != cond:
                    ok = False
    check("Lemma 9.3.12: a tree with n buds, n+2 leaves and n nodes of degree 4 is blossoming iff each inner edge splits it into two parts with one more leaf than buds", ok, f"n <= {nmax}; {tot} labelled trees, {bl} blossoming")


if __name__ == "__main__":
    res = check_trees_and_closure()
    check_bud_planted()
    check_4valent_counts(res)
    check_randmap()
    check_edge_map()
    check_code_length()
    check_opening_structure()
    check_lemma_9_3_12()
    print("FAILURES:", FAIL if FAIL else "none")
    sys.exit(1 if FAIL else 0)
