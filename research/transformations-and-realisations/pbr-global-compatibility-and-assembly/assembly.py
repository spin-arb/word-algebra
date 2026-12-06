r"""Exact constructive assembly, lifts, contractions, and compatibility tests
for multi-letter local first-return cyclic orders in the Gessel-Reutenauer / BWT setting.

Implements:
- Binary realisability enumeration, exact binary run counts, and exit maps E_a, E_c
- Construction 1: Exit-Identity Bridge Splice (c4 and c3), O(N)
- Construction 2: Monotone Middle-Letter Insertion Lift (c3-Lift / c4-Lift),
  Saturation Uniform Lift (m_ac = n_b), and All-Ones Subinterval Contraction Lift
- Construction 3: Universal k-letter Diagonal Prefix-Code Morphism (k >= 3)
- Construction 4: Extreme-Rank Run Contraction (min-rank and max-rank)
- Construction 5: Sparse-Matrix Constrained BWT-L Assembly Solver
- Explicit 2-parameter infinite Adj-bin cap PMC \ Glob family on (5+s, 6, 7+t)
"""

from __future__ import annotations

from itertools import combinations
from typing import Dict, Iterable, Iterator, List, Optional, Sequence, Set, Tuple

Perm = Tuple[int, ...]
Profile = Tuple[Optional[Perm], ...]


# ---------------------------------------------------------------------------
# Basic permutation, necklace, and BWT utilities
# ---------------------------------------------------------------------------

def is_single_cycle(p: Sequence[int]) -> bool:
    n = len(p)
    if n == 0:
        return True
    cur = 0
    for _ in range(n):
        cur = p[cur]
        if cur == 0:
            return _ == n - 1
    return False


def des_set(p: Sequence[int]) -> List[int]:
    return [i for i in range(len(p) - 1) if p[i] > p[i + 1]]


def maj(p: Sequence[int]) -> int:
    return sum(i + 1 for i in des_set(p))


def comaj(p: Sequence[int]) -> int:
    n = len(p)
    return sum(n - 1 - i for i in des_set(p))


def cdes(p: Sequence[int]) -> int:
    return sum(1 for i, v in enumerate(p) if v < i)


def casc(p: Sequence[int]) -> int:
    return sum(1 for i, v in enumerate(p) if v > i)


def rev_perm(p: Sequence[int]) -> Perm:
    """Order-reversal conjugate x -> n - 1 - p(n - 1 - x)."""
    n = len(p)
    return tuple(n - 1 - p[n - 1 - i] for i in range(n))


def std_seq(vals: Sequence[int]) -> Perm:
    order = sorted(vals)
    rk = {v: i for i, v in enumerate(order)}
    return tuple(rk[v] for v in vals)


def induced_cycle(p: Sequence[int], subset: Iterable[int]) -> Perm:
    """Order-preserving standardisation of the first-return map of p on subset."""
    S = sorted(subset)
    if not S:
        return ()
    Sset = set(S)
    idx = {x: i for i, x in enumerate(S)}
    out: List[int] = []
    for x in S:
        y = p[x]
        while y not in Sset:
            y = p[y]
        out.append(idx[y])
    return tuple(out)


def block_offsets(parikh: Sequence[int]) -> List[int]:
    offs = [0]
    for c in parikh:
        offs.append(offs[-1] + c)
    return offs


def is_block_monotone_cycle(sigma: Sequence[int], parikh: Sequence[int]) -> bool:
    n = sum(parikh)
    if len(sigma) != n or sorted(sigma) != list(range(n)):
        return False
    if n > 0 and not is_single_cycle(sigma):
        return False
    offs = block_offsets(parikh)
    for r in range(len(parikh)):
        s, e = offs[r], offs[r + 1]
        for i in range(s, e - 1):
            if sigma[i] >= sigma[i + 1]:
                return False
    return True


def local_cycles_of_sigma(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[Perm, ...]:
    offs = block_offsets(parikh)
    res: List[Perm] = []
    for r, cnt in enumerate(parikh):
        s, e = offs[r], offs[r + 1]
        p: List[int] = []
        for i in range(cnt):
            y = sigma[s + i]
            while not (s <= y < e):
                y = sigma[y]
            p.append(y - s)
        res.append(tuple(p))
    return tuple(res)


def sigma_to_word(sigma: Sequence[int], parikh: Sequence[int], alphabet: str) -> str:
    n = sum(parikh)
    if n == 0:
        return ""
    blk: List[str] = []
    for ch, cnt in zip(alphabet, parikh):
        blk.extend([ch] * cnt)
    cur = 0
    w: List[str] = []
    for _ in range(n):
        w.append(blk[cur])
        cur = sigma[cur]
    return "".join(w)


def word_to_sigma_and_cycles(
    word: str, alphabet: str
) -> Optional[Tuple[Perm, Tuple[int, ...], Tuple[Perm, ...]]]:
    """Return (sigma, parikh, local_cycles) for a primitive circular word, or None if non-primitive."""
    n = len(word)
    if n == 0:
        return (), tuple(0 for _ in alphabet), tuple(() for _ in alphabet)
    rots = sorted((word[i:] + word[:i], i) for i in range(n))
    if len({r[0] for r in rots}) != n:
        return None
    rk = {pos: i for i, (_, pos) in enumerate(rots)}
    sigma = tuple(rk[(pos + 1) % n] for _, pos in rots)
    parikh = tuple(word.count(ch) for ch in alphabet)
    return sigma, parikh, local_cycles_of_sigma(sigma, parikh)


def lyndon_form(w: str) -> str:
    if not w:
        return ""
    return min(w[i:] + w[:i] for i in range(len(w)))


def transition_matrix(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    k = len(parikh)
    offs = block_offsets(parikh)
    blk_of: List[int] = []
    for i, c in enumerate(parikh):
        blk_of.extend([i] * c)
    M = [[0] * k for _ in range(k)]
    for i in range(k):
        for x in range(offs[i], offs[i + 1]):
            M[i][blk_of[sigma[x]]] += 1
    return tuple(tuple(row) for row in M)


# ---------------------------------------------------------------------------
# Binary realisability, exact run count, and exit maps
# ---------------------------------------------------------------------------

def all_binary_pairs(na: int, nb: int) -> Dict[Tuple[Perm, Perm], Tuple[int, Perm]]:
    """Return dict (pi_a, pi_b) -> (run_count m, unique sigma) for all primitive binary necklaces."""
    out: Dict[Tuple[Perm, Perm], Tuple[int, Perm]] = {}
    N = na + nb
    for L_pos in combinations(range(N), na):
        pos_set = set(L_pos)
        b_pos = [i for i in range(N) if i not in pos_set]
        sigma = tuple(L_pos) + tuple(b_pos)
        if not is_single_cycle(sigma):
            continue
        pa, pb = local_cycles_of_sigma(sigma, (na, nb))
        m = sum(1 for x in L_pos if x >= na)
        out[(pa, pb)] = (m, sigma)
    return out


def r_lo_left(pi_a: Sequence[int]) -> int:
    """Minimum exit count from the smaller block B_a (PR #16 L4)."""
    na = len(pi_a)
    if na <= 1:
        return 1
    ds = des_set(pi_a)
    if not ds:
        return 1
    return na - 1 - min(ds)


def r_lo_right(pi_b: Sequence[int]) -> int:
    """Minimum exit count from the larger block B_b (PR #16 L4)."""
    nb = len(pi_b)
    if nb <= 1:
        return 1
    ds = des_set(pi_b)
    if not ds:
        return 1
    return 1 + max(ds)


def exit_map_left(pi_a: Sequence[int], m: int) -> Perm:
    """Standardised exit map E_a(m): T_in(m) -> S_out(m) = [na - m, na) through S_aa = [0, na - m)."""
    na = len(pi_a)
    S_aa = set(range(na - m))
    T_in = sorted(set(range(na)) - {pi_a[x] for x in S_aa})
    out: List[int] = []
    for x in T_in:
        cur = x
        while cur in S_aa:
            cur = pi_a[cur]
        out.append(cur - (na - m))
    return tuple(out)


def exit_map_right(pi_c: Sequence[int], m: int) -> Perm:
    """Standardised exit map E_c(m): T_in(m) -> S_out(m) = [0, m) through S_cc = [m, nc)."""
    nc = len(pi_c)
    S_cc = set(range(m, nc))
    T_in = sorted(set(range(nc)) - {pi_c[x] for x in S_cc})
    out: List[int] = []
    for x in T_in:
        cur = x
        while cur in S_cc:
            cur = pi_c[cur]
        out.append(cur)
    return tuple(out)


def is_identity(p: Sequence[int]) -> bool:
    return all(p[i] == i for i in range(len(p)))


def binary_realisation(pi_a: Perm, pi_b: Perm) -> Optional[Tuple[int, Perm]]:
    """O(N) exact inversion of L_{(na, nb)} using L4 run-count formula."""
    na, nb = len(pi_a), len(pi_b)
    m = max(1, r_lo_left(pi_a), r_lo_right(pi_b))
    if m > min(na, nb):
        return None
    # S_aa = [0, na - m) must be strictly increasing and > id
    for x in range(na - m):
        if pi_a[x] <= x or (x > 0 and pi_a[x] <= pi_a[x - 1]):
            return None
    # S_bb = [m, nb) must be strictly increasing and < id
    for y in range(m, nb):
        if pi_b[y] >= y or (y > m and pi_b[y] <= pi_b[y - 1]):
            return None
    T_aa = {pi_a[x] for x in range(na - m)}
    T_ba = sorted(set(range(na)) - T_aa)
    T_bb = {pi_b[y] for y in range(m, nb)}
    T_ab = sorted(set(range(nb)) - T_bb)
    sigma = [0] * (na + nb)
    for x in range(na - m):
        sigma[x] = pi_a[x]
    for i, x in enumerate(range(na - m, na)):
        sigma[x] = na + T_ab[i]
    for i in range(m):
        sigma[na + i] = T_ba[i]
    for y in range(m, nb):
        sigma[na + y] = na + pi_b[y]
    sig = tuple(sigma)
    if not is_single_cycle(sig):
        return None
    if local_cycles_of_sigma(sig, (na, nb)) != (pi_a, pi_b):
        return None
    return m, sig


# ---------------------------------------------------------------------------
# Construction 1: Exit-Identity Bridge Splice (c4 and c3), O(N)
# ---------------------------------------------------------------------------

def exit_identity_bridge_c4(
    pi_a: Perm, pi_b: Perm, pi_c: Perm
) -> Optional[Perm]:
    """Assemble sigma in GR(na, nb, nc) with M_bc = M_ca = 0 when:
    - (pi_a, pi_b) is binary realisable with run count m_ab;
    - (pi_a, pi_c) is binary realisable with run count m_ac <= m_ab;
    - E_c(m_ac) == id_{m_ac}.
    Contracting B_c recovers Phi_{ab} identically. No assumption on (pi_b, pi_c).
    """
    na, nb, nc = len(pi_a), len(pi_b), len(pi_c)
    rab = binary_realisation(pi_a, pi_b)
    rac = binary_realisation(pi_a, pi_c)
    if rab is None or rac is None:
        return None
    m_ab, phi_ab = rab
    m_ac, phi_ac = rac
    if m_ac > m_ab or not is_identity(exit_map_right(pi_c, m_ac)):
        return None
    N = na + nb + nc
    sigma = [0] * N
    # B_a: [0, na - m_ac) follows phi_ab; [na - m_ac, na) maps increasingly onto T_ac^{(ac)} in B_c
    for x in range(na - m_ac):
        sigma[x] = phi_ab[x]
    T_ac_local = sorted(phi_ac[x] - na for x in range(na - m_ac, na))
    for i, x in enumerate(range(na - m_ac, na)):
        sigma[x] = na + nb + T_ac_local[i]
    # B_b: identical to phi_ab
    for y in range(nb):
        sigma[na + y] = phi_ab[na + y]
    # B_c: [0, m_ac) maps increasingly onto phi_ab([na - m_ac, na)) in B_b; [m_ac, nc) follows phi_ac
    T_cb_global = [phi_ab[x] for x in range(na - m_ac, na)]
    for i in range(m_ac):
        sigma[na + nb + i] = T_cb_global[i]
    for z in range(m_ac, nc):
        sigma[na + nb + z] = na + nb + pi_c[z]
    return tuple(sigma)


def exit_identity_bridge_c3(
    pi_a: Perm, pi_b: Perm, pi_c: Perm
) -> Optional[Perm]:
    """Alphabet-reversal dual of exit_identity_bridge_c4 (M_ba = M_ac = 0).
    Succeeds whenever (pi_b, pi_c), (pi_a, pi_c) are binary realisable with m_ac <= m_bc
    and E_a(m_ac) == id_{m_ac}. Contracting B_a recovers Phi_{bc} identically.
    """
    sig_rev = exit_identity_bridge_c4(rev_perm(pi_c), rev_perm(pi_b), rev_perm(pi_a))
    if sig_rev is None:
        return None
    return rev_perm(sig_rev)


# ---------------------------------------------------------------------------
# Construction 2: Monotone Middle-Letter Insertion Lift (c3-Lift / c4-Lift)
# and its O(N) specialisations (Saturation Uniform Lift, All-Ones Contraction)
# ---------------------------------------------------------------------------

def c3_lift_word(
    w_ac: str, r_seq: Sequence[int], s_seq: Sequence[int]
) -> str:
    """Insert b^{r_i} inside the m = len(r_seq) 'ac' transitions (by a-rank in S_ac)
    and b^{s_j} inside the first t = len(s_seq) 'cc' transitions (by c-rank in [m, m+t)).
    Requires r_seq and s_seq weakly decreasing and positive.
    """
    n = len(w_ac)
    na = w_ac.count("a")
    m = len(r_seq)
    t = len(s_seq)
    rots = sorted((w_ac[i:] + w_ac[:i], i) for i in range(n))
    ins_after: Dict[int, str] = {}
    for i, r in enumerate(r_seq):
        ins_after[rots[na - m + i][1]] = "b" * r
    for j, s in enumerate(s_seq):
        ins_after[rots[na + m + j][1]] = "b" * s
    out: List[str] = []
    for i, ch in enumerate(w_ac):
        out.append(ch)
        if i in ins_after:
            out.append(ins_after[i])
    return "".join(out)


def c4_lift_word(
    w_ac: str, r_seq: Sequence[int], s_seq: Sequence[int]
) -> str:
    """Alphabet-reversal dual of c3_lift_word: inserts b^{r_i} into 'ca' and b^{s_j} into 'aa'."""
    # Reverse alphabet a <-> c on w_ac, apply c3_lift_word, reverse back
    swap = str.maketrans("ac", "ca")
    w_rev = w_ac.translate(swap)
    lifted = c3_lift_word(w_rev, r_seq, s_seq)
    return lifted.translate(swap)


def pb_from_c3_lift(
    pi_c: Perm, m: int, t: int, T_ac: Sequence[int],
    r_seq: Sequence[int], s_seq: Sequence[int]
) -> Perm:
    """Closed-form middle cycle pi_b produced by c3_lift_word(w_ac, r_seq, s_seq)."""
    ell: Dict[int, int] = {}
    for z, r in zip(T_ac, r_seq):
        ell[z] = r
    for j, s in enumerate(s_seq):
        ell[pi_c[m + j]] = s
    Z = sorted(ell.keys())
    Zset = set(Z)
    nxtZ: Dict[int, int] = {}
    for z in Z:
        y = pi_c[z]
        while y not in Zset:
            y = pi_c[y]
        nxtZ[z] = y
    pairs = sorted(((-k, z) for z in Z for k in range(1, ell[z] + 1)))
    rk = {pz: i for i, pz in enumerate(pairs)}
    pb = [0] * len(pairs)
    for i, (nk, z) in enumerate(pairs):
        k = -nk
        if k >= 2:
            pb[i] = rk[(-(k - 1), z)]
        else:
            nz = nxtZ[z]
            pb[i] = rk[(-ell[nz], nz)]
    return tuple(pb)


def uniform_saturation_lift(pi_a: Perm, pi_b: Perm, pi_c: Perm) -> Optional[str]:
    """O(N) realisation at the saturation boundary m_ac = n_b for PW-bin triples."""
    na, nb, nc = len(pi_a), len(pi_b), len(pi_c)
    rab = binary_realisation(pi_a, pi_b)
    rbc = binary_realisation(pi_b, pi_c)
    rac = binary_realisation(pi_a, pi_c)
    if rab is None or rbc is None or rac is None:
        return None
    m_ab, _ = rab
    m_bc, _ = rbc
    m_ac, phi_ac = rac
    if m_ac != nb:
        return None
    w_ac = sigma_to_word(phi_ac, (na, nc), "ac")
    if m_ab == nb:
        return c3_lift_word(w_ac, (1,) * nb, ())
    if m_bc == nb:
        return c4_lift_word(w_ac, (1,) * nb, ())
    return None


def all_ones_contraction_lift(pi_a: Perm, pi_b: Perm, pi_c: Perm) -> Optional[str]:
    """O(N) realisation when m_ac <= n_b <= n_c and pi_b == induced(pi_c, B_c \\ pi_c([n_b, n_c)))
    (or alphabet-reversal dual m_ac <= n_b <= n_a).
    """
    na, nb, nc = len(pi_a), len(pi_b), len(pi_c)
    rac = binary_realisation(pi_a, pi_c)
    if rac is None:
        return None
    m_ac, phi_ac = rac
    w_ac = sigma_to_word(phi_ac, (na, nc), "ac")
    if m_ac <= nb <= nc:
        Z = sorted(set(range(nc)) - {pi_c[x] for x in range(nb, nc)})
        if induced_cycle(pi_c, Z) == pi_b:
            return c3_lift_word(w_ac, (1,) * m_ac, (1,) * (nb - m_ac))
    if m_ac <= nb <= na:
        Z = sorted(set(range(na)) - {pi_a[x] for x in range(0, na - nb)})
        if induced_cycle(pi_a, Z) == pi_b:
            return c4_lift_word(w_ac, (1,) * m_ac, (1,) * (nb - m_ac))
    return None


def _partitions_dec(total: int, k: int) -> Iterator[Tuple[int, ...]]:
    if k == 0:
        if total == 0:
            yield ()
        return
    if total < k:
        return
    def rec(rem: int, left: int, hi: int, cur: List[int]) -> Iterator[Tuple[int, ...]]:
        if left == 1:
            if 1 <= rem <= hi:
                yield tuple(cur + [rem])
            return
        lo = (rem + left - 1) // left
        mx = min(hi, rem - (left - 1))
        for v in range(mx, lo - 1, -1):
            yield from rec(rem - v, left - 1, v, cur + [v])
    yield from rec(total, k, total, [])


def find_monotone_lift(
    pi_a: Perm, pi_b: Perm, pi_c: Perm
) -> Optional[Tuple[str, str, int, Tuple[int, ...], Tuple[int, ...]]]:
    """Search c3-Lift and c4-Lift of w_ac for an exact realisation of (pi_a, pi_b, pi_c).
    Returns (kind, word, t, r_seq, s_seq) or None.
    """
    na, nb, nc = len(pi_a), len(pi_b), len(pi_c)
    rac = binary_realisation(pi_a, pi_c)
    if rac is None:
        return None
    m_ac, phi_ac = rac
    if nb < m_ac:
        return None
    w_ac = sigma_to_word(phi_ac, (na, nc), "ac")

    # Try c3-Lift
    T_ac = sorted(set(range(nc)) - {pi_c[x] for x in range(m_ac, nc)})
    for t in range(0, min(nc - m_ac, nb - m_ac) + 1):
        if t == 0:
            for r_seq in _partitions_dec(nb, m_ac):
                if pb_from_c3_lift(pi_c, m_ac, 0, T_ac, r_seq, ()) == pi_b:
                    return ("c3", c3_lift_word(w_ac, r_seq, ()), 0, r_seq, ())
        else:
            for sum_s in range(t, nb - m_ac + 1):
                for r_seq in _partitions_dec(nb - sum_s, m_ac):
                    for s_seq in _partitions_dec(sum_s, t):
                        if pb_from_c3_lift(pi_c, m_ac, t, T_ac, r_seq, s_seq) == pi_b:
                            return ("c3", c3_lift_word(w_ac, r_seq, s_seq), t, r_seq, s_seq)

    # Try c4-Lift (alphabet-reversal dual)
    ra, rb, rc = rev_perm(pi_c), rev_perm(pi_b), rev_perm(pi_a)
    T_ca_rev = sorted(set(range(na)) - {rc[x] for x in range(m_ac, na)})
    for t in range(0, min(na - m_ac, nb - m_ac) + 1):
        if t == 0:
            for r_seq in _partitions_dec(nb, m_ac):
                if pb_from_c3_lift(rc, m_ac, 0, T_ca_rev, r_seq, ()) == rb:
                    return ("c4", c4_lift_word(w_ac, r_seq, ()), 0, r_seq, ())
        else:
            for sum_s in range(t, nb - m_ac + 1):
                for r_seq in _partitions_dec(nb - sum_s, m_ac):
                    for s_seq in _partitions_dec(sum_s, t):
                        if pb_from_c3_lift(rc, m_ac, t, T_ca_rev, r_seq, s_seq) == rb:
                            return ("c4", c4_lift_word(w_ac, r_seq, s_seq), t, r_seq, s_seq)
    return None


# ---------------------------------------------------------------------------
# Construction 3: Universal Diagonal Prefix-Code Morphism (all k >= 3)
# ---------------------------------------------------------------------------

def diagonal_lift_k(pi: Perm, k: int) -> Optional[str]:
    """Given (pi, pi) binary-realisable on (n, n), return a k-letter primitive word
    over the first k letters ('a', 'b', ...) realising (pi, ..., pi) on (n, ..., n),
    via the order-preserving prefix-code morphism a -> a_0, b -> a_1 a_2 ... a_{k-1}.
    """
    if k < 2:
        return None
    rab = binary_realisation(pi, pi)
    if rab is None:
        return None
    _, phi = rab
    n = len(pi)
    w_ab = sigma_to_word(phi, (n, n), "ab")
    alpha = "".join(chr(ord("a") + i) for i in range(k))
    tail = alpha[1:]
    return "".join(alpha[0] if ch == "a" else tail for ch in w_ab)


def six_ternary_diagonal_lifts(pi: Perm) -> Optional[List[str]]:
    """Return the 6 distinct ternary prefix-code realisations of (pi, pi, pi)
    whenever (pi, pi) is binary-realisable on (n, n) (n >= 2).
    """
    rab = binary_realisation(pi, pi)
    if rab is None:
        return None
    _, phi = rab
    n = len(pi)
    w = sigma_to_word(phi, (n, n), "ab")
    morphs = [
        {"a": "a", "b": "bc"},
        {"a": "a", "b": "cb"},
        {"a": "ab", "b": "c"},
        {"a": "ac", "b": "b"},
        {"a": "b", "b": "ca"},
        {"a": "ba", "b": "c"},
    ]
    return [lyndon_form("".join(m[ch] for ch in w)) for m in morphs]


# ---------------------------------------------------------------------------
# Construction 4: Extreme-Rank Run Contraction
# ---------------------------------------------------------------------------

def contract_min_rank(sigma: Perm, parikh: Sequence[int]) -> Optional[Tuple[Perm, Tuple[int, ...]]]:
    """Contract rank 0 when sigma(0) == 1 and parikh[0] >= 2.
    Preserves block-monotonicity, single-cyclicity, and all pi_r for r >= 1,
    while contracting pi_0 to pi_0|_{B_0 \\ {0}}.
    """
    if not parikh or parikh[0] < 2 or sigma[0] != 1:
        return None
    n = len(sigma)
    inv0 = sigma.index(0)
    out = [0] * (n - 1)
    for y in range(1, n):
        img = 1 if y == inv0 else sigma[y]
        out[y - 1] = img - 1
    new_parikh = (parikh[0] - 1,) + tuple(parikh[1:])
    return tuple(out), new_parikh


def contract_max_rank(sigma: Perm, parikh: Sequence[int]) -> Optional[Tuple[Perm, Tuple[int, ...]]]:
    """Alphabet-reversal dual: contract rank n-1 when sigma(n-1) == n-2 and parikh[-1] >= 2."""
    if not parikh or parikh[-1] < 2 or sigma[-1] != len(sigma) - 2:
        return None
    rev_res = contract_min_rank(rev_perm(sigma), tuple(reversed(parikh)))
    if rev_res is None:
        return None
    s_rev, p_rev = rev_res
    return rev_perm(s_rev), tuple(reversed(p_rev))


# ---------------------------------------------------------------------------
# Construction 5: Sparse-Matrix Constrained BWT-L Assembly Solver
# ---------------------------------------------------------------------------

def solve_profile_constrained(
    parikh: Sequence[int],
    profile: Profile,
    forbidden_edges: Optional[Set[Tuple[int, int]]] = None,
    stop_at_first: bool = False,
) -> Tuple[List[Perm], int]:
    """Direct BWT-L prefix backtracking with forbidden block-transition edges (i, j)
    and online cycle + partial-first-return pruning. Returns (solutions, nodes_visited).
    """
    forb = forbidden_edges or set()
    k = len(parikh)
    n = sum(parikh)
    if n == 0:
        return [()], 1
    offs = block_offsets(parikh)
    blk_of: List[int] = []
    for i, c in enumerate(parikh):
        blk_of.extend([i] * c)
    nxt = [-1] * n
    prv = [-1] * n
    used = [0] * k
    found: List[Perm] = []
    nodes = [0]

    def bt(p: int) -> None:
        if stop_at_first and found:
            return
        nodes[0] += 1
        if p == n:
            if not is_single_cycle(nxt):
                return
            for r in range(k):
                pr = profile[r]
                if pr is None:
                    continue
                s = offs[r]
                for i in range(parikh[r]):
                    y = nxt[s + i]
                    while blk_of[y] != r:
                        y = nxt[y]
                    if y - s != pr[i]:
                        return
            found.append(tuple(nxt))
            return
        dst_b = blk_of[p]
        for r in range(k):
            if used[r] == parikh[r] or (r, dst_b) in forb:
                continue
            u = offs[r] + used[r]
            cur = p
            steps = 1
            premature = False
            while nxt[cur] != -1:
                cur = nxt[cur]
                steps += 1
                if cur == u:
                    premature = steps < n
                    break
            if premature:
                continue
            nxt[u] = p
            prv[p] = u
            ok = True
            bf: Dict[int, int] = {}
            cur = u
            while True:
                b = blk_of[cur]
                if b not in bf:
                    bf[b] = cur - offs[b]
                if prv[cur] == -1 or prv[cur] == u:
                    break
                cur = prv[cur]
            ff: Dict[int, int] = {}
            cur = p
            while True:
                b = blk_of[cur]
                if b not in ff:
                    ff[b] = cur - offs[b]
                if nxt[cur] == -1 or nxt[cur] == p:
                    break
                cur = nxt[cur]
            for b in bf:
                if b in ff and profile[b] is not None:
                    if profile[b][bf[b]] != ff[b]:
                        ok = False
                        break
            if ok:
                used[r] += 1
                bt(p + 1)
                used[r] -= 1
            nxt[u] = -1
            prv[p] = -1
            if stop_at_first and found:
                return

    bt(0)
    return found, nodes[0]


# ---------------------------------------------------------------------------
# Infinite 2-parameter Adj-bin cap PMC \ Glob counterexample family
# ---------------------------------------------------------------------------

def adj_fail_family_profile(s: int, t: int) -> Tuple[Tuple[int, int, int], Tuple[Perm, Perm, Perm]]:
    """Return ((5+s, 6, 7+t), (pi_a^{(s)}, pi_b, pi_c^{(t)})) for s, t >= 0."""
    if s < 0 or t < 0:
        raise ValueError("s, t must be >= 0")
    base_a = (2, 4, 1, 0, 3)
    pa = tuple(list(range(1, s + 1)) + [0 if v == 0 else v + s for v in base_a])
    pb = (1, 5, 3, 0, 2, 4)
    base_c = (6, 2, 4, 5, 0, 1, 3)
    pc = tuple([6 + t] + list(base_c[1:]) + list(range(6, 6 + t)))
    return (5 + s, 6, 7 + t), (pa, pb, pc)


def adj_fail_binary_witnesses(s: int, t: int) -> Tuple[str, str]:
    """Explicit binary primitive words w_ab^{(s)} and w_bc^{(t)}."""
    w_ab = "a" * (2 + s) + "baabbbabb"
    w_bc = "bbb" + "c" * (2 + t) + "bccbcbcc"
    return w_ab, w_bc


def adj_fail_pmc_witnesses(s: int, t: int) -> Tuple[str, str, str]:
    """Explicit ternary PMC witness words in (5+s, 6, 7+t) for (pa,pb,*), (*,pb,pc), (pa,*,pc)."""
    W_ab = "a" * (2 + s) + "baa" + "c" * (7 + t) + "bbbabb"
    W_bc = "a" * (5 + s) + "bbb" + "c" * (2 + t) + "bccbcbcc"
    W_ac = "a" * (2 + s) + "bccbaa" + "c" * (2 + t) + "bccbacbb"
    return W_ab, W_bc, W_ac
