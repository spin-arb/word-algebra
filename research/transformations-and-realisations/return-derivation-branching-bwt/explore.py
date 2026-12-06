"""Exploratory computations for H1-H5."""
from __future__ import annotations

import random
from collections import Counter
from return_derivation import (
    branching_interval,
    bwt_string,
    cyclic_occurrences,
    cyclic_prefix,
    cyclic_run_count,
    decompose_right_extension,
    derive_multiset,
    derive_single,
    ebwt_rows,
    ebwt_string,
    extension_graph,
    generate_primitive_necklaces,
    induced_first_return_ebwt,
    is_prefix_code,
    is_primitive,
    is_tree_bipartite,
    primitive_root,
    run_count,
    spell_word,
    standard_kbonacci,
)


def test_h1_multi_and_boundary():
    print("=== H1: Prefix code, omega-order iso, primitivity/power, multi-necklace composition ===")
    # 1. Exhaustive single-necklace primitive binary n<=10, ternary n<=6, all factors w of len 0..n+2
    prefix_fails = 0
    order_fails = 0
    prim_fails = 0
    power_fails = 0
    comp_fails = 0
    checked_pairs = 0
    checked_comp = 0

    for d, nmax in [(2, 9), (3, 6)]:
        for n in range(1, nmax + 1):
            for T in generate_primitive_necklaces(d, n):
                factors = {()}
                for m in range(1, n + 3):
                    for i in range(n):
                        factors.add(cyclic_prefix(T, i, m))
                for w in factors:
                    checked_pairs += 1
                    D, eta, occs = derive_single(T, w)
                    # Prefix code check
                    if not is_prefix_code([r + w for r in eta.values()]):
                        prefix_fails += 1
                    # Primitivity check
                    if not is_primitive(D):
                        prim_fails += 1
                    # Power check: T^2 and T^3
                    for mult in (2, 3):
                        Dm, etam, _ = derive_single(T * mult, w)
                        if Dm != D * mult or etam != eta:
                            power_fails += 1
                    # Order iso check between D's BWT rows and T's w-rows
                    T_rows = ebwt_rows([T])
                    w_rows = [(idx, pos) for idx, pos in T_rows if pos in set(occs)]
                    D_rows = ebwt_rows([D])
                    mapped = [(0, occs[pos]) for _, pos in D_rows]
                    if mapped != w_rows:
                        order_fails += 1

    # 2. Multi-necklace eBWT composition + order iso on random multisets
    rng = random.Random(20261206)
    multi_checked = 0
    multi_order_fails = 0
    multi_comp_fails = 0
    multi_prefix_fails = 0
    for _ in range(1500):
        c = rng.randint(2, 4)
        d = rng.choice([2, 3])
        M = []
        for _ in range(c):
            n = rng.randint(3, 12)
            T = tuple(rng.randrange(d) for _ in range(n))
            U, _ = primitive_root(T)
            M.append(U)
        # pick a factor w from M[0]
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(0, len(T0) + 2))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        if not is_prefix_code([r + w for r in eta.values()]):
            multi_prefix_fails += 1
        # Order iso check on eBWT rows (only when active necklaces are distinct conjugates,
        # or checking multiset of emitted rotations; let's check exact row correspondence
        # when all active necklaces are pairwise non-conjugate, and compare eBWT strings always)
        active_set = {(active[a], p) for a, occs in enumerate(active_occs) for p in occs}
        M_rows = ebwt_rows(M)
        w_M_rows = [rp for rp in M_rows if rp in active_set]
        D_rows = ebwt_rows(D_M)
        # Check that at every rank r, the infinite periodic word of M at w_M_rows[r]
        # equals eta applied to D_M at D_rows[r]!
        for (mi, mp), (di, dp) in zip(w_M_rows, D_rows):
            mi_expected = active[di]
            mp_expected = active_occs[di][dp]
            # Compare actual infinite periodic words (handles duplicate necklaces cleanly)
            n1 = len(M[mi])
            n2 = len(M[mi_expected])
            L = n1 + n2
            if cyclic_prefix(M[mi], mp, L) != cyclic_prefix(M[mi_expected], mp_expected, L):
                multi_order_fails += 1
                break
        # Composition check with a factor v of D_M[0]
        D0 = D_M[0]
        v = cyclic_prefix(D0, rng.randrange(len(D0)), rng.randint(0, len(D0) + 1))
        DD_M, eta_v, active2, _ = derive_multiset(D_M, v)
        u = spell_word(eta, v) + w
        Du_M, eta_u, active_u, _ = derive_multiset(M, u)
        composed_eta = {sym: spell_word(eta, r_v) for sym, r_v in eta_v.items()}
        active_composed = [active[a] for a in active2]
        if DD_M != Du_M or composed_eta != eta_u or active_composed != active_u:
            multi_comp_fails += 1
        multi_checked += 1

    print(f"Single exhaustive: pairs={checked_pairs}, prefix_fails={prefix_fails}, "
          f"order_fails={order_fails}, prim_fails={prim_fails}, power_fails={power_fails}")
    print(f"Multi-necklace random: checked={multi_checked}, prefix_fails={multi_prefix_fails}, "
          f"order_fails={multi_order_fails}, comp_fails={multi_comp_fails}")


def test_h2_branching_and_order_depth():
    print("\n=== H2: Branching interval decomposition & return-order depth ===")
    rng = random.Random(42)
    tested = 0
    decomp_fails = 0
    non_contiguous = 0
    naive_order_disagree = 0
    prefix_collision_cases = 0
    min_extra_depth_needed = Counter()
    example_disagree = None

    for _ in range(4000):
        d = rng.choice([2, 3])
        n = rng.randint(10, 40)
        T = tuple(rng.randrange(d) for _ in range(n))
        T, _ = primitive_root(T)
        n = len(T)
        if n < 5:
            continue
        w = cyclic_prefix(T, rng.randrange(n), rng.randint(1, 3))
        D, eta, occs = derive_single(T, w)
        if len(occs) < 3:
            continue
        # pick a proper right extension x of w occurring at least twice
        pos0 = rng.choice(occs)
        x = cyclic_prefix(T, pos0, len(w) + rng.randint(1, 6))
        x_occs = set(cyclic_occurrences(T, x))
        if len(x_occs) < 2 or len(x_occs) == len(occs):
            continue
        tested += 1
        v, x_prime = decompose_right_extension(w, x, eta)
        I = branching_interval(w, x_prime, eta)
        # Check contiguity of I in B_w
        if I != list(range(I[0], I[-1] + 1)):
            non_contiguous += 1
        # Check exact match of occurrences in D
        if x_prime == w:
            pred_U = {j for j in range(len(D)) if cyclic_prefix(D, j, len(v)) == v}
        else:
            I_set = set(I)
            pred_U = {
                j for j in range(len(D))
                if cyclic_prefix(D, j, len(v)) == v
                and D[(j + len(v)) % len(D)] in I_set
            }
        actual_U = {j for j, p in enumerate(occs) if p in x_occs}
        if pred_U != actual_U:
            decomp_fails += 1

        # Now check: when U is a union of contexts, what are the return words s of U in D?
        # Does naive lex order on s in B_w^* (or s + c_first) agree with exact order of eta(s) + x?
        U_sorted = sorted(actual_U)
        kU = len(U_sorted)
        s_list = []
        for idx_u in range(kU):
            j0 = U_sorted[idx_u]
            j1 = U_sorted[(idx_u + 1) % kU]
            L = (j1 - j0) % len(D) if kU > 1 else len(D)
            s_list.append(cyclic_prefix(D, j0, L))
        s_set = set(s_list)
        if not is_prefix_code(s_set):
            prefix_collision_cases += 1
        # Compare ordering s_set by s (plain lex in B_w^*) vs by eta(s) + x (exact complete-return order for D_x(T))
        ord_plain = sorted(s_set)
        ord_exact = sorted(s_set, key=lambda s: spell_word(eta, s) + x)
        if ord_plain != ord_exact:
            naive_order_disagree += 1
            if example_disagree is None:
                example_disagree = (T, w, x, v, x_prime, I, D, eta, ord_plain, ord_exact)

        # Also check: does ordering by s + (v + (I[0],)) or s + v + (c_min,) ALWAYS agree with ord_exact?!
        # Wait: let's test s + v + (I[0],) vs s + v + (I[-1],) vs exact!
        # Wait: if s_1 is a prefix of s_2, then s_2 = s_1 + t.
        # In eta(s_1) + x vs eta(s_2) + x = eta(s_1) + eta(t) + x:
        # Compare x vs eta(t) + x!
        # Since x = eta(v) + x', and t starts with v + c for some c in I (Wait: DOES t start with v + c?
        # YES! Because s_2 is a return word to U, so at the end of s_1 inside s_2 we are NOT at U?
        # WAIT: if s_1 is a prefix of s_2, then in s_2 we start at U, go |s_1| steps, and arrive at a position
        # NOT in U (since s_2 is a first return to U)! So t = s_2[|s_1|:] starts with something NOT in U!!
        # Let's check what happens!

    print(f"Tested={tested}, decomp_fails={decomp_fails}, non_contiguous={non_contiguous}")
    print(f"U-return words NOT a prefix code (in B_w^*): {prefix_collision_cases}")
    print(f"Plain lex on s disagrees with exact eta(s)+x order: {naive_order_disagree}")
    if example_disagree is not None:
        T, w, x, v, xp, I, D, eta, op, oe = example_disagree
        print("  Example disagreement:")
        print(f"    T={T}, w={w}, x={x}, v={v}, x'={xp}, I={I}")
        print(f"    eta={eta}")
        print(f"    plain={op}")
        print(f"    exact={oe}")
        for s in oe:
            print(f"      s={s} -> eta(s)+x={spell_word(eta, s) + x}")


def test_h4_clustering_under_derivation():
    print("\n=== H4: BWT run-count transport & clustering preservation under derivation ===")
    # 1. Binary primitive necklaces n<=13: check r(D_w(T)) >= r(BWT(T)|_w), and Christoffel (r=2) preservation
    lb_fails = 0
    christoffel_checked = 0
    christoffel_noncluster = 0
    r_increases_binary = []

    for n in range(2, 13):
        for T in generate_primitive_necklaces(2, n):
            if len(set(T)) < 2:
                continue
            L_T = bwt_string(T)
            r_T = run_count(L_T)
            T_rows = ebwt_rows([T])
            # All distinct circular factors of length 1..n-1
            factors = set()
            for m in range(1, n):
                for i in range(n):
                    factors.add(cyclic_prefix(T, i, m))
            for w in factors:
                D, eta, occs = derive_single(T, w)
                occ_set = set(occs)
                L_T_w = tuple(L_T[r] for r, (_, pos) in enumerate(T_rows) if pos in occ_set)
                L_D = bwt_string(D)
                r_D = run_count(L_D)
                r_Tw = run_count(L_T_w)
                if r_D < r_Tw:
                    lb_fails += 1
                if r_T == 2:
                    christoffel_checked += 1
                    if r_D != len(set(D)):
                        christoffel_noncluster += 1
                if r_D > r_T and len(r_increases_binary) < 5:
                    r_increases_binary.append((T, w, r_T, r_D, len(set(D)), L_T, L_D))

    print(f"Binary n<=12: lb_fails={lb_fails}, christoffel_pairs={christoffel_checked}, "
          f"christoffel_noncluster={christoffel_noncluster}")
    print(f"Binary examples with r(D_w(T)) > r(T): {len(r_increases_binary)}")
    for ex in r_increases_binary[:3]:
        print("  ", ex)

    # 2. Ternary clustering words (r(T) == 3, |alph(T)| == 3) for n <= 11!
    print("\nScanning ternary clustering words (r(T)=3) for n<=10...")
    tern_cluster_words = 0
    tern_perfect_words = 0
    tern_noncluster_derivs = []
    tern_perfect_noncluster_derivs = []
    tern_r_increases = []

    for n in range(3, 11):
        for T in generate_primitive_necklaces(3, n):
            if len(set(T)) < 3:
                continue
            L_T = bwt_string(T)
            r_T = run_count(L_T)
            if r_T != 3:
                continue
            tern_cluster_words += 1
            # Perfectly clustering: L_T is monotonically decreasing (2...2 1...1 0...0)
            is_perfect = all(L_T[i] >= L_T[i + 1] for i in range(n - 1))
            if is_perfect:
                tern_perfect_words += 1
            factors = set()
            for m in range(1, n):
                for i in range(n):
                    factors.add(cyclic_prefix(T, i, m))
            for w in factors:
                D, eta, occs = derive_single(T, w)
                L_D = bwt_string(D)
                r_D = run_count(L_D)
                d_D = len(set(D))
                if r_D > d_D:
                    rec = (n, T, w, L_T, D, L_D, r_D, d_D, is_perfect, eta)
                    if len(tern_noncluster_derivs) < 10:
                        tern_noncluster_derivs.append(rec)
                    if is_perfect and len(tern_perfect_noncluster_derivs) < 10:
                        tern_perfect_noncluster_derivs.append(rec)
                if r_D > r_T and len(tern_r_increases) < 5:
                    tern_r_increases.append((n, T, w, L_T, D, L_D, r_D, d_D, is_perfect))

    print(f"Ternary clustering words n<=10: total={tern_cluster_words}, perfectly_clustering={tern_perfect_words}")
    print(f"Non-clustering derivations of ternary clustering words: {len(tern_noncluster_derivs)} (capped at 10)")
    for rec in tern_noncluster_derivs[:5]:
        n, T, w, LT, D, LD, rD, dD, isp, eta = rec
        print(f"  n={n}, perf={isp}, T={T}, w={w}, L_T={LT} -> D={D}, L_D={LD}, r_D={rD} > |B_w|={dD}, eta={eta}")
    print(f"Non-clustering derivations of PERFECTLY clustering ternary words: {len(tern_perfect_noncluster_derivs)} (capped at 10)")
    for rec in tern_perfect_noncluster_derivs[:5]:
        n, T, w, LT, D, LD, rD, dD, isp, eta = rec
        print(f"  n={n}, T={T}, w={w}, L_T={LT} -> D={D}, L_D={LD}, r_D={rD} > |B_w|={dD}, eta={eta}")
    print(f"Derivations of ternary clustering words with r(D_w(T)) > 3: {len(tern_r_increases)} (capped at 5)")
    for rec in tern_r_increases[:5]:
        print("  ", rec)


def test_h5_kbonacci_bwt_runs():
    print("\n=== H5: k-bonacci BWT runs vs return rank ===")
    for k, max_step in [(2, 13), (3, 14), (4, 13), (5, 11)]:
        print(f"\n{k}-bonacci standard words sigma^n(0):")
        for step in range(1, max_step + 1):
            w = standard_kbonacci(k, step)
            L = bwt_string(w)
            r = run_count(L)
            rc = cyclic_run_count(L)
            # Also check derived word at '0' and at '01' (if present)
            D0, eta0, _ = derive_single(w, (0,))
            r_D0 = run_count(bwt_string(D0))
            print(f"  step={step:2d}, |w|={len(w):5d}, |alph|={len(set(w))}, "
                  f"r(BWT)={r:3d}, r_cyc={rc:3d}, |B_0|={len(eta0)}, r(BWT(D_0))={r_D0:3d}")


if __name__ == "__main__":
    test_h1_multi_and_boundary()
    test_h2_branching_and_order_depth()
    test_h4_clustering_under_derivation()
    test_h5_kbonacci_bwt_runs()
