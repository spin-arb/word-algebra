"""Comprehensive exact verification suite for:
  - L1: Complete-return prefix code, omega-order isomorphism, primitivity/power
        transport, and strict composition functoriality (single & multi-necklace eBWT).
  - L2: Right-extension branching interval decomposition and Zero-Extra-Depth Order Law.
  - L3: Universal eBWT run-count monotonicity, first-letter-boundary deficit bound,
        universal return-alphabet bound, universal clustering closure, and minimal
        n=9 ternary counterexample to perfect-clustering preservation.
  - L4: Sum-of-widths identity, Arnoux-Rauzy vs IET branching-width dichotomy, and
        exact k-bonacci nested BWT identity (with exact exponents a_j, b_j) and
        closed-form run-count formula for k=2..6.

All finite checks are deterministic and report exact domains and counts.
"""
from __future__ import annotations

import itertools
import random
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
    kbonacci_bwt_rle,
    primitive_root,
    run_count,
    spell_word,
    standard_kbonacci,
    zero_extra_depth_branch,
)


def invert_bwt_single_cycle(L):
    n = len(L)
    if n == 0:
        return None
    FL = sorted(range(n), key=lambda i: (L[i], i))
    seen = [False] * n
    cur = 0
    word = []
    for _ in range(n):
        if seen[cur]:
            return None
        seen[cur] = True
        word.append(L[FL[cur]])
        cur = FL[cur]
    if cur != 0:
        return None
    w = tuple(word)
    if primitive_root(w)[1] != 1:
        return None
    return w


def verify_L1() -> None:
    print("[L1] Complete-return prefix code, omega-order iso, primitivity/power, eBWT composition")
    # 1. Exhaustive single-necklace: binary n<=10, ternary n<=6, all factors len 0..n+2
    pairs = 0
    for d, nmax in [(2, 10), (3, 6)]:
        for n in range(1, nmax + 1):
            for T in generate_primitive_necklaces(d, n):
                factors = {()}
                for m in range(1, n + 3):
                    for i in range(n):
                        factors.add(cyclic_prefix(T, i, m))
                T_rows = ebwt_rows([T])
                for w in factors:
                    pairs += 1
                    D, eta, occs = derive_single(T, w)
                    assert is_prefix_code([r + w for r in eta.values()])
                    assert is_primitive(D)
                    # Power transport T^2 and T^3 (including |w| > |T|)
                    for mult in (2, 3):
                        Dm, etam, _ = derive_single(T * mult, w)
                        assert Dm == D * mult and etam == eta
                    # Order isomorphism
                    occ_set = set(occs)
                    w_rows = [pos for _, pos in T_rows if pos in occ_set]
                    D_rows = [occs[pos] for _, pos in ebwt_rows([D])]
                    assert D_rows == w_rows
    print(f"  PASS single exhaustive (binary n<=10, ternary n<=6, |w|<=n+2): {pairs} (T,w) pairs")

    # 2. Exhaustive composition on binary n<=8 (all w, all v) + random multi-necklace (2500 cases)
    comp_exh = 0
    for n in range(1, 9):
        for T in generate_primitive_necklaces(2, n):
            factors = {()}
            for m in range(1, n + 1):
                for i in range(n):
                    factors.add(cyclic_prefix(T, i, m))
            for w in factors:
                D, eta, _ = derive_single(T, w)
                v_factors = {()}
                for m in range(1, len(D) + 1):
                    for j in range(len(D)):
                        v_factors.add(cyclic_prefix(D, j, m))
                for v in v_factors:
                    comp_exh += 1
                    DD, eta_v, _ = derive_single(D, v)
                    u = spell_word(eta, v) + w
                    Du, eta_u, _ = derive_single(T, u)
                    comp_eta = {sym: spell_word(eta, rv) for sym, rv in eta_v.items()}
                    assert DD == Du and comp_eta == eta_u
    print(f"  PASS single exhaustive composition (binary n<=8, all w, all v): {comp_exh} triples")

    rng = random.Random(20261206)
    multi_cases = 0
    dup_cases = 0
    for case in range(2500):
        c = rng.randint(2, 4)
        d = rng.choice([2, 3, 4])
        M = []
        for _ in range(c):
            T = tuple(rng.randrange(d) for _ in range(rng.randint(2, 11)))
            M.append(primitive_root(T)[0])
        if case % 5 == 0:
            # Force duplicate necklaces in M to verify tie handling
            M.append(M[0])
            dup_cases += 1
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(0, len(T0) + 2))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        assert is_prefix_code([r + w for r in eta.values()])
        assert all(is_primitive(D) for D in D_M)
        # Order isomorphism on eBWT rows (comparing infinite periodic words)
        active_set = {(active[a], p) for a, occs in enumerate(active_occs) for p in occs}
        M_rows = ebwt_rows(M)
        w_M_rows = [rp for rp in M_rows if rp in active_set]
        D_rows = ebwt_rows(D_M)
        assert len(w_M_rows) == len(D_rows)
        for (mi, mp), (di, dp) in zip(w_M_rows, D_rows):
            mi_exp = active[di]
            mp_exp = active_occs[di][dp]
            L = len(M[mi]) + len(M[mi_exp])
            assert cyclic_prefix(M[mi], mp, L) == cyclic_prefix(M[mi_exp], mp_exp, L)
        # Strict composition with v in D_M[0]
        D0 = D_M[0]
        v = cyclic_prefix(D0, rng.randrange(len(D0)), rng.randint(0, len(D0) + 1))
        DD_M, eta_v, active2, _ = derive_multiset(D_M, v)
        u = spell_word(eta, v) + w
        Du_M, eta_u, active_u, _ = derive_multiset(M, u)
        comp_eta = {sym: spell_word(eta, rv) for sym, rv in eta_v.items()}
        assert DD_M == Du_M and comp_eta == eta_u and [active[a] for a in active2] == active_u
        multi_cases += 1
    print(f"  PASS multi-necklace eBWT (including {dup_cases} duplicate-necklace cases): {multi_cases} systems")


def verify_L2() -> None:
    print("[L2] Right-extension branching interval decomposition & Zero-Extra-Depth Order Law")
    rng = random.Random(314159)
    tested = 0
    multi_piece = 0
    single_piece = 0
    plain_lex_disagrees = 0
    for _ in range(6000):
        c = rng.choice([1, 1, 2, 3])
        d = rng.choice([2, 3, 4])
        M = [primitive_root(tuple(rng.randrange(d) for _ in range(rng.randint(6, 28))))[0] for _ in range(c)]
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(0, min(3, len(T0))))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        # Pick an occurrence of w in M[active[0]] and extend to x
        a0 = active[0]
        p0 = rng.choice(active_occs[0])
        x = cyclic_prefix(M[a0], p0, len(w) + rng.randint(1, 6))
        v, x_prime = decompose_right_extension(w, x, eta)
        I = branching_interval(w, x_prime, eta)
        assert I and I == list(range(I[0], I[-1] + 1)), "I not contiguous!"
        # Verify exact match of occurrences U across all active necklaces
        U_actual_by_neck = []
        s_set = set()
        for idx_d, (mi, occs) in enumerate(zip(active, active_occs)):
            D = D_M[idx_d]
            x_occs = set(cyclic_occurrences(M[mi], x))
            U_act = {j for j, p in enumerate(occs) if p in x_occs}
            if x_prime == w:
                U_pred = {j for j in range(len(D)) if cyclic_prefix(D, j, len(v)) == v}
            else:
                I_set = set(I)
                U_pred = {
                    j for j in range(len(D))
                    if cyclic_prefix(D, j, len(v)) == v
                    and D[(j + len(v)) % len(D)] in I_set
                }
            assert U_act == U_pred
            U_actual_by_neck.append(sorted(U_act))
            kU = len(U_act)
            if kU > 0:
                Us = sorted(U_act)
                for q in range(kU):
                    j0 = Us[q]
                    j1 = Us[(q + 1) % kU]
                    L = (j1 - j0) % len(D) if kU > 1 else len(D)
                    s_set.add(cyclic_prefix(D, j0, L))

        # Check piece count (active right-extensions of v in I)
        if x_prime == w:
            single_piece += 1
        else:
            seen_c = set()
            for idx_d, U_list in enumerate(U_actual_by_neck):
                D = D_M[idx_d]
                for j in U_list:
                    seen_c.add(D[(j + len(v)) % len(D)])
            if len(seen_c) == 1:
                single_piece += 1
            else:
                multi_piece += 1

        # Verify Zero-Extra-Depth Order Law
        ord_exact = sorted(s_set, key=lambda s: spell_word(eta, s) + x)
        if sorted(s_set) != ord_exact:
            plain_lex_disagrees += 1
        if x_prime == w:
            assert is_prefix_code([s + v for s in s_set])
            assert sorted(s_set, key=lambda s: s + v) == ord_exact
        else:
            for c_star in (I[0], I[len(I) // 2], I[-1]):
                assert is_prefix_code([s + v + (c_star,) for s in s_set])
                assert sorted(s_set, key=lambda s: s + v + (c_star,)) == ord_exact
        tested += 1
    print(f"  PASS branching + zero-extra-depth order law: {tested} cases "
          f"(single-context={single_piece}, multi-context={multi_piece}, plain-lex-disagrees={plain_lex_disagrees})")


def verify_L3() -> None:
    print("[L3] Universal eBWT run monotonicity, fb-deficit, return-alphabet bound & clustering closure")
    # 1. Exhaustive binary n<=12 and ternary n<=8 (all factors w)
    exh_pairs = 0
    for d, nmax in [(2, 12), (3, 8)]:
        for n in range(1, nmax + 1):
            for T in generate_primitive_necklaces(d, n):
                L_T = bwt_string(T)
                r_T = run_count(L_T)
                rows_T = ebwt_rows([T])
                F_T = tuple(T[pos] for _, pos in rows_T)
                b_fb = sum(1 for i in range(n - 1) if F_T[i] != F_T[i + 1] and L_T[i] != L_T[i + 1])
                is_clust = (r_T == len(set(T)))
                factors = set()
                for m in range(1, n + 1):
                    for i in range(n):
                        factors.add(cyclic_prefix(T, i, m))
                for w in factors:
                    exh_pairs += 1
                    D, eta, occs = derive_single(T, w)
                    occ_set = set(occs)
                    L_Tw = tuple(L_T[r] for r, (_, pos) in enumerate(rows_T) if pos in occ_set)
                    L_D = bwt_string(D)
                    r_D = run_count(L_D)
                    assert run_count(L_Tw) <= r_D <= r_T - b_fb
                    assert len(eta) <= r_D <= r_T - b_fb
                    if is_clust:
                        assert r_D == len(eta)
                        if d == 2:
                            # Christoffel: D_w(T) is again Christoffel (perfectly clustering) or unary
                            assert all(L_D[i] >= L_D[i + 1] for i in range(len(L_D) - 1))
    print(f"  PASS exhaustive binary n<=12 & ternary n<=8: {exh_pairs} (T,w) pairs")

    # 2. Direct clustering enumeration: d=3 n<=16 (all factors for n<=12, len<=6 for n>12), d=4 n<=12
    for d, nmax in [(3, 16), (4, 12)]:
        perms = list(itertools.permutations(range(d)))
        c_words = 0
        c_derivs = 0
        min_nonperf_n = None
        min_nonperf_witnesses = []

        def comps(rem, parts):
            if parts == 1:
                yield (rem,)
                return
            for x in range(1, rem - parts + 2):
                for rest in comps(rem - x, parts - 1):
                    yield (x,) + rest

        for n in range(d, nmax + 1):
            for counts in comps(n, d):
                for pi in perms:
                    L = tuple(sym for sym, cnt in zip(pi, counts) for _ in range(cnt))
                    T = invert_bwt_single_cycle(L)
                    if T is None:
                        continue
                    c_words += 1
                    is_perf = (pi == tuple(range(d - 1, -1, -1)))
                    max_m = n - 1 if n <= 12 else 6
                    factors = set()
                    for m in range(1, max_m + 1):
                        for i in range(n):
                            factors.add(cyclic_prefix(T, i, m))
                    for w in factors:
                        c_derivs += 1
                        D, eta, _ = derive_single(T, w)
                        L_D = bwt_string(D)
                        r_D = run_count(L_D)
                        assert r_D == len(eta) <= d
                        if is_perf:
                            is_D_perf = all(L_D[i] >= L_D[i + 1] for i in range(len(L_D) - 1))
                            if not is_D_perf:
                                if min_nonperf_n is None or n < min_nonperf_n:
                                    min_nonperf_n = n
                                    min_nonperf_witnesses = [(T, w, D, L_D, eta)]
                                elif n == min_nonperf_n:
                                    min_nonperf_witnesses.append((T, w, D, L_D, eta))
        print(f"  PASS direct clustering d={d}, n<={nmax}: {c_words} words, {c_derivs} derivations, "
              f"all clustering; minimal non-perfect-preserving length n={min_nonperf_n} "
              f"({len(min_nonperf_witnesses)} (T,w) witnesses at n={min_nonperf_n})")
        if d == 3:
            assert min_nonperf_n == 9
            T0, w0, D0, LD0, eta0 = min_nonperf_witnesses[0]
            print(f"    Minimal d=3 non-perfect witness: T={T0}, w={w0}, D={D0}, L_D={LD0}, eta={eta0}")

    # 3. Multi-necklace eBWT monotonicity + clustering closure (3000 random systems)
    rng = random.Random(271828)
    m_checked = 0
    for _ in range(3000):
        c = rng.randint(2, 4)
        d = rng.choice([2, 3, 4])
        M = [primitive_root(tuple(rng.randrange(d) for _ in range(rng.randint(3, 12))))[0] for _ in range(c)]
        L_M = ebwt_string(M)
        rows_M = ebwt_rows(M)
        F_M = tuple(M[idx][pos] for idx, pos in rows_M)
        r_M = run_count(L_M)
        b_fb = sum(1 for i in range(len(L_M) - 1) if F_M[i] != F_M[i + 1] and L_M[i] != L_M[i + 1])
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(1, len(T0)))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        L_D = ebwt_string(D_M)
        r_D = run_count(L_D)
        active_set = {(active[a], p) for a, occs in enumerate(active_occs) for p in occs}
        L_Mw = tuple(L_M[i] for i, rp in enumerate(rows_M) if rp in active_set)
        assert run_count(L_Mw) <= r_D <= r_M - b_fb
        assert len(eta) <= r_D <= r_M - b_fb
        if r_M == len(set(L_M)):
            assert r_D == len(eta)
        m_checked += 1
    print(f"  PASS multi-necklace eBWT monotonicity/fb-deficit/return-bound: {m_checked} systems")


def kbonacci_C_seq(k: int, max_r: int) -> list[int]:
    """C_r^(k) = |sigma_k^r(0)|_0 for r = 0..max_r."""
    # C_0 = 1, C_1 = 1, C_r = T_{r-1} for r>=1, where T_0=1, T_m = 2^m for 0<=m<k,
    # and T_m = sum_{i=1}^k T_{m-i} for m>=k.
    T = [1]
    for m in range(1, max_r + 1):
        if m < k:
            T.append(2 ** m)
        else:
            T.append(sum(T[m - k:m]))
    return [1] + T[:max_r]


def verify_L4() -> None:
    print("[L4] Sum-of-widths identity, branching-width dichotomy, and k-bonacci exact nested BWT")
    # 1. Sum-of-widths identity across exhaustive binary n<=10 and ternary n<=6
    sw_checked = 0
    for d, nmax in [(2, 10), (3, 6)]:
        for n in range(2, nmax + 1):
            for T in generate_primitive_necklaces(d, n):
                factors = set()
                for m in range(1, n):
                    for i in range(n):
                        factors.add(cyclic_prefix(T, i, m))
                for w in factors:
                    sw_checked += 1
                    _, eta, _ = derive_single(T, w)
                    _, ep, _ = extension_graph(T, w)
                    widths = [len(branching_interval(w, w + (b,), eta)) for b in sorted(ep)]
                    assert sum(widths) == len(eta)
    print(f"  PASS sum-of-widths identity exhaustive (binary n<=10, ternary n<=6): {sw_checked} pairs")

    # 2. Exact k-bonacci nested BWT identity (including exact exponents a_j, b_j) and closed-form run count
    k_checked = 0
    for k, max_n in [(2, 14), (3, 14), (4, 13), (5, 11), (6, 12)]:
        C = kbonacci_C_seq(k, max_n + 2)
        C_get = lambda r: 0 if r < 0 else C[r]
        # Build w_k = sigma^(k-1)(0) ... sigma(0) 0
        wk = tuple(ch for step in range(k - 1, -1, -1) for ch in standard_kbonacci(k, step))
        assert len(wk) == 2 ** k - 1
        assert wk == wk[::-1]  # palindrome
        for n in range(0, max_n + 1):
            wn = standard_kbonacci(k, n)
            Ln = bwt_string(wn)
            r_actual = run_count(Ln)
            # Check closed-form run count
            if k == 2:
                r_formula = 1 if n == 0 else 2
            else:
                q, j = divmod(n, k)
                r_formula = (n + 1) if q == 0 else (2 * (k - 1) * q + 1 + min(j, k - 2))
            assert r_actual == r_formula, f"k={k}, n={n}: got {r_actual}, expected {r_formula}"
            # Check exact base-case BWT word for 0 <= n <= k-1
            if n < k:
                if n == 0:
                    L_expected = (0,)
                else:
                    parts = [n]
                    for sym in range(n - 1, -1, -1):
                        parts.extend([sym] * (2 ** (n - 1 - sym)))
                    L_expected = tuple(parts)
                assert Ln == L_expected, f"base mismatch k={k}, n={n}"
            else:
                # Check exact nested BWT formula with explicit a_j(n), b_j(n)
                L_prev = bwt_string(standard_kbonacci(k, n - k))
                pref = []
                for j in range(1, k):
                    aj = sum(C_get(n - j - c) for c in range(k - j, k))
                    assert aj >= 1
                    pref.extend([j] * aj)
                suff = []
                for j in range(k - 2, -1, -1):
                    bj = sum(C_get(n - j - c) for c in range(1, k - j))
                    assert bj >= 1
                    suff.extend([j] * bj)
                L_expected = tuple(pref) + L_prev + tuple(suff)
                assert Ln == L_expected, f"nested BWT mismatch k={k}, n={n}"
                # Also verify L_prev sits at the exact w_k-block and D_{w_k}(wn) == wn_prev
                Dw, etaw, _ = derive_single(wn, wk)
                assert Dw == standard_kbonacci(k, n - k)
                assert len(etaw) == min(k, n - k + 1) or len(etaw) == len(set(Dw))
            k_checked += 1
        print(f"  PASS k={k}-bonacci (0<=n<={max_n}, max |w|={len(standard_kbonacci(k, max_n))}): "
              f"exact BWT word + nested formula + run count formula")

    # 3. Verify Arnoux-Rauzy vs 3-IET branching-width contrast
    t8 = standard_kbonacci(3, 8)
    ar_bs = 0
    for m in range(1, 20):
        seen = set()
        for i in range(len(t8)):
            w = cyclic_prefix(t8, i, m)
            if w in seen:
                continue
            seen.add(w)
            em, ep, eb = extension_graph(t8, w)
            if len(em) >= 2 and len(ep) >= 2:
                _, eta, _ = derive_single(t8, w)
                widths = [len(branching_interval(w, w + (b,), eta)) for b in sorted(ep)]
                assert len(eta) == 3 and len(ep) == 3 and widths == [1, 1, 1] and is_tree_bipartite(em, ep, eb)
                ar_bs += 1
    # 3-IET word n=40, L = 2^10 1^13 0^17
    L_iet = (2,) * 10 + (1,) * 13 + (0,) * 17
    T_iet = invert_bwt_single_cycle(L_iet)
    assert T_iet is not None and run_count(bwt_string(T_iet)) == 3
    iet_bs = 0
    for m in range(1, 10):
        seen = set()
        for i in range(len(T_iet)):
            w = cyclic_prefix(T_iet, i, m)
            if w in seen:
                continue
            seen.add(w)
            em, ep, eb = extension_graph(T_iet, w)
            _, eta, _ = derive_single(T_iet, w)
            if len(ep) == 2 and len(eta) == 3:
                widths = sorted(len(branching_interval(w, w + (b,), eta)) for b in ep)
                assert widths == [1, 2] and is_tree_bipartite(em, ep, eb)
                iet_bs += 1
    print(f"  PASS Arnoux-Rauzy vs 3-IET dichotomy: t_8 had {ar_bs} bispecials all widths=[1,1,1]; "
          f"3-IET (n=40) had {iet_bs} right-specials (|R|=3) all widths=[1,2]")


def verify_constructions_C2_C4() -> None:
    print("[C2/C4] Direct verification of zero_extra_depth_branch (C2) & O(n) kbonacci_bwt_rle (C4)")
    # C2: verify exact equality of D_x(M) and composed spelling map eta_w o theta_x == eta_x
    # while passing ONLY truncated prefixes of eta[c]+w of length |x'| to zero_extra_depth_branch!
    rng = random.Random(202612)
    c2_checked = 0
    for _ in range(3000):
        c = rng.choice([1, 2, 3])
        d = rng.choice([2, 3, 4])
        M = [primitive_root(tuple(rng.randrange(d) for _ in range(rng.randint(5, 22))))[0] for _ in range(c)]
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(1, min(3, len(T0))))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        a0 = active[0]
        p0 = rng.choice(active_occs[0])
        x = cyclic_prefix(M[a0], p0, len(w) + rng.randint(1, 5))
        _, x_prime = decompose_right_extension(w, x, eta)
        # Strictly truncate complete returns to length |x'|
        eta_trunc = {sym: (r + w)[:len(x_prime)] for sym, r in eta.items()}
        Dx_pred, theta_x, _, _ = zero_extra_depth_branch(D_M, eta_trunc, w, x, eta_for_v=eta)
        Dx_direct, eta_x_direct, _, _ = derive_multiset(M, x)
        comp_eta_x = {sym: spell_word(eta, s) for sym, s in theta_x.items()}
        assert Dx_pred == Dx_direct and comp_eta_x == eta_x_direct
        c2_checked += 1
    print(f"  PASS C2 zero_extra_depth_branch (strictly truncated eta_prefix of depth |x'|): {c2_checked} cases")

    # C4: verify kbonacci_bwt_rle expands to exact bwt_string for k=2..6, plus test n=100 scalability
    c4_checked = 0
    for k, max_n in [(2, 14), (3, 14), (4, 13), (5, 11), (6, 12)]:
        for n in range(0, max_n + 1):
            runs = kbonacci_bwt_rle(k, n)
            expanded = tuple(sym for sym, cnt in runs for _ in range(cnt))
            actual = bwt_string(standard_kbonacci(k, n))
            assert expanded == actual
            assert all(runs[i][0] != runs[i + 1][0] for i in range(len(runs) - 1))
            c4_checked += 1
    # Check O(n) scalability on Tribonacci n=100 (length > 10^26)
    runs_100 = kbonacci_bwt_rle(3, 100)
    total_len_100 = sum(cnt for _, cnt in runs_100)
    assert len(runs_100) == 4 * 33 + 1 + 1 == 134
    print(f"  PASS C4 kbonacci_bwt_rle: {c4_checked} exact materialised matches; "
          f"Tribonacci n=100 has |t_100|={total_len_100} and r(BWT)={len(runs_100)} computed in O(n)")


if __name__ == "__main__":
    verify_L1()
    verify_L2()
    verify_L3()
    verify_L4()
    verify_constructions_C2_C4()
    print("\nALL VERIFICATION CHECKS PASSED.")
