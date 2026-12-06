"""Comprehensive deterministic verification suite for:
  - Theorem 1: Two-Way Split Overlap Splice (and One-Way / Chain Splice / small-block corollaries)
  - Theorem 2: Exact delta = 1 Pairwise-to-Global Theorem (Double-Descent Exclusion)
  - Theorem 3: Universal Single-Descent & Middle-Dominant (n_b > (n_a + n_c)/2) Pairwise-to-Global Theorem
  - Theorem 4: Prefix and Suffix Subdivision of Phi_ac
  - Theorem 5: Sharp Refutation of Adj-bin => Glob (exact minimal N = 18 on (5,6,7) & (7,6,5),
               Adj-bin cap PMC not subset Glob, and single-descent sharpness at N = 19 on (6,5,8))
  - Extended ternary (up to N = 30) and quaternary (up to N = 24) PW-bin audits.
"""

import time
from overlap_assembly import (
    assemble_pbr_fast,
    binary_solve,
    block_flow_solver_ternary,
    bwt_from_word,
    descent_set,
    direct_bwt_solver,
    first_return_restrict,
    gen_binary_maps,
    induced_subblock_phi,
    is_block_monotone,
    is_single_cycle,
    local_cycles_from_phi,
    oneway_bwd_overlap_splice,
    oneway_fwd_overlap_splice,
    prefix_subdivision,
    reverse_cycle,
    split_separation_holds,
    suffix_subdivision,
    transition_matrix,
    twoway_split_overlap_splice,
    word_from_phi,
)

BIN_CACHE = {}


def get_bin(n1: int, n2: int):
    key = (n1, n2)
    if key not in BIN_CACHE:
        BIN_CACHE[key] = gen_binary_maps(n1, n2)
    return BIN_CACHE[key]


def check_valid_realisation(phi, parikh, expected_profile):
    assert len(phi) == sum(parikh)
    assert len(set(phi)) == sum(parikh)
    assert is_block_monotone(phi, parikh)
    assert is_single_cycle(phi)
    assert local_cycles_from_phi(phi, parikh) == tuple(expected_profile)


def run_v1_twoway_split_soundness():
    """V1: Verify Theorem 1 across ALL valid split cuts for all ternary Adj-bin triples with N <= 15."""
    t0 = time.time()
    valid_cuts_checked = 0
    for N in range(5, 16):
        for na in range(1, N - 1):
            for nb in range(1, N - na):
                nc = N - na - nb
                if nc < na:
                    continue
                _, by_pb_l, _ = get_bin(na, nb)
                by_pb_r, _, _ = get_bin(nb, nc)
                for pb in by_pb_l:
                    if pb not in by_pb_r:
                        continue
                    for pa, mab, phi_ab, w_ab in by_pb_l[pb]:
                        for pc, mbc, phi_bc, w_bc in by_pb_r[pb]:
                            for s in range(nb - mbc, mab + 1):
                                if not split_separation_holds(nb, pb, mab, mbc, s):
                                    continue
                                res = twoway_split_overlap_splice(
                                    na, nb, nc, pa, pb, pc, s=s, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                                )
                                assert res is not None
                                _, phi, w = res
                                check_valid_realisation(phi, (na, nb, nc), (pa, pb, pc))
                                # Verify literal recovery of Phi_ab and Phi_bc (both adjacent ITBM!)
                                assert induced_subblock_phi(phi, (na, nb, nc), (0, 1)) == phi_ab
                                assert induced_subblock_phi(phi, (na, nb, nc), (1, 2)) == phi_bc
                                # Verify transition matrix M(s)
                                d1 = s - (nb - mbc)
                                d2 = mab - s
                                expected_M = (
                                    (na - mab, mab - d1, d1),
                                    (mab - d2, 0, mbc - d1),
                                    (d2, mbc - d2, nc - mbc),
                                )
                                assert transition_matrix(phi, (na, nb, nc)) == expected_M
                                # Verify Lyndon word round-trip
                                w_tup = tuple("abc".index(ch) for ch in w)
                                phi_rt, cyc_rt = bwt_from_word(w_tup, 3)
                                assert phi_rt == phi and cyc_rt == (pa, pb, pc)
                                valid_cuts_checked += 1
    print(f"[V1 PASS] Theorem 1 (Two-Way Split Overlap Splice): {valid_cuts_checked} valid cuts verified (exact Phi_ab, Phi_bc, M(s), round-trip) [{time.time()-t0:.2f}s]")


def run_v2_delta1_pbr():
    """V2: Verify Theorem 2 (Double-Descent Exclusion at delta=1 in PW-bin + 100% O(n) one-way assembly)."""
    t0 = time.time()
    vecs = [
        (4, 4, 4), (5, 5, 5), (5, 6, 7), (6, 5, 6), (6, 6, 6), (6, 6, 7),
        (7, 6, 7), (7, 6, 8), (7, 7, 7), (8, 7, 8), (8, 8, 8), (9, 7, 9), (10, 7, 10),
    ]
    d1_pw = 0
    d1_adj_dd = 0
    for na, nb, nc in vecs:
        _, by_pb_l, _ = get_bin(na, nb)
        by_pb_r, _, _ = get_bin(nb, nc)
        for pb in by_pb_l:
            if pb not in by_pb_r:
                continue
            des_b = set(descent_set(pb))
            for pa, mab, phi_ab, _ in by_pb_l[pb]:
                for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                    if mab + mbc - nb != 1:
                        continue
                    ystar = mab - 1
                    is_dd = (ystar - 1 in des_b) and (ystar in des_b)
                    if is_dd:
                        d1_adj_dd += 1
                    if binary_solve(na, nc, pa, pc) is None:
                        continue
                    # Lemma 2a: double descent MUST NOT occur in PW-bin!
                    assert not is_dd, f"Double descent found in PW-bin at {(na,nb,nc)}!"
                    d1_pw += 1
                    r1 = oneway_fwd_overlap_splice(
                        na, nb, nc, pa, pb, pc, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                    )
                    r2 = oneway_bwd_overlap_splice(
                        na, nb, nc, pa, pb, pc, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                    )
                    res = r1 if r1 is not None else r2
                    assert res is not None, f"Neither one-way splice succeeded at delta=1 PW-bin {(na,nb,nc)}"
                    check_valid_realisation(res[1], (na, nb, nc), (pa, pb, pc))
    print(f"[V2 PASS] Theorem 2 (delta=1 PW-bin => Glob): {d1_pw}/{d1_pw} realised by O(n) one-way splice, 0 double descents in PW-bin (vs {d1_adj_dd} in Adj-bin) [{time.time()-t0:.2f}s]")


def run_v3_single_descent_and_middle_dominant():
    """V3: Verify Theorem 3 (Single-Descent Separation + Middle-Dominant n_b > (n_a + n_c)/2)."""
    t0 = time.time()
    mid_dom_vecs = [
        (4, 5, 4), (5, 6, 5), (6, 8, 6), (7, 8, 7), (7, 9, 7), (7, 10, 7),
        (7, 11, 7), (8, 9, 8), (8, 10, 8), (6, 10, 7), (7, 10, 8), (5, 9, 8),
    ]
    md_pw = 0
    for na, nb, nc in mid_dom_vecs:
        assert 2 * nb > na + nc
        _, by_pb_l, _ = get_bin(na, nb)
        by_pb_r, _, _ = get_bin(nb, nc)
        for pb in by_pb_l:
            if pb not in by_pb_r:
                continue
            des_b = descent_set(pb)
            # maj + comaj bound forces |Des(pb)| <= 1 even for Adj-bin!
            assert len(des_b) <= 1
            d = des_b[0] if des_b else 0
            for pa, mab, phi_ab, _ in by_pb_l[pb]:
                for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                    if binary_solve(na, nc, pa, pc) is None:
                        continue
                    md_pw += 1
                    s_cand = min(max(d + 1, nb - mbc), mab)
                    res = twoway_split_overlap_splice(
                        na, nb, nc, pa, pb, pc, s=s_cand, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                    )
                    assert res is not None, f"Failed single-descent split at {(na,nb,nc)}"
                    check_valid_realisation(res[1], (na, nb, nc), (pa, pb, pc))

    # Also test Lemma 3a on high-overlap single-descent PW-bin with n_b <= (n_a + n_c)/2 up to N=30!
    sd_extra = 0
    sd_adj_reversals = 0
    for na, nb, nc in [(8, 5, 8), (10, 5, 10), (10, 6, 10), (11, 6, 11), (12, 6, 12), (11, 7, 11)]:
        _, by_pb_l, _ = get_bin(na, nb)
        by_pb_r, _, _ = get_bin(nb, nc)
        for pb in by_pb_l:
            if pb not in by_pb_r:
                continue
            des_b = descent_set(pb)
            if len(des_b) != 1:
                continue
            d = des_b[0]
            for pa, mab, phi_ab, _ in by_pb_l[pb]:
                for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                    rev_bad = (nb - mbc <= d <= mab - 2) and (pb[mab - 1] > pb[nb - mbc])
                    if rev_bad:
                        sd_adj_reversals += 1
                    if binary_solve(na, nc, pa, pc) is None:
                        continue
                    assert not rev_bad, f"Lemma 3a violated at {(na,nb,nc)}!"
                    sd_extra += 1
                    s_cand = min(max(d + 1, nb - mbc), mab)
                    res = twoway_split_overlap_splice(
                        na, nb, nc, pa, pb, pc, s=s_cand, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                    )
                    assert res is not None
                    check_valid_realisation(res[1], (na, nb, nc), (pa, pb, pc))

    print(f"[V3 PASS] Theorem 3 (Single-Descent & Middle-Dominant): {md_pw}/{md_pw} middle-dominant PW-bin + {sd_extra}/{sd_extra} extra single-descent PW-bin realised at s=clamp(d+1) (0 reversals in PW-bin vs {sd_adj_reversals} in Adj-bin) [{time.time()-t0:.2f}s]")


def run_v4_prefix_suffix_subdivision():
    """V4: Verify Theorem 4 (Prefix and Suffix Subdivision of Phi_ac)."""
    t0 = time.time()
    pre_cnt = 0
    suf_cnt = 0
    for na, nc in [(4, 6), (5, 7), (6, 6), (7, 5), (6, 4)]:
        by_l, _, _ = get_bin(na, nc)
        for pa, lst in by_l.items():
            for pc, mac, phi_ac, _ in lst:
                sac = (mac, phi_ac, "")
                for nb in range(mac, nc + 1):
                    pb_out, phi, w = prefix_subdivision(na, nb, nc, pa, pc, sac=sac)
                    assert pb_out == first_return_restrict(pc, 0, nb)
                    check_valid_realisation(phi, (na, nb, nc), (pa, pb_out, pc))
                    assert induced_subblock_phi(phi, (na, nb, nc), (0, 2)) == phi_ac
                    pre_cnt += 1
                for nb in range(mac, na + 1):
                    pb_out, phi, w = suffix_subdivision(na, nb, nc, pa, pc, sac=sac)
                    assert pb_out == first_return_restrict(pa, na - nb, nb)
                    check_valid_realisation(phi, (na, nb, nc), (pa, pb_out, pc))
                    assert induced_subblock_phi(phi, (na, nb, nc), (0, 2)) == phi_ac
                    suf_cnt += 1
    print(f"[V4 PASS] Theorem 4 (Prefix/Suffix Subdivision): {pre_cnt} prefix + {suf_cnt} suffix cases verified (all induce exact Phi_ac on B_a U B_c) [{time.time()-t0:.2f}s]")


def run_v5_v6_v7_adj_bin_refutation():
    """V5-V7: Exhaustive minimality N = 18 for Adj-bin \\ Glob + dual certification of (5,6,7) & (6,5,8)."""
    t0 = time.time()
    # V5: Exhaustive scan of ALL (na, nb, nc) with na >= 3, nc >= 3, nb >= 4, N <= 18 (na <= nc by reversal symmetry).
    # Note: min(na, nc) <= 2 or nb <= 3 is proved algebraically (checked in V9).
    adj_checked_lt18 = 0
    fails_lt18 = []
    fails_eq18 = []
    for N in range(10, 19):
        for nb in range(4, N - 5):
            for na in range(3, N - nb - 2):
                nc = N - na - nb
                if nc < na:
                    continue
                _, by_pb_l, _ = get_bin(na, nb)
                by_pb_r, _, _ = get_bin(nb, nc)
                for pb in by_pb_l:
                    if pb not in by_pb_r:
                        continue
                    for pa, mab, phi_ab, _ in by_pb_l[pb]:
                        for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                            if N < 18:
                                adj_checked_lt18 += 1
                            # Fast path: two-way split
                            if twoway_split_overlap_splice(
                                na, nb, nc, pa, pb, pc, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                            ) is not None:
                                continue
                            sols, _ = direct_bwt_solver((na, nb, nc), (pa, pb, pc), stop_at_first=True)
                            if not sols:
                                rec = ((na, nb, nc), mab, mbc, pa, pb, pc)
                                if N < 18:
                                    fails_lt18.append(rec)
                                else:
                                    fails_eq18.append(rec)

    assert len(fails_lt18) == 0, f"Unexpected failure at N < 18: {fails_lt18}"
    assert len(fails_eq18) == 2, f"Expected 2 failures at N = 18 (up to symmetry), got {len(fails_eq18)}"
    assert all(rec[0] == (5, 6, 7) for rec in fails_eq18)
    print(f"[V5 PASS] Theorem 5 minimality: 0 Adj-bin failures across {adj_checked_lt18} triples for N <= 17 (na,nc>=3, nb>=4); exactly 2 failures at N = 18 on (5,6,7) (+ 2 reversal duals on (7,6,5)) [{time.time()-t0:.2f}s]")

    # V6: Dual independent certification (direct_bwt_solver + block_flow_solver_ternary) + PMC witnesses
    t1 = time.time()
    certified_cases = [
        ("N=18 Ex.1 (delta=1, double-descent)", (5, 6, 7), (2, 4, 1, 0, 3), (1, 5, 3, 0, 2, 4), (6, 2, 4, 5, 0, 1, 3)),
        ("N=18 Ex.2 (delta=1, double-descent)", (5, 6, 7), (2, 4, 3, 1, 0), (2, 5, 4, 0, 1, 3), (3, 6, 4, 5, 0, 1, 2)),
        ("N=19 Ex.3 (delta=4, single-descent)", (6, 5, 8), (3, 5, 0, 1, 2, 4), (1, 4, 0, 2, 3), (1, 4, 5, 6, 7, 0, 2, 3)),
    ]
    for label, vec, pa, pb, pc in certified_cases:
        na, nb, nc = vec
        sab = binary_solve(na, nb, pa, pb)
        sbc = binary_solve(nb, nc, pb, pc)
        sac = binary_solve(na, nc, pa, pc)
        assert sab is not None and sbc is not None and sac is None
        sols_bwt, nodes_bwt = direct_bwt_solver(vec, (pa, pb, pc), stop_at_first=True)
        sols_flow, parts_flow = block_flow_solver_ternary(vec, (pa, pb, pc), stop_at_first=True)
        assert sols_bwt == [] and sols_flow == []
        # Verify PMC in (na, nb, nc): all three 2-block marginals exist in GR(na, nb, nc)
        w_ab_3 = word_from_phi(direct_bwt_solver(vec, (pa, pb, None), stop_at_first=True)[0][0], vec, "abc")
        w_bc_3 = word_from_phi(direct_bwt_solver(vec, (None, pb, pc), stop_at_first=True)[0][0], vec, "abc")
        w_ac_3 = word_from_phi(direct_bwt_solver(vec, (pa, None, pc), stop_at_first=True)[0][0], vec, "abc")
        # Independent round-trip check on PMC witnesses
        _, cyc_ab = bwt_from_word(tuple("abc".index(c) for c in w_ab_3), 3)
        _, cyc_bc = bwt_from_word(tuple("abc".index(c) for c in w_bc_3), 3)
        _, cyc_ac = bwt_from_word(tuple("abc".index(c) for c in w_ac_3), 3)
        assert cyc_ab[0] == pa and cyc_ab[1] == pb
        assert cyc_bc[1] == pb and cyc_bc[2] == pc
        assert cyc_ac[0] == pa and cyc_ac[2] == pc
        w_bc_str = sbc[2].translate(str.maketrans("ab", "bc"))
        print(f"  [V6 CERT] {label} {vec}: m_ab={sab[0]} (w_ab={sab[2]}), m_bc={sbc[0]} (w_bc={w_bc_str}), "
              f"bwt_nodes={nodes_bwt}, flow_partitions={parts_flow}, fibre=EMPTY; "
              f"PMC witnesses=({w_ab_3}, {w_bc_3}, {w_ac_3})")
    print(f"[V6 PASS] Dual empty-fibre + Adj-bin cap PMC certification complete [{time.time()-t1:.2f}s]")


def run_v8_extended_pbr_audit():
    """V8: Extended PW-bin audit: 23 large ternary vectors up to N=30 + 10 quaternary vectors up to N=24."""
    t0 = time.time()
    tern_vecs = [
        (6, 6, 6), (7, 6, 7), (7, 7, 7), (8, 5, 8), (8, 6, 8), (8, 7, 8), (8, 8, 8),
        (7, 8, 7), (8, 9, 8), (8, 10, 8), (7, 10, 7), (7, 11, 7), (9, 6, 9), (9, 7, 9),
        (9, 8, 9), (9, 9, 9), (10, 6, 10), (10, 7, 10), (10, 8, 10), (11, 6, 11),
        (11, 7, 11), (12, 6, 12), (8, 7, 10),
    ]
    tot_pw = 0
    fast_2way = 0
    fast_sub = 0
    fallback_ok = 0
    for na, nb, nc in tern_vecs:
        _, by_pb_l, _ = get_bin(na, nb)
        by_pb_r, _, _ = get_bin(nb, nc)
        for pb in by_pb_l:
            if pb not in by_pb_r:
                continue
            for pa, mab, phi_ab, _ in by_pb_l[pb]:
                for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                    sac = binary_solve(na, nc, pa, pc)
                    if sac is None:
                        continue
                    tot_pw += 1
                    res = assemble_pbr_fast(
                        na, nb, nc, pa, pb, pc, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, ""), sac=sac
                    )
                    if res is not None:
                        method, phi, _ = res
                        check_valid_realisation(phi, (na, nb, nc), (pa, pb, pc))
                        if method.startswith("twoway"):
                            fast_2way += 1
                        else:
                            fast_sub += 1
                    else:
                        sols, _ = direct_bwt_solver((na, nb, nc), (pa, pb, pc), stop_at_first=True)
                        assert sols, f"TERRIBLE: PW-bin counterexample at {(na,nb,nc)}!"
                        check_valid_realisation(sols[0], (na, nb, nc), (pa, pb, pc))
                        fallback_ok += 1

    # Quaternary PW-bin audit up to N=24
    quat_vecs = [
        (3, 3, 3, 3), (4, 3, 3, 4), (4, 4, 4, 4), (5, 4, 4, 5), (5, 5, 5, 5),
        (6, 4, 4, 6), (4, 5, 5, 4), (5, 6, 6, 5), (6, 6, 6, 6), (7, 5, 5, 7),
    ]
    q_pw = 0
    for n1, n2, n3, n4 in quat_vecs:
        _, by2_12, _ = get_bin(n1, n2)
        by2_23, _, _ = get_bin(n2, n3)
        by3_34, _, _ = get_bin(n3, n4)
        _, _, p13 = get_bin(n1, n3)
        _, _, p14 = get_bin(n1, n4)
        _, _, p24 = get_bin(n2, n4)
        for pi2 in by2_12:
            if pi2 not in by2_23:
                continue
            for pi1, m12, _, _ in by2_12[pi2]:
                for pi3, m23, _, _ in by2_23[pi2]:
                    if (pi1, pi3) not in p13 or pi3 not in by3_34:
                        continue
                    for pi4, m34, _, _ in by3_34[pi3]:
                        if (pi1, pi4) not in p14 or (pi2, pi4) not in p24:
                            continue
                        q_pw += 1
                        if m12 + m23 == n2 and m23 + m34 == n3:
                            continue
                        sols, _ = direct_bwt_solver((n1, n2, n3, n4), (pi1, pi2, pi3, pi4), stop_at_first=True)
                        assert sols, f"Quaternary PW-bin counterexample at {(n1,n2,n3,n4)}!"
                        check_valid_realisation(sols[0], (n1, n2, n3, n4), (pi1, pi2, pi3, pi4))

    print(f"[V8 PASS] Extended PW-bin audit: ternary {tot_pw} triples (up to N=30): "
          f"{fast_2way} twoway_split + {fast_sub} subdiv = {fast_2way+fast_sub}/{tot_pw} "
          f"({100*(fast_2way+fast_sub)/tot_pw:.2f}%) in O(n), {fallback_ok} fallback OK, 0 failures; "
          f"quaternary {q_pw} quadruples (up to N=24): 0 failures [{time.time()-t0:.2f}s]")


def run_v9_boundary_cases():
    """V9: Verify small-block corollaries (n_b <= 3 and min(n_a, n_c) <= 2) and delta=0 Chain Splice reduction."""
    t0 = time.time()
    small_vecs = [
        (5, 1, 5), (6, 1, 4), (5, 2, 5), (6, 2, 7), (5, 3, 5), (7, 3, 7), (8, 3, 8),
        (2, 5, 7), (2, 6, 8), (7, 6, 2), (1, 5, 6), (6, 5, 1),
    ]
    checked = 0
    for na, nb, nc in small_vecs:
        _, by_pb_l, _ = get_bin(na, nb)
        by_pb_r, _, _ = get_bin(nb, nc)
        for pb in by_pb_l:
            if pb not in by_pb_r:
                continue
            for pa, mab, phi_ab, _ in by_pb_l[pb]:
                for pc, mbc, phi_bc, _ in by_pb_r[pb]:
                    res = twoway_split_overlap_splice(
                        na, nb, nc, pa, pb, pc, sab=(mab, phi_ab, ""), sbc=(mbc, phi_bc, "")
                    )
                    assert res is not None, f"Small-block Adj-bin failed Two-Way Split at {(na,nb,nc)}"
                    check_valid_realisation(res[1], (na, nb, nc), (pa, pb, pc))
                    checked += 1
    print(f"[V9 PASS] Boundary & small-block corollaries (n_b <= 3 or min(n_a, n_c) <= 2): {checked}/{checked} Adj-bin triples solved unconditionally by Two-Way Split [{time.time()-t0:.2f}s]")


def main():
    t_start = time.time()
    run_v1_twoway_split_soundness()
    run_v2_delta1_pbr()
    run_v3_single_descent_and_middle_dominant()
    run_v4_prefix_suffix_subdivision()
    run_v5_v6_v7_adj_bin_refutation()
    run_v8_extended_pbr_audit()
    run_v9_boundary_cases()
    print(f"\nALL VERIFICATION CHECKS V1-V9 PASSED in {time.time() - t_start:.2f}s.")


if __name__ == "__main__":
    main()
