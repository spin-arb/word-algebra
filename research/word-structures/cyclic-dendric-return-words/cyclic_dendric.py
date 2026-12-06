"""Exact algorithms for dendric languages, Cassaigne multiplicities,
cyclic return words, Stallings foldings, Whitehead free-factor tests,
Rauzy graphs, and finite S-adic return-morphism DAGs on finite cyclic words.
"""

from __future__ import annotations

from collections import deque, defaultdict
from itertools import permutations, product
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

Word = Tuple[int, ...]
SignedWord = Tuple[int, ...]  # positive i+1 = letter i, negative -(i+1) = letter i^{-1}


# ---------------------------------------------------------------------------
# 1. Primitive necklaces and cyclic factor combinatorics
# ---------------------------------------------------------------------------

def is_primitive(u: Sequence[int]) -> bool:
    """Return True iff finite word u (len >= 1) is not a proper power."""
    n = len(u)
    if n == 0:
        return False
    uu = tuple(u) + tuple(u)
    # Minimal positive period of u^omega dividing n
    for p in range(1, n):
        if n % p == 0 and uu[p:p + n] == tuple(u):
            return False
    return True


def canonical_necklace(u: Sequence[int]) -> Word:
    """Lexicographically smallest cyclic rotation of u."""
    t = tuple(u)
    n = len(t)
    return min(t[i:] + t[:i] for i in range(n))


def canonical_unlabeled_necklace(u: Sequence[int]) -> Word:
    """Canonical representative of [u] up to cyclic rotation AND alphabet bijection."""
    t = tuple(u)
    n = len(t)
    best: Optional[Word] = None
    for i in range(n):
        rot = t[i:] + t[:i]
        mapping: Dict[int, int] = {}
        relabeled = []
        nxt = 0
        for ch in rot:
            if ch not in mapping:
                mapping[ch] = nxt
                nxt += 1
            relabeled.append(mapping[ch])
        cand = tuple(relabeled)
        if best is None or cand < best:
            best = cand
    assert best is not None
    return best


def primitive_necklaces(d: int, n: int, full_alphabet: bool = True) -> List[Word]:
    """Generate all primitive necklaces of length n over {0, ..., d-1} via FKM algorithm."""
    if n <= 0:
        return []
    res: List[Word] = []
    a = [0] * (n + 1)

    def gen(t: int, p: int) -> None:
        if t > n:
            if p == n:
                w = tuple(a[1:])
                if (not full_alphabet) or len(set(w)) == d:
                    res.append(w)
        else:
            a[t] = a[t - p]
            gen(t + 1, p)
            for j in range(a[t - p] + 1, d):
                a[t] = j
                gen(t + 1, t)

    gen(1, 1)
    return res


def cyclic_factor(u: Word, start: int, length: int) -> Word:
    """Factor of u^omega starting at index start (mod len(u)) of given length."""
    n = len(u)
    if length == 0:
        return ()
    s = start % n
    out: List[int] = []
    rem = length
    pos = s
    while rem > 0:
        take = min(rem, n - pos)
        out.extend(u[pos:pos + take])
        rem -= take
        pos = 0
    return tuple(out)


def cyclic_occurrences(u: Word, w: Word) -> List[int]:
    """All positions i in {0, ..., len(u)-1} where w occurs in u^omega."""
    n = len(u)
    m = len(w)
    if m == 0:
        return list(range(n))
    return [i for i in range(n) if cyclic_factor(u, i, m) == w]


def cyclic_factors_of_length(u: Word, length: int) -> Set[Word]:
    """Set L_length([u]) of cyclic factors of u^omega of exact length."""
    n = len(u)
    return {cyclic_factor(u, i, length) for i in range(n)}


def complexity_profile(u: Word) -> Tuple[int, List[int]]:
    """Return (K_[u], [p(0), p(1), ..., p(K_[u])]) where K_[u] = min{n : p(n) = |u|}."""
    n = len(u)
    p_vals: List[int] = []
    for k in range(n + 1):
        pk = len(cyclic_factors_of_length(u, k))
        p_vals.append(pk)
        if pk == n:
            return k, p_vals
    return n, p_vals


# ---------------------------------------------------------------------------
# 2. Extension graphs, Cassaigne multiplicities, acyclicity, and BWT clustering
# ---------------------------------------------------------------------------

def extension_graph(u: Word, w: Word) -> Tuple[Set[int], Set[int], Set[Tuple[int, int]]]:
    """Return (E^-(w), E^+(w), E(w)) in L([u])."""
    n = len(u)
    m = len(w)
    left: Set[int] = set()
    right: Set[int] = set()
    edges: Set[Tuple[int, int]] = set()
    for i in cyclic_occurrences(u, w):
        a = u[(i - 1) % n]
        b = u[(i + m) % n]
        left.add(a)
        right.add(b)
        edges.add((a, b))
    return left, right, edges


def extension_graph_invariants(
    left: Set[int], right: Set[int], edges: Set[Tuple[int, int]]
) -> Dict[str, int | bool]:
    """Compute exact bipartite graph invariants for E(w)."""
    l_cnt = len(left)
    r_cnt = len(right)
    e_cnt = len(edges)
    # Build adjacency on tagged vertices ('L', a) and ('R', b)
    adj: Dict[Tuple[str, int], List[Tuple[str, int]]] = defaultdict(list)
    verts = {("L", a) for a in left} | {("R", b) for b in right}
    for a, b in edges:
        adj[("L", a)].append(("R", b))
        adj[("R", b)].append(("L", a))
    seen: Set[Tuple[str, int]] = set()
    comps = 0
    for v in verts:
        if v not in seen:
            comps += 1
            q = deque([v])
            seen.add(v)
            while q:
                cur = q.popleft()
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append(nxt)
    betti1 = e_cnt - (l_cnt + r_cnt) + comps
    mult = e_cnt - l_cnt - r_cnt + 1
    assert mult == betti1 - (comps - 1)
    return {
        "l": l_cnt,
        "r": r_cnt,
        "e": e_cnt,
        "m": mult,
        "components": comps,
        "betti1": betti1,
        "is_acyclic": betti1 == 0,
        "is_connected": comps == 1,
        "is_dendric": (betti1 == 0 and comps == 1),
        "is_bispecial": (l_cnt >= 2 and r_cnt >= 2),
    }


def analyze_all_factors(u: Word) -> Dict[str, object]:
    """Compute extension graphs and Cassaigne multiplicities for all factors up to K_[u]."""
    K, p_vals = complexity_profile(u)
    s_vals = [p_vals[k + 1] - p_vals[k] for k in range(len(p_vals) - 1)]
    factors_info: Dict[Word, Dict[str, object]] = {}
    bispecials: List[Word] = []
    non_dendric: List[Word] = []
    cyclic_factors: List[Word] = []
    m_sum = 0
    betti_sum = 0
    comp_excess_sum = 0

    for length in range(K + 1):
        for w in sorted(cyclic_factors_of_length(u, length)):
            left, right, edges = extension_graph(u, w)
            inv = extension_graph_invariants(left, right, edges)
            occs = cyclic_occurrences(u, w)
            info: Dict[str, object] = dict(inv)
            info["length"] = length
            info["occ_count"] = len(occs)
            info["left"] = left
            info["right"] = right
            info["edges"] = edges
            factors_info[w] = info
            m_sum += int(inv["m"])
            betti_sum += int(inv["betti1"])
            comp_excess_sum += int(inv["components"]) - 1
            if inv["is_bispecial"]:
                bispecials.append(w)
            if not inv["is_dendric"]:
                non_dendric.append(w)
            if not inv["is_acyclic"]:
                cyclic_factors.append(w)

    return {
        "K": K,
        "p": p_vals,
        "s": s_vals,
        "factors": factors_info,
        "bispecials": bispecials,
        "non_dendric": non_dendric,
        "non_acyclic": cyclic_factors,
        "is_acyclic": len(cyclic_factors) == 0,
        "m_sum": m_sum,
        "betti_sum": betti_sum,
        "comp_excess_sum": comp_excess_sum,
    }


def bwt_word(u: Word, order: Sequence[int]) -> Word:
    """Burrows-Wheeler transform of primitive cyclic word u under total order on alphabet."""
    rank = {a: i for i, a in enumerate(order)}
    n = len(u)
    rots = [u[i:] + u[:i] for i in range(n)]
    rots.sort(key=lambda r: tuple(rank[c] for c in r))
    return tuple(r[-1] for r in rots)


def is_bwt_clustering_for_order(u: Word, order: Sequence[int]) -> bool:
    """Return True iff BWT(u) under `order` has at most |Alph(u)| runs (pi-clustering)."""
    b = bwt_word(u, order)
    seen: Set[int] = set()
    prev: Optional[int] = None
    for ch in b:
        if ch != prev:
            if ch in seen:
                return False
            seen.add(ch)
            prev = ch
    return True


def is_pi_clustering(u: Word) -> bool:
    """Return True iff u is pi-clustering for SOME total order on Alph(u)."""
    alph = sorted(set(u))
    for order in permutations(alph):
        if is_bwt_clustering_for_order(u, order):
            return True
    return False


def is_ordered_alsinic(u: Word) -> bool:
    """Check directly if there exist two total orders <_L, <_R on Alph(u) such that
    every extension graph E_[u](w) (|w| <= K) is non-crossing (planar)."""
    alph = sorted(set(u))
    analysis = analyze_all_factors(u)
    if not analysis["is_acyclic"]:
        return False
    bispecials = analysis["bispecials"]
    factors = analysis["factors"]
    edge_sets = [factors[w]["edges"] for w in bispecials]  # type: ignore[index]

    for ord_l in permutations(alph):
        rl = {a: i for i, a in enumerate(ord_l)}
        for ord_r in permutations(alph):
            rr = {b: i for i, b in enumerate(ord_r)}
            ok = True
            for edges in edge_sets:
                elist = list(edges)
                for idx1 in range(len(elist)):
                    a1, b1 = elist[idx1]
                    for idx2 in range(idx1 + 1, len(elist)):
                        a2, b2 = elist[idx2]
                        if (rl[a1] < rl[a2] and rr[b1] > rr[b2]) or (
                            rl[a1] > rl[a2] and rr[b1] < rr[b2]
                        ):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                return True
    return False


def is_christoffel_conjugate(u: Word) -> bool:
    """Exact check whether binary primitive word u is conjugate to a Christoffel word."""
    alph = sorted(set(u))
    if len(alph) != 2:
        return False
    # Over binary alphabet, u is a Christoffel conjugate iff its BWT clusters (Mantaci-Restivo-Sciortino 2003)
    # Verify directly via rotation coding z_{h, N} (central word characterization: acow Prop 2.2.12)!
    n = len(u)
    a, b = alph
    c_b = sum(1 for ch in u if ch == b)
    from math import gcd
    if gcd(c_b, n) != 1:
        return False
    # Lower Christoffel word of slope c_b / n:
    # letter i (0 <= i < n) is b iff floor((i+1)*c_b/n) - floor(i*c_b/n) == 1 (wait: standard Christoffel uses ceil or floor)
    christ = tuple(
        b if ((i + 1) * c_b) // n - (i * c_b) // n == 1 else a
        for i in range(n)
    )
    return canonical_necklace(u) == canonical_necklace(christ)


# ---------------------------------------------------------------------------
# 3. Cyclic return words, bispecial extension, and derivation
# ---------------------------------------------------------------------------

def return_words_and_derived(u: Word, w: Word) -> Tuple[List[Word], Word]:
    """Compute left return words R_[u](w) (in order of first appearance from first occ)
    and derived cyclic word D_w([u]) over {0, ..., |R|-1}.
    Returns (return_list, derived_word) where theta_w(i) = return_list[i] satisfies
    [theta_w(derived_word)] == [u].
    """
    n = len(u)
    occs = cyclic_occurrences(u, w)
    assert len(occs) >= 1, f"factor {w} does not occur in {u}"
    k = len(occs)
    ret_map: Dict[Word, int] = {}
    ret_list: List[Word] = []
    derived: List[int] = []
    for idx in range(k):
        start = occs[idx]
        end = occs[idx + 1] if idx + 1 < k else occs[0] + n
        r = cyclic_factor(u, start, end - start)
        if r not in ret_map:
            ret_map[r] = len(ret_list)
            ret_list.append(r)
        derived.append(ret_map[r])
    return ret_list, tuple(derived)


def apply_morphism(theta: Sequence[Word], y: Word) -> Word:
    """Concatenate theta[c] for c in y."""
    out: List[int] = []
    for c in y:
        out.extend(theta[c])
    return tuple(out)


def minimal_bispecial_extension(u: Word, w: Word) -> Optional[Tuple[Word, Word, Word]]:
    """For a repeated factor w (occ_count >= 2) in primitive cyclic word u,
    uniquely extend right while r=1 and left while l=1 to the unique minimal
    bispecial extension B(w) = p + w + s. Returns (p, B(w), s), or None if occ_count == 1."""
    if len(cyclic_occurrences(u, w)) <= 1:
        return None
    cur = w
    suf: List[int] = []
    while True:
        _, right, _ = extension_graph(u, cur)
        if len(right) == 1:
            b = next(iter(right))
            cur = cur + (b,)
            suf.append(b)
        else:
            break
    pref: List[int] = []
    while True:
        left, _, _ = extension_graph(u, cur)
        if len(left) == 1:
            a = next(iter(left))
            cur = (a,) + cur
            pref.append(a)
        else:
            break
    pref.reverse()
    return tuple(pref), cur, tuple(suf)


# ---------------------------------------------------------------------------
# 4. Free-group algorithms: Stallings foldings, positive tame basis, Whitehead
# ---------------------------------------------------------------------------

def to_signed(w: Word) -> SignedWord:
    """Convert positive word over {0, ..., d-1} to signed free-group word (+1..+d)."""
    return tuple(c + 1 for c in w)


def free_reduce(w: SignedWord) -> SignedWord:
    """Freely reduce a signed word in F_d."""
    st: List[int] = []
    for x in w:
        if st and st[-1] == -x:
            st.pop()
        else:
            st.append(x)
    return tuple(st)


def invert_signed(w: SignedWord) -> SignedWord:
    return tuple(-x for x in reversed(w))


def stallings_fold(signed_words: Sequence[SignedWord], d: int, prune_root: bool = False) -> Dict[str, object]:
    """Compute the folded Stallings graph of H = <signed_words> <= F_d.
    If prune_root=False: returns the basepointed core graph (keeping vertex 0).
    If prune_root=True: prunes all degree-1 vertices (including 0) to get the unbased core graph
    (valid for rank >= 1; for trivial subgroup returns empty).
    """
    # Represent edges as undirected pairs of directed edges:
    # for positive label a in 1..d: edge (u, a, v) means u --a--> v and v --(-a)--> u.
    # Maintain adjacency: adj[v][lbl] = set of neighbors (lbl in {+-1, ..., +-d})
    adj: Dict[int, Dict[int, Set[int]]] = defaultdict(lambda: defaultdict(set))
    adj[0]  # ensure root exists
    next_v = 1

    for raw in signed_words:
        w = free_reduce(raw)
        if not w:
            continue
        cur = 0
        for idx, lbl in enumerate(w):
            nxt = 0 if idx == len(w) - 1 else next_v
            if nxt == next_v:
                next_v += 1
            adj[cur][lbl].add(nxt)
            adj[nxt][-lbl].add(cur)
            cur = nxt

    active: Set[int] = set(adj.keys())

    def merge(u: int, v: int) -> None:
        if u == v:
            return
        # Always keep 0 as survivor if involved
        if v == 0 or (u != 0 and v < u):
            u, v = v, u
        for lbl, nbrs in list(adj[v].items()):
            for w_nbr in list(nbrs):
                adj[w_nbr][-lbl].discard(v)
                target = u if w_nbr == v else w_nbr
                adj[u][lbl].add(target)
                adj[target][-lbl].add(u)
        del adj[v]
        active.discard(v)

    # Fold until deterministic at every vertex and label
    changed = True
    while changed:
        changed = False
        for v in list(active):
            if v not in active:
                continue
            for lbl, nbrs in list(adj[v].items()):
                if len(nbrs) >= 2:
                    it = iter(nbrs)
                    u1 = next(it)
                    u2 = next(it)
                    merge(u1, u2)
                    changed = True
                    break
            if changed:
                break

    # Prune degree-1 hairs
    pruned = True
    while pruned:
        pruned = False
        for v in list(active):
            if (not prune_root) and v == 0:
                continue
            # Count total incident half-edges (self-loop counts 2!)
            deg = 0
            inc_edge: Optional[Tuple[int, int]] = None
            for lbl, nbrs in adj[v].items():
                for w_nbr in nbrs:
                    deg += 1
                    inc_edge = (lbl, w_nbr)
            if deg == 0 and (prune_root or v != 0):
                del adj[v]
                active.discard(v)
                pruned = True
            elif deg == 1 and inc_edge is not None:
                lbl, w_nbr = inc_edge
                if w_nbr != v:
                    adj[w_nbr][-lbl].discard(v)
                    del adj[v]
                    active.discard(v)
                    pruned = True

    # Count positive edges
    pos_edges: Set[Tuple[int, int, int]] = set()
    for u in active:
        for lbl, nbrs in adj[u].items():
            if lbl > 0:
                for v in nbrs:
                    pos_edges.add((u, lbl, v))

    v_cnt = len(active)
    e_cnt = len(pos_edges)
    rk = 0 if v_cnt == 0 else e_cnt - v_cnt + 1

    # Check finite index (2d-regular on basepointed graph)
    is_regular = (v_cnt >= 1) and all(
        sum(len(adj[v][lbl]) for lbl in range(1, d + 1)) == d
        and sum(len(adj[v][-lbl]) for lbl in range(1, d + 1)) == d
        for v in active
    )
    index: Optional[int] = v_cnt if is_regular else None

    return {
        "vertices": v_cnt,
        "edges": e_cnt,
        "rank": rk,
        "is_full": (v_cnt == 1 and e_cnt == d),
        "index": index,
        "adj": adj,
        "active": active,
        "pos_edges": pos_edges,
    }


def extract_basis_from_core(folded: Dict[str, object]) -> List[SignedWord]:
    """Extract a free basis of the subgroup represented by a connected folded graph
    via a BFS spanning tree."""
    active: Set[int] = folded["active"]  # type: ignore[assignment]
    if not active:
        return []
    adj: Dict[int, Dict[int, Set[int]]] = folded["adj"]  # type: ignore[assignment]
    root = 0 if 0 in active else min(active)
    tree_path: Dict[int, SignedWord] = {root: ()}
    tree_edges: Set[Tuple[int, int, int]] = set()
    q = deque([root])
    while q:
        u = q.popleft()
        for lbl, nbrs in adj[u].items():
            for v in nbrs:
                if v not in tree_path:
                    tree_path[v] = tree_path[u] + (lbl,)
                    if lbl > 0:
                        tree_edges.add((u, lbl, v))
                    else:
                        tree_edges.add((v, -lbl, u))
                    q.append(v)
    basis: List[SignedWord] = []
    pos_edges: Set[Tuple[int, int, int]] = folded["pos_edges"]  # type: ignore[assignment]
    for u, lbl, v in sorted(pos_edges):
        if (u, lbl, v) not in tree_edges:
            w = free_reduce(tree_path[u] + (lbl,) + invert_signed(tree_path[v]))
            basis.append(w)
    return basis


def generate_whitehead_type2(d: int) -> List[Tuple[int, frozenset[int]]]:
    """Generate all non-trivial Type II Whitehead automorphisms (x, Z) of F_d.
    Here x in {+-1, ..., +-d} is the multiplier, Z is a subset of signed letters
    containing x and NOT containing -x, with 2 <= |Z| <= 2d-2.
    Action on positive letter a in {1..d}:
      - if a == x or a == -x: a -> a
      - if a in Z and -a in Z: a -> x^{-1} a x
      - if a in Z and -a not in Z: a -> a x
      - if a not in Z and -a in Z: a -> x^{-1} a
      - if a not in Z and -a not in Z: a -> a
    """
    signed_alph = [i for i in range(1, d + 1)] + [-i for i in range(1, d + 1)]
    autos: List[Tuple[int, frozenset]] = []
    for x in signed_alph:
        others = [y for y in signed_alph if y != x and y != -x]
        m = len(others)
        for mask in range(1, (1 << m) - 1):
            Z = frozenset([x] + [others[j] for j in range(m) if (mask >> j) & 1])
            autos.append((x, Z))
    return autos


_WH_CACHE: Dict[int, List[Tuple[int, frozenset]]] = {}


def apply_whitehead_type2(w: SignedWord, x: int, Z: frozenset) -> SignedWord:
    """Apply Whitehead automorphism (x, Z) to a signed word w."""
    out: List[int] = []
    for lbl in w:
        if lbl == x or lbl == -x:
            out.append(lbl)
        else:
            in_pos = lbl in Z
            in_neg = (-lbl) in Z
            if in_pos and in_neg:
                out.extend((-x, lbl, x))
            elif in_pos:
                out.extend((lbl, x))
            elif in_neg:
                out.extend((-x, lbl))
            else:
                out.append(lbl)
    return free_reduce(tuple(out))


def is_free_factor_subgroup(signed_words: Sequence[SignedWord], d: int) -> bool:
    """Decide whether H = <signed_words> <= F_d is a free factor of F_d
    via Stallings core folding + Gersten/Stallings/Silva-Weil Whitehead edge reduction.
    """
    folded = stallings_fold(signed_words, d, prune_root=True)
    rk = int(folded["rank"])
    if rk == 0:
        return True
    if rk == d:
        return bool(folded["is_full"])
    if int(folded["edges"]) == rk:
        return True

    if d not in _WH_CACHE:
        _WH_CACHE[d] = generate_whitehead_type2(d)
    autos = _WH_CACHE[d]

    cur_folded = folded
    while True:
        cur_edges = int(cur_folded["edges"])
        if cur_edges == rk:
            return True
        basis = extract_basis_from_core(cur_folded)
        improved = False
        for x, Z in autos:
            img = [apply_whitehead_type2(b, x, Z) for b in basis]
            nf = stallings_fold(img, d, prune_root=True)
            if int(nf["edges"]) < cur_edges:
                cur_folded = nf
                improved = True
                break
        if not improved:
            return False


def is_positive_tame_basis(words: Sequence[Word], d: int) -> bool:
    """Exact check whether positive words W = {w_1, ..., w_d} form a positive tame basis of F_d
    (reducible to A via inverse positive elementary Nielsen maps w_i -> w_j^{-1} w_i or w_i w_j^{-1})."""
    if len(words) != d:
        return False
    # Check distinct and nonempty
    if len(set(words)) != d or any(len(w) == 0 for w in words):
        return False
    start = tuple(sorted(words))
    target_len = d
    visited: Set[Tuple[Word, ...]] = {start}
    stack: List[Tuple[Word, ...]] = [start]
    while stack:
        cur = stack.pop()
        if sum(len(w) for w in cur) == target_len:
            # Must be all d distinct single letters
            if len({w[0] for w in cur}) == d:
                return True
            continue
        for i in range(d):
            wi = cur[i]
            li = len(wi)
            for j in range(d):
                if i == j:
                    continue
                wj = cur[j]
                lj = len(wj)
                if lj < li:
                    # Left cancel: wi = wj + rest
                    if wi[:lj] == wj:
                        rest = wi[lj:]
                        if rest not in cur:
                            nxt = tuple(sorted(cur[:i] + (rest,) + cur[i + 1:]))
                            if nxt not in visited:
                                visited.add(nxt)
                                stack.append(nxt)
                    # Right cancel: wi = rest + wj
                    if wi[li - lj:] == wj:
                        rest = wi[:li - lj]
                        if rest not in cur:
                            nxt = tuple(sorted(cur[:i] + (rest,) + cur[i + 1:]))
                            if nxt not in visited:
                                visited.add(nxt)
                                stack.append(nxt)
    return False


def classify_return_set(words: Sequence[Word], d: int) -> Dict[str, object]:
    """Classify a positive return set W subset A^+ in the 5-level free-group hierarchy."""
    sw = [to_signed(w) for w in words]
    folded = stallings_fold(sw, d, prune_root=False)
    k = len(words)
    rk = int(folded["rank"])
    is_free = (k == rk)
    is_basis = bool(is_free and folded["is_full"])
    is_tame = is_positive_tame_basis(words, d) if is_basis else False
    is_ff = is_free_factor_subgroup(sw, d) if is_free else False
    return {
        "size": k,
        "rank": rk,
        "index": folded["index"],
        "is_free": is_free,
        "is_free_factor": is_ff,
        "is_basis": is_basis,
        "is_positive_tame_basis": is_tame,
    }


# ---------------------------------------------------------------------------
# 5. Rauzy graphs and finite S-adic return-morphism DAG
# ---------------------------------------------------------------------------

def rauzy_graph(u: Word, n: int) -> Dict[str, object]:
    """Construct the Rauzy graph G_n([u]): vertices = L_n([u]), edges = L_{n+1}([u])."""
    verts = sorted(cyclic_factors_of_length(u, n))
    edges = sorted(cyclic_factors_of_length(u, n + 1))
    adj: Dict[Word, List[Tuple[Word, Word]]] = {v: [] for v in verts}
    for e in edges:
        src = e[:n]
        dst = e[1:]
        adj[src].append((dst, e))
    betti1 = len(edges) - len(verts) + 1
    return {
        "order": n,
        "vertices": verts,
        "edges": edges,
        "adj": adj,
        "v_count": len(verts),
        "e_count": len(edges),
        "betti1": betti1,
    }


def letter_derivation_dag(u: Word) -> Dict[str, object]:
    """Construct the finite letter-derivation (S-adic) DAG D_1([u]).
    Vertices are canonical unlabeled cyclic words reachable from [u] by iterated
    letter derivation D_a; edges record (src_canon, letter_a, dst_canon, return_morphism, fg_class).
    """
    root = canonical_unlabeled_necklace(u)
    nodes: Dict[Word, Dict[str, object]] = {}
    edges: List[Dict[str, object]] = []
    q = deque([root])
    seen: Set[Word] = {root}

    while q:
        cur = q.popleft()
        d_cur = len(set(cur))
        info = analyze_all_factors(cur)
        nodes[cur] = {
            "length": len(cur),
            "alphabet_size": d_cur,
            "is_acyclic": info["is_acyclic"],
            "K": info["K"],
        }
        if len(cur) == 1:
            continue
        for a in sorted(set(cur)):
            ret_list, derived = return_words_and_derived(cur, (a,))
            dst = canonical_unlabeled_necklace(derived)
            fg = classify_return_set(ret_list, d_cur)
            edges.append({
                "src": cur,
                "letter": a,
                "dst": dst,
                "returns": tuple(ret_list),
                "derived_len": len(derived),
                "alphabet_drop": d_cur - len(set(derived)),
                "fg_class": fg,
            })
            if dst not in seen:
                seen.add(dst)
                q.append(dst)

    return {
        "root": root,
        "nodes": nodes,
        "edges": edges,
    }


def build_truncated_rauzy_Hk(u: Word, w: Word, k: int) -> Tuple[Set[Word], Set[Tuple[Word, int, Word]]]:
    """Construct the w-truncated Rauzy graph H_k(w) for k >= len(w).
    Vertices are suffixes of length min(|w|+t, k) of w * p_w(i), where t is the
    distance back to the most recent ending occurrence of w in u^omega.
    At k = max(|w|+|r|-1) this is the prefix-trie flower graph of R^right_[u](w)
    with betti1 = |R_[u](w)|; at k = |w| it equals the Rauzy graph G_|w|([u]).
    """
    n = len(u)
    m = len(w)
    if k < m:
        raise ValueError("k must be >= len(w)")
    end_pos = {(i + m) % n for i in cyclic_occurrences(u, w)}
    verts_at: Dict[int, Word] = {}
    for i in range(n):
        t = 0
        while (i - t) % n not in end_pos:
            t += 1
        full_len = min(m + t, k)
        verts_at[i] = cyclic_factor(u, i - full_len, full_len)
    verts = set(verts_at.values())
    edges = {(verts_at[i], u[i], verts_at[(i + 1) % n]) for i in range(n)}
    return verts, edges


def return_deficiency_breakdown(u: Word, w: Word) -> Dict[str, object]:
    """For an acyclic cyclic word u and factor w, verify every layer of the
    H_k(w) -> tilde_H_{k-1}(w) -> H_{k-1}(w) tower and compute the exact
    return-deficiency decomposition:
        d - |R_[u](w)| = (d - 1 - s(|w|)) + sum_{k=|w|+1}^{M} sum_{v: w not prefix v} (c(E'_k(v)) - 1).
    """
    d = len(set(u))
    m = len(w)
    info = analyze_all_factors(u)
    assert info["is_acyclic"], "return_deficiency_breakdown requires an acyclic cyclic word"
    rets, _ = return_words_and_derived(u, w)
    M = max([m] + [m + len(r) - 1 for r in rets])
    s_vals: List[int] = info["s"]  # type: ignore[assignment]
    s_m = s_vals[m] if m < len(s_vals) else 0
    prefix_drop = (d - 1) - s_m

    vM, eM = build_truncated_rauzy_Hk(u, w, M)
    assert len(eM) - len(vM) + 1 == len(rets)
    vm, em = build_truncated_rauzy_Hk(u, w, m)
    gm = rauzy_graph(u, m)
    assert len(vm) == gm["v_count"] and len(em) == gm["e_count"]

    excursion_splits: List[Tuple[int, Word, int]] = []
    excursion_drop = 0
    for k in range(M, m, -1):
        vk, ek = build_truncated_rauzy_Hk(u, w, k)
        vk1, ek1 = build_truncated_rauzy_Hk(u, w, k - 1)
        # Out-determinism check
        assert len({(s, b) for (s, b, _) in ek}) == len(ek)
        fibres: Dict[Word, List[Word]] = defaultdict(list)
        for x in vk:
            v = x[1:] if len(x) == k else x
            fibres[v].append(x)
        tilde_v = 0
        tilde_e = 0
        for v, xs in fibres.items():
            if len(v) < k - 1 or v[:m] == w:
                assert xs == [v]
                tilde_v += 1
                tilde_e += sum(1 for (s, _, _) in ek if s == v)
            else:
                assert all(len(x) == k and x[1:] == v for x in xs)
                left_set = {x[0] for x in xs}
                bip_edges: Set[Tuple[int, int]] = set()
                targets_by_b: Dict[int, Word] = {}
                for s, b, dst in ek:
                    if s in xs:
                        bip_edges.add((s[0], b))
                        if b in targets_by_b:
                            assert targets_by_b[b] == dst
                        else:
                            targets_by_b[b] = dst
                right_set = {b for (_, b) in bip_edges}
                inv = extension_graph_invariants(left_set, right_set, bip_edges)
                assert inv["is_acyclic"]
                comps = int(inv["components"])
                tilde_v += comps
                tilde_e += len(right_set)
                if comps > 1:
                    excursion_splits.append((k - 1, v, comps - 1))
                    excursion_drop += comps - 1
        assert (len(ek) - len(vk) + 1) == (tilde_e - tilde_v + 1)
        assert tilde_e == len(ek1)

    assert d - len(rets) == prefix_drop + excursion_drop
    return {
        "d": d,
        "return_count": len(rets),
        "M": M,
        "prefix_drop": prefix_drop,
        "excursion_drop": excursion_drop,
        "excursion_splits": excursion_splits,
    }

