#!/usr/bin/env python3
"""
Exhaustive experiments testing hypotheses H1, H2, H3, H4 within the frozen budget.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, product
from typing import Dict, List, Tuple

from ebwt_first_return import (
    binary_descent_margin,
    binary_fibre_closed_form,
    bwt_from_fl,
    construct_binary_candidate,
    cycle_decomposition,
    ebwt_from_necklaces,
    is_single_cycle,
    lf_and_fl_from_bwt,
    local_first_returns,
    necklaces_from_fl,
    swap_surgery_predict,
)


def all_words_with_parikh(parikh: Tuple[int, ...]):
    """Generate all words over {0..k-1} with exact Parikh vector."""
    n = sum(parikh)
    k = len(parikh)
    if k == 0:
        yield ()
        return
    if k == 1:
        yield (0,) * parikh[0]
        return

    # Recursive placement by choosing positions for letter c
    def rec(c: int, avail: List[int], buf: List[int]):
        if c == k - 1:
            for pos in avail:
                buf[pos] = c
            yield tuple(buf)
            return
        nc = parikh[c]
        if nc == 0:
            yield from rec(c + 1, avail, buf)
            return
        for chosen in combinations(avail, nc):
            chosen_set = set(chosen)
            for pos in chosen:
                buf[pos] = c
            rest = [p for p in avail if p not in chosen_set]
            yield from rec(c + 1, rest, buf)

    yield from rec(0, list(range(n)), [-1] * n)


def test_h1_and_h3_binary(max_n: int = 14):
    print(f"=== TEST H1 & H3: Exhaustive binary eBWT for n <= {max_n} ===")
    total_words = 0
    total_pairs_realised = 0
    non_singleton_fibres = 0
    non_singleton_derangement_fibres = []
    non_singleton_single_cycle_fibres = []
    non_singleton_examples = []
    max_fibre_size = 0
    max_fibre_example = None

    for n in range(0, max_n + 1):
        for n0 in range(0, n + 1):
            n1 = n - n0
            parikh = (n0, n1)
            fibres: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], List[Tuple[int, Tuple[int, ...], Tuple[int, ...]]]] = defaultdict(list)

            for L in all_words_with_parikh(parikh):
                total_words += 1
                _, sigma, p = lf_and_fl_from_bwt(L, 2)
                assert p == parikh
                assert bwt_from_fl(sigma, parikh) == L

                # Verify eBWT round-trip on small n <= 10
                if n <= 10:
                    necks = necklaces_from_fl(sigma, parikh)
                    assert ebwt_from_necklaces(necks) == L

                pi0, pi1 = local_first_returns(sigma, parikh)
                # Compute run count s = |{i < n0 : sigma[i] >= n0}|
                s = sum(1 for i in range(n0) if sigma[i] >= n0)

                # Check H1: cycle decomposition & fixed-point rigidity
                cycs = cycle_decomposition(sigma)
                f0 = sum(1 for cyc in cycs if len(cyc) == 1 and cyc[0] < n0)
                f1 = sum(1 for cyc in cycs if len(cyc) == 1 and cyc[0] >= n0)
                m = sum(1 for cyc in cycs if len(cyc) >= 2)
                for cyc in cycs:
                    if len(cyc) >= 2:
                        has0 = any(x < n0 for x in cyc)
                        has1 = any(x >= n0 for x in cyc)
                        assert has0 and has1, f"Pure multi-element cycle {cyc}"
                c0 = len(cycle_decomposition(pi0))
                c1 = len(cycle_decomposition(pi1))
                fix0 = sum(1 for i, v in enumerate(pi0) if i == v)
                fix1 = sum(1 for i, v in enumerate(pi1) if i == v)
                assert f0 <= fix0 and f1 <= fix1
                assert c0 - f0 == m == c1 - f1
                assert len(cycs) == c0 + c1 - m

                # Check H3 closed-form candidate matches sigma
                assert s >= binary_descent_margin(pi0, pi1)
                cand = construct_binary_candidate(pi0, pi1, s)
                assert cand == sigma

                fibres[(pi0, pi1)].append((s, sigma, L))

            total_pairs_realised += len(fibres)
            for (pi0, pi1), items in fibres.items():
                # Verify closed-form binary fibre finder recovers EXACTLY items!
                cf = binary_fibre_closed_form(pi0, pi1)
                assert sorted((s, sig) for s, sig, _ in items) == cf

                if len(items) > max_fibre_size:
                    max_fibre_size = len(items)
                    max_fibre_example = (parikh, pi0, pi1, items)

                if len(items) > 1:
                    non_singleton_fibres += 1
                    fix0 = sum(1 for i, v in enumerate(pi0) if i == v)
                    fix1 = sum(1 for i, v in enumerate(pi1) if i == v)
                    if fix0 == 0 and fix1 == 0:
                        non_singleton_derangement_fibres.append((parikh, pi0, pi1, items))
                    if is_single_cycle(pi0) and is_single_cycle(pi1) and n0 >= 2 and n1 >= 2:
                        non_singleton_single_cycle_fibres.append((parikh, pi0, pi1, items))
                    if len(non_singleton_examples) < 15 and (fix0 == 0 or fix1 == 0 or (n0 >= 3 and n1 >= 3 and len(items) >= 2)):
                        non_singleton_examples.append((parikh, pi0, pi1, items))

    print(f"Total binary words checked (n <= {max_n}): {total_words}")
    print(f"Total realised (pi0, pi1) pairs: {total_pairs_realised}")
    print(f"Non-singleton fibres: {non_singleton_fibres}")
    print(f"Non-singleton fibres with NO fixed points in EITHER pi0 or pi1: {len(non_singleton_derangement_fibres)}")
    print(f"Non-singleton fibres with BOTH pi0, pi1 single cycles (n0,n1>=2): {len(non_singleton_single_cycle_fibres)}")
    print(f"Max binary fibre size: {max_fibre_size} at parikh={max_fibre_example[0]}, pi0={max_fibre_example[1]}, pi1={max_fibre_example[2]}")

    if non_singleton_derangement_fibres:
        print("\nSURPRISE! Derangement non-singleton fibres found! First 5:")
        for parikh, pi0, pi1, items in non_singleton_derangement_fibres[:5]:
            print(f"  parikh={parikh}, pi0={pi0}, pi1={pi1}:")
            for s, sig, L in items:
                print(f"    s={s}, c={len(cycle_decomposition(sig))}, necks={necklaces_from_fl(sig, parikh)}, L={''.join(map(str, L))}")

    if non_singleton_single_cycle_fibres:
        print("\nSURPRISE! Single-cycle binary non-singleton fibres found! First 5:")
        for parikh, pi0, pi1, items in non_singleton_single_cycle_fibres[:5]:
            print(f"  parikh={parikh}, pi0={pi0}, pi1={pi1}:")
            for s, sig, L in items:
                print(f"    s={s}, c={len(cycle_decomposition(sig))}, necks={necklaces_from_fl(sig, parikh)}, L={''.join(map(str, L))}")

    print("\nInspecting non-singleton fibres where at least one of pi0, pi1 is fixed-point-free (first 10):")
    shown = 0
    for n in range(2, min(max_n, 10) + 1):
        for n0 in range(1, n):
            n1 = n - n0
            parikh = (n0, n1)
            fibres = defaultdict(list)
            for L in all_words_with_parikh(parikh):
                _, sigma, _ = lf_and_fl_from_bwt(L, 2)
                pi = local_first_returns(sigma, parikh)
                s = sum(1 for i in range(n0) if sigma[i] >= n0)
                fibres[pi].append((s, sigma, L))
            for (pi0, pi1), items in fibres.items():
                if len(items) > 1:
                    fix0 = sum(1 for i, v in enumerate(pi0) if i == v)
                    fix1 = sum(1 for i, v in enumerate(pi1) if i == v)
                    # Check if cycle counts in items differ or can be equal!
                    cyc_counts = [len(cycle_decomposition(sig)) for _, sig, _ in items]
                    if len(set(cyc_counts)) != len(cyc_counts) or fix0 == 0 or fix1 == 0:
                        if shown < 10:
                            shown += 1
                            print(f"  parikh={parikh}, pi0={pi0} (fix={fix0}), pi1={pi1} (fix={fix1}), cyc_counts={cyc_counts}:")
                            for s, sig, L in items:
                                print(f"    s={s}, c={len(cycle_decomposition(sig))}, necks={necklaces_from_fl(sig, parikh)}")


def test_h2_separation():
    print("\n=== TEST H2: Single-cycle vs multi-necklace separation for k=3 (n<=9) and k=4 ===")
    # Part 1: k=3, all n_c >= 2, n <= 9
    k3_all_ge2_multi = 0
    k3_has_one_multi_only = []
    k3_has_one_both = 0
    for n in range(3, 10):
        for n0 in range(1, n):
            for n1 in range(1, n - n0):
                n2 = n - n0 - n1
                if n2 < 1:
                    continue
                parikh = (n0, n1, n2)
                by_pi = defaultdict(lambda: {"single": [], "multi": []})
                for L in all_words_with_parikh(parikh):
                    _, sigma, _ = lf_and_fl_from_bwt(L, 3)
                    pis = local_first_returns(sigma, parikh)
                    if all(is_single_cycle(p) for p in pis):
                        if is_single_cycle(sigma):
                            by_pi[pis]["single"].append((sigma, L))
                        else:
                            by_pi[pis]["multi"].append((sigma, L))
                for pis, d in by_pi.items():
                    if d["multi"]:
                        if min(parikh) >= 2:
                            k3_all_ge2_multi += 1
                        else:
                            if not d["single"]:
                                k3_has_one_multi_only.append((parikh, pis, d["multi"]))
                            else:
                                k3_has_one_both += 1

    print(f"k=3, all n_c>=2 (n<=9): single-cycle tuples with multi-necklace sigma = {k3_all_ge2_multi} (expected 0)")
    print(f"k=3, min(n_c)=1 (n<=9): single-cycle tuples with BOTH single & multi = {k3_has_one_both}")
    print(f"k=3, min(n_c)=1 (n<=9): single-cycle tuples with MULTI ONLY (no single necklace!) = {len(k3_has_one_multi_only)}")
    for parikh, pis, multis in k3_has_one_multi_only[:8]:
        sig, L = multis[0]
        print(f"  MULTI-ONLY k=3 witness: parikh={parikh}, pis={pis}, necks={necklaces_from_fl(sig, parikh)}, L={''.join(map(str, L))}")

    # Part 2: k=4, small Parikh vectors with all n_c >= 2
    for parikh in [(2, 2, 2, 2), (3, 2, 2, 2), (2, 3, 2, 2), (3, 3, 2, 2), (3, 2, 3, 2), (3, 2, 2, 3)]:
        by_pi = defaultdict(lambda: {"single": 0, "multi": 0, "multi_ex": None})
        total = 0
        for L in all_words_with_parikh(parikh):
            total += 1
            _, sigma, _ = lf_and_fl_from_bwt(L, 4)
            pis = local_first_returns(sigma, parikh)
            if all(is_single_cycle(p) for p in pis):
                if is_single_cycle(sigma):
                    by_pi[pis]["single"] += 1
                else:
                    by_pi[pis]["multi"] += 1
                    if by_pi[pis]["multi_ex"] is None:
                        by_pi[pis]["multi_ex"] = (sigma, L)
        multi_only = [(pis, d["multi_ex"]) for pis, d in by_pi.items() if d["multi"] > 0 and d["single"] == 0]
        both = sum(1 for d in by_pi.values() if d["multi"] > 0 and d["single"] > 0)
        single_only = sum(1 for d in by_pi.values() if d["multi"] == 0 and d["single"] > 0)
        print(f"k=4 parikh={parikh} ({total} words): total single-cycle tuples realised={len(by_pi)} (single-only={single_only}, both={both}, MULTI-ONLY={len(multi_only)})")
        for pis, (sig, L) in multi_only[:3]:
            print(f"  MULTI-ONLY k=4 witness: pis={pis}, necks={necklaces_from_fl(sig, parikh)}")


def test_h4_swap_surgery():
    print("\n=== TEST H4: Exhaustive verification of BWT adjacent-swap surgery calculus ===")
    total_swaps = 0
    intra_swaps = 0
    boundary_swaps = 0
    fibre_preserving_swaps = 0
    fibre_preserving_examples = []

    configs = [
        (2, 11),  # all binary words n <= 11
        (3, 8),   # all ternary words n <= 8
        (4, 6),   # all quaternary words n <= 6
    ]
    for k, max_n in configs:
        swaps_k = 0
        for n in range(2, max_n + 1):
            for L in product(range(k), repeat=n):
                _, sigma, parikh = lf_and_fl_from_bwt(L, k)
                pi_orig = local_first_returns(sigma, parikh)
                offsets = set()
                acc = 0
                for nc in parikh[:-1]:
                    acc += nc
                    offsets.add(acc)
                for j in range(n - 1):
                    if L[j] == L[j + 1]:
                        continue
                    total_swaps += 1
                    swaps_k += 1
                    is_boundary = (j + 1) in offsets
                    if is_boundary:
                        boundary_swaps += 1
                    else:
                        intra_swaps += 1

                    # Construct swapped L' and sigma'
                    Lp = list(L)
                    Lp[j], Lp[j + 1] = Lp[j + 1], Lp[j]
                    _, sigma_p, parikh_p = lf_and_fl_from_bwt(Lp, k)
                    assert parikh_p == parikh

                    # Verify sigma' == (j j+1) o sigma
                    sigma_composed = tuple(
                        (j + 1 if v == j else (j if v == j + 1 else v)) for v in sigma
                    )
                    assert sigma_p == sigma_composed

                    # Verify algebraic prediction matches exact local_first_returns(sigma')
                    pi_actual = local_first_returns(sigma_p, parikh)
                    pi_pred = swap_surgery_predict(sigma, parikh, j)
                    assert pi_actual == pi_pred, f"Surgery mismatch! L={L}, j={j}, actual={pi_actual}, pred={pi_pred}"

                    # Verify intra-block unconditional formula: pi'_c == (local_j  local_j+1) o pi_c
                    if not is_boundary:
                        # Find block c containing j and j+1
                        acc2 = 0
                        for c, nc in enumerate(parikh):
                            if acc2 <= j < acc2 + nc:
                                lj = j - acc2
                                expected_c = tuple(
                                    lj + 1 if v == lj else (lj if v == lj + 1 else v)
                                    for v in pi_orig[c]
                                )
                                assert pi_actual[c] == expected_c
                                break
                            acc2 += nc

                    if pi_actual == pi_orig:
                        fibre_preserving_swaps += 1
                        if len(fibre_preserving_examples) < 10 and n <= 6:
                            fibre_preserving_examples.append((k, parikh, L, j, is_boundary, pi_orig, necklaces_from_fl(sigma, parikh), necklaces_from_fl(sigma_p, parikh)))

        print(f"  k={k}, n<={max_n}: verified {swaps_k} valid adjacent swaps (0 mismatches)")

    print(f"Total swaps verified: {total_swaps} (intra-block: {intra_swaps}, boundary: {boundary_swaps})")
    print(f"Fibre-preserving single swaps (Phi(sigma') == Phi(sigma)): {fibre_preserving_swaps}")
    for ex in fibre_preserving_examples[:8]:
        k, parikh, L, j, is_b, pi_orig, n1, n2 = ex
        print(f"  fibre-preserving swap: k={k}, parikh={parikh}, L={''.join(map(str,L))}, j={j}, boundary={is_b}, necks {n1} -> {n2}, pi={pi_orig}")


if __name__ == "__main__":
    test_h1_and_h3_binary(14)
    test_h2_separation()
    test_h4_swap_surgery()
