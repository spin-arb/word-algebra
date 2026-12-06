#!/usr/bin/env python3
"""Exact algorithms for finite cyclic words, M-dendricity, [w]-complete bifix codes,
cut-advance permutations, Stallings folding, multi-orbit decoding, and internal transformations.
"""

from __future__ import annotations
from collections import deque, defaultdict
from itertools import product
from math import gcd
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Finite cyclic words, factors, extension graphs, M-dendricity
# ---------------------------------------------------------------------------

def minimal_rotation(w: str) -> str:
    n = len(w)
    if n == 0:
        return ""
    ww = w + w
    return min(ww[i:i + n] for i in range(n))


def is_primitive(w: str) -> bool:
    if not w:
        return False
    return (w + w).find(w, 1) == len(w)


def primitive_root(w: str) -> str:
    if not w:
        return ""
    p = (w + w).find(w, 1)
    return w[:p]


def cyclic_factor(w: str, i: int, length: int) -> str:
    """Factor of length `length` starting at position i mod len(w) on w^infinity."""
    n = len(w)
    i %= n
    if length == 0:
        return ""
    reps = (i + length + n - 1) // n
    return (w * reps)[i:i + length]


def cyclic_factors_of_length(w: str, length: int) -> Set[str]:
    n = len(w)
    if length == 0:
        return {""}
    return {cyclic_factor(w, i, length) for i in range(n)}


def complexity_profile(w: str, max_len: Optional[int] = None) -> List[int]:
    n = len(primitive_root(w))
    if max_len is None:
        max_len = n
    return [len(cyclic_factors_of_length(w, L)) for L in range(max_len + 1)]


def saturation_length(w: str) -> int:
    n_prim = len(primitive_root(w))
    for L in range(n_prim + 1):
        if len(cyclic_factors_of_length(w, L)) == n_prim:
            return L
    return n_prim


def extension_graph_from_factors(
    u: str,
    factors_len_u_plus_1: Set[str],
    factors_len_u_plus_2: Set[str],
) -> Tuple[Set[str], Set[str], Set[Tuple[str, str]]]:
    """Return (L(u), R(u), B(u)) for factor u."""
    k = len(u)
    L_set = {x[0] for x in factors_len_u_plus_1 if x[1:] == u}
    R_set = {x[-1] for x in factors_len_u_plus_1 if x[:-1] == u}
    B_set = {(x[0], x[-1]) for x in factors_len_u_plus_2 if x[1:1 + k] == u}
    return L_set, R_set, B_set


def extension_graph_multi(words: Sequence[str], u: str) -> Tuple[Set[str], Set[str], Set[Tuple[str, str]]]:
    """Extension graph of u in the union language U_j L([words[j]])."""
    k = len(u)
    L_set: Set[str] = set()
    R_set: Set[str] = set()
    B_set: Set[Tuple[str, str]] = set()
    for w in words:
        n = len(w)
        for i in range(n):
            if cyclic_factor(w, i, k) == u:
                a = w[(i - 1) % n]
                b = w[(i + k) % n]
                L_set.add(a)
                R_set.add(b)
                B_set.add((a, b))
    return L_set, R_set, B_set


def classify_bipartite_graph(
    L_set: Set[str],
    R_set: Set[str],
    B_set: Set[Tuple[str, str]],
) -> Dict[str, object]:
    """Classify bipartite extension graph E(u) on L(u) U R(u) with edges B(u)."""
    v_count = len(L_set) + len(R_set)
    e_count = len(B_set)
    multiplicity = e_count - v_count + 1  # Cassaigne's m(u)

    if v_count == 0:
        return {
            "vertices": 0, "edges": 0, "components": 0,
            "multiplicity": 1, "connected": True, "acyclic": True, "tree": False,
        }

    adj: Dict[Tuple[str, str], List[Tuple[str, str]]] = defaultdict(list)
    nodes = [("L", a) for a in L_set] + [("R", b) for b in R_set]
    for a, b in B_set:
        adj[("L", a)].append(("R", b))
        adj[("R", b)].append(("L", a))

    visited: Set[Tuple[str, str]] = set()
    components = 0
    for node in nodes:
        if node not in visited:
            components += 1
            q = deque([node])
            visited.add(node)
            while q:
                cur = q.popleft()
                for nxt in adj[cur]:
                    if nxt not in visited:
                        visited.add(nxt)
                        q.append(nxt)

    connected = (components == 1)
    # A graph with V vertices, E edges, C components is acyclic iff E == V - C
    acyclic = (e_count == v_count - components)
    tree = connected and acyclic
    return {
        "vertices": v_count,
        "edges": e_count,
        "components": components,
        "multiplicity": multiplicity,
        "connected": connected,
        "acyclic": acyclic,
        "tree": tree,
    }


def dendricity_horizon_multi(words: Sequence[str], max_len: Optional[int] = None) -> int:
    """Largest M >= -1 such that every factor u of length <= M in U L([w]) has a tree extension graph."""
    if max_len is None:
        max_len = max(len(primitive_root(w)) for w in words) + 2
    horizon = -1
    for length in range(max_len + 1):
        factors: Set[str] = set()
        for w in words:
            factors |= cyclic_factors_of_length(w, length)
        all_tree = True
        for u in factors:
            L_set, R_set, B_set = extension_graph_multi(words, u)
            info = classify_bipartite_graph(L_set, R_set, B_set)
            if not info["tree"]:
                all_tree = False
                break
        if all_tree:
            horizon = length
        else:
            break
    return horizon


def dendricity_horizon(w: str) -> int:
    return dendricity_horizon_multi([w], max_len=len(primitive_root(w)) + 1)


def is_bispecial(w: str, u: str) -> bool:
    L_set, R_set, _ = extension_graph_multi([w], u)
    return len(L_set) >= 2 and len(R_set) >= 2


# ---------------------------------------------------------------------------
# 2. Bifix codes, [w]-completeness, cut-advance permutation, multi-orbit decoding
# ---------------------------------------------------------------------------

def is_prefix_free(Z: Iterable[str]) -> bool:
    s = sorted(set(Z), key=len)
    for i, x in enumerate(s):
        if x == "":
            return False
        for y in s[i + 1:]:
            if y.startswith(x):
                return False
    return True


def is_suffix_free(Z: Iterable[str]) -> bool:
    s = sorted(set(Z), key=len)
    for i, x in enumerate(s):
        if x == "":
            return False
        for y in s[i + 1:]:
            if y.endswith(x):
                return False
    return True


def is_bifix(Z: Iterable[str]) -> bool:
    Z_set = set(Z)
    return len(Z_set) > 0 and "" not in Z_set and is_prefix_free(Z_set) and is_suffix_free(Z_set)


def in_cyclic_language(w: str, u: str) -> bool:
    return u in cyclic_factors_of_length(w, len(u))


def analyze_bifix_on_cyclic_word(w: str, Z: Iterable[str]) -> Dict[str, object]:
    """Full exact analysis of a bifix code Z subset L([w]) on cyclic word [w]."""
    Z_set = set(Z)
    n = len(w)
    if not is_bifix(Z_set):
        raise ValueError("Z is not a non-empty bifix code")
    for z in Z_set:
        if not in_cyclic_language(w, z):
            raise ValueError(f"Codeword {z!r} is not in L([w])")

    max_len = max(len(z) for z in Z_set)
    # Find unique starting codeword z^+(i) and ending codeword z^-(i) at each position i
    z_plus: List[Optional[str]] = [None] * n
    z_minus: List[Optional[str]] = [None] * n
    for i in range(n):
        ray_out = cyclic_factor(w, i, max_len)
        for L in range(1, max_len + 1):
            pref = ray_out[:L]
            if pref in Z_set:
                z_plus[i] = pref
                break
        ray_in = cyclic_factor(w, i - max_len, max_len)
        for L in range(1, max_len + 1):
            suff = ray_in[max_len - L:]
            if suff in Z_set:
                z_minus[i] = suff
                break

    prefix_complete = all(x is not None for x in z_plus)
    suffix_complete = all(x is not None for x in z_minus)
    complete = prefix_complete and suffix_complete

    # Check if every z in Z actually occurs as z^+(i) (unused codewords can't exist if Z is bifix and in L([w])!)
    used = {x for x in z_plus if x is not None}

    result: Dict[str, object] = {
        "N": n,
        "alphabet_size": len(set(w)),
        "code_size": len(Z_set),
        "max_len": max_len,
        "min_len": min(len(z) for z in Z_set),
        "prefix_complete": prefix_complete,
        "suffix_complete": suffix_complete,
        "complete": complete,
        "all_codewords_used": (used == Z_set),
        "z_plus": z_plus,
    }

    if not complete:
        return result

    # Cut-advance lift tilde_phi(i) = i + |z^+(i)| and permutation phi(i) = tilde_phi(i) mod N
    lengths = [len(x) for x in z_plus]  # type: ignore[arg-type]
    phi = [(i + lengths[i]) % n for i in range(n)]
    is_bijection = (len(set(phi)) == n)
    sum_lengths = sum(lengths)
    assert sum_lengths % n == 0, "Sum of codeword lengths must be a multiple of N!"
    degree = sum_lengths // n

    # Verify constant straddle count c(j) for j = 0..N-1
    # Count pairs (i_lift, i_lift + len) with i_lift <= j < i_lift + len
    # For each residue r in 0..N-1, shifts r + t*N <= j < r + t*N + lengths[r]
    straddle = []
    for j in range(n):
        cnt = 0
        for r in range(n):
            L = lengths[r]
            # Need r + t*N <= j and j < r + t*N + L
            # i.e. j - L < r + t*N <= j
            # Count integers t with (j - L - r) < t*N <= (j - r)
            hi = (j - r) // n
            lo = (j - L - r) // n
            cnt += hi - lo
        straddle.append(cnt)

    # Orbits of phi, winding numbers, and decoded cyclic words
    # Canonical ordering of Z -> integer symbols 0..|Z|-1 (or string labels)
    Z_sorted = sorted(Z_set)
    sym_of = {z: idx for idx, z in enumerate(Z_sorted)}

    visited = [False] * n
    orbits: List[List[int]] = []
    windings: List[int] = []
    decoded_words: List[Tuple[int, ...]] = []
    for start in range(n):
        if not visited[start]:
            orb = []
            cur = start
            w_sum = 0
            dec = []
            while not visited[cur]:
                visited[cur] = True
                orb.append(cur)
                w_sum += lengths[cur]
                dec.append(sym_of[z_plus[cur]])  # type: ignore[index]
                cur = phi[cur]
            assert w_sum % n == 0
            orbits.append(orb)
            windings.append(w_sum // n)
            decoded_words.append(tuple(dec))

    # Internal factors I(Z) = {x : exists u,v in A^+ with u x v in Z}
    internal_factors: Set[str] = set()
    proper_prefixes: Set[str] = set()
    proper_suffixes: Set[str] = set()
    for z in Z_set:
        Lz = len(z)
        for a in range(Lz):
            proper_prefixes.add(z[:a])
        for a in range(1, Lz + 1):
            proper_suffixes.add(z[a:])
        for i in range(1, Lz):
            for j in range(i, Lz):
                internal_factors.add(z[i:j])

    kernel = Z_set & internal_factors

    result.update({
        "phi": phi,
        "is_bijection": is_bijection,
        "degree": degree,
        "straddle_counts": straddle,
        "straddle_constant": (len(set(straddle)) == 1 and straddle[0] == degree),
        "num_orbits": len(orbits),
        "orbits": orbits,
        "windings": windings,
        "decoded_words": decoded_words,
        "Z_sorted": Z_sorted,
        "internal_factors": internal_factors,
        "max_internal_len": max((len(x) for x in internal_factors), default=-1),
        "kernel": kernel,
        "proper_prefixes": proper_prefixes,
        "proper_suffixes": proper_suffixes,
    })
    return result


# ---------------------------------------------------------------------------
# 3. Stallings Folding for Subgroups of Free Groups F_A
# ---------------------------------------------------------------------------

def stallings_fold(alphabet: Sequence[str], words: Iterable[str]) -> Dict[str, object]:
    """Exact Stallings folding algorithm for subgroup H = <words> <= F_alphabet.

    Returns exact vertex count, edge count, rank, whether `words` is a free basis of H,
    whether H has finite index in F_alphabet, and the exact index [F_alphabet : H] (or None if infinite).
    """
    word_list = list(words)
    alpha = list(alphabet)
    d = len(alpha)

    # Build flower automaton on vertex IDs with union-find for merging
    parent: List[int] = [0]

    def find(u: int) -> int:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    def new_vertex() -> int:
        vid = len(parent)
        parent.append(vid)
        return vid

    # Directed edges as set of (u, label, v)
    edges: Set[Tuple[int, str, int]] = set()
    for w in word_list:
        if not w:
            continue
        cur = 0
        for idx, ch in enumerate(w):
            nxt = 0 if idx == len(w) - 1 else new_vertex()
            edges.add((cur, ch, nxt))
            cur = nxt

    # Fold iteratively until deterministic in both directions (out-edges and in-edges)
    changed = True
    while changed:
        changed = False
        # Canonicalize edges via find()
        new_edges: Set[Tuple[int, str, int]] = set()
        for u, ch, v in edges:
            new_edges.add((find(u), ch, find(v)))
        edges = new_edges

        # Check outgoing conflicts: (u, ch) -> multiple v
        out_map: Dict[Tuple[int, str], int] = {}
        for u, ch, v in list(edges):
            key = (u, ch)
            if key in out_map and find(out_map[key]) != find(v):
                ru, rv = find(out_map[key]), find(v)
                if ru != rv:
                    # Keep smaller representative (so 0 stays 0)
                    if ru < rv:
                        parent[rv] = ru
                    else:
                        parent[ru] = rv
                    changed = True
            else:
                out_map[key] = v

        if changed:
            continue

        # Check incoming conflicts: (v, ch) -> multiple u
        in_map: Dict[Tuple[int, str], int] = {}
        for u, ch, v in list(edges):
            key = (v, ch)
            if key in in_map and find(in_map[key]) != find(u):
                ru, rv = find(in_map[key]), find(u)
                if ru != rv:
                    if ru < rv:
                        parent[rv] = ru
                    else:
                        parent[ru] = rv
                    changed = True
            else:
                in_map[key] = u

    # Final canonicalization
    edges = {(find(u), ch, find(v)) for u, ch, v in edges}
    vertices: Set[int] = {find(0)}
    for u, _, v in edges:
        vertices.add(u)
        vertices.add(v)

    # Prune degree-1 hair (except base vertex 0) -- shouldn't arise for positive words without inverses,
    # included for total generality.
    while True:
        deg: Dict[int, int] = defaultdict(int)
        for u, _, v in edges:
            deg[u] += 1
            deg[v] += 1
        leaves = [v for v in vertices if v != find(0) and deg[v] <= 1]
        if not leaves:
            break
        leaf_set = set(leaves)
        edges = {(u, ch, v) for u, ch, v in edges if u not in leaf_set and v not in leaf_set}
        vertices -= leaf_set

    V = len(vertices)
    E = len(edges)
    rank = E - V + 1  # Graph is connected since every loop passes through base vertex 0

    # Check if every vertex has out-degree d and in-degree d (complete covering of bouquet R_d)
    out_deg: Dict[int, int] = defaultdict(int)
    in_deg: Dict[int, int] = defaultdict(int)
    for u, ch, v in edges:
        out_deg[u] += 1
        in_deg[v] += 1
    is_finite_index = all(out_deg[v] == d and in_deg[v] == d for v in vertices)
    index = V if is_finite_index else None

    # By Hopfianity of finitely generated free groups, a generating set of size m is a free basis iff m == rank
    # (assuming distinct elements in word_list)
    m = len(word_list)
    is_free_basis = (m == rank)

    return {
        "V": V,
        "E": E,
        "rank": rank,
        "num_generators": m,
        "is_free_basis": is_free_basis,
        "is_finite_index": is_finite_index,
        "index": index,
        "vertices": sorted(vertices),
        "edges": sorted(edges),
    }


# ---------------------------------------------------------------------------
# 4. Exhaustive Enumerator of [w]-Complete Bifix Codes up to length L
# ---------------------------------------------------------------------------

def enumerate_complete_bifix_codes(
    w: str,
    max_len: int,
    max_degree: Optional[int] = None,
) -> List[Tuple[str, ...]]:
    """Exhaustively enumerate all [w]-complete bifix codes Z subset L_{<= max_len}([w]).

    Uses exact backtracking over positions i = 0..N-1 with prefix/suffix consistency
    and endpoint-bijectivity pruning.
    """
    n = len(w)
    # Precompute all factors starting at i of length 1..max_len
    fac = [[cyclic_factor(w, i, L) for L in range(max_len + 1)] for i in range(n)]
    # Precompute suffix starting at (end - L) of length L
    # Map (L, factor) -> list of start positions i
    by_factor: Dict[str, List[int]] = defaultdict(list)
    for i in range(n):
        for L in range(1, max_len + 1):
            by_factor[fac[i][L]].append(i)

    found: Set[Tuple[str, ...]] = set()
    assigned: List[int] = [0] * n  # 0 means unassigned; >0 means length at pos i
    used_end: List[bool] = [False] * n
    # Also track chosen codewords as a dict codeword -> count (reference count)
    chosen: Dict[str, int] = defaultdict(int)

    def can_add_codeword(z: str) -> bool:
        if chosen[z] > 0:
            return True
        # Must not be prefix/suffix of any existing codeword or vice versa
        for ez, cnt in chosen.items():
            if cnt == 0:
                continue
            if z.startswith(ez) or ez.startswith(z) or z.endswith(ez) or ez.endswith(z):
                return False
        return True

    def backtrack(pos: int, current_sum: int) -> None:
        while pos < n and assigned[pos] > 0:
            pos += 1
        if pos == n:
            if max_degree is not None and current_sum > max_degree * n:
                return
            code = tuple(sorted(z for z, c in chosen.items() if c > 0))
            found.add(code)
            return

        # Pruning on max_degree
        if max_degree is not None:
            remaining = sum(1 for x in assigned[pos:] if x == 0)
            if current_sum + remaining > max_degree * n:
                return

        for L in range(1, max_len + 1):
            z = fac[pos][L]
            if not can_add_codeword(z):
                continue
            # All occurrences of z MUST be assigned length L!
            occ = by_factor[z]
            ok = True
            newly_assigned: List[Tuple[int, int]] = []
            seen_ends: Set[int] = set()
            for i in occ:
                end_i = (i + L) % n
                if assigned[i] > 0:
                    if assigned[i] != L:
                        ok = False
                        break
                else:
                    if used_end[end_i] or end_i in seen_ends:
                        ok = False
                        break
                    seen_ends.add(end_i)
                    newly_assigned.append((i, end_i))
            if not ok:
                continue

            added_sum = L * len(newly_assigned)
            if max_degree is not None and current_sum + added_sum > max_degree * n:
                continue

            # Commit
            chosen[z] += 1
            for i, end_i in newly_assigned:
                assigned[i] = L
                used_end[end_i] = True

            backtrack(pos + 1, current_sum + added_sum)

            # Undo
            for i, end_i in newly_assigned:
                assigned[i] = 0
                used_end[end_i] = False
            chosen[z] -= 1
            if chosen[z] == 0:
                del chosen[z]

    backtrack(0, 0)
    return sorted(found)


# ---------------------------------------------------------------------------
# 5. Internal Transformation (Bifix Surgery) on [w]-Complete Bifix Codes
# ---------------------------------------------------------------------------

def internal_expand(w: str, Z: Set[str], x: str) -> Optional[Set[str]]:
    """Try elementary internal transformation (expansion) at factor x in L([w])\\{''}.

    Preconditions:
      - x is not empty, x in L([w])
      - L_{[w]}(x) * x subset Z  and  x * R_{[w]}(x) subset Z
      - x is not a proper prefix or proper suffix of any z in Z \\ (L(x)x U xR(x))
      - No self-overlap issue: result Z' must be a valid [w]-complete bifix code.
    Returns Z' if valid, else None.
    """
    if not x or not in_cyclic_language(w, x):
        return None
    L_set, R_set, B_set = extension_graph_multi([w], x)
    left_ext = {a + x for a in L_set}
    right_ext = {x + b for b in R_set}
    if not (left_ext <= Z and right_ext <= Z):
        return None
    # Disjointness check: if left_ext and right_ext intersect (when x = c^r and c^{r+1} in L([w])),
    # the simple replacement can fail; test exact resulting set!
    bilat = {a + x + b for (a, b) in B_set}
    Z_new = (Z - (left_ext | right_ext)) | {x} | bilat
    if not is_bifix(Z_new):
        return None
    try:
        info = analyze_bifix_on_cyclic_word(w, Z_new)
    except ValueError:
        return None
    if not info["complete"]:
        return None
    return Z_new


def internal_contract(w: str, Z: Set[str], x: str) -> Optional[Set[str]]:
    """Inverse of elementary internal transformation at kernel codeword x in Z."""
    if x not in Z:
        return None
    L_set, R_set, B_set = extension_graph_multi([w], x)
    bilat = {a + x + b for (a, b) in B_set}
    if not (bilat <= Z):
        return None
    left_ext = {a + x for a in L_set}
    right_ext = {x + b for b in R_set}
    Z_new = (Z - ({x} | bilat)) | left_ext | right_ext
    if not is_bifix(Z_new):
        return None
    try:
        info = analyze_bifix_on_cyclic_word(w, Z_new)
    except ValueError:
        return None
    if not info["complete"]:
        return None
    return Z_new


# ---------------------------------------------------------------------------
# 6. Decoded multi-orbit dendricity check (over integer symbol alphabets)
# ---------------------------------------------------------------------------

def extension_graph_tuple_multi(
    words: Sequence[Tuple[int, ...]],
    u: Tuple[int, ...],
) -> Tuple[Set[int], Set[int], Set[Tuple[int, int]]]:
    k = len(u)
    L_set: Set[int] = set()
    R_set: Set[int] = set()
    B_set: Set[Tuple[int, int]] = set()
    for w in words:
        n = len(w)
        for i in range(n):
            match = True
            for t in range(k):
                if w[(i + t) % n] != u[t]:
                    match = False
                    break
            if match:
                L_set.add(w[(i - 1) % n])
                R_set.add(w[(i + k) % n])
                B_set.add((w[(i - 1) % n], w[(i + k) % n]))
    return L_set, R_set, B_set


def dendricity_horizon_tuple_multi(
    words: Sequence[Tuple[int, ...]],
    max_len: Optional[int] = None,
) -> int:
    if max_len is None:
        max_len = max(len(w) for w in words) + 1
    horizon = -1
    for length in range(max_len + 1):
        factors: Set[Tuple[int, ...]] = set()
        for w in words:
            n = len(w)
            for i in range(n):
                factors.add(tuple(w[(i + t) % n] for t in range(length)))
        all_tree = True
        for u in factors:
            L_set, R_set, B_set = extension_graph_tuple_multi(words, u)
            # Reuse classify_bipartite_graph by converting ints to str
            info = classify_bipartite_graph(
                {str(a) for a in L_set},
                {str(b) for b in R_set},
                {(str(a), str(b)) for a, b in B_set},
            )
            if not info["tree"]:
                all_tree = False
                break
        if all_tree:
            horizon = length
        else:
            break
    return horizon


# ---------------------------------------------------------------------------
# 7. Word generators: Christoffel words, primitive necklaces, ternary dendric words
# ---------------------------------------------------------------------------

def christoffel_word(p: int, q: int) -> str:
    """Lower Christoffel word of slope p/q (gcd(p,q)=1, p>=1, q>=1) over {'0','1'}.
    Length is p + q, with p ones and q zeros.
    """
    assert gcd(p, q) == 1 and p >= 1 and q >= 1
    n = p + q
    # Standard formula: letter k (1..n) is '1' iff floor(k*p/n) > floor((k-1)*p/n)
    # Wait: lower Christoffel starts with 0, ends with 1; (k*p) mod n goes 0 -> p -> ...
    out = []
    cur = 0
    for _ in range(n):
        nxt = cur + p
        if nxt >= n:
            out.append("1")
            cur = nxt - n
        else:
            out.append("0")
            cur = nxt
    # Wait: that starts with 0 unless p >= n; for p=2, q=3 (n=5):
    # cur=0 -> nxt=2<5 -> '0', cur=2 -> nxt=4<5 -> '0', cur=4 -> nxt=6>=5 -> '1', cur=1 -> nxt=3<5 -> '0', cur=3 -> nxt=5>=5 -> '1'
    # Gives '00101'! Check: central word is '010', 0 + 010 + 1 = 00101!
    return "".join(out)


def primitive_necklaces(alphabet: str, n: int, full_alphabet: bool = True) -> List[str]:
    """Generate all canonical primitive necklaces of length n over `alphabet`."""
    seen: Set[str] = set()
    alpha_set = set(alphabet)
    for tup in product(alphabet, repeat=n):
        w = "".join(tup)
        if full_alphabet and set(w) != alpha_set:
            continue
        if not is_primitive(w):
            continue
        mw = minimal_rotation(w)
        seen.add(mw)
    return sorted(seen)


# ---------------------------------------------------------------------------
# 8. Derived bifix code partial(Z), containment depth, incidence graph G(Z),
#    coset automaton C(Z), and full BPR internal transformations
# ---------------------------------------------------------------------------

def containment_depth(Z: Set[str], degree: int, u: str) -> int:
    """Exact occurrence-independent strict containment depth int_Z(u) = k - 1 - |u| + e_Z(u),
    where e_Z(u) is the number of ending positions b in 1..|u| such that u[:b] has a suffix in Z.
    """
    e = 0
    lu = len(u)
    for b in range(1, lu + 1):
        pref = u[:b]
        for z in Z:
            if pref.endswith(z):
                e += 1
                break
    return degree - 1 - lu + e


def derived_bifix_code_algebraic(w: str, Z: Set[str]) -> Set[str]:
    """Algebraic formula partial(Z) = max_{pref,suff}(K(Z) U (P(Z) cap S(Z)))."""
    info = analyze_bifix_on_cyclic_word(w, Z)
    if not info["complete"] or info["degree"] < 2:  # type: ignore[operator]
        raise ValueError("Derived code requires a [w]-complete bifix code of degree >= 2")
    W = (info["kernel"] | (info["proper_prefixes"] & info["proper_suffixes"])) - {""}  # type: ignore[operator]
    out: Set[str] = set()
    for u in W:
        if not any(u != v and (v.startswith(u) or v.endswith(u)) for v in W):
            out.add(u)
    return out


def derived_bifix_code_geometric(w: str, Z: Set[str]) -> Tuple[Set[str], List[int]]:
    """Geometric cut-advance lift formula:
      tilde_phi_{partial(Z)}(i) = min(tilde_phi_Z(i), max{tilde_phi_Z(r) : r < i < tilde_phi_Z(r)}).
    Returns (partial(Z), lengths_per_position).
    """
    info = analyze_bifix_on_cyclic_word(w, Z)
    if not info["complete"] or info["degree"] < 2:  # type: ignore[operator]
        raise ValueError("Derived code requires a [w]-complete bifix code of degree >= 2")
    n = len(w)
    z_plus = info["z_plus"]
    max_len = info["max_len"]
    lengths: List[int] = []
    Zp: Set[str] = set()
    for i in range(n):
        end_i = i + len(z_plus[i])  # type: ignore[index,arg-type]
        max_straddle = max(
            r + len(z_plus[r % n])  # type: ignore[index,arg-type]
            for r in range(i - max_len, i)  # type: ignore[operator]
            if r + len(z_plus[r % n]) > i  # type: ignore[index,arg-type]
        )
        psi_i = min(end_i, max_straddle)
        L = psi_i - i
        lengths.append(L)
        Zp.add(cyclic_factor(w, i, L))
    return Zp, lengths


def incidence_graph_and_coset_automaton(Z: Iterable[str]) -> Dict[str, object]:
    """Construct the bipartite incidence graph G(Z) on (P(Z)\\{''}) U (S(Z)\\{''})
    and the quotient coset automaton C(Z) on {0: {''}} U Comp(G(Z)).
    """
    Z_set = set(Z)
    P: Set[str] = set()
    S: Set[str] = set()
    edges: Set[Tuple[str, str]] = set()
    for z in Z_set:
        for i in range(1, len(z)):
            p, s = z[:i], z[i:]
            P.add(p)
            S.add(s)
            edges.add((p, s))

    nodes = [("P", p) for p in P] + [("S", s) for s in S]
    adj: Dict[Tuple[str, str], List[Tuple[str, str]]] = defaultdict(list)
    for p, s in edges:
        adj[("P", p)].append(("S", s))
        adj[("S", s)].append(("P", p))

    vis: Set[Tuple[str, str]] = set()
    comps: List[List[Tuple[str, str]]] = []
    for nd in sorted(nodes):
        if nd not in vis:
            comp = []
            q = deque([nd])
            vis.add(nd)
            while q:
                cur = q.popleft()
                comp.append(cur)
                for nxt in adj[cur]:
                    if nxt not in vis:
                        vis.add(nxt)
                        q.append(nxt)
            comps.append(comp)

    V_G = len(nodes)
    E_G = len(edges)
    C_G = len(comps)
    acyclic_G = (E_G == V_G - C_G)
    beta1_G = E_G - V_G + C_G

    p_class: Dict[str, int] = {"": 0}
    for idx, comp in enumerate(comps, 1):
        for side, val in comp:
            if side == "P":
                p_class[val] = idx

    c_edges: Set[Tuple[int, str, int]] = set()
    for p in P | {""}:
        for z in Z_set:
            if z.startswith(p) and len(z) > len(p):
                a = z[len(p)]
                pa = p + a
                tgt = 0 if pa in Z_set else p_class[pa]
                c_edges.add((p_class[p], a, tgt))

    out_map: Dict[Tuple[int, str], Set[int]] = defaultdict(set)
    in_map: Dict[Tuple[int, str], Set[int]] = defaultdict(set)
    for u, a, v in c_edges:
        out_map[(u, a)].add(v)
        in_map[(v, a)].add(u)

    deterministic = all(len(s) == 1 for s in out_map.values())
    codeterministic = all(len(s) == 1 for s in in_map.values())
    reversible = deterministic and codeterministic

    return {
        "V_G": V_G,
        "E_G": E_G,
        "C_G": C_G,
        "euler_G": V_G - E_G,
        "beta1_G": beta1_G,
        "acyclic_G": acyclic_G,
        "V_C": 1 + C_G,
        "E_C": len(c_edges),
        "deterministic": deterministic,
        "codeterministic": codeterministic,
        "reversible": reversible,
        "p_class": p_class,
        "c_edges": sorted(c_edges),
    }


def full_bpr_internal_expand(w: str, Z: Set[str], x: str) -> Optional[Set[str]]:
    """Full BPR internal transformation T_x(Z) at any x in H_{[w]}(Z) \\ {''}."""
    if not x or not in_cyclic_language(w, x):
        return None
    if any(z in x for z in Z):
        return None
    n = len(w)
    r = len(x)
    info = analyze_bifix_on_cyclic_word(w, Z)
    if not info["complete"]:
        return None
    lengths = [len(z) for z in info["z_plus"]]  # type: ignore[union-attr]
    occ = {i for i in range(n) if cyclic_factor(w, i, r) == x}
    if not occ or len(occ) == n:
        return None

    new_lengths = [0] * n
    for j in range(n):
        if j in occ:
            new_lengths[j] = r
        else:
            cur_end = j + lengths[j]
            steps = 0
            while (cur_end - r) % n in occ:
                nxt_start = cur_end - r
                cur_end = nxt_start + lengths[nxt_start % n]
                steps += 1
                if steps > n + 2:
                    return None
            new_lengths[j] = cur_end - j

    Z_new = {cyclic_factor(w, j, new_lengths[j]) for j in range(n)}
    if not is_bifix(Z_new):
        return None
    info_new = analyze_bifix_on_cyclic_word(w, Z_new)
    if not info_new["complete"] or info_new["degree"] != info["degree"]:
        return None
    return Z_new


def factor_maximal_internal_expand(w: str, Z: Set[str], x: str) -> Optional[Tuple[Set[str], int]]:
    """Factor-maximal internal transformation (handles both non-unary and unary self-overlapping cases).
    Returns (Z_new, theoretical_delta_cardinality).
    """
    if not x or not in_cyclic_language(w, x):
        return None
    L_set, R_set, B_set = extension_graph_multi([w], x)
    left_ext = {a + x for a in L_set}
    right_ext = {x + b for b in R_set}
    if not (left_ext <= Z and right_ext <= Z):
        return None
    is_unary = (len(set(x)) == 1)
    c = x[0]
    r = len(x)
    if is_unary and (c * (r + 1)) in (left_ext | right_ext):
        if set(w) == {c}:
            return None
        n = len(w)
        max_m = 0
        runs: Set[str] = set()
        for i in range(n):
            if w[i] != c and w[(i + 1) % n] == c:
                m = 0
                while w[(i + 1 + m) % n] == c:
                    m += 1
                if m >= r:
                    runs.add(w[i] + (c * m) + w[(i + 1 + m) % n])
                    max_m = max(max_m, m)
        Z_new = (Z - (left_ext | right_ext)) | {x} | runs
        delta = sum(
            classify_bipartite_graph(*extension_graph_multi([w], c * m))["multiplicity"]  # type: ignore[misc]
            for m in range(r, max_m + 1)
        )
        return Z_new, int(delta)
    else:
        bilat = {a + x + b for (a, b) in B_set}
        Z_new = (Z - (left_ext | right_ext)) | {x} | bilat
        delta = int(classify_bipartite_graph(L_set, R_set, B_set)["multiplicity"])  # type: ignore[arg-type]
        return Z_new, delta


if __name__ == "__main__":
    # Quick smoke test on Fibonacci Christoffel word [00101001] (len 8, p=3, q=5)
    w = christoffel_word(3, 5)
    print("Christoffel(3,5):", w, "M_max:", dendricity_horizon(w), "L_sat:", saturation_length(w))
    codes = enumerate_complete_bifix_codes(w, max_len=4, max_degree=3)
    print(f"Found {len(codes)} complete bifix codes with max_len<=4, deg<=3")
    for Z in codes:
        info = analyze_bifix_on_cyclic_word(w, Z)
        st = stallings_fold("01", Z)
        dec_m = dendricity_horizon_tuple_multi(info["decoded_words"])  # type: ignore[arg-type]
        print(
            f"  Z={Z} deg={info['degree']} |Z|={len(Z)} maxI={info['max_internal_len']} "
            f"orbs={info['num_orbits']} winds={info['windings']} "
            f"St=(V={st['V']},rk={st['rank']},basis={st['is_free_basis']},idx={st['index']}) "
            f"dec_M={dec_m}"
        )
