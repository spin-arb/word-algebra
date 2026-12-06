#!/usr/bin/env python3
"""
Master reproducible verification suite for investigation:
  transformations-and-realisations--ebwt-multi-necklace-first-return

Verifies all boundary cases, proved laws, exact reference algorithms, and
constructive witnesses documented in:
  - library/laws/ebwt-multi-necklace-first-return.md
  - library/constructions/ebwt-swap-surgery.md
"""

from __future__ import annotations

from collections import defaultdict
from itertools import product
from math import comb

from ebwt_first_return import (
    apply_bwt_swap,
    binary_descent_margin,
    binary_fibre_closed_form,
    bwt_from_fl,
    construct_binary_candidate,
    cycle_decomposition,
    cycle_supports,
    ebwt_from_necklaces,
    is_single_cycle,
    lf_and_fl_from_bwt,
    local_first_returns,
    merge_multi_to_single,
    necklaces_from_fl,
    swap_surgery_predict,
)
from run_experiments import all_words_with_parikh


def verify_boundary_cases():
    # n = 0
    for k in (0, 1, 2, 3):
        lf, sig, parikh = lf_and_fl_from_bwt((), k)
        assert lf == () and sig == () and parikh == (0,) * k
        assert bwt_from_fl(sig, parikh) == ()
        assert necklaces_from_fl(sig, parikh) == ()
        assert ebwt_from_necklaces(()) == ()
        assert local_first_returns(sig, parikh) == ((),) * k

    # k = 1, n = 1..6
    for n in range(1, 7):
        L = (0,) * n
        _, sig, parikh = lf_and_fl_from_bwt(L, 1)
        assert sig == tuple(range(n))
        assert necklaces_from_fl(sig, parikh) == ((0,),) * n
        assert ebwt_from_necklaces(((0,),) * n) == L
        assert local_first_returns(sig, parikh) == (tuple(range(n)),)

    # Binary with one empty block: (n0, 0) and (0, n1)
    for m in range(0, 6):
        assert binary_fibre_closed_form(tuple(range(m)), ()) == [(0, tuple(range(m)))]
        assert binary_fibre_closed_form((), tuple(range(m))) == [(0, tuple(range(m)))]

    # Binary (1, 1): unique pair (id_1, id_1) has fibre size min(1,1)+1 = 2
    f11 = binary_fibre_closed_form((0,), (0,))
    assert len(f11) == 2
    assert f11 == [(0, (0, 1)), (1, (1, 0))]
    print("[PASS] Boundary cases (n=0, k=1, empty blocks, (1,1))")


def verify_binary_laws(max_n: int = 14):
    total_words = 0
    total_pairs = 0
    non_singleton_count = 0

    for n in range(0, max_n + 1):
        for n0 in range(0, n + 1):
            n1 = n - n0
            parikh = (n0, n1)
            id_pair = (tuple(range(n0)), tuple(range(n1)))
            fibres = defaultdict(list)

            for L in all_words_with_parikh(parikh):
                total_words += 1
                _, sig, p = lf_and_fl_from_bwt(L, 2)
                assert p == parikh
                assert bwt_from_fl(sig, parikh) == L
                if n <= 9:
                    assert ebwt_from_necklaces(necklaces_from_fl(sig, parikh)) == L

                # Fixed-point prefix/suffix rigidity
                fix0 = [i for i in range(n0) if sig[i] == i]
                fix1 = [j for j in range(n0, n) if sig[j] == j]
                assert fix0 == list(range(len(fix0)))
                assert fix1 == list(range(n - len(fix1), n))
                for i in range(len(fix0), n0):
                    assert sig[i] > i
                for j in range(n0, n - len(fix1)):
                    assert sig[j] < j

                pi0, pi1 = local_first_returns(sig, parikh)
                s = sum(1 for i in range(n0) if sig[i] >= n0)
                assert s >= binary_descent_margin(pi0, pi1)
                assert construct_binary_candidate(pi0, pi1, s) == sig
                fibres[(pi0, pi1)].append((s, len(cycle_decomposition(sig)), sig))

            # Exact image cardinality: comb(n, n0) - min(n0, n1)
            expected_image = comb(n, n0) - min(n0, n1)
            assert len(fibres) == expected_image
            total_pairs += len(fibres)

            # Almost-global injectivity & cycle-stratified strict injectivity
            for pair, items in fibres.items():
                cf = binary_fibre_closed_form(pair[0], pair[1])
                assert sorted((s, sig) for s, _, sig in items) == cf
                c_vals = [c for _, c, _ in items]
                assert len(c_vals) == len(set(c_vals)), "Cycle-stratified injectivity failed"
                if pair == id_pair:
                    assert len(items) == min(n0, n1) + 1
                    assert sorted(c_vals) == list(range(n - min(n0, n1), n + 1))
                    if len(items) > 1:
                        non_singleton_count += 1
                else:
                    assert len(items) == 1

    assert total_words == (1 << (max_n + 1)) - 1
    assert non_singleton_count == comb(max_n, 2)
    print(
        f"[PASS] Binary eBWT laws (n <= {max_n}): {total_words} words, "
        f"{total_pairs} realised pairs, {non_singleton_count} non-singleton fibres (all = identity pair)"
    )


def verify_swap_surgery_and_iff():
    total = 0
    fp_merges = 0
    fp_splits = 0
    for k, max_n in [(2, 11), (3, 8), (4, 6)]:
        for n in range(2, max_n + 1):
            for L in product(range(k), repeat=n):
                _, sig, parikh = lf_and_fl_from_bwt(L, k)
                pi_orig = local_first_returns(sig, parikh)
                cs = cycle_supports(sig, parikh)
                node_cyc = {x: (cid, supp) for cid, (cyc, supp) in enumerate(cs) for x in cyc}
                boundaries = set()
                acc = 0
                for nc in parikh[:-1]:
                    acc += nc
                    boundaries.add(acc)

                for j in range(n - 1):
                    if L[j] == L[j + 1]:
                        continue
                    total += 1
                    sig_p = apply_bwt_swap(sig, parikh, j)
                    pi_p = local_first_returns(sig_p, parikh)
                    assert swap_surgery_predict(sig, parikh, j) == pi_p

                    is_boundary = (j + 1) in boundaries
                    c1, s1 = node_cyc[j]
                    c2, s2 = node_cyc[j + 1]
                    if c1 != c2:
                        disj = s1.isdisjoint(s2)
                        is_merge = True
                    else:
                        cs_p = cycle_supports(sig_p, parikh)
                        node_cyc_p = {x: (cid, supp) for cid, (cyc, supp) in enumerate(cs_p) for x in cyc}
                        _, s1p = node_cyc_p[j]
                        _, s2p = node_cyc_p[j + 1]
                        disj = s1p.isdisjoint(s2p)
                        is_merge = False

                    assert (pi_p == pi_orig) == (is_boundary and disj)
                    if pi_p == pi_orig:
                        if is_merge:
                            fp_merges += 1
                        else:
                            fp_splits += 1

    print(
        f"[PASS] BWT Swap Surgery & Fibre-Preserving IFF Theorem: "
        f"{total} swaps verified (0 mismatches; {fp_merges} merges, {fp_splits} splits)"
    )


def verify_universal_merge_and_witnesses():
    # 1. Universal multi-to-single merge on k=3 (min=1) and k=4 (all>=2)
    merged = 0
    for parikh in [(2, 2, 1), (3, 3, 1), (3, 1, 3), (2, 2, 2, 2), (3, 2, 2, 2), (3, 3, 2, 2)]:
        k = len(parikh)
        for L in all_words_with_parikh(parikh):
            _, sig, _ = lf_and_fl_from_bwt(L, k)
            pis = local_first_returns(sig, parikh)
            if all(is_single_cycle(p) for p in pis) and not is_single_cycle(sig):
                m = len(cycle_decomposition(sig))
                sig_star, swaps = merge_multi_to_single(sig, parikh)
                assert len(swaps) == m - 1
                assert is_single_cycle(sig_star)
                assert local_first_returns(sig_star, parikh) == pis
                merged += 1
    print(f"[PASS] Universal Multi-to-Single Merge: {merged} multi-necklace single-cycle realisations merged")

    # 2. Disjoint-alphabet interleaved composition witness: {0,2} U {1,3}
    # Use w02 = 000222 (a^3 c^3 on {0,2}) and w13 = 113133 (on {1,3})
    L_comp = ebwt_from_necklaces([(0, 0, 0, 2, 2, 2), (1, 1, 3, 1, 3, 3)])
    _, sig_comp, p_comp = lf_and_fl_from_bwt(L_comp, 4)
    assert p_comp == (3, 3, 3, 3) and len(cycle_decomposition(sig_comp)) == 2
    pis_comp = local_first_returns(sig_comp, p_comp)
    assert all(is_single_cycle(p) for p in pis_comp)
    sig_merged, swaps_comp = merge_multi_to_single(sig_comp, p_comp)
    assert len(swaps_comp) == 1 and is_single_cycle(sig_merged)
    assert local_first_returns(sig_merged, p_comp) == pis_comp
    print(
        f"[PASS] Interleaved disjoint-alphabet merge witness on (3,3,3,3): "
        f"swap j={swaps_comp[0]}, merged necklace={''.join('abcd'[x] for x in necklaces_from_fl(sig_merged, p_comp)[0])}"
    )

    # 3. Gapped spectrum {3, 5} at (4, 4, 1) and (1, 4, 4)
    target_441 = ((0, 1, 3, 2), (0, 1, 3, 2), (0,))
    c_counts_441 = set()
    for L in all_words_with_parikh((4, 4, 1)):
        _, sig, _ = lf_and_fl_from_bwt(L, 3)
        if local_first_returns(sig, (4, 4, 1)) == target_441:
            c_counts_441.add(len(cycle_decomposition(sig)))
    assert c_counts_441 == {3, 5}
    # Also confirm binary (4,4) pair ((0,1,3,2), (0,1,3,2)) is UNREALISABLE
    assert binary_fibre_closed_form((0, 1, 3, 2), (0, 1, 3, 2)) == []

    target_144 = ((0,), (1, 0, 2, 3), (1, 0, 2, 3))
    c_counts_144 = set()
    for L in all_words_with_parikh((1, 4, 4)):
        _, sig, _ = lf_and_fl_from_bwt(L, 3)
        if local_first_returns(sig, (1, 4, 4)) == target_144:
            c_counts_144.add(len(cycle_decomposition(sig)))
    assert c_counts_144 == {3, 5}
    print("[PASS] Gapped cycle-count spectrum {3, 5} verified at (4,4,1) and (1,4,4); binary (4,4) unrealisable")

    # 4. Minimal fixed-point-free varying-c witness at (4, 4, 4) & 3-swap triangle surgery
    target_444 = ((2, 3, 0, 1), (1, 0, 3, 2), (2, 3, 0, 1))
    L_tri = (1, 2, 0, 0, 1, 0, 2, 1, 2, 2, 0, 1)
    _, sig_tri, _ = lf_and_fl_from_bwt(L_tri, 3)
    assert len(cycle_decomposition(sig_tri)) == 3
    assert local_first_returns(sig_tri, (4, 4, 4)) == target_444
    s1 = apply_bwt_swap(sig_tri, (4, 4, 4), 0)
    s2 = apply_bwt_swap(s1, (4, 4, 4), 5)
    s3 = apply_bwt_swap(s2, (4, 4, 4), 10)
    assert len(cycle_decomposition(s1)) == 2 and local_first_returns(s1, (4, 4, 4)) != target_444
    assert len(cycle_decomposition(s2)) == 1 and local_first_returns(s2, (4, 4, 4)) != target_444
    assert len(cycle_decomposition(s3)) == 2 and local_first_returns(s3, (4, 4, 4)) == target_444
    assert necklaces_from_fl(s3, (4, 4, 4)) == ((0, 0, 1, 1, 2, 2), (0, 0, 2, 2, 1, 1))
    print("[PASS] Minimal fixed-point-free varying-c witness & 3-swap triangle surgery at (4,4,4)")

    # 5. Motivating (3, 3) obstruction surgery certificate
    pi_a, pi_b = (2, 0, 1), (1, 2, 0)  # (0 2 1) and (0 1 2)
    assert binary_descent_margin(pi_a, pi_b) == 2
    assert binary_fibre_closed_form(pi_a, pi_b) == []
    cand2 = construct_binary_candidate(pi_a, pi_b, 2)
    assert cand2 == (2, 4, 5, 0, 1, 3)
    assert bwt_from_fl(cand2, (3, 3)) == (1, 1, 0, 1, 0, 0)  # bba|baa
    assert local_first_returns(cand2, (3, 3)) == ((2, 1, 0), (2, 1, 0))
    # Verify all 3 valid swaps from cand2
    sw1 = apply_bwt_swap(cand2, (3, 3), 1)
    sw2 = apply_bwt_swap(cand2, (3, 3), 2)
    sw3 = apply_bwt_swap(cand2, (3, 3), 3)
    assert local_first_returns(sw1, (3, 3)) == ((1, 2, 0), (1, 2, 0))
    assert local_first_returns(sw2, (3, 3)) == ((0, 1, 2), (0, 1, 2))
    assert local_first_returns(sw3, (3, 3)) == ((2, 0, 1), (2, 0, 1))
    # Check the other 3 single-cycle pairs of (3,3) ARE uniquely realised
    for pa, pb, expected_neck in [
        ((1, 2, 0), (2, 0, 1), (0, 0, 0, 1, 1, 1)),
        ((1, 2, 0), (1, 2, 0), (0, 0, 1, 0, 1, 1)),
        ((2, 0, 1), (2, 0, 1), (0, 0, 1, 1, 0, 1)),
    ]:
        sols = binary_fibre_closed_form(pa, pb)
        assert len(sols) == 1
        assert necklaces_from_fl(sols[0][1], (3, 3)) == (expected_neck,)
    print("[PASS] (3,3) obstruction closed-form & swap-surgery certificate verified")


if __name__ == "__main__":
    verify_boundary_cases()
    verify_binary_laws(14)
    verify_swap_surgery_and_iff()
    verify_universal_merge_and_witnesses()
    print("\nALL VERIFICATIONS PASSED.")
