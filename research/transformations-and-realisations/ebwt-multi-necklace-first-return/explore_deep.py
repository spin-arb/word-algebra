#!/usr/bin/env python3
"""
Deep exploratory checks for:
  1. Exact verification of the Fibre-Preserving BWT Swap Theorem (if-and-only-if).
  2. Cycle-count spectra of eBWT fibres for k=3 (n<=9) and k=4 (small Parikh):
     contiguity, gaps, and multi-cycle vs min-cycle structure for arbitrary local perms.
  3. Minimum BWT-swap distance inside fibres of same cycle count (e.g. primitive necklaces).
  4. Complete 20-vertex BWT swap graph of G(3, 3) and surgery analysis of ((0 2 1), (0 1 2)).
  5. Verification of the Disjoint-Block Merge Algorithm on all multi-necklace single-cycle
     realisations for k=3 (n<=9) and k=4 (2,2,2,2), (3,2,2,2), (3,3,2,2).
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from itertools import product
from typing import Dict, List, Sequence, Set, Tuple

from ebwt_first_return import (
    block_of_index,
    block_offsets,
    bwt_from_fl,
    cycle_decomposition,
    is_single_cycle,
    lf_and_fl_from_bwt,
    local_first_returns,
    necklaces_from_fl,
)
from run_experiments import all_words_with_parikh


def cycle_supports(sigma: Sequence[int], parikh: Sequence[int]) -> List[Tuple[Tuple[int, ...], Set[int]]]:
    """Return list of (cycle, set_of_block_ids_visited)."""
    res = []
    for cyc in cycle_decomposition(sigma):
        supp = {block_of_index(x, parikh) for x in cyc}
        res.append((cyc, supp))
    return res


def check_fibre_preserving_iff():
    print("=== 1. Verify Fibre-Preserving BWT Swap IFF Theorem ===")
    total_checked = 0
    total_fp = 0
    merge_count = 0
    split_count = 0

    for k, max_n in [(2, 11), (3, 8), (4, 6)]:
        for n in range(2, max_n + 1):
            for L in product(range(k), repeat=n):
                _, sigma, parikh = lf_and_fl_from_bwt(L, k)
                pi_orig = local_first_returns(sigma, parikh)
                # Build cycle id and support map for sigma
                cs = cycle_supports(sigma, parikh)
                node_cyc = {}
                for cid, (cyc, supp) in enumerate(cs):
                    for x in cyc:
                        node_cyc[x] = (cid, supp)

                offsets = set()
                acc = 0
                for nc in parikh[:-1]:
                    acc += nc
                    offsets.add(acc)

                for j in range(n - 1):
                    if L[j] == L[j + 1]:
                        continue
                    total_checked += 1
                    Lp = list(L)
                    Lp[j], Lp[j + 1] = Lp[j + 1], Lp[j]
                    _, sigma_p, _ = lf_and_fl_from_bwt(Lp, k)
                    pi_p = local_first_returns(sigma_p, parikh)
                    is_fp = (pi_p == pi_orig)

                    # Compute IFF predicate:
                    # (a) j is a block boundary
                    is_boundary = (j + 1) in offsets
                    # (b) either distinct cycles with disjoint supports, or same cycle splitting into disjoint supports
                    cid_j, supp_j = node_cyc[j]
                    cid_j1, supp_j1 = node_cyc[j + 1]
                    if cid_j != cid_j1:
                        disjoint_cond = supp_j.isdisjoint(supp_j1)
                        kind = "merge"
                    else:
                        # Check supports of the two resulting cycles in sigma_p
                        cs_p = cycle_supports(sigma_p, parikh)
                        node_cyc_p = {}
                        for cid2, (cyc2, supp2) in enumerate(cs_p):
                            for x in cyc2:
                                node_cyc_p[x] = (cid2, supp2)
                        c1p, s1p = node_cyc_p[j]
                        c2p, s2p = node_cyc_p[j + 1]
                        assert c1p != c2p
                        disjoint_cond = s1p.isdisjoint(s2p)
                        kind = "split"

                    pred_fp = is_boundary and disjoint_cond
                    assert is_fp == pred_fp, (
                        f"IFF theorem mismatch! k={k}, L={L}, j={j}, is_fp={is_fp}, "
                        f"is_boundary={is_boundary}, disjoint_cond={disjoint_cond}, kind={kind}"
                    )
                    if is_fp:
                        total_fp += 1
                        if kind == "merge":
                            merge_count += 1
                        else:
                            split_count += 1

    print(f"Verified {total_checked} swaps across k=2 (n<=11), k=3 (n<=8), k=4 (n<=6): 0 mismatches!")
    print(f"Fibre-preserving swaps: {total_fp} (disjoint-support merges: {merge_count}, splits: {split_count})")


def merge_multi_to_single(sigma: Sequence[int], parikh: Sequence[int]) -> Tuple[Tuple[int, ...], List[int]]:
    """
    Constructive O(n)-step algorithm (Theorem: Universal Multi-to-Single-Necklace Merge):
    Given any sigma in G(parikh) realising single-cycle local orders (pi_0, ..., pi_{k-1}),
    repeatedly pick any adjacent pair (j, j+1) in distinct cycles and apply (j j+1) o sigma
    until a single global n-cycle is obtained. Returns (sigma_star, list_of_swap_positions).
    """
    n = sum(parikh)
    cur = list(sigma)
    swaps = []
    pi_orig = local_first_returns(cur, parikh)
    assert all(is_single_cycle(p) for p in pi_orig)

    while True:
        cycs = cycle_decomposition(cur)
        if len(cycs) <= 1:
            break
        node_cid = {}
        for cid, cyc in enumerate(cycs):
            for x in cyc:
                node_cid[x] = cid
        # Find smallest j with node_cid[j] != node_cid[j+1]
        found = None
        for j in range(n - 1):
            if node_cid[j] != node_cid[j + 1]:
                found = j
                break
        assert found is not None
        # Apply (found found+1) o cur
        cur = [found + 1 if v == found else (found if v == found + 1 else v) for v in cur]
        swaps.append(found)
        # Verify stays in G(parikh) and preserves Phi
        _ = bwt_from_fl(cur, parikh)
        assert local_first_returns(cur, parikh) == pi_orig

    assert is_single_cycle(cur)
    return tuple(cur), swaps


def test_merge_algorithm():
    print("\n=== 2. Verify Universal Multi-to-Single Merge Algorithm ===")
    merged_total = 0
    for parikh in [
        (2, 2, 1), (3, 2, 1), (3, 3, 1), (4, 2, 1), (3, 1, 3), (1, 3, 3),
        (2, 2, 2, 2), (3, 2, 2, 2), (3, 3, 2, 2), (3, 2, 3, 2),
    ]:
        k = len(parikh)
        count_multi = 0
        for L in all_words_with_parikh(parikh):
            _, sigma, _ = lf_and_fl_from_bwt(L, k)
            pis = local_first_returns(sigma, parikh)
            if all(is_single_cycle(p) for p in pis) and not is_single_cycle(sigma):
                count_multi += 1
                m = len(cycle_decomposition(sigma))
                sig_star, swaps = merge_multi_to_single(sigma, parikh)
                assert len(swaps) == m - 1
                merged_total += 1
        print(f"  parikh={parikh}: constructively merged {count_multi} multi-necklace single-cycle realisations")
    print(f"Total merged cleanly: {merged_total} (0 failures)")


def inspect_k3_fibre_spectra(max_n: int = 9):
    print(f"\n=== 3. Ternary (k=3) eBWT Fibre Cycle-Count Spectra for n <= {max_n} ===")
    total_fibres = 0
    multi_cycle_count_fibres = 0
    gapped_spectra = []
    same_cyc_dist_counter = Counter()
    max_spectrum_span = 0
    max_span_example = None
    no_fix_varying_c = []

    for n in range(3, max_n + 1):
        for n0 in range(1, n):
            for n1 in range(1, n - n0):
                n2 = n - n0 - n1
                if n2 < 1:
                    continue
                parikh = (n0, n1, n2)
                fibres = defaultdict(list)
                for L in all_words_with_parikh(parikh):
                    _, sigma, _ = lf_and_fl_from_bwt(L, 3)
                    pis = local_first_returns(sigma, parikh)
                    c = len(cycle_decomposition(sigma))
                    fibres[pis].append((c, sigma, L))

                for pis, items in fibres.items():
                    total_fibres += 1
                    c_set = sorted({c for c, _, _ in items})
                    if len(c_set) > 1:
                        multi_cycle_count_fibres += 1
                        span = c_set[-1] - c_set[0]
                        if span > max_spectrum_span:
                            max_spectrum_span = span
                            max_span_example = (parikh, pis, c_set, len(items))
                        # Check contiguity
                        if c_set != list(range(c_set[0], c_set[-1] + 1)):
                            gapped_spectra.append((parikh, pis, c_set, items))
                        # Check if NO fixed points in ANY pi_c
                        if all(all(i != v for i, v in enumerate(p)) for p in pis):
                            no_fix_varying_c.append((parikh, pis, c_set, items))

    print(f"Total ternary fibres (all n_c>=1, n<={max_n}): {total_fibres}")
    print(f"Fibres with >=2 distinct global cycle counts: {multi_cycle_count_fibres}")
    print(f"Fibres with GAPPED (non-contiguous) cycle-count spectrum: {len(gapped_spectra)}")
    for ex in gapped_spectra[:5]:
        parikh, pis, c_set, items = ex
        print(f"  GAPPED SPECTRUM! parikh={parikh}, pis={pis}, c_set={c_set}")
        for c, sig, L in items[:6]:
            print(f"    c={c}, necks={necklaces_from_fl(sig, parikh)}, L={''.join(map(str, L))}")

    print(f"Fibres with NO fixed points in ANY pi_c yet varying c(sigma): {len(no_fix_varying_c)}")
    for ex in no_fix_varying_c[:5]:
        parikh, pis, c_set, items = ex
        print(f"  NO-FIX VARYING C! parikh={parikh}, pis={pis}, c_set={c_set}")
        for c, sig, L in items[:6]:
            print(f"    c={c}, necks={necklaces_from_fl(sig, parikh)}, L={''.join(map(str, L))}")

    print(f"Max spectrum span: {max_spectrum_span} at {max_span_example}")


def inspect_fibre_swap_distances():
    print("\n=== 4. BWT-Swap Distance Within Same-Cycle-Count Ternary Fibres (2,2,2) and (3,2,2) ===")
    for parikh in [(2, 2, 2), (3, 2, 2), (2, 3, 2)]:
        k = len(parikh)
        words = list(all_words_with_parikh(parikh))
        # Build swap graph
        adj = {L: [] for L in words}
        word_info = {}
        for L in words:
            _, sigma, _ = lf_and_fl_from_bwt(L, k)
            pis = local_first_returns(sigma, parikh)
            c = len(cycle_decomposition(sigma))
            word_info[L] = (pis, c, sigma)
            for j in range(len(L) - 1):
                if L[j] != L[j + 1]:
                    Lp = list(L)
                    Lp[j], Lp[j + 1] = Lp[j + 1], Lp[j]
                    adj[L].append((tuple(Lp), j))

        # Group by (pis, c=1)
        by_pi_single = defaultdict(list)
        for L, (pis, c, _) in word_info.items():
            if c == 1:
                by_pi_single[pis].append(L)

        for pis, L_list in sorted(by_pi_single.items()):
            if len(L_list) < 2:
                continue
            # Compute pairwise BFS distance in full swap graph
            min_d = 999
            dist_hist = Counter()
            sample_d2 = None
            for src in L_list:
                dist = {src: 0}
                parent = {}
                q = deque([src])
                while q:
                    u = q.popleft()
                    if dist[u] >= 4:
                        continue
                    for v, j in adj[u]:
                        if v not in dist:
                            dist[v] = dist[u] + 1
                            parent[v] = (u, j)
                            q.append(v)
                for dst in L_list:
                    if dst <= src:
                        continue
                    d = dist.get(dst, -1)
                    dist_hist[d] += 1
                    if 0 < d < min_d:
                        min_d = d
                    if d == 2 and sample_d2 is None:
                        mid, j2 = parent[dst]
                        _, j1 = parent[mid]
                        sample_d2 = (src, j1, mid, j2, dst)
            print(f"  parikh={parikh}, pis={pis}, #primitive={len(L_list)}, min_dist={min_d}, hist={dict(sorted(dist_hist.items()))}")
            if sample_d2:
                src, j1, mid, j2, dst = sample_d2
                _, c_mid, sig_mid = word_info[mid]
                pi_mid, _, _ = word_info[mid]
                print(f"    sample dist-2 path: {''.join(map(str,src))} --(j={j1})--> {''.join(map(str,mid))} (c={c_mid}, pi={pi_mid}) --(j={j2})--> {''.join(map(str,dst))}")


def analyze_33_swap_graph():
    print("\n=== 5. Complete 20-Vertex BWT Swap Graph of G(3, 3) ===")
    parikh = (3, 3)
    words = sorted(all_words_with_parikh(parikh))
    print(f"Total vertices in G(3, 3): {len(words)}")
    for L in words:
        _, sigma, _ = lf_and_fl_from_bwt(L, 2)
        pi0, pi1 = local_first_returns(sigma, parikh)
        s = sum(1 for i in range(3) if sigma[i] >= 3)
        c = len(cycle_decomposition(sigma))
        necks = necklaces_from_fl(sigma, parikh)
        necks_str = ",".join("".join("ab"[x] for x in w) for w in necks)
        L_str = "".join("ab"[x] for x in L)
        L_split = L_str[:3] + "|" + L_str[3:]
        tag = "PRIMITIVE" if c == 1 else f"c={c}"
        if L_str == "bbabaa":
            tag += "  <-- UNIQUE s=2 CANDIDATE FOR ((0 2 1),(0 1 2))"
        print(f"  L={L_split}  s={s}  {tag:10s}  pi_a={pi0}  pi_b={pi1}  necks=[{necks_str}]")

    # Show exact neighbors of sigma^(2) = bbabaa
    L0 = (1, 1, 0, 1, 0, 0)
    _, sig0, _ = lf_and_fl_from_bwt(L0, 2)
    print("\nNeighbors of L0 = bba|baa (sigma^(2) = (0 2 5 3)(1 4)):")
    for j in range(5):
        if L0[j] != L0[j + 1]:
            Lp = list(L0)
            Lp[j], Lp[j + 1] = Lp[j + 1], Lp[j]
            _, sigp, _ = lf_and_fl_from_bwt(Lp, 2)
            pi0, pi1 = local_first_returns(sigp, parikh)
            necks = necklaces_from_fl(sigp, parikh)
            necks_str = ",".join("".join("ab"[x] for x in w) for w in necks)
            Lp_str = "".join("ab"[x] for x in Lp)
            print(f"  swap j={j} ({'boundary' if j==2 else 'intra-B_a' if j<2 else 'intra-B_b'}): -> {Lp_str[:3]}|{Lp_str[3:]}  c={len(cycle_decomposition(sigp))}  pi_a={pi0}  pi_b={pi1}  necks=[{necks_str}]")


if __name__ == "__main__":
    check_fibre_preserving_iff()
    test_merge_algorithm()
    inspect_k3_fibre_spectra(9)
    inspect_fibre_swap_distances()
    analyze_33_swap_graph()
