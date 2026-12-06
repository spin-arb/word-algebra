"""Exact reference operations for return-word derivation, multi-necklace eBWT,
right-extension context branching, and BWT run-complexity analysis.

All conventions follow the investigation log:
- Words are tuples of symbols (e.g., ints or chars) with a total order.
- Cyclic occurrences of w in T of length n>=1 are positions i in {0, ..., n-1}
  such that w is a prefix of the infinite periodic word rot(T, i)^omega.
  This handles w = () (empty), self-overlapping w, and |w| >= n uniformly.
- Multi-necklace eBWT uses the exact omega-order u^omega < v^omega (decided
  on the Fine-Wilf bound |u| + |v| - gcd(|u|, |v|)).
"""
from __future__ import annotations

from functools import cmp_to_key
from math import gcd
from typing import Dict, Iterable, List, Sequence, Tuple, TypeVar

Sym = TypeVar("Sym")
Word = Tuple[Sym, ...]


def to_word(s: Sequence[Sym]) -> Word:
    return tuple(s)


def is_primitive(T: Word) -> bool:
    n = len(T)
    if n == 0:
        return False
    for p in range(1, n // 2 + 1):
        if n % p == 0 and T == T[:p] * (n // p):
            return False
    return True


def primitive_root(T: Word) -> Tuple[Word, int]:
    n = len(T)
    for p in range(1, n + 1):
        if n % p == 0 and T == T[:p] * (n // p):
            return T[:p], n // p
    return T, 1


def cyclic_prefix(T: Word, start: int, length: int) -> Word:
    n = len(T)
    if length == 0:
        return ()
    rot = T[start:] + T[:start]
    q, rem = divmod(length, n)
    return rot * q + rot[:rem]


def cyclic_occurrences(T: Word, w: Word) -> List[int]:
    """All positions i in [0, len(T)) where w is a prefix of rot(T, i)^omega."""
    n = len(T)
    m = len(w)
    if m == 0:
        return list(range(n))
    return [i for i in range(n) if cyclic_prefix(T, i, m) == w]


def cmp_omega(u: Word, v: Word) -> int:
    """Exact comparison of u^omega vs v^omega using the Fine-Wilf bound."""
    nu, nv = len(u), len(v)
    bound = nu + nv - gcd(nu, nv)
    for k in range(bound):
        a = u[k % nu]
        b = v[k % nv]
        if a < b:
            return -1
        if a > b:
            return 1
    return 0


def cmp_omega_rot(item1: Tuple[int, int, Word], item2: Tuple[int, int, Word]) -> int:
    """Compare rotations (neck_idx, pos, word) by omega-order, breaking ties deterministically."""
    _, p1, T1 = item1
    _, p2, T2 = item2
    n1, n2 = len(T1), len(T2)
    bound = n1 + n2 - gcd(n1, n2)
    for k in range(bound):
        a = T1[(p1 + k) % n1]
        b = T2[(p2 + k) % n2]
        if a < b:
            return -1
        if a > b:
            return 1
    return 0


def ebwt_rows(M: Sequence[Word]) -> List[Tuple[int, int]]:
    """Return sorted list of (necklace_index, pos) in exact eBWT omega-order.

    For equal necklaces (or equal rotations of non-primitive words), preserves
    input (necklace_index, pos) order stably.
    """
    items = [(idx, pos, T) for idx, T in enumerate(M) for pos in range(len(T))]
    items.sort(key=cmp_to_key(cmp_omega_rot))
    return [(idx, pos) for idx, pos, _ in items]


def ebwt_string(M: Sequence[Word]) -> Word:
    """Last column L of the eBWT matrix for multiset M of cyclic words."""
    rows = ebwt_rows(M)
    return tuple(M[idx][(pos - 1) % len(M[idx])] for idx, pos in rows)


def bwt_string(T: Word) -> Word:
    return ebwt_string([T])


def run_count(L: Word) -> int:
    """Number of maximal equal-letter runs in linear word L."""
    if not L:
        return 0
    return 1 + sum(1 for i in range(len(L) - 1) if L[i] != L[i + 1])


def cyclic_run_count(L: Word) -> int:
    """Number of maximal equal-letter runs in L viewed circularly."""
    if not L:
        return 0
    r = run_count(L)
    if r > 1 and L[0] == L[-1]:
        return r - 1
    return r


def return_words_single(T: Word, w: Word) -> Tuple[List[int], List[Word]]:
    """Return (occurrences, return_word_sequence) for w in cyclic word T."""
    n = len(T)
    occs = cyclic_occurrences(T, w)
    k = len(occs)
    if k == 0:
        return [], []
    if k == 1:
        return occs, [cyclic_prefix(T, occs[0], n)]
    rets: List[Word] = []
    for j in range(k):
        length = (occs[(j + 1) % k] - occs[j]) % n
        rets.append(cyclic_prefix(T, occs[j], length))
    return occs, rets


def derive_multiset(M: Sequence[Word], w: Word) -> Tuple[
    List[Word],
    Dict[int, Word],
    List[int],
    List[List[int]],
]:
    """Derive a multiset M of cyclic words at factor w.

    Returns:
      D_M: list of derived cyclic words (over integer alphabet 0..m-1 ordered by
           complete return words r + w lexicographically) for each T_i in M
           that contains w (in order of active_indices).
      eta: dict mapping derived symbol int -> return word r (tuple of base symbols).
      active_indices: indices i of M[i] containing w.
      active_occs: for each active necklace, its sorted occurrence positions of w.
    """
    active_indices: List[int] = []
    active_occs: List[List[int]] = []
    raw_seqs: List[List[Word]] = []
    ret_set = set()
    for idx, T in enumerate(M):
        occs, rets = return_words_single(T, w)
        if occs:
            active_indices.append(idx)
            active_occs.append(occs)
            raw_seqs.append(rets)
            ret_set.update(rets)
    ordered_rets = sorted(ret_set, key=lambda r: r + w)
    sym_of = {r: i for i, r in enumerate(ordered_rets)}
    eta = {i: r for i, r in enumerate(ordered_rets)}
    D_M = [tuple(sym_of[r] for r in seq) for seq in raw_seqs]
    return D_M, eta, active_indices, active_occs


def derive_single(T: Word, w: Word) -> Tuple[Word, Dict[int, Word], List[int]]:
    D_M, eta, active, active_occs = derive_multiset([T], w)
    if not D_M:
        return (), {}, []
    return D_M[0], eta, active_occs[0]


def spell_word(eta: Dict[int, Word], v: Word) -> Word:
    out: List = []
    for c in v:
        out.extend(eta[c])
    return tuple(out)


def induced_first_return_ebwt(M: Sequence[Word], P: set[Tuple[int, int]]) -> Dict[int, Tuple[int, Word]]:
    """First return of backward step LF on M's eBWT rows restricted to positions P.

    Maps row_rank(p) -> (row_rank(q), emitted_word) where q is the previous
    element of P along the cycle of p, and emitted_word spells M[idx][q..p).
    Note: for equal necklaces, row_rank uses the stable eBWT row index.
    """
    rows = ebwt_rows(M)
    rank = {rp: r for r, rp in enumerate(rows)}
    res: Dict[int, Tuple[int, Word]] = {}
    for idx, pos in P:
        T = M[idx]
        n = len(T)
        step = 1
        while (idx, (pos - step) % n) not in P:
            step += 1
        q = (pos - step) % n
        emitted = cyclic_prefix(T, q, step)
        res[rank[(idx, pos)]] = (rank[(idx, q)], emitted)
    return res


def decompose_right_extension(w: Word, x: Word, eta: Dict[int, Word]) -> Tuple[Word, Word]:
    """Factor x = eta(v) + x' by splitting x at all occurrences of w inside x.

    Precondition: x starts with w and is a factor of the ambient cyclic multiset M
    whose w-return spelling map is eta.
    Returns (v, x') where v is a word over B_w and x' starts with w and contains
    no second occurrence of w.
    """
    mw = len(w)
    mx = len(x)
    assert x[:mw] == w, "x must start with w"
    if mw == 0:
        # Every position is an occurrence of empty word w=(); eta is single-letter map.
        inv = {r: c for c, r in eta.items()}
        return tuple(inv[(ch,)] for ch in x), ()
    inv = {r: c for c, r in eta.items()}
    occ_pos = [p for p in range(mx - mw + 1) if x[p:p + mw] == w]
    assert occ_pos and occ_pos[0] == 0
    v_syms: List[int] = []
    for j in range(len(occ_pos) - 1):
        seg = x[occ_pos[j]:occ_pos[j + 1]]
        v_syms.append(inv[seg])
    x_prime = x[occ_pos[-1]:]
    return tuple(v_syms), x_prime


def branching_interval(w: Word, x_prime: Word, eta: Dict[int, Word]) -> List[int]:
    """Return sorted list of derived symbols c in B_w such that x_prime is a
    prefix of eta[c] + w.
    """
    m = len(x_prime)
    return [c for c in sorted(eta) if (eta[c] + w)[:m] == x_prime]


def is_prefix_code(words: Iterable[Word]) -> bool:
    ws = sorted(set(words))
    for i in range(len(ws) - 1):
        a, b = ws[i], ws[i + 1]
        if len(a) <= len(b) and b[:len(a)] == a:
            return False
    return True


def extension_graph(T: Word, w: Word) -> Tuple[set, set, set]:
    """Return (E_minus, E_plus, E_bi) for factor w in cyclic word T."""
    n = len(T)
    m = len(w)
    em, ep, eb = set(), set(), set()
    for pos in cyclic_occurrences(T, w):
        a = T[(pos - 1) % n]
        b = T[(pos + m) % n]
        em.add(a)
        ep.add(b)
        eb.add((a, b))
    return em, ep, eb


def is_tree_bipartite(em: set, ep: set, eb: set) -> bool:
    """Check whether bipartite graph on (L=em, R=ep) with edges eb is a tree."""
    if not em or not ep:
        return False
    if len(eb) != len(em) + len(ep) - 1:
        return False
    # BFS connectivity check
    adj: Dict[Tuple[int, object], List[Tuple[int, object]]] = {}
    for a in em:
        adj[(0, a)] = []
    for b in ep:
        adj[(1, b)] = []
    for a, b in eb:
        adj[(0, a)].append((1, b))
        adj[(1, b)].append((0, a))
    start = next(iter(adj))
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == len(adj)


def generate_primitive_necklaces(d: int, n: int) -> List[Word]:
    """Generate all primitive necklaces of length n over alphabet {0, ..., d-1}
    (FKM / Duval Lyndon word generator).
    """
    res: List[Word] = []
    a = [0] * (n + 1)

    def db(t: int, p: int) -> None:
        if t > n:
            if p == n:
                res.append(tuple(a[1:n + 1]))
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, d):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return res


def standard_kbonacci(k: int, steps: int) -> Word:
    """Generate k-bonacci standard word sigma^steps(0) where
    sigma(i) = 0 (i+1) for 0 <= i < k-1, sigma(k-1) = 0.
    k=2: Fibonacci; k=3: Tribonacci; k=4: Quadribonacci.
    """
    w: List[int] = [0]
    for _ in range(steps):
        nxt: List[int] = []
        for ch in w:
            if ch < k - 1:
                nxt.append(0)
                nxt.append(ch + 1)
            else:
                nxt.append(0)
        w = nxt
    return tuple(w)


def zero_extra_depth_branch(
    D_M: Sequence[Word],
    eta_prefix: Dict[int, Word],
    w: Word,
    x: Word,
    eta_for_v: Dict[int, Word] | None = None,
) -> Tuple[List[Word], Dict[int, Word], Word, List[int]]:
    """Construct the derived multiset D_x(M) and its return-word spelling map
    over B_w directly from D_M, w, x, and prefixes of eta[c] + w of length |x'|
    (zero extra bytes of eta beyond depth |x'| - |w| past w).

    Returns (D_x_M, theta_x_over_Bw, v, I) where theta_x_over_Bw maps the
    ordered alphabet of D_x(M) to return words in B_w^+.
    """
    mw = len(w)
    # Factor x = eta(v) + x' using occurrences of w in x
    if mw == 0:
        assert eta_for_v is not None
        inv = {r: c for c, r in eta_for_v.items()}
        v = tuple(inv[(ch,)] for ch in x)
        x_prime: Word = ()
    else:
        occ_pos = [p for p in range(len(x) - mw + 1) if x[p:p + mw] == w]
        assert occ_pos and occ_pos[0] == 0
        v_syms: List[int] = []
        if len(occ_pos) > 1:
            assert eta_for_v is not None
            inv = {r: c for c, r in eta_for_v.items()}
            for j in range(len(occ_pos) - 1):
                v_syms.append(inv[x[occ_pos[j]:occ_pos[j + 1]]])
        v = tuple(v_syms)
        x_prime = x[occ_pos[-1]:]

    m_xp = len(x_prime)
    I = [c for c in sorted(eta_prefix) if eta_prefix[c][:m_xp] == x_prime]
    I_set = set(I)

    raw_seqs: List[List[Word]] = []
    s_set = set()
    for D in D_M:
        nD = len(D)
        if x_prime == w:
            U = [j for j in range(nD) if cyclic_prefix(D, j, len(v)) == v]
        else:
            U = [
                j for j in range(nD)
                if cyclic_prefix(D, j, len(v)) == v
                and D[(j + len(v)) % nD] in I_set
            ]
        if not U:
            continue
        kU = len(U)
        seq: List[Word] = []
        for q in range(kU):
            j0 = U[q]
            j1 = U[(q + 1) % kU]
            length = (j1 - j0) % nD if kU > 1 else nD
            s = cyclic_prefix(D, j0, length)
            seq.append(s)
            s_set.add(s)
        raw_seqs.append(seq)

    if x_prime == w:
        ordered_s = sorted(s_set, key=lambda s: s + v)
    else:
        c_star = I[0]
        ordered_s = sorted(s_set, key=lambda s: s + v + (c_star,))

    sym_of = {s: idx for idx, s in enumerate(ordered_s)}
    theta = {idx: s for idx, s in enumerate(ordered_s)}
    D_x_M = [tuple(sym_of[s] for s in seq) for seq in raw_seqs]
    return D_x_M, theta, v, I


def kbonacci_bwt_rle(k: int, n: int) -> List[Tuple[int, int]]:
    """Compute the exact run-length encoding [(symbol, run_length), ...] of
    BWT(sigma_k^n(0)) in O(n) arithmetic operations without materialising the
    exponentially long word sigma_k^n(0).
    """
    assert k >= 2 and n >= 0
    T = [1]
    for m in range(1, n + 2):
        T.append(2 ** m if m < k else sum(T[m - k:m]))
    C = [1] + T[:n + 1]

    def C_get(r: int) -> int:
        return 0 if r < 0 else C[r]

    def merge_runs(runs: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        out: List[Tuple[int, int]] = []
        for sym, cnt in runs:
            if cnt == 0:
                continue
            if out and out[-1][0] == sym:
                out[-1] = (sym, out[-1][1] + cnt)
            else:
                out.append((sym, cnt))
        return out

    def build(m: int) -> List[Tuple[int, int]]:
        if m < k:
            if m == 0:
                return [(0, 1)]
            base = [(m, 1)]
            for sym in range(m - 1, -1, -1):
                base.append((sym, 2 ** (m - 1 - sym)))
            return base
        pref = [
            (j, sum(C_get(m - j - c) for c in range(k - j, k)))
            for j in range(1, k)
        ]
        mid = build(m - k)
        suff = [
            (j, sum(C_get(m - j - c) for c in range(1, k - j)))
            for j in range(k - 2, -1, -1)
        ]
        return merge_runs(pref + mid + suff)

    return build(n)

