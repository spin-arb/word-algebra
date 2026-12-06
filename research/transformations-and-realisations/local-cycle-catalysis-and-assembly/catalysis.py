"""Universal catalysis, position asymmetry, and constructive assembly for local cyclic orders.

Self-contained exact algorithms for Gessel-Reutenauer / BWT local first-return cycles:
- Forward/inverse Gessel-Reutenauer maps on primitive necklaces.
- Exact O(N_out) Universal Single-Catalyst Block-Chain Assembly at any alphabet cut j.
- Exact O(N) Catalyst Inflation Operator preserving the induced cycle on all original letters.
- Fast exact binary realisability decision and multi-letter BWT-L backtracking solver.
"""

from __future__ import annotations

from itertools import permutations
from typing import Dict, List, Optional, Sequence, Tuple


def block_starts(parikh: Sequence[int]) -> Tuple[int, ...]:
    starts = []
    acc = 0
    for c in parikh:
        if c < 0:
            raise ValueError(f"Negative Parikh count in {parikh}")
        starts.append(acc)
        acc += c
    return tuple(starts)


def is_single_cycle(perm: Sequence[int]) -> bool:
    n = len(perm)
    if n == 0:
        return True
    cur = 0
    for step in range(1, n + 1):
        cur = perm[cur]
        if cur == 0:
            return step == n
    return False


def is_block_increasing(parikh: Sequence[int], sigma: Sequence[int]) -> bool:
    pos = 0
    for count in parikh:
        for i in range(pos, pos + count - 1):
            if sigma[i] >= sigma[i + 1]:
                return False
        pos += count
    return True


def is_gr_cycle(parikh: Sequence[int], sigma: Sequence[int]) -> bool:
    n = sum(parikh)
    return (
        len(sigma) == n
        and len(set(sigma)) == n
        and all(0 <= x < n for x in sigma)
        and is_block_increasing(parikh, sigma)
        and is_single_cycle(sigma)
    )


def descent_set(perm: Sequence[int]) -> Tuple[int, ...]:
    """0-based descent positions i in {0, ..., m-2} with perm[i] > perm[i+1]."""
    return tuple(i for i in range(len(perm) - 1) if perm[i] > perm[i + 1])


def maj(perm: Sequence[int]) -> int:
    return sum(i + 1 for i in descent_set(perm))


def comaj(perm: Sequence[int]) -> int:
    m = len(perm)
    return sum(m - 1 - i for i in descent_set(perm))


def cdes(perm: Sequence[int]) -> int:
    return sum(1 for i, v in enumerate(perm) if i > v)


def casc(perm: Sequence[int]) -> int:
    return sum(1 for i, v in enumerate(perm) if i < v)


def parse_cycle(cycle: Sequence[int]) -> Tuple[int, ...]:
    m = len(cycle)
    perm = [0] * m
    for i in range(m):
        perm[cycle[i]] = cycle[(i + 1) % m]
    return tuple(perm)


def cycle_notation(perm: Sequence[int]) -> str:
    if not perm:
        return "()"
    seq = [0]
    cur = perm[0]
    while cur != 0:
        seq.append(cur)
        cur = perm[cur]
    return "(" + " ".join(str(x) for x in seq) + ")"


def fwd_cycle(m: int) -> Tuple[int, ...]:
    if m <= 1:
        return (0,) if m == 1 else ()
    return tuple((i + 1) % m for i in range(m))


def rev_cycle(m: int) -> Tuple[int, ...]:
    if m <= 1:
        return (0,) if m == 1 else ()
    return tuple((i - 1) % m for i in range(m))


def reverse_cycle_order(perm: Sequence[int]) -> Tuple[int, ...]:
    """Conjugate perm by x -> m - 1 - x (alphabet-reversal action on local cycle)."""
    m = len(perm)
    return tuple(m - 1 - perm[m - 1 - i] for i in range(m))


def all_cycles(m: int) -> List[Tuple[int, ...]]:
    if m <= 0:
        return [()]
    if m == 1:
        return [(0,)]
    res = [parse_cycle((0,) + tail) for tail in permutations(range(1, m))]
    res.sort()
    return res


def word_to_gr(word: Sequence[int], num_letters: Optional[int] = None) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Compute (parikh, sigma) for a primitive circular word over {0..k-1}."""
    n = len(word)
    if n == 0:
        return (), ()
    k = (max(word) + 1) if num_letters is None else num_letters
    counts = [0] * k
    for ch in word:
        counts[ch] += 1
    rots = [tuple(word[i:] + word[:i]) for i in range(n)]
    order = sorted(range(n), key=lambda i: rots[i])
    for idx in range(n - 1):
        if rots[order[idx]] == rots[order[idx + 1]]:
            raise ValueError(f"Word {word} is not primitive")
    rank_of = [0] * n
    for r, pos in enumerate(order):
        rank_of[pos] = r
    sigma = tuple(rank_of[(order[r] + 1) % n] for r in range(n))
    return tuple(counts), sigma


def sigma_to_word(parikh: Sequence[int], sigma: Sequence[int]) -> Tuple[int, ...]:
    """Inverse Gessel-Reutenauer map returning the canonical Lyndon word."""
    n = sum(parikh)
    if n == 0:
        return ()
    blk = []
    for r, c in enumerate(parikh):
        blk.extend([r] * c)
    out = []
    cur = 0
    for _ in range(n):
        out.append(blk[cur])
        cur = sigma[cur]
    return tuple(out)


def local_cycles(parikh: Sequence[int], sigma: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """Extract all local first-return cycles in O(N) time by a single cycle walk."""
    n = sum(parikh)
    k = len(parikh)
    starts = block_starts(parikh)
    blk = []
    for r, c in enumerate(parikh):
        blk.extend([r] * c)
    first_seen = [-1] * k
    prev_seen = [-1] * k
    perms = [[0] * c for c in parikh]
    cur = 0
    for _ in range(n):
        r = blk[cur]
        local = cur - starts[r]
        if first_seen[r] == -1:
            first_seen[r] = local
        else:
            perms[r][prev_seen[r]] = local
        prev_seen[r] = local
        cur = sigma[cur]
    for r in range(k):
        if parikh[r] > 0:
            perms[r][prev_seen[r]] = first_seen[r]
    return tuple(tuple(p) for p in perms)


def induced_cycle(parikh: Sequence[int], sigma: Sequence[int], keep_blocks: Sequence[int]) -> Tuple[int, ...]:
    """Standardised first-return permutation of sigma on the union of keep_blocks."""
    starts = block_starts(parikh)
    kept_positions = []
    for r in keep_blocks:
        kept_positions.extend(range(starts[r], starts[r] + parikh[r]))
    kept_set = set(kept_positions)
    pos_to_new = {p: idx for idx, p in enumerate(kept_positions)}
    m = len(kept_positions)
    if m == 0:
        return ()
    out = [0] * m
    for idx, p in enumerate(kept_positions):
        cur = sigma[p]
        while cur not in kept_set:
            cur = sigma[cur]
        out[idx] = pos_to_new[cur]
    return tuple(out)


def binary_realisable(pi_a: Sequence[int], pi_b: Sequence[int]) -> Optional[Tuple[int, Tuple[int, ...]]]:
    """Exact O(N) decision and unique reconstruction for binary (pi_a, pi_b).

    Returns (run_count, sigma) if realisable, else None.
    """
    na = len(pi_a)
    nb = len(pi_b)
    des_a = descent_set(pi_a)
    des_b = descent_set(pi_b)
    ra = (na - 1 - des_a[0]) if des_a else 1
    rb = (1 + des_b[-1]) if des_b else 1
    r = max(1, ra, rb)
    if r > min(na, nb):
        return None
    # Check boundary exceedances on stay blocks
    for x in range(na - r):
        if pi_a[x] <= x:
            return None
    for y in range(r, nb):
        if pi_b[y] >= y:
            return None
    t_aa = {pi_a[x] for x in range(na - r)}
    t_bb = {pi_b[y] for y in range(r, nb)}
    t_ba = [x for x in range(na) if x not in t_aa]
    t_ab = [y for y in range(nb) if y not in t_bb]
    sigma = [0] * (na + nb)
    for x in range(na - r):
        sigma[x] = pi_a[x]
    for i in range(r):
        sigma[na - r + i] = na + t_ab[i]
    for i in range(r):
        sigma[na + i] = t_ba[i]
    for y in range(r, nb):
        sigma[na + y] = na + pi_b[y]
    sigma_t = tuple(sigma)
    if not is_single_cycle(sigma_t):
        return None
    lcs = local_cycles((na, nb), sigma_t)
    if lcs == (tuple(pi_a), tuple(pi_b)):
        return r, sigma_t
    return None


def universal_catalyst_bound(profile: Sequence[Sequence[int]], cut_pos: int) -> int:
    """Exact catalyst multiplicity used by the Universal Block-Chain Catalyst Assembly."""
    k = len(profile)
    if not (0 <= cut_pos <= k):
        raise ValueError(f"cut_pos={cut_pos} out of range 0..{k}")
    total = 0
    for idx, pi in enumerate(profile):
        m = len(pi)
        des = set(descent_set(pi))
        r = idx + 1  # 1-indexed block
        if r <= cut_pos:
            # a_r < z
            cm = comaj(pi)
            if r < cut_pos:
                saving = 1 if (m >= 2 and (m - 2) in des) else 0
            elif r == cut_pos and cut_pos < k:
                saving = len(des)
            elif r == cut_pos and cut_pos == k and k >= 2:
                saving = (m - 1) if (m >= 2 and 0 in des) else 0
            else:
                # k == 1, cut_pos == 1
                saving = 0
            total += cm - saving
        else:
            # z < a_r
            mj = maj(pi)
            if r < k:
                saving = (m - 1) if (m >= 2 and (m - 2) in des) else 0
            elif r == k and cut_pos >= 1:
                saving = len(des)
            elif r == k and cut_pos == 0 and k >= 2:
                saving = 1 if (m >= 2 and 0 in des) else 0
            else:
                # k == 1, cut_pos == 0
                saving = 0
            total += mj - saving
    return total


def universal_catalyst_assemble(
    profile: Sequence[Sequence[int]], cut_pos: int
) -> Tuple[Tuple[int, ...], int]:
    """Constructive O(N_out) Universal Single-Catalyst Block-Chain Assembly.

    Alphabet over integers:
    - original letters a_1, ..., a_{cut_pos} map to 0, ..., cut_pos - 1;
    - catalyst letter z maps to cut_pos;
    - original letters a_{cut_pos+1}, ..., a_k map to cut_pos + 1, ..., k.

    Returns (word, n_z). If n_z == 0, the returned word uses only the original letters
    (still indexed in {0..k} \\ {cut_pos}).
    """
    k = len(profile)
    if k == 0:
        return (), 0
    if not (0 <= cut_pos <= k):
        raise ValueError(f"cut_pos={cut_pos} out of range 0..{k}")

    z_sym = cut_pos
    word: List[int] = []
    n_z = 0

    for idx, pi in enumerate(profile):
        m = len(pi)
        r = idx + 1  # 1-indexed
        sym = idx if idx < cut_pos else idx + 1
        des = set(descent_set(pi))

        if r <= cut_pos:
            # a_r < z: ascending z-run lengths
            if r < cut_pos:
                # next letter b_r = a_{r+1} satisfies a_r < b_r < z
                v_last = m - 1
                exps = [0] * m
                acc = 0
                for i in range(m):
                    exps[i] = acc
                    if i in des and i < m - 2:
                        acc += 1
            elif r == cut_pos and cut_pos < k:
                # next letter b_r = a_{r+1} satisfies a_r < z < b_r
                v_last = m - 1
                exps = [0] * m
                acc = 0
                for i in range(m - 1):
                    exps[i] = acc
                    if i in des:
                        acc += 1
                exps[m - 1] = 0
            elif r == cut_pos and cut_pos == k and k >= 2:
                # next letter b_k = a_1 satisfies b_k < a_k < z
                v_last = 0
                exps = [0] * m
                acc = 0
                exps[0] = 0
                for i in range(1, m):
                    exps[i] = acc
                    if i in des:
                        acc += 1
            else:
                # k == 1, cut_pos == 1: single block, no transition
                v_last = m - 1
                exps = [0] * m
                acc = 0
                for i in range(m):
                    exps[i] = acc
                    if i in des:
                        acc += 1
        else:
            # z < a_r: descending z-run lengths
            if r < k:
                # next letter b_r = a_{r+1} satisfies z < a_r < b_r
                v_last = m - 1
                exps = [0] * m
                acc = 0
                exps[m - 1] = 0
                for i in range(m - 2, -1, -1):
                    if i in des and i < m - 2:
                        acc += 1
                    exps[i] = acc
            elif r == k and cut_pos >= 1:
                # next letter b_k = a_1 satisfies b_k < z < a_k
                v_last = 0
                exps = [0] * m
                acc = 0
                for i in range(m - 1, 0, -1):
                    if i in des:
                        acc += 1
                    exps[i] = acc
                exps[0] = 0
            elif r == k and cut_pos == 0 and k >= 2:
                # next letter b_k = a_1 satisfies z < b_k < a_k
                v_last = 0
                exps = [0] * m
                acc = 0
                for i in range(m - 1, 0, -1):
                    if i in des:
                        acc += 1
                    exps[i] = acc
                exps[0] = exps[1] if m >= 2 else 0
            else:
                # k == 1, cut_pos == 0: single block
                v_last = 0
                exps = [0] * m
                acc = 0
                for i in range(m - 1, -1, -1):
                    if i in des:
                        acc += 1
                    exps[i] = acc

        # Walk pi starting at u_start = pi[v_last] so that v_last is emitted last
        u = pi[v_last]
        for _ in range(m):
            word.append(sym)
            e = exps[u]
            if e:
                word.extend([z_sym] * e)
                n_z += e
            u = pi[u]

    return tuple(word), n_z


def kraft_word_length_sum(alphabet_size: int, count: int) -> int:
    """Exact minimum sum of lengths L_b(count) of `count` distinct nonempty words over a b-letter alphabet."""
    if count <= 0:
        return 0
    if alphabet_size < 1:
        raise ValueError("alphabet_size must be >= 1")
    if alphabet_size == 1:
        return count * (count + 1) // 2
    total = 0
    length = 1
    avail = alphabet_size
    rem = count
    while rem > 0:
        take = min(rem, avail)
        total += take * length
        rem -= take
        length += 1
        avail *= alphabet_size
    return total


def shortest_d_words(
    d: int, count: int, z_syms: Sequence[int], below_letter: bool
) -> List[Tuple[int, ...]]:
    """Return `count` shortest nonempty words over z_syms (len d), sorted in <_a order."""
    words: List[Tuple[int, ...]] = []
    frontier: List[Tuple[int, ...]] = [()]
    while len(words) < count:
        nxt: List[Tuple[int, ...]] = []
        for w in frontier:
            for c in z_syms:
                nw = w + (c,)
                words.append(nw)
                nxt.append(nw)
                if len(words) == count:
                    break
            if len(words) == count:
                break
        frontier = nxt
    sentinel = (min(z_syms) - 1,) if not below_letter else (max(z_syms) + 1,)
    words.sort(key=lambda w: w + sentinel)
    return words


def universal_d_catalyst_assemble(
    profile: Sequence[Sequence[int]], cut_pos: int, d: int
) -> Tuple[Tuple[int, ...], int]:
    """Universal d-catalyst Block-Chain Assembly at cut_pos in {0..k} (d >= 1).

    Alphabet:
      0 .. cut_pos - 1          : a_1 .. a_{cut_pos}
      cut_pos .. cut_pos + d - 1: z_1 .. z_d
      cut_pos + d .. k + d - 1  : a_{cut_pos + 1} .. a_k

    Returns (word, total_z_count). Specialises to universal_catalyst_assemble at d = 1.
    """
    k = len(profile)
    if k == 0:
        return (), 0
    if not (0 <= cut_pos <= k):
        raise ValueError(f"cut_pos={cut_pos} out of range 0..{k}")
    if d < 1:
        raise ValueError(f"d must be >= 1, got {d}")

    z_syms = tuple(range(cut_pos, cut_pos + d))
    word: List[int] = []
    total_z = 0

    for idx, pi in enumerate(profile):
        m = len(pi)
        r = idx + 1
        sym = idx if idx < cut_pos else idx + d
        des = set(descent_set(pi))

        if r <= cut_pos:
            if r < cut_pos:
                v_last = m - 1
                active_des = [i for i in range(m - 2) if i in des]
                gaps = [()] + shortest_d_words(d, len(active_des), z_syms, below_letter=False)
                g_of: List[Tuple[int, ...]] = [()] * m
                blk_idx = 0
                for i in range(m):
                    g_of[i] = gaps[blk_idx]
                    if i in des and i < m - 2:
                        blk_idx += 1
            elif r == cut_pos and cut_pos < k:
                v_last = m - 1
                active_des = [i for i in range(m - 2) if i in des]
                gaps = [()] + shortest_d_words(d, len(active_des), z_syms, below_letter=False)
                g_of = [()] * m
                blk_idx = 0
                for i in range(m - 1):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1
                g_of[m - 1] = ()
            elif r == cut_pos and cut_pos == k and k >= 2:
                v_last = 0
                active_des = [i for i in range(1, m - 1) if i in des]
                gaps = [()] + shortest_d_words(d, len(active_des), z_syms, below_letter=False)
                g_of = [()] * m
                blk_idx = 0
                g_of[0] = ()
                for i in range(1, m):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1
            else:
                v_last = m - 1
                active_des = sorted(des)
                gaps = [()] + shortest_d_words(d, len(active_des), z_syms, below_letter=False)
                g_of = [()] * m
                blk_idx = 0
                for i in range(m):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1
        else:
            if r < k:
                v_last = m - 1
                active_des = [i for i in range(m - 2) if i in des]
                gaps = shortest_d_words(d, len(active_des), z_syms, below_letter=True) + [()]
                g_of = [()] * m
                blk_idx = 0
                for i in range(m - 1):
                    g_of[i] = gaps[blk_idx]
                    if i in des and i < m - 2:
                        blk_idx += 1
                g_of[m - 1] = ()
            elif r == k and cut_pos >= 1:
                v_last = 0
                active_des = [i for i in range(1, m - 1) if i in des]
                gaps = shortest_d_words(d, len(active_des), z_syms, below_letter=True) + [()]
                g_of = [()] * m
                g_of[0] = ()
                blk_idx = 0
                for i in range(1, m):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1
            elif r == k and cut_pos == 0 and k >= 2:
                v_last = 0
                active_des = [i for i in range(1, m - 1) if i in des]
                gaps = shortest_d_words(d, len(active_des), z_syms, below_letter=True) + [()]
                g_of = [()] * m
                blk_idx = 0
                g_of[0] = gaps[0]
                for i in range(1, m):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1
            else:
                v_last = 0
                active_des = sorted(des)
                gaps = shortest_d_words(d, len(active_des), z_syms, below_letter=True) + [()]
                g_of = [()] * m
                blk_idx = 0
                for i in range(m):
                    g_of[i] = gaps[blk_idx]
                    if i in des:
                        blk_idx += 1

        u = pi[v_last]
        for _ in range(m):
            word.append(sym)
            g = g_of[u]
            if g:
                word.extend(g)
                total_z += len(g)
            u = pi[u]

    return tuple(word), total_z


def mu_cycle(m: int) -> Tuple[int, ...]:
    """Unique single m-cycle (m >= 3) achieving max maj = C(m, 2) - 1 (Des = {1..m-2})."""
    if m < 3:
        raise ValueError("mu_cycle defined for m >= 3")
    h = m // 2
    rem = [x for x in range(m - 1, -1, -1) if x != h]
    return (h,) + tuple(rem)


def pi_mid_family(t: int) -> Tuple[int, ...]:
    """Single (2t+1)-cycle (t >= 2) with Des = {t-1, t} for the (t, 1, t) mid-beating family."""
    if t < 2:
        raise ValueError("t must be >= 2")
    m = 2 * t + 1
    perm = [0] * m
    for i in range(t - 1):
        perm[i] = i + 1
    perm[t - 1] = 2 * t
    perm[t] = t + 1
    perm[t + 1] = 0
    perm[t + 2] = t
    for i in range(t + 3, 2 * t + 1):
        perm[i] = i - 1
    return tuple(perm)


def pi_bot_family(m: int) -> Tuple[int, ...]:
    """Single m-cycle (0, 2, 3, ..., m-1, 1) (m >= 4) with Des = {0, m-2}."""
    if m < 4:
        raise ValueError("m must be >= 4")
    return parse_cycle((0,) + tuple(range(2, m)) + (1,))


def pi_syn_family(t: int) -> Tuple[int, ...]:
    """Single (2t+2)-cycle (t >= 2) with Des = {0, t, t+1} for unbounded two-catalyst synergy."""
    if t < 2:
        raise ValueError("t must be >= 2")
    m = 2 * t + 2
    perm = [0] * m
    perm[0] = 2
    perm[1] = 0
    for i in range(2, t):
        perm[i] = i + 1
    perm[t] = 2 * t + 1
    perm[t + 1] = t + 2
    perm[t + 2] = 1
    perm[t + 3] = t + 1
    for i in range(t + 4, 2 * t + 2):
        perm[i] = i - 1
    return tuple(perm)


def inflate_catalyst(
    parikh: Sequence[int], sigma: Sequence[int], z_block: int
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Exact O(N) Catalyst Inflation Operator I_z: GR(..., n_z, ...) -> GR(..., n_z+1, ...).

    Preserves the exact induced cycle on all blocks r != z_block (hence all original
    local cycles). Works for every n_z >= 1 (and for n_z == 0 reduces to canonical
    cut insertion when N >= 1).
    """
    parikh_list = list(parikh)
    n = sum(parikh_list)
    if n == 0:
        raise ValueError("Cannot inflate empty cycle")
    starts = block_starts(parikh_list)
    sz = starts[z_block]
    nz = parikh_list[z_block]

    if nz == 0:
        # Canonical cut insertion at cut sz (side t = sz if sz < n else sz - 1)
        q = sz
        t = sz if sz < n else sz - 1
    else:
        if n == 1:
            raise ValueError("Unary cycle of length 1 cannot be inflated to unary length 2")
        if sigma[sz] > sz:
            # Case A: bottom of B_z moves up -> insert q = sz, subdivide x -> sz
            q = sz
            t = sz
        elif sigma[sz + nz - 1] < sz + nz - 1:
            # Case B: top of B_z moves down -> insert q = sz + nz, subdivide x -> sz + nz - 1
            q = sz + nz
            t = sz + nz - 1
        else:
            # Case C: sigma(sz) < sz and sigma(sz + nz - 1) > sz + nz - 1
            p = sz
            for y in range(sz, sz + nz - 1):
                if sigma[y] < y:
                    p = y
            q = p + 1
            t = p

    # Find predecessor x of t
    x = sigma.index(t)

    def iota(v: int) -> int:
        return v if v < q else v + 1

    new_sigma = [0] * (n + 1)
    for y in range(n):
        if y == x:
            new_sigma[iota(y)] = q
        else:
            new_sigma[iota(y)] = iota(sigma[y])
    new_sigma[q] = iota(t)

    parikh_list[z_block] += 1
    return tuple(parikh_list), tuple(new_sigma)


def solve_profile_exact(
    parikh: Sequence[int],
    partial_profile: Sequence[Optional[Sequence[int]]],
    limit: Optional[int] = 1,
) -> List[Tuple[int, ...]]:
    """Exact BWT-L prefix backtracking solver with online cycle & local-cycle pruning.

    Returns up to `limit` (or all if limit is None) GR cycles sigma in GR(parikh)
    whose local first-return cycles match every non-None entry of partial_profile.
    """
    k = len(parikh)
    n = sum(parikh)
    if n == 0:
        return [()]
    starts = block_starts(parikh)
    blk_of = []
    for r, c in enumerate(parikh):
        blk_of.extend([r] * c)
    targets = [tuple(p) if p is not None else None for p in partial_profile]

    # Pre-check: diagonal boundary exceedances for extreme blocks
    # Not strictly needed for soundness, handled naturally by search + pruning.
    fwd = [-1] * n
    bwd = [-1] * n
    next_in_block = [0] * k
    results: List[Tuple[int, ...]] = []

    def backtrack(p: int) -> None:
        if limit is not None and len(results) >= limit:
            return
        if p == n:
            sigma = tuple(fwd)
            if is_single_cycle(sigma):
                lcs = local_cycles(parikh, sigma)
                if all(targets[r] is None or lcs[r] == targets[r] for r in range(k)):
                    results.append(sigma)
            return

        for r in range(k):
            idx = next_in_block[r]
            if idx >= parikh[r]:
                continue
            u = starts[r] + idx
            # Pruning 0: no self-loops when n > 1
            if u == p and n > 1:
                continue
            # Pruning 1: extreme block boundary exceedance (Lemma 0, for n > 1)
            if n > 1:
                if r == 0 and blk_of[p] == 0 and p <= u:
                    continue
                if r == k - 1 and blk_of[p] == k - 1 and p >= u:
                    continue
            # Pruning 2: if u and p are in the SAME constrained block, must match target[r][idx] == p - starts[r]
            if blk_of[p] == r and targets[r] is not None:
                if targets[r][idx] != p - starts[r]:
                    continue

            # Walk forward from p to check premature cycle and find first hit per block
            cur = p
            steps = 1
            premature = False
            fwd_first: Dict[int, int] = {}
            while cur != -1:
                br = blk_of[cur]
                if br not in fwd_first and targets[br] is not None:
                    fwd_first[br] = cur - starts[br]
                nxt = fwd[cur]
                if nxt == u:
                    if steps + 1 < n:
                        premature = True
                    break
                cur = nxt
                steps += 1
            if premature:
                continue

            # Walk backward from u to find first hit per block and check partial local cycles
            cur = u
            ok = True
            seen_bwd = set()
            while cur != -1:
                br = blk_of[cur]
                if br not in seen_bwd and targets[br] is not None:
                    seen_bwd.add(br)
                    if br in fwd_first:
                        if targets[br][cur - starts[br]] != fwd_first[br]:
                            ok = False
                            break
                cur = bwd[cur]
            if not ok:
                continue

            fwd[u] = p
            bwd[p] = u
            next_in_block[r] = idx + 1
            backtrack(p + 1)
            next_in_block[r] = idx
            fwd[u] = -1
            bwd[p] = -1
            if limit is not None and len(results) >= limit:
                return

    backtrack(0)
    return results


def exact_catalysis_threshold(
    profile: Sequence[Sequence[int]], cut_pos: int, max_nz: Optional[int] = None
) -> Tuple[int, Optional[Tuple[int, ...]]]:
    """Find the exact minimum n_z >= 0 realising profile at cut_pos.

    Returns (kappa, witness_sigma) where witness_sigma is in GR(parikh_with_z) if kappa > 0
    or GR(parikh) if kappa == 0.
    """
    base_parikh = tuple(len(p) for p in profile)
    if len(profile) == 2:
        res = binary_realisable(profile[0], profile[1])
        if res is not None:
            return 0, res[1]
    elif len(profile) == 1:
        if base_parikh[0] == 1:
            return 0, (0,)
    else:
        sols = solve_profile_exact(base_parikh, profile, limit=1)
        if sols:
            return 0, sols[0]

    ub = universal_catalyst_bound(profile, cut_pos)
    cap = ub if max_nz is None else min(ub, max_nz)
    for nz in range(1, cap + 1):
        ext_parikh = base_parikh[:cut_pos] + (nz,) + base_parikh[cut_pos:]
        ext_profile = tuple(profile[:cut_pos]) + (None,) + tuple(profile[cut_pos:])
        sols = solve_profile_exact(ext_parikh, ext_profile, limit=1)
        if sols:
            return nz, sols[0]
    # Fallback: universal assembly guarantees <= ub
    word, nz = universal_catalyst_assemble(profile, cut_pos)
    _, sig = word_to_gr(word, num_letters=len(profile) + 1)
    return nz, sig
