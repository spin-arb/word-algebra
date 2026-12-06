"""Exact constructive algorithms for assembling local first-return cyclic orders
into a global primitive necklace in the Gessel-Reutenauer / BWT setting.

Conventions:
- Alphabet Sigma = {0 < 1 < ... < k-1} of size k >= 1.
- Parikh vector counts = (n_0, ..., n_{k-1}) with n_j >= 1, total length N = sum(counts).
- First-letter blocks B_j = [offset_j, offset_j + n_j) partition {0, ..., N-1}.
- A primitive necklace [w] is represented canonically by its lexicographically
  minimal rotation (its Lyndon representative) as a tuple of ints in 0..k-1.
- The forward shift permutation psi in S_N (inverse of the BWT standard
  permutation / LF-mapping) maps rank(c u) -> rank(u c); it is a single N-cycle
  strictly increasing on each block B_j.
- A local first-return cycle sigma_j on block B_j is represented in one-line
  notation as a tuple of length n_j on {0, ..., n_j - 1} forming a single n_j-cycle.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cmp_to_key, lru_cache
from itertools import combinations, permutations
from math import gcd
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Basic permutation and necklace utilities
# ---------------------------------------------------------------------------

def is_single_cycle(perm: Sequence[int]) -> bool:
    """Return True iff perm on 0..m-1 is a single m-cycle (vacuously False for m=0)."""
    m = len(perm)
    if m == 0:
        return False
    seen = [False] * m
    cur = 0
    for _ in range(m):
        if not (0 <= cur < m) or seen[cur]:
            return False
        seen[cur] = True
        cur = perm[cur]
    return cur == 0


def one_line_to_cycle(perm: Sequence[int]) -> Tuple[int, ...]:
    """Convert a single-cycle one-line permutation on 0..m-1 to cycle notation starting at 0."""
    assert is_single_cycle(perm), f"Not a single cycle: {perm}"
    cyc = [0]
    while perm[cyc[-1]] != 0:
        cyc.append(perm[cyc[-1]])
    return tuple(cyc)


def cycle_to_one_line(cyc: Sequence[int]) -> Tuple[int, ...]:
    """Convert a single cycle tuple (c_0, ..., c_{m-1}) to one-line notation on 0..m-1."""
    m = len(cyc)
    ol = [0] * m
    for i in range(m):
        ol[cyc[i]] = cyc[(i + 1) % m]
    return tuple(ol)


def descents(perm: Sequence[int]) -> List[int]:
    """0-based descent set Des(perm) = {i in 0..m-2 : perm[i] > perm[i+1]}."""
    return [i for i in range(len(perm) - 1) if perm[i] > perm[i + 1]]


def maj(perm: Sequence[int]) -> int:
    """Major index: sum_{i in Des(perm)} (i + 1)."""
    return sum(i + 1 for i in descents(perm))


def comaj(perm: Sequence[int]) -> int:
    """Co-major index: sum_{i in Des(perm)} (m - 1 - i)."""
    m = len(perm)
    return sum(m - 1 - i for i in descents(perm))


def reverse_conjugate(perm: Sequence[int]) -> Tuple[int, ...]:
    """Order-reversal conjugate rev(perm)(i) = (m - 1) - perm((m - 1) - i)."""
    m = len(perm)
    return tuple(m - 1 - perm[m - 1 - i] for i in range(m))


def std_perm(vals: Sequence[int]) -> Tuple[int, ...]:
    """Standardisation (relative order pattern) of a sequence of distinct integers."""
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    rank = [0] * len(vals)
    for r, idx in enumerate(order):
        rank[idx] = r
    return tuple(rank)


def block_offsets(counts: Sequence[int]) -> List[int]:
    offs = [0]
    for c in counts[:-1]:
        offs.append(offs[-1] + c)
    return offs


def lyndon_representative(word: Sequence[int]) -> Optional[Tuple[int, ...]]:
    """Return the Lyndon representative of word if primitive, else None."""
    w = tuple(word)
    n = len(w)
    if n == 0:
        return None
    rots = [w[i:] + w[:i] for i in range(n)]
    if len(set(rots)) < n:
        return None
    return min(rots)


def mobius(n: int) -> int:
    """Mobius function mu(n) for n >= 1."""
    if n == 1:
        return 1
    p = 2
    primes = 0
    x = n
    while p * p <= x:
        if x % p == 0:
            x //= p
            primes += 1
            if x % p == 0:
                return 0
        p += 1
    if x > 1:
        primes += 1
    return -1 if (primes % 2 == 1) else 1


def multinomial(counts: Sequence[int]) -> int:
    from math import factorial
    res = factorial(sum(counts))
    for c in counts:
        res //= factorial(c)
    return res


def count_primitive_necklaces(counts: Sequence[int]) -> int:
    """Exact number L(n_0, ..., n_{k-1}) of primitive necklaces with given Parikh vector."""
    N = sum(counts)
    if N == 0:
        return 0
    g = 0
    for c in counts:
        g = gcd(g, c)
    total = 0
    for d in range(1, g + 1):
        if g % d == 0:
            total += mobius(d) * multinomial([c // d for c in counts])
    assert total % N == 0
    return total // N


@lru_cache(maxsize=None)
def partitions_at_most_k(n: int, k: int) -> int:
    """Number p_{<= k}(n) of integer partitions of n into at most k parts."""
    if n < 0:
        return 0
    if n == 0:
        return 1
    if k <= 0:
        return 0
    # p_{<= k}(n) = p_{<= k-1}(n) + p_{<= k}(n - k)
    return partitions_at_most_k(n, k - 1) + partitions_at_most_k(n - k, k)


# ---------------------------------------------------------------------------
# Gessel-Reutenauer / BWT bijection and local first-return extraction
# ---------------------------------------------------------------------------

def bwt_forward_shift(word: Sequence[int]) -> Tuple[int, ...]:
    """Compute the forward cyclic shift permutation psi in S_N of a primitive word."""
    w = tuple(word)
    N = len(w)
    rots = sorted(w[i:] + w[:i] for i in range(N))
    if len(set(rots)) < N:
        raise ValueError(f"Word is not primitive: {w}")
    idx = {r: i for i, r in enumerate(rots)}
    return tuple(idx[r[1:] + (r[0],)] for r in rots)


def shift_to_primitive_necklace(psi: Sequence[int], counts: Sequence[int]) -> Tuple[int, ...]:
    """Inverse Gessel-Reutenauer / BWT map: from a single N-cycle psi strictly
    increasing on each block B_j to the Lyndon representative of the unique
    primitive necklace with Parikh vector counts.
    """
    N = sum(counts)
    if len(psi) != N or not is_single_cycle(psi):
        raise ValueError("psi must be a single N-cycle")
    offs = block_offsets(counts)
    letter_of = []
    for j, c in enumerate(counts):
        # Verify strict monotonicity on B_j
        start, end = offs[j], offs[j] + c
        for x in range(start, end - 1):
            if not (psi[x] < psi[x + 1]):
                raise ValueError(f"psi is not strictly increasing on block {j}")
        letter_of.extend([j] * c)
    # Read letters around the single cycle starting from rank 0
    word = []
    cur = 0
    for _ in range(N):
        word.append(letter_of[cur])
        cur = psi[cur]
    canon = lyndon_representative(word)
    assert canon is not None, "Single-cycle block-increasing psi must yield a primitive word"
    return canon


def first_return_cycle(psi: Sequence[int], start: int, length: int) -> Tuple[int, ...]:
    """Extract the local first-return cycle of psi on block [start, start+length)."""
    end = start + length
    res = [0] * length
    for x in range(start, end):
        y = psi[x]
        while not (start <= y < end):
            y = psi[y]
        res[x - start] = y - start
    return tuple(res)


def local_cyclic_orders(word: Sequence[int], k: Optional[int] = None) -> Tuple[Tuple[int, ...], Tuple[Tuple[int, ...], ...]]:
    """Return (counts, (sigma_0, ..., sigma_{k-1})) for a primitive word over 0..k-1."""
    w = tuple(word)
    if k is None:
        k = max(w) + 1
    counts = tuple(w.count(j) for j in range(k))
    if any(c == 0 for c in counts):
        raise ValueError("All letters 0..k-1 must occur at least once")
    psi = bwt_forward_shift(w)
    offs = block_offsets(counts)
    sigmas = tuple(first_return_cycle(psi, offs[j], counts[j]) for j in range(k))
    return counts, sigmas


# ---------------------------------------------------------------------------
# Binary O(N) exact decision, unique reconstruction & impossibility certificate
# ---------------------------------------------------------------------------

def exit_map_standardisation(sigma: Sequence[int], stay_start: int, stay_end: int) -> Tuple[int, ...]:
    """Compute std(tau) in O(m) time, where tau maps the external entry set
    E = {0..m-1} \\ sigma([stay_start, stay_end)) to the exit set
    X = {0..m-1} \\ [stay_start, stay_end) by iterating sigma until exiting
    [stay_start, stay_end).
    """
    m = len(sigma)
    in_img = [False] * m
    for x in range(stay_start, stay_end):
        in_img[sigma[x]] = True
    entries = [x for x in range(m) if not in_img[x]]
    exits = []
    for e in entries:
        cur = e
        while stay_start <= cur < stay_end:
            cur = sigma[cur]
        exits.append(cur)
    return std_perm(exits)


@dataclass(frozen=True)
class BinaryResult:
    realisable: bool
    r: int
    psi: Optional[Tuple[int, ...]] = None
    necklace: Optional[Tuple[int, ...]] = None
    certificate_kind: Optional[str] = None
    certificate_detail: Optional[Dict[str, object]] = None


def binary_run_count_lower_bound(sigma_a: Sequence[int], sigma_b: Sequence[int]) -> int:
    """Compute r_lo = max(1, n_a - 1 - min Des(sigma_a), 1 + max Des(sigma_b))."""
    na, nb = len(sigma_a), len(sigma_b)
    des_a = descents(sigma_a)
    des_b = descents(sigma_b)
    r_a = (na - 1 - des_a[0]) if des_a else 1
    r_b = (des_b[-1] + 1) if des_b else 1
    return max(1, r_a, r_b)


def binary_decide_and_reconstruct(sigma_a: Sequence[int], sigma_b: Sequence[int]) -> BinaryResult:
    """Exact O(N) decision, unique reconstruction, and structural impossibility
    certificate for binary local cyclic orders (sigma_a, sigma_b) in C_{na} x C_{nb}.
    """
    na, nb = len(sigma_a), len(sigma_b)
    if not is_single_cycle(sigma_a) or not is_single_cycle(sigma_b):
        raise ValueError("sigma_a and sigma_b must each be a single cycle")

    r = binary_run_count_lower_bound(sigma_a, sigma_b)
    if r > min(na, nb):
        return BinaryResult(
            realisable=False,
            r=r,
            certificate_kind="run_count_exceeds_min_block",
            certificate_detail={
                "r_lo": r,
                "min_block": min(na, nb),
                "des_a": descents(sigma_a),
                "des_b": descents(sigma_b),
            },
        )

    # Check (C1): std(sigma_a|_{A_ab}) == std(tau_b)
    lhs_c1 = std_perm([sigma_a[x] for x in range(na - r, na)])
    rhs_c1 = exit_map_standardisation(sigma_b, r, nb)
    # Check (C2): std(sigma_b|_{B_ba}) == std(tau_a)
    lhs_c2 = std_perm([sigma_b[y] for y in range(0, r)])
    rhs_c2 = exit_map_standardisation(sigma_a, 0, na - r)

    c1_ok = (lhs_c1 == rhs_c1)
    c2_ok = (lhs_c2 == rhs_c2)
    if not (c1_ok and c2_ok):
        if not c1_ok and not c2_ok:
            kind = "both_exit_patterns_mismatch"
        elif not c1_ok:
            kind = "C1_a_return_b_exit_mismatch"
        else:
            kind = "C2_b_return_a_exit_mismatch"
        return BinaryResult(
            realisable=False,
            r=r,
            certificate_kind=kind,
            certificate_detail={
                "r": r,
                "std_sigma_a_Aab": lhs_c1,
                "std_tau_b": rhs_c1,
                "std_sigma_b_Bba": lhs_c2,
                "std_tau_a": rhs_c2,
            },
        )

    # Four-piece unique reconstruction of psi in S_{na + nb}
    N = na + nb
    psi = [0] * N
    # 1. A_aa = [0, na - r) -> B_a
    img_aaa = [False] * na
    for x in range(0, na - r):
        psi[x] = sigma_a[x]
        img_aaa[sigma_a[x]] = True
    # 2. B_ba = [0, r) in B_b -> B_a \ sigma_a(A_aa) order-preservingly
    ent_a = [x for x in range(na) if not img_aaa[x]]
    for idx_b, target_a in enumerate(ent_a):
        psi[na + idx_b] = target_a
    # 3. B_bb = [r, nb) in B_b -> B_b
    img_bbb = [False] * nb
    for y in range(r, nb):
        psi[na + y] = na + sigma_b[y]
        img_bbb[sigma_b[y]] = True
    # 4. A_ab = [na - r, na) -> B_b \ sigma_b(B_bb) order-preservingly
    ent_b = [y for y in range(nb) if not img_bbb[y]]
    for offset, target_b in enumerate(ent_b):
        psi[na - r + offset] = na + target_b

    psi_t = tuple(psi)
    necklace = shift_to_primitive_necklace(psi_t, (na, nb))
    return BinaryResult(realisable=True, r=r, psi=psi_t, necklace=necklace)


# ---------------------------------------------------------------------------
# Gap-word bijection: binary partition fibre & general k-letter block fibre
# ---------------------------------------------------------------------------

def _weak_partitions(total: int, length: int, max_val: Optional[int] = None) -> Iterable[Tuple[int, ...]]:
    """Yield all non-decreasing tuples (u_0 <= ... <= u_{length-1}) of nonnegative
    integers summing to total.
    """
    if length == 0:
        if total == 0:
            yield ()
        return
    if total < 0:
        return
    # Build from right (largest) to left
    hi = total if max_val is None else min(total, max_val)
    lo = (total + length - 1) // length
    for last in range(lo, hi + 1):
        for prefix in _weak_partitions(total - last, length - 1, last):
            yield prefix + (last,)


def binary_single_block_fibre_a(na: int, nb: int, sigma_a: Sequence[int]) -> List[Tuple[int, ...]]:
    """Construct all p_{<= na}(nb - comaj(sigma_a)) binary primitive necklaces
    of Parikh vector (na, nb) whose a-block first-return cycle is sigma_a.
    """
    assert is_single_cycle(sigma_a) and len(sigma_a) == na
    des_set = set(descents(sigma_a))
    # Baseline minimum gap vector v_min[i] = #{j in Des(sigma_a) : j < i}
    v_min = [0] * na
    acc = 0
    for i in range(na):
        v_min[i] = acc
        if i in des_set:
            acc += 1
    rem = nb - sum(v_min)
    if rem < 0:
        return []
    cyc = one_line_to_cycle(sigma_a)
    res = []
    for u in _weak_partitions(rem, na):
        v = [v_min[i] + u[i] for i in range(na)]
        # Read a b^{v[r]} along the cycle cyc
        w: List[int] = []
        for rank in cyc:
            w.append(0)
            w.extend([1] * v[rank])
        canon = lyndon_representative(w)
        assert canon is not None
        res.append(canon)
    return sorted(res)


def binary_single_block_fibre_b(na: int, nb: int, sigma_b: Sequence[int]) -> List[Tuple[int, ...]]:
    """Construct all p_{<= nb}(na - maj(sigma_b)) binary primitive necklaces
    of Parikh vector (na, nb) whose b-block first-return cycle is sigma_b.
    """
    # By alphabet-reversal symmetry: w has (na, nb) and sigma_b iff comp(w) has
    # (nb, na) and sigma_a = rev(sigma_b).
    comp_necks = binary_single_block_fibre_a(nb, na, reverse_conjugate(sigma_b))
    res = []
    for w in comp_necks:
        cw = tuple(1 - c for c in w)
        canon = lyndon_representative(cw)
        assert canon is not None
        res.append(canon)
    return sorted(res)


def gap_word_cmp(u: Tuple[int, ...], v: Tuple[int, ...], x: int) -> int:
    """Compare gap words u, v in (Sigma \\ {x})* under <_x: u <_x v iff u x <_{lex} v x."""
    ux = u + (x,)
    vx = v + (x,)
    if ux < vx:
        return -1
    if ux > vx:
        return 1
    return 0


def gap_word_single_block_fibre(
    counts: Sequence[int], block_idx: int, sigma_x: Sequence[int]
) -> List[Tuple[int, ...]]:
    """Construct all primitive necklaces with Parikh vector counts whose
    first-return cycle on block_idx is sigma_x, using the general k-letter
    gap-word bijection (Theorem A).
    """
    k = len(counts)
    nx = counts[block_idx]
    assert is_single_cycle(sigma_x) and len(sigma_x) == nx
    des_set = set(descents(sigma_x))
    rem_other = [counts[j] if j != block_idx else 0 for j in range(k)]
    other_letters = [j for j in range(k) if j != block_idx]

    # Enumerate all gap words available within the remaining Parikh budget,
    # ordered by <_x, and pick non-decreasing chains g_0 <=_x ... <=_x g_{nx-1}
    # with strict jumps at Des(sigma_x) and total Parikh vector = rem_other.
    all_words: List[Tuple[int, ...]] = [()]

    def gen_words(prefix: List[int], rem: List[int]) -> None:
        for ch in other_letters:
            if rem[ch] > 0:
                rem[ch] -= 1
                prefix.append(ch)
                all_words.append(tuple(prefix))
                gen_words(prefix, rem)
                prefix.pop()
                rem[ch] += 1

    gen_words([], list(rem_other))
    all_words.sort(key=cmp_to_key(lambda u, v: gap_word_cmp(u, v, block_idx)))
    word_parikh = [tuple(w.count(j) for j in range(k)) for w in all_words]
    num_words = len(all_words)

    # Precompute remaining total length budget
    total_other = sum(rem_other)
    word_lens = [len(w) for w in all_words]

    cyc = one_line_to_cycle(sigma_x)
    results: List[Tuple[int, ...]] = []
    chosen: List[Tuple[int, ...]] = []

    def backtrack(pos: int, min_idx: int, rem: List[int], rem_len: int) -> None:
        if pos == nx:
            if rem_len == 0:
                w: List[int] = []
                for rank in cyc:
                    w.append(block_idx)
                    w.extend(chosen[rank])
                canon = lyndon_representative(w)
                assert canon is not None
                results.append(canon)
            return
        # Need strict increase at every descent i >= pos
        strict_after = sum(1 for i in des_set if i >= pos)
        if min_idx + strict_after >= num_words:
            return
        for idx in range(min_idx, num_words - strict_after):
            wl = word_lens[idx]
            if wl > rem_len:
                continue
            wp = word_parikh[idx]
            ok = True
            for j in other_letters:
                if wp[j] > rem[j]:
                    ok = False
                    break
            if not ok:
                continue
            # If last position, must use exact remaining budget
            if pos == nx - 1 and wl != rem_len:
                continue
            for j in other_letters:
                rem[j] -= wp[j]
            chosen.append(all_words[idx])
            next_min = idx + 1 if pos in des_set else idx
            backtrack(pos + 1, next_min, rem, rem_len - wl)
            chosen.pop()
            for j in other_letters:
                rem[j] += wp[j]

    backtrack(0, 0, list(rem_other), total_other)
    return sorted(results)


# ---------------------------------------------------------------------------
# General k-letter exact solver via bigram matrices & external-entry partitions
# ---------------------------------------------------------------------------

def _valid_block_rows(sigma_i: Sequence[int], counts: Sequence[int], i: int) -> List[Tuple[int, ...]]:
    """All nonnegative integer rows (r_{i,0}, ..., r_{i,k-1}) summing to counts[i]
    such that r_{i,j} <= counts[j] and sigma_i is strictly increasing on the stay
    sub-block B_{i,i} = [L_i, L_i + r_{i,i}).
    """
    k = len(counts)
    ni = counts[i]
    des_i = set(descents(sigma_i))
    rows: List[Tuple[int, ...]] = []

    def gen_row(j: int, rem: int, cur: List[int]) -> None:
        if j == k:
            if rem == 0:
                left = sum(cur[:i])
                stay_len = cur[i]
                # Stay block [left, left + stay_len) must contain no descent of sigma_i
                for pos in range(left, left + stay_len - 1):
                    if pos in des_i:
                        return
                # If k >= 2, cannot stay forever in B_i (otherwise disconnected)
                if k >= 2 and stay_len == ni:
                    return
                rows.append(tuple(cur))
            return
        max_v = min(rem, counts[j])
        for v in range(max_v + 1):
            cur.append(v)
            gen_row(j + 1, rem - v, cur)
            cur.pop()

    gen_row(0, ni, [])
    return rows


def _is_strongly_connected_eulerian(R: Sequence[Sequence[int]]) -> bool:
    """Check weak (hence strong, since Eulerian) connectivity on k vertices."""
    k = len(R)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in range(k):
            if v not in seen and R[u][v] > 0:
                seen.add(v)
                stack.append(v)
    return len(seen) == k


def _ordered_partitions(elements: List[int], sizes: Sequence[int]) -> Iterable[List[List[int]]]:
    """Yield all ordered partitions of sorted `elements` into sorted subsets of given sizes."""
    if not sizes:
        assert not elements
        yield []
        return
    s0 = sizes[0]
    if len(sizes) == 1:
        assert len(elements) == s0
        yield [list(elements)]
        return
    elem_set = set(elements)
    for comb in combinations(elements, s0):
        part0 = list(comb)
        rest = [e for e in elements if e not in set(part0)]
        for tail in _ordered_partitions(rest, sizes[1:]):
            yield [part0] + tail


def general_bigram_partition_solve(
    counts: Sequence[int],
    sigmas: Sequence[Sequence[int]],
    find_all: bool = False,
) -> List[Tuple[int, ...]]:
    """Exact general k-letter constructive solver via Eulerian bigram matrices R = (r_{ij})
    with stay-block monotonicity pruning and external-entry partitions.

    Returns a list of Lyndon representatives realising (counts, sigmas):
    - empty list iff unrealisable;
    - at least one witness (if find_all=False) or the complete fibre (if find_all=True).
    """
    k = len(counts)
    assert len(sigmas) == k
    for j in range(k):
        assert len(sigmas[j]) == counts[j] and is_single_cycle(sigmas[j])

    if k == 1:
        if counts[0] == 1:
            return [(0,)]
        return []  # a^m for m >= 2 is not primitive

    if k == 2:
        res = binary_decide_and_reconstruct(sigmas[0], sigmas[1])
        return [res.necklace] if res.realisable and res.necklace is not None else []

    offs = block_offsets(counts)
    N = sum(counts)
    cand_rows = [_valid_block_rows(sigmas[i], counts, i) for i in range(k)]

    # Enumerate Eulerian matrices R with row sums = col sums = counts
    valid_matrices: List[Tuple[Tuple[int, ...], ...]] = []
    col_rem = list(counts)
    chosen_rows: List[Tuple[int, ...]] = []

    def gen_mat(i: int) -> None:
        if i == k:
            if all(c == 0 for c in col_rem) and _is_strongly_connected_eulerian(chosen_rows):
                valid_matrices.append(tuple(chosen_rows))
            return
        for row in cand_rows[i]:
            ok = True
            for j in range(k):
                if row[j] > col_rem[j]:
                    ok = False
                    break
            if not ok:
                continue
            for j in range(k):
                col_rem[j] -= row[j]
            chosen_rows.append(row)
            gen_mat(i + 1)
            chosen_rows.pop()
            for j in range(k):
                col_rem[j] += row[j]

    gen_mat(0)

    solutions: List[Tuple[int, ...]] = []
    for R in valid_matrices:
        # For each block j, compute stay sub-block B_{j,j} and external entry set E_j
        stay_ranges: List[Tuple[int, int]] = []
        ext_entries: List[List[int]] = []
        subblock_starts: List[List[int]] = []
        for j in range(k):
            starts_j = [0]
            for m in range(k - 1):
                starts_j.append(starts_j[-1] + R[j][m])
            subblock_starts.append(starts_j)
            s_lo, s_hi = starts_j[j], starts_j[j] + R[j][j]
            stay_ranges.append((s_lo, s_hi))
            img_stay = {sigmas[j][x] for x in range(s_lo, s_hi)}
            ext_entries.append([x for x in range(counts[j]) if x not in img_stay])

        # Enumerate partitions of E_j into (I_{i->j} for i != j) of sizes R[i][j]
        def backtrack_j(j: int, psi: List[int]) -> bool:
            if j == k:
                # Check single N-cycle and exact first-return maps on all k blocks
                if not is_single_cycle(psi):
                    return False
                for b in range(k):
                    if first_return_cycle(psi, offs[b], counts[b]) != tuple(sigmas[b]):
                        return False
                neck = shift_to_primitive_necklace(psi, counts)
                solutions.append(neck)
                return not find_all  # True means stop early
            sources = [i for i in range(k) if i != j]
            sizes = [R[i][j] for i in sources]
            for parts in _ordered_partitions(ext_entries[j], sizes):
                # Fill psi on B_{i,j} -> I_{i->j} strictly order-preservingly
                for src, part in zip(sources, parts):
                    base_src = offs[src] + subblock_starts[src][j]
                    for idx, local_tgt in enumerate(part):
                        psi[base_src + idx] = offs[j] + local_tgt
                if backtrack_j(j + 1, psi):
                    return True
            return False

        psi_init = [-1] * N
        for j in range(k):
            s_lo, s_hi = stay_ranges[j]
            for x in range(s_lo, s_hi):
                psi_init[offs[j] + x] = offs[j] + sigmas[j][x]

        stop = backtrack_j(0, psi_init)
        if stop and not find_all:
            break

    return sorted(set(solutions))
