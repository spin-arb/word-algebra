"""Constructive overlap assembly and exact compatibility verification for
local first-return cyclic orders in the Gessel-Reutenauer / BWT setting.

Self-contained exact algorithms for:
  - Forward/inverse Gessel-Reutenauer / BWT maps and local first-return cycles
  - O(n * min(n_a, n_b)) exact binary inversion
  - O(n) Two-Way Split Overlap Splice (generalising Chain Splice to overlap delta >= 0)
  - O(n) Forward and Backward One-Way Overlap Splices
  - O(n) Prefix and Suffix Subdivision of binary (a, c) realisations
  - Independent exact global solvers (direct BWT-L prefix backtracking + block-flow
    transition-matrix enumerator) for dual certification of empty fibres.
"""

from itertools import combinations
from typing import Dict, List, Optional, Sequence, Tuple


def is_single_cycle(perm: Sequence[int]) -> bool:
    n = len(perm)
    if n == 0:
        return True
    cur = 0
    seen = 0
    while True:
        cur = perm[cur]
        seen += 1
        if cur == 0:
            return seen == n
        if seen > n:
            return False


def descent_set(perm: Sequence[int]) -> List[int]:
    return [i for i in range(len(perm) - 1) if perm[i] > perm[i + 1]]


def std_seq(seq: Sequence[int]) -> Tuple[int, ...]:
    order = sorted(range(len(seq)), key=lambda i: seq[i])
    res = [0] * len(seq)
    for r, idx in enumerate(order):
        res[idx] = r
    return tuple(res)


def reverse_cycle(pi: Sequence[int]) -> Tuple[int, ...]:
    k = len(pi)
    return tuple(k - 1 - pi[k - 1 - i] for i in range(k))


def reverse_phi(phi: Sequence[int]) -> Tuple[int, ...]:
    n = len(phi)
    return tuple(n - 1 - phi[n - 1 - i] for i in range(n))


def first_return_restrict(pi: Sequence[int], start: int, length: int) -> Tuple[int, ...]:
    """Order-preserving standardisation to [length] of the first-return map of pi on [start, start+length)."""
    res = []
    end = start + length
    for r in range(length):
        x = pi[start + r]
        while not (start <= x < end):
            x = pi[x]
        res.append(x - start)
    return tuple(res)


def local_cycles_from_phi(phi: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    starts = []
    s = 0
    for c in parikh:
        starts.append(s)
        s += c
    cycles = []
    for st, m in zip(starts, parikh):
        end = st + m
        pi = [0] * m
        for r in range(m):
            x = phi[st + r]
            while not (st <= x < end):
                x = phi[x]
            pi[r] = x - st
        cycles.append(tuple(pi))
    return tuple(cycles)


def is_block_monotone(phi: Sequence[int], parikh: Sequence[int]) -> bool:
    s = 0
    for m in parikh:
        for i in range(s, s + m - 1):
            if phi[i] >= phi[i + 1]:
                return False
        s += m
    return True


def induced_subblock_phi(phi: Sequence[int], parikh: Sequence[int], blocks: Sequence[int]) -> Tuple[int, ...]:
    """Order-preserving standardisation of the first-return map of phi on the union of blocks."""
    starts = []
    s = 0
    for m in parikh:
        starts.append(s)
        s += m
    elems = []
    for b in blocks:
        elems.extend(range(starts[b], starts[b] + parikh[b]))
    elem_set = set(elems)
    idx_map = {v: i for i, v in enumerate(elems)}
    out = []
    for x in elems:
        y = phi[x]
        while y not in elem_set:
            y = phi[y]
        out.append(idx_map[y])
    return tuple(out)


def word_from_phi(phi: Sequence[int], parikh: Sequence[int], alphabet: str = "abcd") -> str:
    n = sum(parikh)
    starts = []
    s = 0
    for m in parikh:
        starts.append(s)
        s += m
    blk_of = [0] * n
    for c, (st, m) in enumerate(zip(starts, parikh)):
        for x in range(st, st + m):
            blk_of[x] = c
    out = []
    cur = 0
    for _ in range(n):
        out.append(alphabet[blk_of[cur]])
        cur = phi[cur]
    return "".join(out)


def bwt_from_word(w: Sequence[int], k: int) -> Tuple[Tuple[int, ...], Tuple[Tuple[int, ...], ...]]:
    n = len(w)
    rots = [w[i:] + w[:i] for i in range(n)]
    order = sorted(range(n), key=lambda i: rots[i])
    pos = [0] * n
    for r, idx in enumerate(order):
        pos[idx] = r
    phi = tuple(pos[(order[r] + 1) % n] for r in range(n))
    parikh = tuple(w.count(c) for c in range(k))
    return phi, local_cycles_from_phi(phi, parikh)


def transition_matrix(phi: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    k = len(parikh)
    n = sum(parikh)
    blk_of = [0] * n
    s = 0
    for c, m in enumerate(parikh):
        for x in range(s, s + m):
            blk_of[x] = c
        s += m
    M = [[0] * k for _ in range(k)]
    for x, y in enumerate(phi):
        M[blk_of[x]][blk_of[y]] += 1
    return tuple(tuple(row) for row in M)


def binary_solve(
    na: int, nb: int, pa: Sequence[int], pb: Sequence[int]
) -> Optional[Tuple[int, Tuple[int, ...], str]]:
    """Exact O(n * min(na, nb)) binary solver returning (m, phi, word) or None."""
    # Maximum diagonal prefix of pa (strictly increasing and pa[x] > x)
    la = 0
    while la < na and pa[la] > la and (la == 0 or pa[la - 1] < pa[la]):
        la += 1
    # Maximum diagonal suffix of pb (strictly increasing and pb[y] < y)
    lb = 0
    while lb < nb:
        idx = nb - 1 - lb
        if pb[idx] < idx and (lb == 0 or pb[idx] < pb[idx + 1]):
            lb += 1
        else:
            break
    m_min = max(1, na - la, nb - lb)
    m_max = min(na, nb)
    pa_t = tuple(pa)
    pb_t = tuple(pb)
    N = na + nb
    for m in range(m_min, m_max + 1):
        T_aa = {pa_t[x] for x in range(na - m)}
        T_bb = {pb_t[y] for y in range(m, nb)}
        T_ba = [x for x in range(na) if x not in T_aa]
        T_ab = [y for y in range(nb) if y not in T_bb]
        phi = [0] * N
        for x in range(na - m):
            phi[x] = pa_t[x]
        for i in range(m):
            phi[na - m + i] = na + T_ab[i]
            phi[na + i] = T_ba[i]
        for y in range(m, nb):
            phi[na + y] = na + pb_t[y]
        if is_single_cycle(phi):
            la_c, lb_c = local_cycles_from_phi(phi, (na, nb))
            if la_c == pa_t and lb_c == pb_t:
                return m, tuple(phi), word_from_phi(phi, (na, nb), "ab")
    return None


def gen_binary_maps(n1: int, n2: int):
    """Enumerate all primitive binary necklaces of content (n1, n2) via FKM, returning
    by_left[pa] -> list of (pb, m, phi, w), by_right[pb] -> list of (pa, m, phi, w), and pair set."""
    n = n1 + n2
    a = [0] * (n + 1)
    by_left: Dict[Tuple[int, ...], List] = {}
    by_right: Dict[Tuple[int, ...], List] = {}
    pairs = set()

    def db(t: int, p: int, ones: int):
        if ones > n2 or ones + (n - t + 1) < n2:
            return
        if t > n:
            if p == n and ones == n2:
                w = tuple(a[1:])
                phi, (pa, pb) = bwt_from_word(w, 2)
                m = sum(1 for r in range(n1) if phi[r] >= n1)
                by_left.setdefault(pa, []).append((pb, m, phi, w))
                by_right.setdefault(pb, []).append((pa, m, phi, w))
                pairs.add((pa, pb))
        else:
            a[t] = a[t - p]
            db(t + 1, p, ones + a[t])
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t, ones + j)

    db(1, 1, 0)
    return by_left, by_right, pairs


# ---------------------------------------------------------------------------
# Constructive O(n) overlap assembly algorithms (Theorems 1-4)
# ---------------------------------------------------------------------------


def split_separation_holds(nb: int, pb: Sequence[int], mab: int, mbc: int, s: int) -> bool:
    """Exact Split-Separation Condition for Two-Way Split Overlap Splice at cut s in [nb-mbc, mab]."""
    lo = nb - mbc
    if not (lo <= s <= mab):
        return False
    # P = [0, lo), M1 = [lo, s), M2 = [s, mab), Q = [mab, nb)
    # (1) pb strictly increasing on M1 and on M2
    for i in range(lo, s - 1):
        if pb[i] >= pb[i + 1]:
            return False
    for i in range(s, mab - 1):
        if pb[i] >= pb[i + 1]:
            return False
    P_M2 = [pb[y] for y in range(0, lo)] + [pb[y] for y in range(s, mab)]
    M1 = [pb[y] for y in range(lo, s)]
    M2 = [pb[y] for y in range(s, mab)]
    M1_Q = [pb[y] for y in range(lo, s)] + [pb[y] for y in range(mab, nb)]
    # (2) max pb(P U M2) < min pb(M1)
    if P_M2 and M1 and max(P_M2) >= min(M1):
        return False
    # (3) max pb(M2) < min pb(M1 U Q)
    if M2 and M1_Q and max(M2) >= min(M1_Q):
        return False
    return True


def twoway_split_overlap_splice(
    na: int,
    nb: int,
    nc: int,
    pa: Sequence[int],
    pb: Sequence[int],
    pc: Sequence[int],
    s: Optional[int] = None,
    sab=None,
    sbc=None,
) -> Optional[Tuple[int, Tuple[int, ...], str]]:
    """Constructive O(n) Two-Way Split Overlap Splice Phi(s) (Theorem 1).

    If s is None, finds the first cut s in [nb - mbc, mab] satisfying Split-Separation
    (for single-descent pb, directly checks s = clamp(d + 1, nb - mbc, mab)).
    Returns (s, phi, lyndon_word) or None.
    """
    if sab is None:
        sab = binary_solve(na, nb, pa, pb)
    if sbc is None:
        sbc = binary_solve(nb, nc, pb, pc)
    if sab is None or sbc is None:
        return None
    mab, phi_ab, _ = sab
    mbc, phi_bc, _ = sbc
    lo = nb - mbc
    if lo > mab:
        return None
    if s is None:
        # Check endpoints first (fwd / bwd one-way), then interior cuts
        cand_cuts = [mab, lo] + list(range(lo + 1, mab))
        for c in cand_cuts:
            if split_separation_holds(nb, pb, mab, mbc, c):
                s = c
                break
        if s is None:
            return None
    else:
        if not split_separation_holds(nb, pb, mab, mbc, s):
            return None

    d1 = s - lo
    d2 = mab - s
    N = na + nb + nc
    phi = [-1] * N
    # B_a:
    for x in range(na - mab):
        phi[x] = phi_ab[x]
    for x in range(na - mab, na - d1):
        phi[x] = phi_ab[x]
    for i in range(d1):
        phi[na - d1 + i] = na + phi_bc[lo + i]
    # B_b:
    for y in range(s):
        phi[na + y] = phi_ab[na + y]
    for y in range(s, nb):
        phi[na + y] = na + phi_bc[y]
    # B_c:
    for i in range(d2):
        phi[na + nb + i] = phi_ab[na + s + i]
    for z in range(d2, mbc):
        phi[na + nb + z] = na + phi_bc[nb + z]
    for z in range(mbc, nc):
        phi[na + nb + z] = na + phi_bc[nb + z]

    return s, tuple(phi), word_from_phi(phi, (na, nb, nc), "abc")


def oneway_fwd_overlap_splice(
    na: int, nb: int, nc: int, pa: Sequence[int], pb: Sequence[int], pc: Sequence[int], sab=None, sbc=None
):
    if sab is None:
        sab = binary_solve(na, nb, pa, pb)
    if sab is None:
        return None
    return twoway_split_overlap_splice(na, nb, nc, pa, pb, pc, s=sab[0], sab=sab, sbc=sbc)


def oneway_bwd_overlap_splice(
    na: int, nb: int, nc: int, pa: Sequence[int], pb: Sequence[int], pc: Sequence[int], sab=None, sbc=None
):
    if sbc is None:
        sbc = binary_solve(nb, nc, pb, pc)
    if sbc is None:
        return None
    return twoway_split_overlap_splice(na, nb, nc, pa, pb, pc, s=nb - sbc[0], sab=sab, sbc=sbc)


def prefix_subdivision(
    na: int, nb: int, nc: int, pa: Sequence[int], pc: Sequence[int], sac=None
) -> Optional[Tuple[Tuple[int, ...], Tuple[int, ...], str]]:
    """Constructive O(n) Prefix Subdivision of Phi_ac (Theorem 4a).

    Requires (pa, pc) binary-realisable with mac <= nb <= nc.
    Returns (pb_realised, phi, lyndon_word) where pb_realised == pc|_{[0, nb)}.
    """
    if sac is None:
        sac = binary_solve(na, nc, pa, pc)
    if sac is None:
        return None
    mac, phi_ac, _ = sac
    if not (mac <= nb <= nc):
        return None
    N = na + nb + nc
    phi = [-1] * N
    for x in range(na):
        y = phi_ac[x]
        phi[x] = y if y < na else y + nb
    for r in range(nb):
        y = phi_ac[na + r]
        phi[na + r] = y if y < na else y + nb
    for z in range(nb):
        phi[na + nb + z] = na + z
    for z in range(nb, nc):
        phi[na + nb + z] = phi_ac[na + z] + nb
    pb_out = first_return_restrict(pc, 0, nb)
    return pb_out, tuple(phi), word_from_phi(phi, (na, nb, nc), "abc")


def suffix_subdivision(
    na: int, nb: int, nc: int, pa: Sequence[int], pc: Sequence[int], sac=None
) -> Optional[Tuple[Tuple[int, ...], Tuple[int, ...], str]]:
    """Constructive O(n) Suffix Subdivision of Phi_ac (Theorem 4b, alphabet-reversal dual).

    Requires (pa, pc) binary-realisable with mac <= nb <= na.
    Returns (pb_realised, phi, lyndon_word) where pb_realised == pa|_{[na-nb, na)}.
    """
    if sac is None:
        sac = binary_solve(na, nc, pa, pc)
    if sac is None:
        return None
    mac, _, _ = sac
    if not (mac <= nb <= na):
        return None
    res = prefix_subdivision(nc, nb, na, reverse_cycle(pc), reverse_cycle(pa))
    if res is None:
        return None
    pb_dual, phi_dual, _ = res
    phi = reverse_phi(phi_dual)
    pb_out = reverse_cycle(pb_dual)
    return pb_out, phi, word_from_phi(phi, (na, nb, nc), "abc")


def assemble_pbr_fast(
    na: int, nb: int, nc: int, pa: Sequence[int], pb: Sequence[int], pc: Sequence[int], sab=None, sbc=None, sac=None
) -> Optional[Tuple[str, Tuple[int, ...], str]]:
    """Fast O(n)-per-cut constructive PBR assembler: tries Two-Way Split Overlap Splice,
    then Prefix Subdivision, then Suffix Subdivision. Returns (method, phi, word) or None."""
    pb_t = tuple(pb)
    res = twoway_split_overlap_splice(na, nb, nc, pa, pb, pc, sab=sab, sbc=sbc)
    if res is not None:
        s, phi, w = res
        return f"twoway_split(s={s})", phi, w
    if sac is None:
        sac = binary_solve(na, nc, pa, pc)
    if sac is not None:
        mac = sac[0]
        if mac <= nb <= nc and first_return_restrict(pc, 0, nb) == pb_t:
            _, phi, w = prefix_subdivision(na, nb, nc, pa, pc, sac=sac)
            return "prefix_subdivision", phi, w
        if mac <= nb <= na and first_return_restrict(pa, na - nb, nb) == pb_t:
            _, phi, w = suffix_subdivision(na, nb, nc, pa, pc, sac=sac)
            return "suffix_subdivision", phi, w
    return None


# ---------------------------------------------------------------------------
# Independent exact global solvers (for dual certification of empty fibres)
# ---------------------------------------------------------------------------


def direct_bwt_solver(
    parikh: Sequence[int],
    profile: Sequence[Optional[Sequence[int]]],
    stop_at_first: bool = True,
) -> Tuple[List[Tuple[int, ...]], int]:
    """Direct BWT-L prefix backtracking solver with online cycle and partial first-return
    pruning. Returns (list_of_phis, visited_nodes)."""
    k = len(parikh)
    n = sum(parikh)
    starts = [0] * k
    s = 0
    for c, m in enumerate(parikh):
        starts[c] = s
        s += m
    blk_of = [0] * n
    for c, m in enumerate(parikh):
        for x in range(starts[c], starts[c] + m):
            blk_of[x] = c

    prof = [tuple(p) if p is not None else None for p in profile]
    next_ptr = [-1] * n
    prev_ptr = [-1] * n
    used = [0] * k
    sols: List[Tuple[int, ...]] = []
    nodes = [0]

    def backtrack(p: int):
        if p == n:
            if is_single_cycle(next_ptr):
                locs = local_cycles_from_phi(next_ptr, parikh)
                if all(prof[c] is None or locs[c] == prof[c] for c in range(k)):
                    sols.append(tuple(next_ptr))
            return
        for r in range(k):
            if used[r] >= parikh[r]:
                continue
            u = starts[r] + used[r]
            nodes[0] += 1
            next_ptr[u] = p
            prev_ptr[p] = u
            used[r] += 1

            # Check premature cycle and partial first-return constraints
            ok = True
            # Walk forward from p
            fwd_first = {}
            cur = p
            steps = 1
            while cur != -1:
                if cur == u:
                    if steps < n:
                        ok = False
                    break
                bc = blk_of[cur]
                if prof[bc] is not None and bc not in fwd_first:
                    fwd_first[bc] = cur - starts[bc]
                cur = next_ptr[cur]
                steps += 1
            if ok and cur != u:
                # Walk backward from u
                back_first = {}
                cur_b = u
                while cur_b != -1:
                    bc = blk_of[cur_b]
                    if prof[bc] is not None and bc not in back_first:
                        back_first[bc] = cur_b - starts[bc]
                        if bc in fwd_first and prof[bc][back_first[bc]] != fwd_first[bc]:
                            ok = False
                            break
                    cur_b = prev_ptr[cur_b]
            if ok:
                backtrack(p + 1)
                if stop_at_first and sols:
                    used[r] -= 1
                    next_ptr[u] = -1
                    prev_ptr[p] = -1
                    return

            used[r] -= 1
            next_ptr[u] = -1
            prev_ptr[p] = -1

    backtrack(0)
    return sols, nodes[0]


def block_flow_solver_ternary(
    parikh: Tuple[int, int, int],
    profile: Tuple[Sequence[int], Sequence[int], Sequence[int]],
    stop_at_first: bool = True,
) -> Tuple[List[Tuple[int, ...]], int]:
    """Independent exact ternary fibre solver via balanced strongly-connected
    transition matrices M and off-diagonal target partitions T_{c,d}.
    Returns (list_of_phis, tested_partitions)."""
    na, nb, nc = parikh
    pa, pb, pc = tuple(profile[0]), tuple(profile[1]), tuple(profile[2])
    N = na + nb + nc

    # Admissible Maa (prefix of pa strictly increasing with pa[x] > x)
    max_aa = 0
    while max_aa < na and pa[max_aa] > max_aa and (max_aa == 0 or pa[max_aa - 1] < pa[max_aa]):
        max_aa += 1
    # Admissible Mcc (suffix of pc strictly increasing with pc[z] < z)
    max_cc = 0
    while max_cc < nc:
        idx = nc - 1 - max_cc
        if pc[idx] < idx and (max_cc == 0 or pc[idx] < pc[idx + 1]):
            max_cc += 1
        else:
            break

    sols: List[Tuple[int, ...]] = []
    tested = 0

    for Maa in range(max_aa + 1):
        rem_a = na - Maa
        T_aa = {pa[x] for x in range(Maa)}
        R_a = [x for x in range(na) if x not in T_aa]
        for Mcc in range(max_cc + 1):
            rem_c = nc - Mcc
            T_cc = {pc[z] for z in range(nc - Mcc, nc)}
            R_c = [z for z in range(nc) if z not in T_cc]
            for Mba in range(min(nb, rem_a) + 1):
                Mca = rem_a - Mba
                if Mca > rem_c:
                    continue
                Mcb = rem_c - Mca
                if Mcb > nb:
                    continue
                for Mbb in range(nb - Mba + 1):
                    Mbc = nb - Mba - Mbb
                    Mab = nb - Mbb - Mcb
                    if Mab < 0 or Mab > rem_a:
                        continue
                    Mac = rem_a - Mab
                    if Mac + Mbc != rem_c:
                        continue
                    # Strong connectivity of off-diagonal graph on {0, 1, 2}
                    adj = [
                        [Mab > 0, Mac > 0],
                        [Mba > 0, Mbc > 0],
                        [Mca > 0, Mcb > 0],
                    ]
                    # Check reachability from 0 and to 0
                    # Simple BFS on 3 nodes
                    mat = [[0, Mab, Mac], [Mba, 0, Mbc], [Mca, Mcb, 0]]
                    fwd_vis = {0}
                    for _ in range(2):
                        for u in list(fwd_vis):
                            for v in range(3):
                                if mat[u][v] > 0:
                                    fwd_vis.add(v)
                    bwd_vis = {0}
                    for _ in range(2):
                        for u in list(bwd_vis):
                            for v in range(3):
                                if mat[v][u] > 0:
                                    bwd_vis.add(v)
                    if len(fwd_vis) < 3 or len(bwd_vis) < 3:
                        continue
                    # Diagonal monotonicity on S_bb = [Mba, Mba + Mbb)
                    if any(pb[i] >= pb[i + 1] for i in range(Mba, Mba + Mbb - 1)):
                        continue
                    T_bb = {pb[y] for y in range(Mba, Mba + Mbb)}
                    R_b = [y for y in range(nb) if y not in T_bb]

                    # Iterate over target partitions for each block:
                    # R_a -> T_ba (size Mba) & T_ca (size Mca)
                    # R_b -> T_ab (size Mab) & T_cb (size Mcb)
                    # R_c -> T_ac (size Mac) & T_bc (size Mbc)
                    for T_ba in combinations(R_a, Mba):
                        T_ba_s = set(T_ba)
                        T_ca = [x for x in R_a if x not in T_ba_s]
                        for T_ab in combinations(R_b, Mab):
                            T_ab_s = set(T_ab)
                            T_cb = [y for y in R_b if y not in T_ab_s]
                            for T_ac in combinations(R_c, Mac):
                                T_ac_s = set(T_ac)
                                T_bc = [z for z in R_c if z not in T_ac_s]
                                tested += 1
                                phi = [0] * N
                                # B_a
                                for x in range(Maa):
                                    phi[x] = pa[x]
                                for i, y in enumerate(T_ab):
                                    phi[Maa + i] = na + y
                                for i, z in enumerate(T_ac):
                                    phi[Maa + Mab + i] = na + nb + z
                                # B_b
                                for i, x in enumerate(T_ba):
                                    phi[na + i] = x
                                for y in range(Mba, Mba + Mbb):
                                    phi[na + y] = na + pb[y]
                                for i, z in enumerate(T_bc):
                                    phi[na + Mba + Mbb + i] = na + nb + z
                                # B_c
                                for i, x in enumerate(T_ca):
                                    phi[na + nb + i] = x
                                for i, y in enumerate(T_cb):
                                    phi[na + nb + Mca + i] = na + y
                                for z in range(nc - Mcc, nc):
                                    phi[na + nb + z] = na + nb + pc[z]
                                if is_single_cycle(phi):
                                    if local_cycles_from_phi(phi, parikh) == (pa, pb, pc):
                                        sols.append(tuple(phi))
                                        if stop_at_first:
                                            return sols, tested
    return sols, tested
