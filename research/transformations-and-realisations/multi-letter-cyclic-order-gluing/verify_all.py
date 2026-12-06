"""Reproducible verification suite for multi-letter local cyclic order gluing.

Run from repository root or this directory:
    python3 verify_all.py
"""

from __future__ import annotations

from itertools import permutations, product
import gluing as G


def brute_force_lyndon(parikh):
    """Independent slow generator via multiset permutations, for cross-checking Sawada."""
    letters = []
    for ch, cnt in enumerate(parikh):
        letters.extend([ch] * cnt)
    seen = set()
    out = []
    for perm in set(permutations(letters)):
        if perm in seen:
            continue
        rots = [perm[i:] + perm[:i] for i in range(len(perm))]
        if len(set(rots)) == len(perm):
            lyn = min(rots)
            if lyn not in seen:
                seen.add(lyn)
                out.append(lyn)
    out.sort()
    return out


def check_1_bijection_and_boundaries():
    print("=== 1. BIJECTION, BOUNDARY CASES, AND LYNDON GENERATOR CROSS-CHECK ===")
    assert G.word_to_gr_sigma(()) == ((), ())
    assert G.gr_sigma_to_lyndon((), ()) == ()
    assert G.word_to_gr_sigma((0,)) == ((1,), (0,))
    assert G.gr_sigma_to_lyndon((1,), (0,)) == (0,)
    for n in range(2, 6):
        assert G.generate_fixed_content_lyndon((n,)) == []
    for p in [(3, 3), (2, 2, 2), (3, 2, 1)]:
        sawada = sorted(G.generate_fixed_content_lyndon(p))
        brute = brute_force_lyndon(p)
        assert sawada == brute, f"Lyndon mismatch on {p}"
        for w in sawada:
            p2, sig = G.word_to_gr_sigma(w)
            assert p2 == p
            assert G.gr_sigma_to_lyndon(p, sig) == w
            L = G.sigma_to_bwt(p, sig)
            p3, sig3 = G.bwt_to_sigma(L)
            assert p3 == p and sig3 == sig
        print(f"  cross-checked {p}: {len(sawada)} Lyndon words, forward/inverse GR & BWT exact")


def check_2_anti_monotone_and_catalysis():
    print("\n=== 2. ANTI-MONOTONE FAMILY (rev_m, fwd_m) & EXACT CATALYSIS THRESHOLDS ===")
    # Binary impossibility for m = 3..7
    for m in range(3, 8):
        sols = G.solve_profile_direct((m, m), (G.rev_cycle(m), G.fwd_cycle(m)))
        assert sols == [], f"Unexpected binary witness at m={m}"
        # Also verify unique witness for rev_m alone gives rho_b == rev_m
        sols_a = G.solve_profile_direct((m, m), (G.rev_cycle(m), None))
        assert len(sols_a) == 1
        assert G.local_profile((m, m), sols_a[0])[1] == G.rev_cycle(m)
    print("  binary (m, m): (rev_m, fwd_m) impossible for all m=3..7; rev_m alone has unique fibre with rho_b=rev_m")

    # Closed-form W_m (top, n_c = m-2) and U_m (middle, n_x = 2m-5) for m = 3..25
    for m in range(3, 26):
        w = G.build_W_m(m)
        p, s = G.word_to_gr_sigma(w)
        assert p == (m, m, m - 2)
        prof = G.local_profile(p, s)
        assert prof[0] == G.rev_cycle(m) and prof[1] == G.fwd_cycle(m)

        # Order-reversal dual of W_m for bottom catalysis (m-2, m, m)
        w_bot = tuple(2 - ch for ch in w)
        p_b, s_b = G.word_to_gr_sigma(w_bot)
        assert p_b == (m - 2, m, m)
        prof_b = G.local_profile(p_b, s_b)
        # Reversing alphabet + rank order swaps (rev_m, fwd_m) -> (rev_m, fwd_m)!
        assert prof_b[1] == G.rev_cycle(m) and prof_b[2] == G.fwd_cycle(m)

        u = G.build_U_m(m)
        pu, su = G.word_to_gr_sigma(u)
        assert pu == (m, 2 * m - 5, m)
        prof_u = G.local_profile(pu, su)
        assert prof_u[0] == G.rev_cycle(m) and prof_u[2] == G.fwd_cycle(m)
    print("  closed-form W_m (top/bottom, n_c=m-2) and U_m (middle, n_x=2m-5) verified for all m=3..25")

    # Lower bounds via direct solver
    for m in range(4, 9):
        sols = G.solve_profile_direct((m, m, m - 3), (G.rev_cycle(m), G.fwd_cycle(m), None), stop_at_first=True)
        assert sols == []
    print("  top catalysis lower bound: (m, m, m-3) has 0 witnesses for m=4..8")

    for m in range(4, 7):
        sols = G.solve_profile_direct((m, 2 * m - 6, m), (G.rev_cycle(m), None, G.fwd_cycle(m)), stop_at_first=True)
        assert sols == []
    print("  middle catalysis lower bound: (m, 2m-6, m) has 0 witnesses for m=4..6")

    # Structural inequalities verified on all solutions for small cases
    for m, nc in [(3, 1), (3, 2), (3, 3), (4, 2), (4, 3)]:
        p = (m, m, nc)
        sols = G.solve_profile_direct(p, (G.rev_cycle(m), G.fwd_cycle(m), None))
        blk = G.block_of_positions(p)
        for s in sols:
            M = [[0] * 3 for _ in range(3)]
            for u, v in enumerate(s):
                M[blk[u]][blk[v]] += 1
            assert M[0][0] + M[0][1] - M[1][2] <= 2
    for m, nx in [(3, 1), (3, 2), (3, 3), (4, 3), (4, 4), (4, 5)]:
        p = (m, nx, m)
        sols = G.solve_profile_direct(p, (G.rev_cycle(m), None, G.fwd_cycle(m)))
        blk = G.block_of_positions(p)
        for s in sols:
            M = [[0] * 3 for _ in range(3)]
            for u, v in enumerate(s):
                M[blk[u]][blk[v]] += 1
            assert M[0][0] + M[0][2] + M[2][0] + M[2][2] <= 5
    print("  structural inequalities (top: k_aa+k_ab-k_bc <= 2; middle: k_aa+k_ab+k_ba+k_bb <= 5) verified on all solutions")

    # Single-letter catalysis sweep for binary-forbidden pairs
    for na, nb in [(3, 3), (3, 4), (4, 3), (4, 4), (3, 5), (5, 3)]:
        _, fib_ab = G.enumerate_gr_and_profiles((na, nb))
        forb = [(ra, rb) for ra in G.all_cycles(na) for rb in G.all_cycles(nb) if (ra, rb) not in fib_ab]
        res = {}
        for name, p3, ab_idx in [
            ("bottom", (1, na, nb), (1, 2)),
            ("middle", (na, 1, nb), (0, 2)),
            ("top", (na, nb, 1), (0, 1)),
        ]:
            _, fib3 = G.enumerate_gr_and_profiles(p3)
            m_ab = {(pr[ab_idx[0]], pr[ab_idx[1]]) for pr in fib3}
            res[name] = sum(1 for pair in forb if pair in m_ab)
        print(f"  n_c=1 catalysis of ({na},{nb}) [{len(forb)} forbidden]: bottom={res['bottom']}, middle={res['middle']}, top={res['top']}")

    # (4, 4) with n_c = 2
    _, fib44 = G.enumerate_gr_and_profiles((4, 4))
    forb44 = [(ra, rb) for ra in G.all_cycles(4) for rb in G.all_cycles(4) if (ra, rb) not in fib44]
    res44 = {}
    for name, p3, ab_idx in [("bottom", (2, 4, 4), (1, 2)), ("middle", (4, 2, 4), (0, 2)), ("top", (4, 4, 2), (0, 1))]:
        _, fib3 = G.enumerate_gr_and_profiles(p3)
        m_ab = {(pr[ab_idx[0]], pr[ab_idx[1]]) for pr in fib3}
        res44[name] = sum(1 for pair in forb44 if pair in m_ab)
    print(f"  n_c=2 catalysis of (4,4) [{len(forb44)} forbidden]: bottom={res44['bottom']}, middle={res44['middle']}, top={res44['top']}")


def check_3_transition_isomorphism():
    print("\n=== 3. MASTER CYCLIC-DESCENT TRANSITION ISOMORPHISM ===")
    total_checked = 0
    for p in [(3, 3), (4, 3), (3, 3, 2), (3, 3, 3), (4, 3, 2), (2, 2, 2, 2)]:
        sigmas, _ = G.enumerate_gr_and_profiles(p)
        starts = G.block_starts(p)
        k = len(p)
        for s in sigmas:
            prof = G.local_profile(p, s)
            for a in range(k):
                for b in range(k):
                    I_glob = [u for u in range(starts[a], starts[a] + p[a]) if starts[b] <= s[u] < starts[b] + p[b]]
                    if not I_glob:
                        continue
                    I_loc = [u - starts[a] for u in I_glob]
                    J_loc = [s[u] - starts[b] for u in I_glob]
                    assert I_loc == list(range(I_loc[0], I_loc[-1] + 1))
                    assert J_loc == sorted(J_loc)
                    ra_sub = G.first_return_on_subset(prof[a], I_loc)
                    rb_sub = G.first_return_on_subset(prof[b], J_loc)
                    assert ra_sub == rb_sub
                    assert G.cdes(ra_sub) <= G.cdes(prof[b])
                    assert G.casc(ra_sub) <= G.casc(prof[b])
                    total_checked += 1
    print(f"  verified exact cycle isomorphism & cdes/casc bounds across {total_checked} block-pair transitions")


def check_4_itbm_and_cut_insertion():
    print("\n=== 4. INDUCED TWO-BLOCK MONOTONICITY (ITBM) & CANONICAL CUT INSERTION ===")
    # 4a. Singleton-omission exact iff criterion
    singleton_checks = 0
    for p, omit in [
        ((1, 3, 3), 0), ((3, 1, 3), 1), ((3, 3, 1), 2),
        ((1, 2, 3), 0), ((2, 1, 3), 1), ((3, 2, 1), 2),
    ]:
        sigmas, _ = G.enumerate_gr_and_profiles(p)
        starts = G.block_starts(p)
        blk = G.block_of_positions(p)
        s_omit = starts[omit]
        keep = [r for r in range(3) if r != omit]
        for sig in sigmas:
            inv = [0] * len(sig)
            for u, v in enumerate(sig):
                inv[v] = u
            x = inv[s_omit]
            y = sig[s_omit]
            bx = blk[x]
            cond_left = (x == starts[bx]) or (sig[x - 1] < y)
            cond_right = (x == starts[bx] + p[bx] - 1) or (y < sig[x + 1])
            predicted = cond_left and cond_right
            sp, tau = G.induced_letters_return(p, sig, keep)
            actual = G.is_block_increasing(sp, tau)
            assert predicted == actual
            singleton_checks += 1
    print(f"  singleton-omission exact iff ITBM criterion verified on {singleton_checks} GR cycles")

    # 4b. Guaranteed middle-omission ITBM for (2, m, 1) and (1, m, 2)
    gm_count = 0
    for m in range(1, 8):
        for p in [(2, m, 1), (1, m, 2)]:
            sigmas, _ = G.enumerate_gr_and_profiles(p)
            for s in sigmas:
                sp, tau = G.induced_letters_return(p, s, (0, 2))
                assert G.is_block_increasing(sp, tau)
                gm_count += 1
    print(f"  guaranteed middle-omission ITBM for (2,m,1) & (1,m,2) (m=1..7) verified on {gm_count} GR cycles")

    # 4c. Canonical cut insertion across all cuts and sides
    ins_checks = 0
    for p in [(3, 3), (4, 3), (4, 4), (2, 2, 2), (3, 2, 2)]:
        sigmas, _ = G.enumerate_gr_and_profiles(p)
        k = len(p)
        for sig in sigmas:
            prof = G.local_profile(p, sig)
            for cut in range(k + 1):
                sides = []
                if cut < k:
                    sides.append("right")
                if cut > 0:
                    sides.append("left")
                for side in sides:
                    p_new, s_new = G.canonical_cut_insert(p, sig, cut, side=side)
                    assert G.is_gr_cycle(p_new, s_new)
                    keep = [r for r in range(k + 1) if r != cut]
                    sp, tau = G.induced_letters_return(p_new, s_new, keep)
                    assert sp == p and tau == sig
                    prof_new = G.local_profile(p_new, s_new)
                    assert tuple(prof_new[r] for r in keep) == prof
                    assert prof_new[cut] == (0,)
                    ins_checks += 1
    print(f"  canonical cut insertion verified exact (GR validity, exact induced sigma, local profile preservation) on {ins_checks} cases")


def check_5_three_way_compatibility():
    print("\n=== 5. THREE-WAY COMPATIBILITY: ALL-ITBM vs GLOBAL vs PMC vs PBR ===")
    # 5a. (3,3,3) All-ITBM vs PBR separation
    _, fib33 = G.enumerate_gr_and_profiles((3, 3))
    _, fib333 = G.enumerate_gr_and_profiles((3, 3, 3))
    fwd3 = G.fwd_cycle(3)
    prof_all_fwd = (fwd3, fwd3, fwd3)
    assert (fwd3, fwd3) in fib33
    sols_fwd = fib333[prof_all_fwd]
    itbm_fwd = sum(
        1 for s in sols_fwd
        if all(G.is_block_increasing(*G.induced_letters_return((3, 3, 3), s, kp)) for kp in [(0, 1), (0, 2), (1, 2)])
    )
    assert len(sols_fwd) == 30 and itbm_fwd == 0
    print(f"  (3,3,3) ((0 1 2),(0 1 2),(0 1 2)): PBR=True, |fibre|={len(sols_fwd)}, all-ITBM={itbm_fwd}")

    # 5b. Exact minimality of ternary PMC-Borromean obstructions (n <= 10 has 0; n = 11 has 2 on (3,5,3), 6 on (5,3,3) & (3,3,5))
    pm_borr_le_10 = 0
    for total_n in range(3, 11):
        for n1 in range(1, total_n - 1):
            for n2 in range(1, total_n - n1):
                n3 = total_n - n1 - n2
                if min(n1, n2, n3) < 3:
                    continue
                _, fib = G.enumerate_gr_and_profiles((n1, n2, n3))
                tot = len(G.all_cycles(n1)) * len(G.all_cycles(n2)) * len(G.all_cycles(n3))
                if len(fib) < tot:
                    pm_borr_le_10 += 1
    assert pm_borr_le_10 == 0
    print("  ternary n <= 10: 0 PMC-Borromean obstructions (all Parikh vectors with min(n_r)>=3 are 100% globally surjective)")

    for p, expected_borr in [((3, 5, 3), 2), ((5, 3, 3), 6), ((3, 3, 5), 6)]:
        _, fib = G.enumerate_gr_and_profiles(p)
        glob = set(fib.keys())
        m01 = {(r[0], r[1]) for r in glob}
        m02 = {(r[0], r[2]) for r in glob}
        m12 = {(r[1], r[2]) for r in glob}
        borr = [
            (r0, r1, r2)
            for r0 in G.all_cycles(p[0])
            for r1 in G.all_cycles(p[1])
            if (r0, r1) in m01
            for r2 in G.all_cycles(p[2])
            if (r0, r2) in m02 and (r1, r2) in m12 and (r0, r1, r2) not in glob
        ]
        assert len(borr) == expected_borr
        print(f"  ternary {p} (n=11): glob={len(glob)}/96, PMC-Borromean={len(borr)}")

    # 5c. PBR => Global finite check
    bin_real = {}
    for a in range(1, 7):
        for b in range(1, 7):
            _, fib = G.enumerate_gr_and_profiles((a, b))
            bin_real[(a, b)] = set(fib.keys())

    pbr_total_checked = 0
    for p in [
        (3, 3, 3), (4, 3, 3), (3, 4, 3), (5, 3, 3), (3, 5, 3),
        (4, 4, 4), (5, 5, 5), (6, 6, 3), (6, 3, 6), (6, 6, 6),
        (3, 3, 3, 3), (4, 4, 3, 3), (4, 4, 4, 4),
    ]:
        if len(p) == 3:
            r0s = sorted({x[0] for x in bin_real[(p[0], p[1])]})
            pbr = [
                (r0, r1, r2)
                for r0 in r0s
                for r1 in [x[1] for x in bin_real[(p[0], p[1])] if x[0] == r0]
                for r2 in [x[1] for x in bin_real[(p[0], p[2])] if x[0] == r0]
                if (r1, r2) in bin_real[(p[1], p[2])]
            ]
        else:
            r0s = sorted({x[0] for x in bin_real[(p[0], p[1])]})
            pbr = [
                (r0, r1, r2, r3)
                for r0 in r0s
                for r1 in [x[1] for x in bin_real[(p[0], p[1])] if x[0] == r0]
                for r2 in [x[1] for x in bin_real[(p[0], p[2])] if x[0] == r0]
                if (r1, r2) in bin_real[(p[1], p[2])]
                for r3 in [x[1] for x in bin_real[(p[0], p[3])] if x[0] == r0]
                if (r1, r3) in bin_real[(p[1], p[3])] and (r2, r3) in bin_real[(p[2], p[3])]
            ]
        for prof in pbr:
            sols = G.solve_profile_direct(p, prof, stop_at_first=True)
            assert len(sols) == 1, f"PBR counterexample found at {p}: {prof}"
            pbr_total_checked += 1
    print(f"  PBR => Global verified with 0 counterexamples across {pbr_total_checked} PBR tuples (up to (6,6,6) and (4,4,4,4))")


def check_6_block_refinement_and_delimitation():
    print("\n=== 6. RANK-SPLITTING BLOCK REFINEMENT & DELIMITING COUNTEREXAMPLES ===")
    checked = 0
    for coarse_p, groups in [
        ((4, 3), ((2, 2), (3,))),
        ((4, 3), ((1, 3), (3,))),
        ((3, 4), ((3,), (2, 2))),
        ((5, 3), ((2, 3), (3,))),
        ((4, 4), ((2, 2), (2, 2))),
        ((3, 3, 2), ((1, 2), (3,), (2,))),
    ]:
        sigmas, _ = G.enumerate_gr_and_profiles(coarse_p)
        pi_map = [cj for cj, grp in enumerate(groups) for _ in grp]
        for s in sigmas:
            w_c = G.gr_sigma_to_lyndon(coarse_p, s)
            w_r, ref_p = G.rank_split_word(w_c, groups)
            assert tuple(pi_map[ch] for ch in w_r) == w_c
            p_r, s_r = G.word_to_gr_sigma(w_r)
            assert p_r == ref_p and s_r == s
            prof_c = G.local_profile(coarse_p, s)
            prof_r = G.local_profile(ref_p, s_r)
            idx = 0
            for cj, grp in enumerate(groups):
                off = 0
                for sz in grp:
                    assert prof_r[idx] == G.first_return_on_subset(prof_c[cj], range(off, off + sz))
                    off += sz
                    idx += 1
            checked += 1
    print(f"  rank-splitting refinement R_{{pi,n}} verified exact on {checked} primitive necklaces")

    # Delimitation 1: merging {a,b}->X on primitive word w = acbc destroys primitivity!
    w_nonprim = (0, 2, 1, 2)  # a c b c
    _, s_np = G.word_to_gr_sigma(w_nonprim)
    assert not G.is_block_increasing((2, 2), s_np)  # has descent at internal boundary 0|1!
    w_merged = tuple(0 if ch < 2 else 1 for ch in w_nonprim)  # X c X c = (Xc)^2
    assert w_merged == (0, 1, 0, 1)  # non-primitive!
    print("  delimitation 1: w=acbc is primitive, sigma not in GR(2,2), pi_*(w)=XcXc loses primitivity")

    # Delimitation 2: merging {a,b}->X on primitive w = aacbabb (our catalysis witness!) stays primitive
    # as X^2 c X^2 b^2 -> X^2 c X^4? Wait: {a,b}->X gives XXcXXXX = X^6 c, STILL primitive,
    # whose sigma changes AND whose local cycle on X restricts to (0 1 2) on a, NOT (0 2 1)!
    w_cat = G.build_W_m(3)  # a a c b a b b
    _, s_cat = G.word_to_gr_sigma(w_cat)
    assert not G.is_block_increasing((6, 1), s_cat)
    w_cat_m = tuple(0 if ch < 2 else 1 for ch in w_cat)  # X X c X X X X
    p_cm, s_cm = G.word_to_gr_sigma(w_cat_m)
    assert p_cm == (6, 1) and s_cm != s_cat
    rho_X = G.local_profile(p_cm, s_cm)[0]
    assert G.first_return_on_subset(rho_X, range(0, 3)) != G.local_profile((3, 3, 1), s_cat)[0]
    print("  delimitation 2: w=aacbabb is primitive, pi_*(w)=XXcXXXX stays primitive, but sigma changes and rho_X|_{B_a} != rho_a(w)")


def check_7_direct_solver_cross_validation():
    print("\n=== 7. DIRECT SOLVER CROSS-VALIDATION vs EXHAUSTIVE ENUMERATION ===")
    checked_profs = 0
    for p in [
        (2, 2), (3, 2), (3, 3), (4, 3), (3, 4), (4, 4), (5, 3),
        (2, 2, 2), (3, 2, 2), (3, 3, 1), (3, 1, 3), (1, 3, 3),
        (3, 3, 2), (3, 2, 3), (2, 3, 3),
    ]:
        _, fib = G.enumerate_gr_and_profiles(p)
        for prof in product(*(G.all_cycles(c) for c in p)):
            sols_d = sorted(G.solve_profile_direct(p, prof))
            sols_e = sorted(fib.get(prof, []))
            assert sols_d == sols_e, f"Solver mismatch on {p}, {prof}"
            checked_profs += 1
    print(f"  solve_profile_direct matched exhaustive enumeration on ALL {checked_profs} profiles (0 discrepancies)")


if __name__ == "__main__":
    check_1_bijection_and_boundaries()
    check_2_anti_monotone_and_catalysis()
    check_3_transition_isomorphism()
    check_4_itbm_and_cut_insertion()
    check_5_three_way_compatibility()
    check_6_block_refinement_and_delimitation()
    check_7_direct_solver_cross_validation()
    print("\nALL CHECKS PASSED.")
