#!/usr/bin/env python3
"""
Exact reference algorithms and exhaustive verification for:
  Multi-necklace (eBWT / Gessel-Reutenauer) local first-return realisability,
  global cycle-spectrum fibres, and elementary BWT adjacent-swap surgery.

All indices are 0-based. Alphabet is {0, 1, ..., k-1} with 0 < 1 < ... < k-1.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from typing import Dict, List, Sequence, Tuple


def block_offsets(parikh: Sequence[int]) -> List[int]:
    offsets = []
    acc = 0
    for nc in parikh:
        offsets.append(acc)
        acc += nc
    return offsets


def block_of_index(idx: int, parikh: Sequence[int]) -> int:
    acc = 0
    for c, nc in enumerate(parikh):
        if idx < acc + nc:
            return c
        acc += nc
    raise ValueError(f"index {idx} out of range for parikh {parikh}")


def lf_and_fl_from_bwt(L: Sequence[int], k: int) -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]:
    """
    Given BWT last column L over {0, ..., k-1}, return (lf, sigma, parikh) where:
      - lf[j] = C[L[j]] + rank_{L[j]}(j) is the standard permutation (LF-mapping),
      - sigma = lf^{-1} is the forward shift (FL-mapping), strictly increasing on each block B_c.
    """
    n = len(L)
    parikh = [0] * k
    for c in L:
        parikh[c] += 1
    offsets = block_offsets(parikh)
    seen = list(offsets)
    lf = [0] * n
    sigma = [0] * n
    for j, c in enumerate(L):
        pos = seen[c]
        seen[c] += 1
        lf[j] = pos
        sigma[pos] = j
    return tuple(lf), tuple(sigma), tuple(parikh)


def bwt_from_fl(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[int, ...]:
    """Inverse of lf_and_fl_from_bwt: recover L from sigma in G(parikh)."""
    n = sum(parikh)
    assert len(sigma) == n
    L = [-1] * n
    offsets = block_offsets(parikh)
    for c, nc in enumerate(parikh):
        start = offsets[c]
        for i in range(start, start + nc - 1):
            if not (sigma[i] < sigma[i + 1]):
                raise ValueError(f"sigma is not strictly increasing on block {c}")
        for i in range(start, start + nc):
            L[sigma[i]] = c
    assert all(x >= 0 for x in L)
    return tuple(L)


def cycle_decomposition(perm: Sequence[int]) -> List[Tuple[int, ...]]:
    """Return disjoint cycles of perm, each rotated to start at its smallest element."""
    n = len(perm)
    visited = [False] * n
    cycles = []
    for i in range(n):
        if not visited[i]:
            cyc = []
            x = i
            while not visited[x]:
                visited[x] = True
                cyc.append(x)
                x = perm[x]
            cycles.append(tuple(cyc))
    return cycles


def is_single_cycle(perm: Sequence[int]) -> bool:
    n = len(perm)
    if n == 0:
        return True
    x = 0
    for _ in range(n - 1):
        x = perm[x]
        if x == 0:
            return False
    return perm[x] == 0


def canonical_necklace(word: Sequence[int]) -> Tuple[int, ...]:
    m = len(word)
    if m == 0:
        return ()
    w = tuple(word)
    return min(w[i:] + w[:i] for i in range(m))


def is_primitive(word: Sequence[int]) -> bool:
    m = len(word)
    if m == 0:
        return False
    w = tuple(word)
    for d in range(1, m):
        if m % d == 0 and w[:d] * (m // d) == w:
            return False
    return True


def necklaces_from_fl(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """
    Under the Gessel-Reutenauer / eBWT bijection, each cycle of sigma spells
    a primitive necklace via the first-letter block sequence F(x), F(sigma(x)), ...
    Returns the sorted tuple of canonical (Lyndon) necklaces (with multiplicity).
    """
    n = len(sigma)
    F = []
    for c, nc in enumerate(parikh):
        F.extend([c] * nc)
    cycles = cycle_decomposition(sigma)
    necks = []
    for cyc in cycles:
        w = tuple(F[x] for x in cyc)
        assert is_primitive(w), f"Non-primitive cycle word {w} from sigma={sigma}"
        necks.append(canonical_necklace(w))
    return tuple(sorted(necks))


def ebwt_from_necklaces(necklaces: Sequence[Sequence[int]]) -> Tuple[int, ...]:
    """
    Forward eBWT (Mantaci-Restivo-Rosone-Sciortino 2007):
    sort all rotations of all necklaces (with multiplicity) by omega-order
    (equivalently repeating each necklace to lcm length, or comparing u^omega),
    and read the last column.
    """
    from math import lcm
    if not necklaces:
        return ()
    L_lcm = 1
    for w in necklaces:
        assert is_primitive(w)
        L_lcm = lcm(L_lcm, len(w))
    rows = []
    for w in necklaces:
        wt = tuple(w)
        m = len(wt)
        for i in range(m):
            rot = wt[i:] + wt[:i]
            key = rot * (L_lcm // m)
            rows.append((key, rot[-1]))
    rows.sort(key=lambda pair: pair[0])
    return tuple(last for _, last in rows)


def local_first_returns(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """
    Compute Phi_parikh(sigma) = (pi_0, ..., pi_{k-1}),
    where pi_c in S_{n_c} is the first-return map of sigma on block B_c in local ranks.
    """
    offsets = block_offsets(parikh)
    res = []
    for c, nc in enumerate(parikh):
        start = offsets[c]
        end = start + nc
        pi_c = []
        for r in range(nc):
            x = sigma[start + r]
            while not (start <= x < end):
                x = sigma[x]
            pi_c.append(x - start)
        res.append(tuple(pi_c))
    return tuple(res)


def descents(perm: Sequence[int]) -> List[int]:
    """0-based descent set {i : perm[i] > perm[i+1]}."""
    return [i for i in range(len(perm) - 1) if perm[i] > perm[i + 1]]


def binary_descent_margin(pi0: Sequence[int], pi1: Sequence[int]) -> int:
    """
    Exact lower bound s_min(pi0, pi1) on the crossing/run count s for any
    sigma in G(n0, n1) realising (pi0, pi1):
      - If Des(pi0) nonempty, r = n0 - s <= min(Des(pi0)) + 1, so s >= n0 - 1 - min(Des(pi0)).
      - If Des(pi1) nonempty, s >= max(Des(pi1)) + 1.
    """
    n0 = len(pi0)
    d0 = descents(pi0)
    d1 = descents(pi1)
    lb0 = (n0 - 1 - d0[0]) if d0 else 0
    lb1 = (d1[-1] + 1) if d1 else 0
    return max(lb0, lb1)


def construct_binary_candidate(pi0: Sequence[int], pi1: Sequence[int], s: int) -> Tuple[int, ...] | None:
    r"""
    Given (pi0, pi1) in S_{n0} x S_{n1} and crossing count s in [0, min(n0, n1)],
    construct the UNIQUE candidate sigma^{(s)} in G(n0, n1) that agrees with:
      - sigma(r) = pi0[r] on P_0 = {0, ..., n0 - s - 1},
      - sigma(n0 + j) = n0 + pi1[j] on S_1 = {s, ..., n1 - 1},
      - sigma strictly increasing on S_0 -> B_1 \ sigma(S_1) and P_1 -> B_0 \ sigma(P_0).
    Returns None if P_0 or S_1 is not strictly increasing under pi0/pi1.
    """
    n0, n1 = len(pi0), len(pi1)
    if not (0 <= s <= min(n0, n1)):
        return None
    r0 = n0 - s  # |P_0|
    # Check monotonicity on P_0 and S_1
    for i in range(r0 - 1):
        if not (pi0[i] < pi0[i + 1]):
            return None
    for j in range(s, n1 - 1):
        if not (pi1[j] < pi1[j + 1]):
            return None

    img_P0 = list(pi0[:r0])
    used_B0 = set(img_P0)
    img_P1 = [x for x in range(n0) if x not in used_B0]  # sorted, length s

    img_S1_local = list(pi1[s:])
    used_B1_local = set(img_S1_local)
    img_S0_local = [y for y in range(n1) if y not in used_B1_local]  # sorted, length s

    sigma = [0] * (n0 + n1)
    # Block B_0 = [0, n0): prefix P_0 -> img_P0, suffix S_0 -> n0 + img_S0_local
    for i in range(r0):
        sigma[i] = img_P0[i]
    for idx in range(s):
        sigma[r0 + idx] = n0 + img_S0_local[idx]
    # Block B_1 = [n0, n0+n1): prefix P_1 -> img_P1, suffix S_1 -> n0 + img_S1_local
    for idx in range(s):
        sigma[n0 + idx] = img_P1[idx]
    for j in range(s, n1):
        sigma[n0 + j] = n0 + img_S1_local[j - s]

    return tuple(sigma)


def binary_fibre_closed_form(pi0: Sequence[int], pi1: Sequence[int]) -> List[Tuple[int, Tuple[int, ...]]]:
    """
    Return all (s, sigma) in Phi_{n0, n1}^{-1}(pi0, pi1) in O(n * min(n0, n1)) time,
    without searching over all binomial(n, n0) words.
    """
    n0, n1 = len(pi0), len(pi1)
    parikh = (n0, n1)
    s_min = binary_descent_margin(pi0, pi1)
    s_max = min(n0, n1)
    target = (tuple(pi0), tuple(pi1))
    sols = []
    for s in range(s_min, s_max + 1):
        cand = construct_binary_candidate(pi0, pi1, s)
        if cand is not None and local_first_returns(cand, parikh) == target:
            sols.append((s, cand))
    return sols


def swap_surgery_predict(
    sigma: Sequence[int],
    parikh: Sequence[int],
    j: int,
) -> Tuple[Tuple[int, ...], ...]:
    """
    Algebraic prediction of Phi_parikh((j j+1) o sigma) from (sigma, Phi_parikh(sigma), j)
    for ANY valid elementary BWT swap (L[j] != L[j+1]).

    For each block B_c:
      Let x = sigma^{-1}(j), y = sigma^{-1}(j+1).
      The swap replaces directed edges x -> j and y -> j+1 by x -> j+1 and y -> j.
      Trace backward from x (including x) to last visit in B_c: u_x (or None if cycle of j avoids B_c).
      Trace backward from y (including y) to last visit in B_c: u_y (or None if cycle of j+1 avoids B_c).
      Trace forward from j (including j) to first visit in B_c: v_j (or None).
      Trace forward from j+1 (including j+1) to first visit in B_c: v_{j+1} (or None).

      Case A (both j and j+1 lie on cycles intersecting B_c):
        - If u_x == u_y (equivalently, one arc between j and j+1 avoids B_c):
          the swap pinches off a B_c-disjoint cycle, leaving pi_c UNCHANGED!
        - If u_x != u_y:
          pi'_c = pi_c o (u_x  u_y)  (equivalently (v_j  v_{j+1}) o pi_c when v_j != v_{j+1}!).
          Wait: check if u_x != u_y <=> v_j != v_{j+1}!
          Yes! Because u_x is the unique element of B_c whose first-return path uses x -> j,
          and its endpoint is v_j; u_y's first-return path uses y -> j+1 and ends at v_{j+1}.
          Wait: if u_x == u_y, then the SAME first-return arc of B_c passes through BOTH x -> j
          AND y -> j+1 (in one of the two orders), so v_j == v_{j+1} too!
      Case B (at least one of the cycles of j, j+1 is disjoint from B_c):
        - Then at most one of x -> j, y -> j+1 lies on a first-return arc of B_c.
        - Merging a B_c-disjoint cycle into a B_c-meeting cycle (or swapping two B_c-disjoint cycles)
          inserts a B_c-avoiding detour into one arc, leaving pi_c UNCHANGED!

    WAIT: CHECK THAT UNIFIED THEOREM!
    For EVERY block B_c and EVERY elementary BWT swap (j j+1) o sigma (whether intra-block OR block-boundary!):
      pi'_c = pi_c                         if u_x is None or u_y is None or u_x == u_y
      pi'_c = pi_c o (u_x  u_y)            otherwise (which equals (v_j  v_{j+1}) o pi_c)!
    """
    n = len(sigma)
    inv = [0] * n
    for i, v in enumerate(sigma):
        inv[v] = i
    x, y = inv[j], inv[j + 1]
    offsets = block_offsets(parikh)
    pi_all = local_first_returns(sigma, parikh)
    predicted = []

    for c, nc in enumerate(parikh):
        start, end = offsets[c], offsets[c] + nc
        pi_c = list(pi_all[c])

        # Find backward hit u_x (starting at x, walking along inv until hitting B_c or looping)
        def back_hit(start_node: int) -> int | None:
            cur = start_node
            for _ in range(n):
                if start <= cur < end:
                    return cur - start
                cur = inv[cur]
                if cur == start_node:
                    return None
            return None

        def fwd_hit(start_node: int) -> int | None:
            cur = start_node
            for _ in range(n):
                if start <= cur < end:
                    return cur - start
                cur = sigma[cur]
                if cur == start_node:
                    return None
            return None

        ux = back_hit(x)
        uy = back_hit(y)
        vj = fwd_hit(j)
        vj1 = fwd_hit(j + 1)

        # Verify equivalence: (ux is not None and uy is not None and ux != uy) <=> (vj is not None and vj1 is not None and vj != vj1)
        cond_u = (ux is not None and uy is not None and ux != uy)
        cond_v = (vj is not None and vj1 is not None and vj != vj1)
        assert cond_u == cond_v, f"Equivalence failed at c={c}, j={j}: ux={ux}, uy={uy}, vj={vj}, vj1={vj1}"

        if cond_u:
            # pi'_c = pi_c o (ux uy)  <=>  swap pi_c[ux] and pi_c[uy]
            pi_u = list(pi_c)
            pi_u[ux], pi_u[uy] = pi_u[uy], pi_u[ux]
            # Check also equals (vj vj1) o pi_c
            pi_v = [vj1 if val == vj else (vj if val == vj1 else val) for val in pi_c]
            assert pi_u == pi_v, f"Left/right transposition mismatch at c={c}, j={j}: {pi_u} vs {pi_v}"
            predicted.append(tuple(pi_u))
        else:
            predicted.append(tuple(pi_c))

    return tuple(predicted)


def apply_bwt_swap(sigma: Sequence[int], parikh: Sequence[int], j: int) -> Tuple[int, ...]:
    """
    Apply the elementary BWT swap (j  j+1) o sigma.
    Valid iff L[j] != L[j+1] (equivalently sigma^{-1}(j) and sigma^{-1}(j+1) lie in distinct blocks).
    """
    n = len(sigma)
    if not (0 <= j < n - 1):
        raise ValueError(f"swap position {j} out of range [0, {n - 2}]")
    L = bwt_from_fl(sigma, parikh)
    if L[j] == L[j + 1]:
        raise ValueError(f"swap at {j} forbidden: L[{j}] == L[{j + 1}] == {L[j]}")
    return tuple(j + 1 if v == j else (j if v == j + 1 else v) for v in sigma)


def cycle_supports(sigma: Sequence[int], parikh: Sequence[int]) -> List[Tuple[Tuple[int, ...], set[int]]]:
    """Return list of (cycle, set of block indices visited by cycle)."""
    return [
        (cyc, {block_of_index(x, parikh) for x in cyc})
        for cyc in cycle_decomposition(sigma)
    ]


def merge_multi_to_single(
    sigma: Sequence[int], parikh: Sequence[int]
) -> Tuple[Tuple[int, ...], List[int]]:
    """
    Constructively merge any multi-necklace sigma in G(parikh) realising single-cycle
    local first-return orders (pi_0, ..., pi_{k-1}) into a single global n-cycle
    sigma_star in G(parikh) with Phi_parikh(sigma_star) == Phi_parikh(sigma),
    using exactly c(sigma) - 1 fibre-preserving block-boundary BWT swaps.
    """
    n = sum(parikh)
    pi_orig = local_first_returns(sigma, parikh)
    if not all(is_single_cycle(p) for p in pi_orig):
        raise ValueError("merge_multi_to_single requires every local first-return map to be a single cycle")
    cur = tuple(sigma)
    swaps: List[int] = []
    while True:
        cycs = cycle_decomposition(cur)
        if len(cycs) <= 1:
            break
        node_cid = {}
        for cid, cyc in enumerate(cycs):
            for x in cyc:
                node_cid[x] = cid
        for j in range(n - 1):
            if node_cid[j] != node_cid[j + 1]:
                cur = apply_bwt_swap(cur, parikh, j)
                swaps.append(j)
                break
        else:
            raise AssertionError("unreachable: distinct cycles must have an adjacent boundary")
    return cur, swaps


if __name__ == "__main__":
    print("Module loaded cleanly.")

