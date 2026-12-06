"""Exact reference algorithms for compatible-cut return derivation,
iterated derivation composition, bispecial canonicalisation, and
Stallings-folding free-group analysis on finite cyclic and linear words.
"""

from __future__ import annotations

from collections import defaultdict, deque
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# Basic cyclic-word factor, occurrence, extension-graph, and special utilities
# ---------------------------------------------------------------------------

def is_primitive(w: str) -> bool:
    """Return True iff w is nonempty and not a proper power z^k (k >= 2)."""
    n = len(w)
    if n == 0:
        return False
    return (w + w).find(w, 1) == n


def canonical_necklace(w: str) -> str:
    """Return the lexicographically minimal cyclic rotation of w."""
    n = len(w)
    if n == 0:
        return ""
    ww = w + w
    return min(ww[i : i + n] for i in range(n))


def cyclic_factor_at(w: str, start: int, length: int) -> str:
    """Return w^omega[start : start + length]."""
    n = len(w)
    if length == 0:
        return ""
    s = start % n
    reps = (s + length + n - 1) // n
    return (w * reps)[s : s + length]


def cyclic_occurrences(w: str, u: str) -> Tuple[int, ...]:
    """Return sorted start positions in 0..len(w)-1 where u occurs in w^omega."""
    n = len(w)
    m = len(u)
    if m == 0:
        return tuple(range(n))
    reps = (n + m + n - 1) // n + 1
    ww = w * reps
    return tuple(i for i in range(n) if ww[i : i + m] == u)


def cyclic_factors_up_to(w: str, max_len: Optional[int] = None) -> Dict[int, Set[str]]:
    """Return {L: set of cyclic factors of w of length L} for 0 <= L <= max_len."""
    n = len(w)
    if max_len is None:
        max_len = n
    out: Dict[int, Set[str]] = {0: {""}}
    reps = (n + max_len + n - 1) // n + 1
    ww = w * reps
    for L in range(1, max_len + 1):
        out[L] = {ww[i : i + L] for i in range(n)}
    return out


def extension_graph(w: str, u: str) -> Tuple[Set[str], Set[str], Set[Tuple[str, str]]]:
    """Return (L(u), R(u), E(u)) for cyclic factor u in w^omega.

    Vertices of E(u) are (a, b) with a in L(u), b in R(u), aub in F_cyc(w).
    """
    n = len(w)
    m = len(u)
    occs = cyclic_occurrences(w, u)
    L_set: Set[str] = set()
    R_set: Set[str] = set()
    edges: Set[Tuple[str, str]] = set()
    for i in occs:
        a = w[(i - 1) % n]
        b = w[(i + m) % n]
        L_set.add(a)
        R_set.add(b)
        edges.add((a, b))
    return L_set, R_set, edges


def bipartite_topology(
    left: Set[str], right: Set[str], edges: Set[Tuple[str, str]]
) -> Tuple[int, int, int]:
    """Return (num_components, first_betti, multiplicity) of bipartite graph (left, right, edges).

    multiplicity = |E| - |left| - |right| + 1 = b_1 - (c - 1).
    """
    adj: Dict[Tuple[int, str], List[Tuple[int, str]]] = {}
    for a in left:
        adj[(0, a)] = []
    for b in right:
        adj[(1, b)] = []
    for a, b in edges:
        adj[(0, a)].append((1, b))
        adj[(1, b)].append((0, a))
    visited: Set[Tuple[int, str]] = set()
    comps = 0
    for v in adj:
        if v not in visited:
            comps += 1
            q = deque([v])
            visited.add(v)
            while q:
                cur = q.popleft()
                for nxt in adj[cur]:
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)
    V = len(left) + len(right)
    E = len(edges)
    b1 = E - V + comps
    mult = E - V + 1  # = b1 - (comps - 1)
    return comps, b1, mult


def is_tree_extension(w: str, u: str) -> bool:
    """Return True iff the extension graph E_w(u) is a tree (c=1, b1=0)."""
    L_set, R_set, edges = extension_graph(w, u)
    if not L_set and not R_set:
        return False
    c, b1, _ = bipartite_topology(L_set, R_set, edges)
    return c == 1 and b1 == 0


def bilateral_multiplicity(w: str, u: str) -> int:
    """Return Cassaigne's bilateral multiplicity m_w(u) = |E| - |L| - |R| + 1."""
    L_set, R_set, edges = extension_graph(w, u)
    return len(edges) - len(L_set) - len(R_set) + 1


def unicity_threshold(w: str) -> int:
    """Return smallest L >= 0 such that every cyclic factor of length L occurs uniquely."""
    n = len(w)
    for L in range(n + 1):
        facs = cyclic_factors_up_to(w, L)[L]
        if len(facs) == n:
            return L
    return n


def special_factors(w: str) -> Tuple[Set[str], Set[str], Set[str]]:
    """Return (LS(w), RS(w), BS(w)) of all left-special, right-special, bispecial cyclic factors.

    For primitive w, all special factors have length < unicity_threshold(w) <= n - 1.
    Includes empty word epsilon whenever |alph(w)| >= 2.
    """
    K = unicity_threshold(w)
    facs = cyclic_factors_up_to(w, max(0, K - 1))
    ls: Set[str] = set()
    rs: Set[str] = set()
    bs: Set[str] = set()
    for L in range(0, K):
        for u in facs[L]:
            L_set, R_set, _ = extension_graph(w, u)
            is_l = len(L_set) >= 2
            is_r = len(R_set) >= 2
            if is_l:
                ls.add(u)
            if is_r:
                rs.add(u)
            if is_l and is_r:
                bs.add(u)
    return ls, rs, bs


# ---------------------------------------------------------------------------
# Cut derivation (general cut sets, single factors, letter subsets, factor sets)
# ---------------------------------------------------------------------------

def cut_derivation(
    w: str, cut_positions: Sequence[int]
) -> Tuple[Tuple[int, ...], Tuple[str, ...], Dict[int, str]]:
    """Cut cyclic word w at sorted positions C subseteq Z/nZ (nonempty).

    Returns:
      - derived_word: tuple of integer symbol IDs 0..|R|-1 (length |C|),
        with symbols numbered in order of first appearance starting at min(C)
        (lexicographically sorted return words -> canonical alphabet bijection).
      - return_words: tuple of distinct return words sorted lexicographically.
      - morphism: dict mapping symbol_id -> return word string.
    """
    n = len(w)
    pos = sorted(set(p % n for p in cut_positions))
    if not pos:
        raise ValueError("cut_positions must be nonempty")
    blocks: List[str] = []
    c = len(pos)
    for idx in range(c):
        start = pos[idx]
        nxt = pos[(idx + 1) % c]
        length = (nxt - start) % n
        if length == 0:
            length = n
        blocks.append(cyclic_factor_at(w, start, length))
    ret_words = tuple(sorted(set(blocks)))
    word_to_id = {rw: i for i, rw in enumerate(ret_words)}
    derived = tuple(word_to_id[b] for b in blocks)
    morph = {i: rw for i, rw in enumerate(ret_words)}
    return derived, ret_words, morph


def factor_derivation(
    w: str, u: str
) -> Tuple[Tuple[int, ...], Tuple[str, ...], Dict[int, str]]:
    """Right-return derivation D_u(w) for nonempty cyclic factor u."""
    if len(u) == 0:
        raise ValueError("u must be nonempty")
    occs = cyclic_occurrences(w, u)
    if not occs:
        raise ValueError(f"factor {u!r} does not occur in {w!r}")
    return cut_derivation(w, occs)


def subset_derivation(
    w: str, S: Iterable[str]
) -> Tuple[Tuple[int, ...], Tuple[str, ...], Dict[int, str]]:
    """Subset-cut return derivation D_S(w) for nonempty letter subset S subseteq alph(w)."""
    S_set = set(S)
    if not S_set:
        raise ValueError("S must be nonempty")
    occs = [i for i, ch in enumerate(w) if ch in S_set]
    if not occs:
        raise ValueError(f"subset {S_set!r} does not occur in {w!r}")
    return cut_derivation(w, occs)


def derived_tuples_isomorphic(d1: Tuple[int, ...], d2: Tuple[int, ...]) -> bool:
    """Check if two cyclic words over integer alphabets are equal up to rotation and alphabet bijection."""
    if len(d1) != len(d2):
        return False
    m = len(d1)
    if m == 0:
        return True
    for shift in range(m):
        bij: Dict[int, int] = {}
        inv: Dict[int, int] = {}
        ok = True
        for i in range(m):
            a = d1[i]
            b = d2[(i + shift) % m]
            if a in bij:
                if bij[a] != b:
                    ok = False
                    break
            else:
                if b in inv:
                    ok = False
                    break
                bij[a] = b
                inv[b] = a
        if ok:
            return True
    return False


# ---------------------------------------------------------------------------
# H1: Factor equivalences and bispecial canonicalisation
# ---------------------------------------------------------------------------

def bispecial_closure(w: str, u: str) -> Tuple[str, int, int]:
    """For a repeated cyclic factor u (c_w(u) >= 2), compute its unique bispecial closure
    bar(u) = p u s (with |p| left unique extensions and |s| right unique extensions).

    Returns (bar_u, len_p, len_s). Raises ValueError if c_w(u) < 2.
    """
    occs = cyclic_occurrences(w, u)
    if len(occs) < 2:
        raise ValueError("bispecial_closure requires a repeated factor (c_w(u) >= 2)")
    cur = u
    len_s = 0
    while True:
        _, R_set, _ = extension_graph(w, cur)
        if len(R_set) == 1:
            b = next(iter(R_set))
            cur = cur + b
            len_s += 1
        else:
            break
    len_p = 0
    while True:
        L_set, _, _ = extension_graph(w, cur)
        if len(L_set) == 1:
            a = next(iter(L_set))
            cur = a + cur
            len_p += 1
        else:
            break
    return cur, len_p, len_s


def shift_canonical_cut(occs: Sequence[int], n: int) -> Tuple[int, ...]:
    """Canonical representative of the cyclic shift orbit {C + t mod n : t in Z/nZ}."""
    s = sorted(set(p % n for p in occs))
    return min(tuple(sorted((p + t) % n for p in s)) for t in range(n))


def factor_equivalence_classes(w: str) -> Dict[str, object]:
    """Partition all repeated nonempty cyclic factors of w under:
      - exact_occ: Occ_w(u) == Occ_w(v)  (bijects with RS^+(w))
      - ctx_equiv: same bispecial closure bar(u)  (bijects with BS^+(w))
      - shift_occ: Occ_w(v) == Occ_w(u) + t mod n
    Also returns any gapped shift-equivalent distinct bispecial pairs.
    """
    n = len(w)
    K = unicity_threshold(w)
    facs_by_len = cyclic_factors_up_to(w, max(1, K - 1))
    repeated: List[str] = []
    for L in range(1, K):
        for u in sorted(facs_by_len[L]):
            if len(cyclic_occurrences(w, u)) >= 2:
                repeated.append(u)

    exact_classes: Dict[Tuple[int, ...], List[str]] = defaultdict(list)
    ctx_classes: Dict[str, List[str]] = defaultdict(list)
    shift_classes: Dict[Tuple[int, ...], List[str]] = defaultdict(list)

    for u in repeated:
        occs = cyclic_occurrences(w, u)
        exact_classes[occs].append(u)
        bu, _, _ = bispecial_closure(w, u)
        ctx_classes[bu].append(u)
        shift_classes[shift_canonical_cut(occs, n)].append(u)

    _, rs, bs = special_factors(w)
    rs_pos = {u for u in rs if len(u) >= 1}
    bs_pos = {u for u in bs if len(u) >= 1}

    # Group bispecial factors by shift orbit of their occurrence sets
    bs_by_shift: Dict[Tuple[int, ...], List[str]] = defaultdict(list)
    for b in sorted(bs_pos):
        bs_by_shift[shift_canonical_cut(cyclic_occurrences(w, b), n)].append(b)
    gapped_bs_groups = [grp for grp in bs_by_shift.values() if len(grp) >= 2]

    return {
        "repeated": repeated,
        "exact_classes": dict(exact_classes),
        "ctx_classes": dict(ctx_classes),
        "shift_classes": dict(shift_classes),
        "rs_pos": rs_pos,
        "bs_pos": bs_pos,
        "gapped_bs_groups": gapped_bs_groups,
    }


# ---------------------------------------------------------------------------
# H2: Durand composition and prefix-cone factorisation
# ---------------------------------------------------------------------------

def prefix_cone_decomposition(
    w: str, u: str, v: str
) -> Tuple[Tuple[int, ...], str, Set[int]]:
    """For nonempty cyclic factors u, v of w with u a prefix of v:
    Decompose v = tau_u(q) * p where |tau_u(q)| is the last complete occurrence
    of u inside v, and return (q, p, S_u(p)) where
      S_u(p) = {b in B_u : p is a prefix of tau_u(b) + u}.
    """
    if not v.startswith(u) or len(u) == 0:
        raise ValueError("u must be a nonempty prefix of v")
    _, ret_words, morph = factor_derivation(w, u)
    word_to_id = {rw: i for i, rw in enumerate(ret_words)}

    # Find all complete occurrences of u inside v
    deltas: List[int] = []
    m = len(u)
    for i in range(len(v) - m + 1):
        if v[i : i + m] == u:
            deltas.append(i)
    assert deltas and deltas[0] == 0

    q_list: List[int] = []
    for idx in range(len(deltas) - 1):
        blk = v[deltas[idx] : deltas[idx + 1]]
        if blk not in word_to_id:
            raise AssertionError(f"Return block {blk!r} not in R_w({u!r})")
        q_list.append(word_to_id[blk])
    q = tuple(q_list)
    p = v[deltas[-1] :]

    cone: Set[int] = set()
    for sym, rw in morph.items():
        if (rw + u).startswith(p):
            cone.add(sym)
    return q, p, cone


def cone_occurrences_in_derived(
    derived: Tuple[int, ...], q: Tuple[int, ...], cone: Set[int]
) -> Tuple[int, ...]:
    """Return sorted indices j in 0..len(derived)-1 where derived^omega[j:j+|q|]==q
    and derived^omega[j+|q|] in cone.
    """
    m = len(derived)
    ql = len(q)
    out: List[int] = []
    for j in range(m):
        ok = True
        for t in range(ql):
            if derived[(j + t) % m] != q[t]:
                ok = False
                break
        if ok and derived[(j + ql) % m] in cone:
            out.append(j)
    return tuple(out)


def single_factor_exists_for_cut(
    derived: Tuple[int, ...], target_positions: Tuple[int, ...]
) -> Optional[Tuple[Tuple[int, ...], int]]:
    """Check whether target_positions equals Occ_derived(v') + shift (mod len(derived))
    for SOME cyclic factor v' of derived (including empty factor if target_positions is all).

    Returns (v', shift) if found, else None.
    """
    m = len(derived)
    target_set = set(target_positions)
    if len(target_set) == m:
        return ((), 0)
    # Any cyclic factor of length > m has the same occurrence set as its length-m prefix
    # (or occurs at most once if derived is primitive, or periodically if periodic).
    # Check all lengths 1..m (sufficient since derived^omega has period m).
    seen_factors: Set[Tuple[int, ...]] = set()
    for L in range(1, m + 1):
        for start in range(m):
            fac = tuple(derived[(start + t) % m] for t in range(L))
            if fac in seen_factors:
                continue
            seen_factors.add(fac)
            occs = [
                j
                for j in range(m)
                if all(derived[(j + t) % m] == fac[t] for t in range(L))
            ]
            if len(occs) != len(target_set):
                continue
            for shift in range(m):
                if {(j + shift) % m for j in occs} == target_set:
                    return (fac, shift)
    return None


# ---------------------------------------------------------------------------
# H3: Subset-cut return words, G^+_S(w), and Stallings folding in F_A
# ---------------------------------------------------------------------------

def subset_return_topology(w: str, S: Iterable[str]) -> Dict[str, object]:
    """Compute exact subset-return invariants for nonempty S subseteq alph(w):
      - R_w(S), U_T = F_cyc(w) cap (A\\S)^*
      - sum_{u in U_T} m_w(u), sum_{u in U_T} e_{SS}(u)
      - bipartite right-extension graph G^+_S(w) between R_w(S) and S:
        components c, first Betti b_1, right-branching excess Delta^+_S
      - Stallings folding of R_w(S) in F_A: rank, basis status, core-size, index_if_finite.
    """
    A = set(w)
    S_set = set(S)
    if not S_set or not S_set.issubset(A):
        raise ValueError("S must be a nonempty subset of alph(w)")
    T_set = A - S_set
    n = len(w)

    # Enumerate U_T = F_cyc(w) cap T^* (always finite since S_set != empty)
    U_T: Set[str] = {""}
    for L in range(1, n):
        found_any = False
        for i in range(n):
            f = cyclic_factor_at(w, i, L)
            if all(ch in T_set for ch in f):
                U_T.add(f)
                found_any = True
        if not found_any:
            break

    sum_m = 0
    sum_e_SS = 0
    all_U_T_tree = True
    all_U_T_acyclic = True
    for u in U_T:
        L_u, R_u, E_u = extension_graph(w, u)
        c_u, b1_u, m_u = bipartite_topology(L_u, R_u, E_u)
        sum_m += m_u
        if not (c_u == 1 and b1_u == 0):
            all_U_T_tree = False
        if b1_u != 0:
            all_U_T_acyclic = False
        sum_e_SS += sum(1 for a, b in E_u if a in S_set and b in S_set)

    derived, ret_words, morph = subset_derivation(w, S_set)
    # Build bipartite graph G^+_S(w) between R_w(S) and S
    # Edge (r, s') iff r followed immediately by s' in w^omega at some S-cut occurrence
    pos = sorted(i for i, ch in enumerate(w) if ch in S_set)
    g_edges: Set[Tuple[str, str]] = set()
    c_pos = len(pos)
    for idx in range(c_pos):
        start = pos[idx]
        nxt = pos[(idx + 1) % c_pos]
        length = (nxt - start) % n
        if length == 0:
            length = n
        rw = cyclic_factor_at(w, start, length)
        next_s = w[nxt]
        g_edges.add((rw, next_s))

    c_G, b1_G, mult_G = bipartite_topology(set(ret_words), S_set, g_edges)
    delta_plus = len(g_edges) - len(ret_words)

    stall = stallings_fold(ret_words, sorted(A))

    return {
        "A": sorted(A),
        "S": sorted(S_set),
        "T": sorted(T_set),
        "U_T": sorted(U_T, key=lambda x: (len(x), x)),
        "sum_m_U_T": sum_m,
        "sum_e_SS": sum_e_SS,
        "all_U_T_tree": all_U_T_tree,
        "all_U_T_acyclic": all_U_T_acyclic,
        "return_words": ret_words,
        "derived": derived,
        "G_plus_edges": sorted(g_edges),
        "c_G": c_G,
        "b1_G": b1_G,
        "delta_plus": delta_plus,
        "stallings": stall,
    }


def stallings_fold(words: Sequence[str], alphabet: Sequence[str]) -> Dict[str, object]:
    """Exact Stallings folding of a finite set of positive words in the free group F(alphabet).

    Builds the bouquet of loops at basepoint 0, folds iteratively until immersed,
    then computes:
      - rank: Betti number |E| - |V| + 1 of the folded graph (rank of <words> <= F_A)
      - is_free_generating_set: rank == len(words) (no nontrivial relation among words)
      - generates_full_group: folded graph is the single-vertex full rose of size |A|
      - is_basis_of_FA: generates_full_group and len(words) == len(alphabet)
      - finite_index: index [F_A : <words>] if folded core is a finite covering of the rose, else None
      - num_vertices, num_edges of folded graph.
    """
    alpha = list(alphabet)
    # Directed edges labeled by letters a in alpha:
    # out_adj[v][a] = set of target vertices u (edge v --a--> u)
    # in_adj[v][a] = set of source vertices u (edge u --a--> v)
    parent: Dict[int, int] = {0: 0}

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    out_adj: Dict[int, Dict[str, Set[int]]] = defaultdict(lambda: defaultdict(set))
    in_adj: Dict[int, Dict[str, Set[int]]] = defaultdict(lambda: defaultdict(set))

    next_v = 1
    for w in words:
        if not w:
            continue
        cur = 0
        for idx, ch in enumerate(w):
            nxt = 0 if idx == len(w) - 1 else next_v
            if nxt == next_v:
                parent[next_v] = next_v
                next_v += 1
            out_adj[cur][ch].add(nxt)
            in_adj[nxt][ch].add(cur)
            cur = nxt

    def merge(u: int, v: int) -> None:
        ru, rv = find(u), find(v)
        if ru == rv:
            return
        # Always keep 0 as root if present
        if rv == 0:
            ru, rv = rv, ru
        parent[rv] = ru
        # Move all outgoing and incoming edges of rv to ru
        for ch, targets in list(out_adj[rv].items()):
            for t in list(targets):
                rt = find(t)
                in_adj[rt][ch].discard(rv)
                out_adj[ru][ch].add(rt)
                in_adj[rt][ch].add(ru)
            out_adj[rv][ch].clear()
        for ch, sources in list(in_adj[rv].items()):
            for s in list(sources):
                rs = find(s)
                out_adj[rs][ch].discard(rv)
                in_adj[ru][ch].add(rs)
                out_adj[rs][ch].add(ru)
            in_adj[rv][ch].clear()
        out_adj.pop(rv, None)
        in_adj.pop(rv, None)

    # Iteratively fold until every vertex has out-degree <= 1 and in-degree <= 1 per letter
    changed = True
    while changed:
        changed = False
        active_verts = [v for v in list(parent.keys()) if find(v) == v]
        for v in active_verts:
            if find(v) != v:
                continue
            for ch in list(out_adj[v].keys()):
                targets = {find(t) for t in out_adj[v][ch]}
                out_adj[v][ch] = targets
                if len(targets) > 1:
                    t_list = sorted(targets)
                    for t in t_list[1:]:
                        merge(t_list[0], t)
                    changed = True
                    break
            if changed:
                break
            for ch in list(in_adj[v].keys()):
                sources = {find(s) for s in in_adj[v][ch]}
                in_adj[v][ch] = sources
                if len(sources) > 1:
                    s_list = sorted(sources)
                    for s in s_list[1:]:
                        merge(s_list[0], s)
                    changed = True
                    break
            if changed:
                break

    # Collect active vertices and edges
    verts = {find(v) for v in parent}
    edges: Set[Tuple[int, str, int]] = set()
    for v in verts:
        for ch, targets in out_adj[v].items():
            for t in targets:
                edges.add((v, ch, find(t)))

    # Prune valence-1 vertices other than basepoint 0 (no need for rank, needed for core / index)
    V_count = len(verts)
    E_count = len(edges)
    rank = E_count - V_count + 1

    # Check if full covering of rose (every vertex has out-degree 1 and in-degree 1 for every letter)
    out_deg = defaultdict(set)
    in_deg = defaultdict(set)
    for u, ch, v in edges:
        out_deg[u].add(ch)
        in_deg[v].add(ch)
    alpha_set = set(alpha)
    is_covering = all(
        out_deg[v] == alpha_set and in_deg[v] == alpha_set for v in verts
    )
    finite_index = V_count if is_covering else None
    generates_full = is_covering and V_count == 1
    nonempty_count = sum(1 for w in words if len(w) > 0)
    is_free_gen = (rank == nonempty_count) and (len(set(words)) == len(words))
    is_basis = generates_full and is_free_gen and (nonempty_count == len(alpha))

    return {
        "rank": rank,
        "num_words": len(words),
        "num_vertices": V_count,
        "num_edges": E_count,
        "generates_full_group": generates_full,
        "is_free_generating_set": is_free_gen,
        "is_basis_of_FA": is_basis,
        "finite_index": finite_index,
    }


# ---------------------------------------------------------------------------
# H4: Boundary-annotated linear-word derivation and composition
# ---------------------------------------------------------------------------

def linear_occurrences(w: str, u: str) -> Tuple[int, ...]:
    """Return sorted start positions 0 <= i <= len(w)-len(u) where u occurs in linear word w."""
    if len(u) == 0:
        return tuple(range(len(w) + 1))
    m = len(u)
    return tuple(i for i in range(len(w) - m + 1) if w[i : i + m] == u)


def linear_boundary_derivation(
    w: str, u: str
) -> Tuple[str, Tuple[int, ...], str, Tuple[str, ...], Dict[int, str]]:
    """Compute boundary-annotated linear derivation hat{D}_u(w) = (p_u, D_u(w), s_u, R_lin, tau_u).

    Requires u nonempty and occurring at least once in w.
    Satisfies exact reconstruction: w == p_u + ''.join(tau_u[b] for b in D_u(w)) + s_u.
    """
    if len(u) == 0:
        raise ValueError("u must be nonempty")
    occs = linear_occurrences(w, u)
    if not occs:
        raise ValueError(f"factor {u!r} does not occur in linear word {w!r}")
    p_u = w[: occs[0]]
    s_u = w[occs[-1] :]
    blocks = [w[occs[j] : occs[j + 1]] for j in range(len(occs) - 1)]
    ret_words = tuple(sorted(set(blocks)))
    word_to_id = {rw: i for i, rw in enumerate(ret_words)}
    derived = tuple(word_to_id[b] for b in blocks)
    morph = {i: rw for i, rw in enumerate(ret_words)}
    return p_u, derived, s_u, ret_words, morph


def linear_reconstruct(
    p_u: str, derived: Tuple[int, ...], s_u: str, morph: Dict[int, str]
) -> str:
    """Exact inverse of linear_boundary_derivation."""
    return p_u + "".join(morph[b] for b in derived) + s_u


def linear_tuple_occurrences(
    seq: Tuple[int, ...], pat: Tuple[int, ...]
) -> Tuple[int, ...]:
    """Return sorted start positions where pat occurs in linear integer tuple seq."""
    m = len(pat)
    if m == 0:
        return tuple(range(len(seq) + 1))
    return tuple(i for i in range(len(seq) - m + 1) if seq[i : i + m] == pat)


def linear_boundary_derivation_tuple(
    seq: Tuple[int, ...], pat: Tuple[int, ...]
) -> Tuple[
    Tuple[int, ...],
    Tuple[int, ...],
    Tuple[int, ...],
    Tuple[Tuple[int, ...], ...],
    Dict[int, Tuple[int, ...]],
]:
    """Boundary-annotated linear derivation on integer-alphabet tuples."""
    if len(pat) == 0:
        raise ValueError("pat must be nonempty")
    occs = linear_tuple_occurrences(seq, pat)
    if not occs:
        raise ValueError("pat does not occur in seq")
    p_v = seq[: occs[0]]
    s_v = seq[occs[-1] :]
    blocks = [seq[occs[j] : occs[j + 1]] for j in range(len(occs) - 1)]
    ret_words = tuple(sorted(set(blocks)))
    w2i = {rw: i for i, rw in enumerate(ret_words)}
    derived = tuple(w2i[b] for b in blocks)
    morph = {i: rw for i, rw in enumerate(ret_words)}
    return p_v, derived, s_v, ret_words, morph


# ---------------------------------------------------------------------------
# Word family generators (Christoffel, Tribonacci / Arnoux-Rauzy, necklaces)
# ---------------------------------------------------------------------------

def christoffel_word(a_count: int, b_count: int) -> str:
    """Lower Christoffel word with a_count 'a's and b_count 'b's (gcd(a_count, b_count) == 1)."""
    from math import gcd

    if a_count <= 0 or b_count <= 0 or gcd(a_count, b_count) != 1:
        raise ValueError("Need positive coprime counts")
    n = a_count + b_count
    # Standard lower Christoffel word: step from (0,0) to (a_count, b_count)
    # Using Beatty/rotation rule: b at step k iff floor((k+1)*b/n) > floor(k*b/n)
    out = []
    for k in range(n):
        if ((k + 1) * b_count) // n > (k * b_count) // n:
            out.append("b")
        else:
            out.append("a")
    return "".join(out)


def tribonacci_word(order: int) -> str:
    """Apply Tribonacci morphism a->ab, b->ac, c->a `order` times to 'a'."""
    w = "a"
    sub = {"a": "ab", "b": "ac", "c": "a"}
    for _ in range(order):
        w = "".join(sub[ch] for ch in w)
    return w


def quadbonacci_word(order: int) -> str:
    """Apply 4-bonacci morphism a->ab, b->ac, c->ad, d->a `order` times to 'a'."""
    w = "a"
    sub = {"a": "ab", "b": "ac", "c": "ad", "d": "a"}
    for _ in range(order):
        w = "".join(sub[ch] for ch in w)
    return w


def all_primitive_necklaces(alphabet: str, length: int, full_alphabet: bool = True) -> List[str]:
    """Generate all canonical primitive necklaces of given length over alphabet."""
    alpha_set = set(alphabet)
    seen: Set[str] = set()
    res: List[str] = []

    def gen(prefix: List[str]) -> None:
        if len(prefix) == length:
            w = "".join(prefix)
            if full_alphabet and set(w) != alpha_set:
                return
            if not is_primitive(w):
                return
            c = canonical_necklace(w)
            if c not in seen:
                seen.add(c)
                res.append(c)
            return
        for ch in alphabet:
            prefix.append(ch)
            gen(prefix)
            prefix.pop()

    gen([])
    return sorted(res)


# ---------------------------------------------------------------------------
# Compatible-cut poset & exact E_{D_S}(eps) topological decomposition
# ---------------------------------------------------------------------------

def compatible_cut_poset(w: str) -> Dict[str, object]:
    """Construct the compatible-cut poset on repeated nonempty cyclic factors of w.

    Nodes are exact occurrence-set classes indexed by their unique maximal
    right-special representative u in RS^+(w).
    Edges (u -> v) are strict prefix coarsenings u <_pref v (so Occ_w(v) subseteq Occ_w(u))
    classified into:
      - 'single-factor-direct': |S_u(p)| in {1, |R_w(u)|} (immediate single factor v' in {q, qb})
      - 'cone-accidental': 1 < |S_u(p)| < |R_w(u)|, yet a shifted single factor v' happens to match
      - 'cone-obstructed': 1 < |S_u(p)| < |R_w(u)| and NO single factor of D_u(w) realises Occ_w(v)
    """
    info = factor_equivalence_classes(w)
    rs_reps = sorted(info["rs_pos"], key=lambda s: (len(s), s))
    occ_map = {u: cyclic_occurrences(w, u) for u in rs_reps}
    deriv_cache = {u: factor_derivation(w, u) for u in rs_reps}

    prefix_edges = []
    for u in rs_reps:
        du, rw_u, _ = deriv_cache[u]
        for v in rs_reps:
            if v == u or not v.startswith(u):
                continue
            q, p, cone = prefix_cone_decomposition(w, u, v)
            cone_idx = cone_occurrences_in_derived(du, q, cone)
            if len(cone) == 1:
                b = next(iter(cone))
                kind = "single-factor-direct"
                witness = (q + (b,), 0)
            elif len(cone) == len(rw_u):
                kind = "single-factor-direct"
                witness = (q, 0)
            else:
                sf = single_factor_exists_for_cut(du, cone_idx)
                if sf is not None:
                    kind = "cone-accidental"
                    witness = sf
                else:
                    kind = "cone-obstructed"
                    witness = (q, tuple(sorted(cone)))
            prefix_edges.append(
                {
                    "u": u,
                    "v": v,
                    "q": q,
                    "p": p,
                    "cone": tuple(sorted(cone)),
                    "num_returns_u": len(rw_u),
                    "kind": kind,
                    "witness": witness,
                }
            )

    # Also build general exact inclusion edges Occ_w(v) strict-subset Occ_w(u)
    inclusion_edges = []
    occ_sets = {u: set(occ_map[u]) for u in rs_reps}
    for u in rs_reps:
        for v in rs_reps:
            if u != v and occ_sets[v] < occ_sets[u]:
                inclusion_edges.append((u, v))

    return {
        "rs_nodes": rs_reps,
        "bs_classes": info["ctx_classes"],
        "gapped_bs_groups": info["gapped_bs_groups"],
        "prefix_edges": prefix_edges,
        "inclusion_edges": inclusion_edges,
    }


def derived_eps_topology_analysis(w: str, S: Iterable[str]) -> Dict[str, object]:
    """Compute exact topology of E_{D_S(w)}(eps) and test the (U_T, V)-tree contraction formula.

    Returns actual (c_d, b1_d) of E_{D_S(w)}(eps), whether the (U_T, V)-tree hypothesis holds,
    and (when it holds) the exact predicted (c_G, sum_{v in R_w(S)} (c(T_{R_S(v)}(v)) - 1))
    together with per-return-word contraction defect c_Q(v) - 1.
    """
    A = set(w)
    S_set = set(S)
    n = len(w)
    res = subset_return_topology(w, S_set)
    U_T = res["U_T"]
    V = sorted({s + u for s in S_set for u in U_T if cyclic_occurrences(w, s + u)})

    # Actual E_{D_S(w)}(eps)
    der = res["derived"]
    m = len(der)
    E_d = {(str(der[i]), str(der[(i + 1) % m])) for i in range(m)}
    L_d = {str(x) for x in set(der)}
    c_d, b1_d, mult_d = bipartite_topology(L_d, L_d, E_d)

    # Check (U_T, V)-tree hypothesis
    uv_tree_hyp = res["all_U_T_tree"]
    if uv_tree_hyp:
        for v in V:
            for u in U_T:
                uv = u + v
                if cyclic_occurrences(w, uv) and not is_tree_extension(w, uv):
                    uv_tree_hyp = False
                    break
            if not uv_tree_hyp:
                break

    per_v_defect: Dict[str, int] = {}
    pred_b1: Optional[int] = None
    if uv_tree_hyp:
        pos = sorted(i for i, ch in enumerate(w) if ch in S_set)
        c_pos = len(pos)
        pred_b1 = 0
        for v in res["return_words"]:
            left_v: Set[str] = set()
            right_v: Set[str] = set()
            edges_v: Set[Tuple[str, str]] = set()
            for idx in range(c_pos):
                start = pos[idx]
                nxt = pos[(idx + 1) % c_pos]
                r1_len = (nxt - start) % n
                if r1_len == 0:
                    r1_len = n
                r1 = cyclic_factor_at(w, start, r1_len)
                if cyclic_factor_at(w, nxt, len(v)) == v:
                    a = w[(nxt + len(v)) % n]
                    left_v.add(r1)
                    right_v.add(a)
                    edges_v.add((r1, a))
            Q = right_v & S_set
            edges_Q = {(r1, q) for r1, q in edges_v if q in Q}
            N_Q = {r1 for r1, _ in edges_Q}
            c_Q, b1_Q, _ = bipartite_topology(N_Q, Q, edges_Q)
            per_v_defect[v] = c_Q - 1
            pred_b1 += c_Q - 1

    return {
        "c_G": res["c_G"],
        "b1_G": res["b1_G"],
        "c_d": c_d,
        "b1_d": b1_d,
        "mult_d": mult_d,
        "uv_tree_hyp": uv_tree_hyp,
        "pred_c_d": res["c_G"] if uv_tree_hyp else None,
        "pred_b1_d": pred_b1,
        "per_v_defect": per_v_defect,
        "return_words": res["return_words"],
        "stallings": res["stallings"],
    }


def iet3_periodic_word(l1: int, l2: int, l3: int) -> Optional[str]:
    """Generate the periodic 3-IET cyclic word on Z/(l1+l2+l3) with permutation (3, 2, 1),
    if it forms a single full orbit of length N = l1 + l2 + l3.
    """
    N = l1 + l2 + l3
    x = 0
    vis: Set[int] = set()
    chars: List[str] = []
    while x not in vis:
        vis.add(x)
        if x < l1:
            chars.append("a")
            x = x + l2 + l3
        elif x < l1 + l2:
            chars.append("b")
            x = x + l3 - l1
        else:
            chars.append("c")
            x = x - l1 - l2
    if len(chars) != N:
        return None
    return "".join(chars)


def rotation3_word(i1: int, i2: int, i3: int, step: int) -> str:
    """Generate the cyclic 3-interval rotation coding of x -> (x + step) mod (i1 + i2 + i3)
    with intervals [0, i1) -> 'a', [i1, i1 + i2) -> 'b', [i1 + i2, N) -> 'c'.
    """
    N = i1 + i2 + i3
    return "".join(
        "a" if (k * step) % N < i1 else ("b" if (k * step) % N < i1 + i2 else "c")
        for k in range(N)
    )


