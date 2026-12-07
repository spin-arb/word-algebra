"""Core exact algorithms for local first-return cyclic orders, block inflation,
universal catalysis, superlinear marginal catalysis, rank-splitting refinement,
direct BWT-L assembly, and higher-order marginal compatibility (MC_r).
"""
from __future__ import annotations

from collections import defaultdict
from functools import cmp_to_key
from itertools import permutations
import math
from typing import Dict, List, Optional, Sequence, Tuple


def bwt_forward_perm(word: Sequence[int]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Return (parikh_tuple, phi) for a primitive circular word over 0..k-1."""
    n = len(word)
    if n == 0:
        return (), ()
    k = max(word) + 1
    parikh = [0] * k
    for ch in word:
        parikh[ch] += 1
    rots = [tuple(word[i:] + word[:i]) for i in range(n)]
    order = sorted(range(n), key=lambda i: rots[i])
    for r in range(n - 1):
        if rots[order[r]] == rots[order[r + 1]]:
            raise ValueError("Word is not primitive")
    pos_to_rank = [0] * n
    for rank, pos in enumerate(order):
        pos_to_rank[pos] = rank
    phi = tuple(pos_to_rank[(order[rank] + 1) % n] for rank in range(n))
    return tuple(parikh), phi


def word_from_phi(parikh: Sequence[int], phi: Sequence[int]) -> Tuple[int, ...]:
    """Reconstruct canonical Lyndon word from block-monotone n-cycle phi."""
    n = sum(parikh)
    if n == 0:
        return ()
    blk = []
    for c, cnt in enumerate(parikh):
        blk.extend([c] * cnt)
    out = []
    cur = 0
    for _ in range(n):
        out.append(blk[cur])
        cur = phi[cur]
    if cur != 0:
        raise ValueError("phi is not a single n-cycle")
    return tuple(out)


def is_valid_gr(parikh: Sequence[int], phi: Sequence[int]) -> bool:
    """Check whether phi is a single n-cycle strictly increasing on each block."""
    n = sum(parikh)
    if len(phi) != n:
        return False
    if n == 0:
        return True
    seen = [False] * n
    cur = 0
    for _ in range(n):
        if seen[cur]:
            return False
        seen[cur] = True
        cur = phi[cur]
    if cur != 0:
        return False
    offset = 0
    for cnt in parikh:
        for i in range(offset, offset + cnt - 1):
            if phi[i] >= phi[i + 1]:
                return False
        offset += cnt
    return True


def local_cycles(parikh: Sequence[int], phi: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """Extract local first-return cycles (one-line form on [n_c]) for all blocks."""
    n = sum(parikh)
    k = len(parikh)
    offsets = []
    s = 0
    for cnt in parikh:
        offsets.append(s)
        s += cnt
    blk = [0] * n
    for c, cnt in enumerate(parikh):
        for i in range(offsets[c], offsets[c] + cnt):
            blk[i] = c
    first_seen = [-1] * k
    last_seen = [-1] * k
    pis = [[0] * cnt for cnt in parikh]
    cur = 0
    for _ in range(n):
        c = blk[cur]
        loc = cur - offsets[c]
        if first_seen[c] == -1:
            first_seen[c] = loc
        else:
            pis[c][last_seen[c]] = loc
        last_seen[c] = loc
        cur = phi[cur]
    for c in range(k):
        if parikh[c] > 0:
            pis[c][last_seen[c]] = first_seen[c]
    return tuple(tuple(p) for p in pis)


def local_cycles_of_word(word: Sequence[int], k: Optional[int] = None) -> Tuple[Tuple[int, ...], Tuple[Tuple[int, ...], ...]]:
    """Return (parikh, local_cycles) for a primitive word over 0..k-1."""
    parikh, phi = bwt_forward_perm(word)
    if k is not None and len(parikh) < k:
        parikh = parikh + (0,) * (k - len(parikh))
    return parikh, local_cycles(parikh, phi)


def single_cycles(m: int) -> List[Tuple[int, ...]]:
    """Return all (m-1)! single m-cycles on [m] in one-line notation."""
    if m == 0:
        return [()]
    if m == 1:
        return [(0,)]
    res = []
    for p in permutations(range(1, m)):
        arr = [0] * m
        cur = 0
        for nxt in p:
            arr[cur] = nxt
            cur = nxt
        arr[cur] = 0
        res.append(tuple(arr))
    return res


def des_set(pi: Sequence[int]) -> List[int]:
    return [i for i in range(len(pi) - 1) if pi[i] > pi[i + 1]]


def maj(pi: Sequence[int]) -> int:
    return sum(i + 1 for i in des_set(pi))


def comaj(pi: Sequence[int]) -> int:
    m = len(pi)
    return sum(m - 1 - i for i in des_set(pi))


def rev_cycle(m: int) -> Tuple[int, ...]:
    return tuple((i - 1) % m for i in range(m))


def fwd_cycle(m: int) -> Tuple[int, ...]:
    return tuple((i + 1) % m for i in range(m))


def rev_dual(pi: Sequence[int]) -> Tuple[int, ...]:
    m = len(pi)
    return tuple(m - 1 - pi[m - 1 - i] for i in range(m))


def max_descent_cycle(m: int) -> Tuple[int, ...]:
    """Explicit single m-cycle with maximum possible descent count m - 2 (for all m >= 3)."""
    assert m >= 3
    if m % 2 == 1:
        q = m // 2
        arr = [0] * m
        arr[0] = q
        for i in range(1, q + 1):
            arr[i] = m - i
        for i in range(q + 1, m):
            arr[i] = m - 1 - i
        return tuple(arr)
    else:
        q = m // 2
        arr = [0] * m
        for i in range(q):
            arr[i] = m - 1 - i
        for i in range(q, m - 1):
            arr[i] = m - 2 - i
        arr[m - 1] = q - 1
        return tuple(arr)


def alpha_cycle(n0: int, s: int) -> Tuple[int, ...]:
    """Single n0-cycle with prefix ascents {0..n0-s} and suffix descents T={n0-s+1..n0-1}."""
    assert 2 <= s <= n0
    arr = [0] * n0
    for x in range(n0 - s):
        arr[x] = x + 1
    arr[n0 - s] = n0 - 1
    arr[n0 - s + 1] = 0
    for x in range(n0 - s + 2, n0):
        arr[x] = x - 1
    return tuple(arr)


def induced_cdes(pi: Sequence[int], subset: Sequence[int]) -> int:
    """Compute cdes of first-return restriction pi|_subset."""
    S = set(subset)
    if len(S) <= 1:
        return 0
    cdes = 0
    for x in subset:
        cur = pi[x]
        while cur not in S:
            cur = pi[cur]
        if cur < x:
            cdes += 1
    return cdes


def block_inflate(parikh: Sequence[int], phi: Sequence[int], block_idx: int) -> Tuple[Tuple[int, ...], Tuple[int, ...], int]:
    """Universal Block-Inflation Theorem: insert one rank p inside block B_{block_idx}
    preserving GR block-monotonicity, single-cyclicity, and all other local cycles pi_d (d != block_idx).
    Returns (new_parikh, new_phi, inserted_rank_p).
    """
    n = sum(parikh)
    assert n >= 2, "Requires total length N >= 2"
    assert parikh[block_idx] >= 1, "Target block must be nonempty"
    L = sum(parikh[:block_idx])
    R = L + parikh[block_idx]

    z_plus = None
    for z in range(L, R):
        if phi[z] > z:
            z_plus = z
            break

    if z_plus is not None:
        z = z_plus
        p = z
    else:
        z = R - 1
        p = R

    u = phi.index(z)

    def iota(val: int) -> int:
        return val if val < p else val + 1

    new_phi = [0] * (n + 1)
    for y in range(n):
        ny = iota(y)
        if y == u:
            new_phi[ny] = p
        else:
            new_phi[ny] = iota(phi[y])
    new_phi[p] = iota(z)

    new_parikh = list(parikh)
    new_parikh[block_idx] += 1
    return tuple(new_parikh), tuple(new_phi), p


def contract_rank(parikh: Sequence[int], phi: Sequence[int], block_idx: int, p: int) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Left inverse of block_inflate: contract rank p out of block B_{block_idx}."""
    n = sum(parikh)
    def un_iota(val: int) -> int:
        return val if val < p else val - 1
    u = phi.index(p)
    v = phi[p]
    old_phi = [0] * (n - 1)
    for y in range(n):
        if y == p:
            continue
        oy = un_iota(y)
        if y == u:
            old_phi[oy] = un_iota(v)
        else:
            old_phi[oy] = un_iota(phi[y])
    old_parikh = list(parikh)
    old_parikh[block_idx] -= 1
    return tuple(old_parikh), tuple(old_phi)


def universal_catalyse(
    parikh: Sequence[int],
    target_pis: Sequence[Tuple[int, ...]],
    cut: int,
    extra_catalyst: int = 0,
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Constructive Universal Catalysis: given any k >= 2, parikh (n_1,...,n_k),
    arbitrary target_pis = (pi_1,...,pi_k), and alphabet cut j in {0,...,k}
    (placing catalyst x_* between a_j and a_{j+1}), return (ext_parikh, word)
    realising target_pis on all original blocks.
    """
    k = len(parikh)
    assert k >= 2, "For k=1, binary marginal construction applies directly"
    assert 0 <= cut <= k
    orig_letter = [c if c < cut else c + 1 for c in range(k)]
    cat_letter = cut

    blocks_words: List[List[int]] = []
    bump_block_idx = None

    for c in range(k):
        m = parikh[c]
        pi = target_pis[c]
        ac = orig_letter[c]
        anext = orig_letter[(c + 1) % k]
        ds = set(des_set(pi))

        e = [0] * m
        if ac < cat_letter:
            if anext > cat_letter:
                last_rank = m - 1
                for i in range(m - 2):
                    e[i + 1] = e[i] + (1 if i in ds else 0)
                e[m - 1] = 0
                if bump_block_idx is None:
                    bump_block_idx = c
            elif anext > ac:
                last_rank = m - 1
                for i in range(m - 2):
                    e[i + 1] = e[i] + (1 if i in ds else 0)
                e[m - 1] = e[m - 2] if m >= 2 else 0
                if bump_block_idx is None:
                    bump_block_idx = c
            else:
                last_rank = 0
                for i in range(1, m - 1):
                    e[i + 1] = e[i] + (1 if i in ds else 0)
                e[0] = 0
        else:
            if anext < cat_letter:
                last_rank = 0
                for i in range(m - 2, 0, -1):
                    e[i] = e[i + 1] + (1 if i in ds else 0)
                e[0] = 0
                if bump_block_idx is None:
                    bump_block_idx = c
            elif anext < ac:
                last_rank = 0
                for i in range(m - 2, 0, -1):
                    e[i] = e[i + 1] + (1 if i in ds else 0)
                e[0] = e[1] if m >= 2 else 0
                if bump_block_idx is None:
                    bump_block_idx = c
            else:
                last_rank = m - 1
                for i in range(m - 3, -1, -1):
                    e[i] = e[i + 1] + (1 if i in ds else 0)
                e[m - 1] = 0

        cyc_ranks = []
        cur = pi[last_rank]
        for _ in range(m):
            cyc_ranks.append(cur)
            cur = pi[cur]
        assert cyc_ranks[-1] == last_rank

        blk_w: List[int] = []
        for idx, r in enumerate(cyc_ranks):
            blk_w.append(ac)
            cnt = e[r]
            if idx == m - 1 and c == bump_block_idx:
                cnt += extra_catalyst
            blk_w.extend([cat_letter] * cnt)
        blocks_words.append(blk_w)

    assert bump_block_idx is not None
    word = tuple(ch for bw in blocks_words for ch in bw)
    n_cat = word.count(cat_letter)
    ext_parikh = list(parikh)
    ext_parikh.insert(cut, n_cat)
    return tuple(ext_parikh), word


def one_b_marginal_catalyse(pi_a: Sequence[int], cut: int) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Constructive O(m^{3/2}) single-block marginal catalysis of ANY pi_a in Cyc(m)
    on balanced (m, m) with catalyst at cut in {0, 1, 2}, using one-b gap words {c^r b c^s}.
    Returns (ext_parikh, word).
    """
    m = len(pi_a)
    assert cut in (0, 1, 2)
    # Assign letter labels according to cut
    if cut == 0:
        cat, a, b = 0, 1, 2
    elif cut == 1:
        a, cat, b = 0, 1, 2
    else:
        a, b, cat = 0, 1, 2

    # Generate first m words of form c^r b c^s ordered by total c-count j = r + s
    gap_pool: List[Tuple[int, ...]] = []
    j = 0
    while len(gap_pool) < m:
        for r in range(j + 1):
            s = j - r
            gap_pool.append((cat,) * r + (b,) + (cat,) * s)
            if len(gap_pool) == m:
                break
        j += 1

    # Sort gap_pool in strictly increasing <_a order: u <_a v iff u + (a,) < v + (a,)
    gap_pool.sort(key=cmp_to_key(lambda u, v: -1 if u + (a,) < v + (a,) else (1 if u + (a,) > v + (a,) else 0)))

    # Spell circular word following pi_a
    w: List[int] = []
    cur = 0
    for _ in range(m):
        w.append(a)
        w.extend(gap_pool[cur])
        cur = pi_a[cur]
    word = tuple(w)
    ext_parikh = [0, 0, 0]
    for ch in word:
        ext_parikh[ch] += 1
    return tuple(ext_parikh), word


def two_sided_catalyse_rev_fwd(ma: int, mb: int, nx: int = 1, nz: int = 1) -> Tuple[int, ...]:
    """Explicit 4-run primitive word x^{nx} b^{mb} z^{nz} a^{ma} over {0<1<2<3}
    realising (rev_{ma}, fwd_{mb}) on (B_1, B_2) for ALL ma, mb >= 1 and nx, nz >= 1.
    """
    return (0,) * nx + (2,) * mb + (3,) * nz + (1,) * ma


def rank_split_refine(word: Sequence[int], block_splits: Sequence[Sequence[int]]) -> Tuple[int, ...]:
    """Apply Rank-Splitting Block Refinement R_{pi, n} (PR #18) to a primitive word:
    each coarse block j is split into consecutive refined letters with sizes block_splits[j].
    """
    parikh, phi = bwt_forward_perm(word)
    assert len(block_splits) == len(parikh)
    for cnt, sp in zip(parikh, block_splits):
        assert sum(sp) == cnt
    refined_parikh = tuple(x for sp in block_splits for x in sp)
    return word_from_phi(refined_parikh, phi)


def outer_catalyst_word_rev_fwd(m: int, nc: int) -> Tuple[int, ...]:
    """Exact outer-catalyst word u_{m, nc} from PR #21 Theorem 4 on (m, m, nc) for nc >= m - 2."""
    assert m >= 3 and nc >= m - 2
    r = nc - m + 3
    w = [0, 0]
    for _ in range(m - 3):
        w.extend([2, 0])
    w.extend([1] * (m - 1))
    w.extend([2] * r)
    w.extend([0, 1])
    return tuple(w)


def middle_catalyst_word_rev_fwd(m: int, nb: int) -> Tuple[int, ...]:
    """Exact middle-catalyst word v_{m, nb} from PR #21 Theorem 5 on (m, nb, m) for nb >= 2m - 5."""
    assert m >= 3 and nb >= 2 * m - 5
    e = nb - 2 * m + 6
    w = [0, 0, 2, 0] + [1] * e
    for _ in range(m - 3):
        w.extend([2, 1])
    w.extend([2, 2])
    for _ in range(m - 3):
        w.extend([0, 1])
    return tuple(w)


def hierarchy_witnesses(k: int) -> Tuple[Tuple[int, ...], Dict[int, Tuple[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]]]]:
    """Construct the single Parikh vector n_k and all level-r profiles & explicit witnesses
    separating MC_k(n_k) < MC_{k-1}(n_k) < ... < MC_2(n_k) < MC_1(n_k) for any k >= 3.
    Returns (parikh, {r: (target_profile, [W^{(-0)}, W^{(-1)}, ..., W^{(-(r-1))}])}).
    """
    assert k >= 3
    nb = 4 * k - 3
    nk = 2 * k
    n_rest = [nb] * (k - 2) + [nk]
    n0 = max(2 * k, 4 + sum(n_rest[1:]))
    parikh = (n0,) + tuple(n_rest)

    levels: Dict[int, Tuple[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]]] = {}
    for r in range(2, k + 1):
        s_r = 2 * r + sum(n_rest[r - 1:])
        target = tuple(
            [alpha_cycle(n0, s_r)]
            + [fwd_cycle(parikh[j]) if j < r else rev_cycle(parikh[j]) for j in range(1, k)]
        )
        witnesses: List[Tuple[int, ...]] = []
        # W^{(-0)} realising {1..k-1}
        if r == k:
            w0 = [0] * (n0 - (nk - 2))
            for i in range(1, k - 1):
                w0.extend([i] * parikh[i])
            for _ in range(nk - 2):
                w0.extend([k - 1, 0])
            w0.extend([k - 1, k - 1])
        else:
            rem0 = n0 - (k - r - 1)
            w0 = []
            for i in range(1, r):
                w0.extend([i] * parikh[i])
            for i in range(r, k - 1):
                w0.extend([i] * parikh[i])
                w0.append(0)
            w0.extend([k - 1] * parikh[k - 1])
            w0.extend([0] * rem0)
        witnesses.append(tuple(w0))

        # W^{(-j)} for j in 1..r-1 realising {0..k-1} \ {j}
        for j in range(1, r):
            if r == k:
                if j == k - 1:
                    wj = [0] * (n0 - (2 * k - 2)) + [k - 1]
                    for i in range(1, k - 1):
                        wj.extend([i] * parikh[i])
                    wj.append(k - 1)
                    for _ in range(2 * k - 2):
                        wj.extend([0, k - 1])
                else:
                    wj = [0] * (n0 - (2 * k - 2)) + [j]
                    for i in range(1, k - 1):
                        if i != j:
                            wj.extend([i] * parikh[i])
                    for _ in range(nk - 2):
                        wj.extend([k - 1, j])
                    wj.extend([k - 1, k - 1])
                    for _ in range(2 * k - 2):
                        wj.extend([0, j])
            else:
                rem_j = parikh[j] - (2 * r)
                wj = [0] * (n0 - s_r + 1) + [k - 1] + [j] * rem_j
                for i in range(1, r):
                    if i != j:
                        wj.extend([i] * parikh[i])
                for _ in range(parikh[k - 1] - 1):
                    wj.extend([k - 1, 0])
                for i in range(k - 2, r - 1, -1):
                    for _ in range(parikh[i]):
                        wj.extend([i, 0])
                for _ in range(2 * r):
                    wj.extend([j, 0])
            witnesses.append(tuple(wj))

        levels[r] = (target, witnesses)
    return parikh, levels


def perspective_entropy(x: float, y: float) -> float:
    """f(x, y) = (x+y) log2(x+y) - x log2(x) - y log2(y) with 0 log2 0 = 0."""
    def xlogx(v: float) -> float:
        return 0.0 if v <= 0.0 else v * math.log2(v)
    return xlogx(x + y) - xlogx(x) - xlogx(y)


def solve_profile_direct(
    parikh: Sequence[int],
    target_pis: Sequence[Optional[Tuple[int, ...]]],
    limit: int = 1,
    node_budget: int = 500_000,
) -> Tuple[List[Tuple[int, ...]], int, bool]:
    """Exact BWT-L prefix backtracking solver with online cycle and partial first-return pruning."""
    n = sum(parikh)
    k = len(parikh)
    offsets = []
    s = 0
    for cnt in parikh:
        offsets.append(s)
        s += cnt
    blk_of = [0] * n
    for c, cnt in enumerate(parikh):
        for i in range(offsets[c], offsets[c] + cnt):
            blk_of[i] = c

    phi = [-1] * n
    inv_phi = [-1] * n
    used = [0] * k
    solutions: List[Tuple[int, ...]] = []
    nodes = 0
    exhausted = False
    constrained = [c for c in range(k) if target_pis[c] is not None]

    def backtrack(p: int) -> None:
        nonlocal nodes, exhausted
        if len(solutions) >= limit or exhausted:
            return
        nodes += 1
        if nodes > node_budget:
            exhausted = True
            return
        if p == n:
            if is_valid_gr(parikh, phi):
                lcs = local_cycles(parikh, phi)
                if all(lcs[c] == target_pis[c] for c in constrained):
                    solutions.append(tuple(phi))
            return

        p_blk = blk_of[p]
        for c in range(k):
            if used[c] >= parikh[c]:
                continue
            u = offsets[c] + used[c]

            if u == p and n > 1:
                continue
            if c == 0 and p_blk == 0 and p <= u:
                continue
            if c == k - 1 and p_blk == k - 1 and p >= u:
                continue
            if c == p_blk and target_pis[c] is not None:
                if target_pis[c][used[c]] != p - offsets[c]:
                    continue

            phi[u] = p
            inv_phi[p] = u
            used[c] += 1

            ok = True
            steps = 1
            cur = p
            fwd_first: Dict[int, int] = {}
            while True:
                cb = blk_of[cur]
                if target_pis[cb] is not None and cb not in fwd_first:
                    fwd_first[cb] = cur - offsets[cb]
                nxt = phi[cur]
                if nxt == -1:
                    break
                steps += 1
                if nxt == u:
                    if steps < n:
                        ok = False
                    break
                cur = nxt

            if ok and steps < n:
                back_first: Dict[int, int] = {}
                cur = u
                while True:
                    cb = blk_of[cur]
                    if target_pis[cb] is not None and cb not in back_first:
                        back_first[cb] = cur - offsets[cb]
                        if cb in fwd_first:
                            if target_pis[cb][back_first[cb]] != fwd_first[cb]:
                                ok = False
                                break
                    prv = inv_phi[cur]
                    if prv == -1:
                        break
                    cur = prv

            if ok:
                backtrack(p + 1)

            used[c] -= 1
            phi[u] = -1
            inv_phi[p] = -1
            if len(solutions) >= limit or exhausted:
                return

    backtrack(0)
    return solutions, nodes, exhausted


def binary_realisable(na: int, nb: int, pi_a: Tuple[int, ...], pi_b: Tuple[int, ...]) -> Optional[Tuple[int, Tuple[int, ...]]]:
    """O(n * min(na, nb)) exact binary realisability check (returns (m, phi) or None)."""
    n = na + nb
    la = 0
    while la < na and pi_a[la] > la and (la == 0 or pi_a[la] > pi_a[la - 1]):
        la += 1
    lb = 0
    while lb < nb:
        idx = nb - 1 - lb
        if pi_b[idx] < idx and (lb == 0 or pi_b[idx] < pi_b[idx + 1]):
            lb += 1
        else:
            break
    m_min = max(1, na - la, nb - lb)
    m_max = min(na, nb)
    for m in range(m_min, m_max + 1):
        t_aa = {pi_a[x] for x in range(na - m)}
        t_ba = [x for x in range(na) if x not in t_aa]
        t_bb = {pi_b[y] for y in range(m, nb)}
        t_ab = [y for y in range(nb) if y not in t_bb]
        phi = [0] * n
        for x in range(na - m):
            phi[x] = pi_a[x]
        for i in range(m):
            phi[na - m + i] = na + t_ab[i]
            phi[na + i] = t_ba[i]
        for y in range(m, nb):
            phi[na + y] = na + pi_b[y]
        if is_valid_gr((na, nb), phi):
            lcs = local_cycles((na, nb), phi)
            if lcs == (pi_a, pi_b):
                return m, tuple(phi)
    return None
