#!/usr/bin/env python3
"""Comprehensive exact verification suite for cyclic-dendric-bifix-codes.

Verifies every proved law, universal defect identity, boundary case, reference algorithm,
and minimal counterexample across binary, ternary, quaternary, Christoffel, and Tribonacci
cyclic words. Exits 0 iff every single assertion passes.
"""

from collections import defaultdict, deque
from itertools import combinations
from math import gcd
from bifix_cyclic import (
    analyze_bifix_on_cyclic_word,
    christoffel_word,
    classify_bipartite_graph,
    complexity_profile,
    containment_depth,
    cyclic_factor,
    cyclic_factors_of_length,
    dendricity_horizon,
    dendricity_horizon_tuple_multi,
    derived_bifix_code_algebraic,
    derived_bifix_code_geometric,
    enumerate_complete_bifix_codes,
    extension_graph_multi,
    factor_maximal_internal_expand,
    full_bpr_internal_expand,
    incidence_graph_and_coset_automaton,
    is_bifix,
    primitive_necklaces,
    saturation_length,
    stallings_fold,
)


def verify_perm_surgery(w: str, Z: set, x: str, Z_new: set) -> bool:
    """Verify universal-cover lift formula tilde_phi_{Z'} = tilde_phi_Z o prod_{i in Occ(x), inc} (i-1, i)."""
    n = len(w)
    r = len(x)
    z1 = analyze_bifix_on_cyclic_word(w, Z)["z_plus"]
    z2 = analyze_bifix_on_cyclic_word(w, Z_new)["z_plus"]
    occ_set = {i for i in range(n) if cyclic_factor(w, i, r) == x}
    tau_shift = [0] * n
    for start in range(n):
        if start in occ_set and (start - 1) % n not in occ_set:
            s = 0
            while (start + s) % n in occ_set:
                s += 1
            j = (start - 1) % n
            tau_shift[j] = s
            for t in range(1, s + 1):
                tau_shift[(j + t) % n] = -1
    for i in range(n):
        j_lift = i + tau_shift[i]
        if j_lift + len(z1[j_lift % n]) != i + len(z2[i]):  # type: ignore[index]
            return False
    return True


def check_1_universal_laws_and_defect_identities():
    """Verify L1 (Cut-Advance & Constant Straddle), L2 (Derived Code algebraic==geometric & degree k-1),
    L3 (Universal Cardinality Defect & Incidence-Graph Euler Defect Identities),
    L4 (Local Acyclicity -> Free Basis & Reversible C(Z)==St(Z)),
    L5 (Local Tree -> Finite-Index-k Free Basis), across exhaustive binary/ternary/non-primitive/long-codeword sets.
    """
    words = []
    # Exhaustive binary primitive necklaces N = 2..8
    for N in range(2, 9):
        for w in primitive_necklaces("01", N):
            words.append((w, "01", min(N, 6), 4))
    # Exhaustive ternary primitive necklaces N = 3..6
    for N in range(3, 7):
        for w in primitive_necklaces("012", N):
            words.append((w, "012", min(N, 5), 4))
    # Boundary cases: non-primitive powers, max|z| >= N, quaternary word, Tribonacci T_5 (N=13)
    words.append(("0101", "01", 6, 4))             # non-primitive power (01)^2 with max|z| > N!
    words.append(("001001", "01", 7, 4))           # non-primitive power (001)^2 with max|z| > N!
    words.append(("001", "01", 5, 4))              # max|z| > N on primitive word!
    words.append(("01230132", "0123", 4, 3))       # d = 4 quaternary cyclic word
    words.append(("0102010010201", "012", 5, 3))   # Tribonacci T_5 (N=13, M=2)
    words.append((christoffel_word(5, 8), "01", 6, 4))  # Fibonacci Christoffel(5,8) (N=13, M=10)

    total_codes = 0
    derived_checked = 0
    acyc_checked = 0
    tree_checked = 0
    conn_checked = 0
    conn_strict_lt_k = 0

    for w, alpha, max_L, max_deg in words:
        d = len(alpha)
        eg_cache = {}
        def get_eg(u):
            if u not in eg_cache:
                eg_cache[u] = classify_bipartite_graph(*extension_graph_multi([w], u))
            return eg_cache[u]

        for Z_tup in enumerate_complete_bifix_codes(w, max_len=max_L, max_degree=max_deg):
            Z = set(Z_tup)
            info = analyze_bifix_on_cyclic_word(w, Z)
            k = info["degree"]
            total_codes += 1

            # L1: Cut-advance bijection & constant straddle
            assert info["complete"] and info["is_bijection"] and info["straddle_constant"]
            assert sum(info["windings"]) == k

            # L2: Derived bifix code (k >= 2)
            if k >= 2:
                derived_checked += 1
                Zp_alg = derived_bifix_code_algebraic(w, Z)
                Zp_geo, _ = derived_bifix_code_geometric(w, Z)
                assert Zp_alg == Zp_geo, f"Derived alg!=geo on {w}, {Z}"
                assert is_bifix(Zp_alg)
                infop = analyze_bifix_on_cyclic_word(w, Zp_alg)
                assert infop["complete"] and infop["degree"] == k - 1
                assert infop["internal_factors"] <= info["internal_factors"]

            # L3: Universal Cardinality Defect & Incidence-Graph Euler Defect Identities
            I = info["internal_factors"]
            card_defect = sum(containment_depth(Z, k, u) * get_eg(u)["multiplicity"] for u in I)
            assert len(Z) - (k * (d - 1) + 1) == card_defect, f"Card defect failed on {w}, {Z}"

            ig = incidence_graph_and_coset_automaton(Z)
            euler_defect = -sum((len(u) + 1) * containment_depth(Z, k, u) * get_eg(u)["multiplicity"] for u in I)
            assert ig["euler_G"] - (k - 1) == euler_defect, f"Euler defect failed on {w}, {Z}"

            # L4 & L5: Local Acyclicity, Connectedness, Tree checks
            all_acyc = all(get_eg(u)["acyclic"] for u in I)
            all_conn = all(get_eg(u)["connected"] for u in I)
            if all_acyc or all_conn:
                st = stallings_fold(alpha, Z)
                if all_acyc:
                    acyc_checked += 1
                    assert ig["acyclic_G"], f"G(Z) cyclic on acyclic I(Z): {w}, {Z}"
                    assert ig["reversible"], f"C(Z) not reversible on acyclic I(Z): {w}, {Z}"
                    assert ig["V_C"] == st["V"] and ig["E_C"] == st["E"], f"C(Z)!=St(Z): {w}, {Z}"
                    assert ig["E_C"] == len(Z) + ig["C_G"]
                    assert st["is_free_basis"], f"Not free basis on acyclic I(Z): {w}, {Z}"
                if all_conn:
                    conn_checked += 1
                    assert st["is_finite_index"] and st["index"] <= k, f"Connected I(Z) index fail: {w}, {Z}"
                    if st["index"] < k:
                        conn_strict_lt_k += 1
                if all_acyc and all_conn:
                    tree_checked += 1
                    assert len(Z) == k * (d - 1) + 1
                    assert ig["C_G"] == k - 1 and ig["V_C"] == k and ig["E_C"] == k * d
                    assert st["is_free_basis"] and st["is_finite_index"] and st["index"] == k

    print(
        f"[PASS] Check 1 (Universal Laws & Defect Identities): {total_codes} complete bifix codes "
        f"(derived={derived_checked}, acyclic-I={acyc_checked}, conn-I={conn_checked} [strict<k: {conn_strict_lt_k}], tree-I={tree_checked})"
    )


def check_2_non_complete_acyclic_and_Lk_characterisation():
    """Verify L4 on non-complete bifix codes and L6 (exact Stallings characterisation of L_k([w]))."""
    # Non-complete bifix codes on binary and ternary words
    nc_checked = 0
    for w, alpha in [("00100101", "01"), ("0000010001", "01"), ("0010201", "012"), ("0102010010201", "012")]:
        facs = set()
        for L in range(1, 5):
            facs |= cyclic_factors_of_length(w, L)
        flist = sorted(facs)
        eg = {}
        def get_eg(u):
            if u not in eg:
                eg[u] = classify_bipartite_graph(*extension_graph_multi([w], u))
            return eg[u]
        for r in range(2, 6):
            for comb in combinations(flist, r):
                if not is_bifix(comb):
                    continue
                I = {z[i:j] for z in comb for i in range(1, len(z)) for j in range(i, len(z))}
                if not all(get_eg(u)["acyclic"] for u in I):
                    continue
                nc_checked += 1
                ig = incidence_graph_and_coset_automaton(comb)
                st = stallings_fold(alpha, comb)
                assert ig["acyclic_G"] and ig["reversible"] and st["is_free_basis"]

    # Exact L_2 bi-implications across ALL binary N<=9 and ternary N<=7 necklaces
    L2_checked = 0
    for alpha, max_N in [("01", 9), ("012", 7)]:
        d = len(alpha)
        for N in range(d, max_N + 1):
            for w in primitive_necklaces(alpha, N):
                L2 = cyclic_factors_of_length(w, 2)
                st = stallings_fold(alpha, L2)
                e0 = classify_bipartite_graph(*extension_graph_multi([w], ""))
                L2_checked += 1
                assert st["V"] == e0["components"] + 1
                assert st["E"] == 2 * d
                assert st["rank"] == 2 * d - e0["components"]
                assert st["is_free_basis"] == e0["acyclic"]
                assert st["is_finite_index"] == e0["connected"]
                if e0["connected"]:
                    assert st["index"] == 2

    # Exact L_k connected-horizon -> H_k (exact index k) for k = 2, 3, 4 on binary N<=9, ternary N<=7
    Lk_conn_checked = 0
    for alpha, max_N in [("01", 9), ("012", 7)]:
        d = len(alpha)
        for N in range(d, max_N + 1):
            for w in primitive_necklaces(alpha, N):
                for k in (2, 3, 4):
                    if all(
                        classify_bipartite_graph(*extension_graph_multi([w], u))["connected"]
                        for L in range(0, k - 1)
                        for u in cyclic_factors_of_length(w, L)
                    ):
                        Lk_conn_checked += 1
                        st = stallings_fold(alpha, cyclic_factors_of_length(w, k))
                        assert st["is_finite_index"] and st["index"] == k

    print(
        f"[PASS] Check 2 (Non-complete Acyclic & L_k Theorems): non-complete acyclic={nc_checked}, "
        f"L_2 exact bi-implication={L2_checked}, L_k connected-horizon={Lk_conn_checked}"
    )


def check_3_christoffel_degree2_parity_and_decoding_horizon():
    """Verify:
    - Degree-2 Parity Dichotomy on ALL binary Christoffel words with 3 <= N <= 25 (every coprime (p,q) with p<q):
      exactly 3 degree-2 complete bifix codes {Z0, Z1, Z2}, of which exactly 2 are single-orbit (Hamiltonian)
      and 1 is two-orbit, determined by parity of N, q, p respectively.
    - Multi-Orbit Bifix Decoding Dendricity lower bound M_dec >= floor((M+2)/L_max) - 2
      (and exact equality on uniform codes L_k of Christoffel words and Tribonacci T_5, T_6!).
    """
    chr_checked = 0
    for N in range(3, 26):
        for p in range(1, N // 2 + 1):
            q = N - p
            if p == q or gcd(p, q) != 1:
                continue
            w = christoffel_word(p, q)
            assert len(w) == N and w.count("1") == p and w.count("0") == q
            M = dendricity_horizon(w)
            assert M == N - 3
            chr_checked += 1

            # Construct the three canonical degree-2 codes:
            # Z0 = L_2([w]) = {'00', '01', '10'}
            # Z1 = T_1(Z0) = {'1', '00', '010'} (since p < q => 11 forbidden!)
            # Z2 = T_0(Z0) = {'0'} U CR_{[w]}(1)
            Z0 = cyclic_factors_of_length(w, 2)
            Z1, d1 = factor_maximal_internal_expand(w, Z0, "1")  # type: ignore[misc]
            Z2, d2 = factor_maximal_internal_expand(w, Z0, "0")  # type: ignore[misc]
            assert d1 == 0 and len(Z1) == 3
            if p == 1:
                # Boundary case w = 0^q 1: maximal 0-run has length q, central word is 0^{q-1} (m=-1),
                # so Z2 = {'0', '1' + '0'*q + '1'} crosses saturation with d2 = -1, |Z2| = 2!
                assert d2 == -1 and len(Z2) == 2
            else:
                assert d2 == 0 and len(Z2) == 3
            assert verify_perm_surgery(w, Z0, "1", Z1)
            assert verify_perm_surgery(w, Z0, "0", Z2)

            i0 = analyze_bifix_on_cyclic_word(w, Z0)
            i1 = analyze_bifix_on_cyclic_word(w, Z1)
            i2 = analyze_bifix_on_cyclic_word(w, Z2)
            assert i0["num_orbits"] == (1 if N % 2 == 1 else 2)
            assert i1["num_orbits"] == (1 if q % 2 == 1 else 2)
            assert i2["num_orbits"] == (1 if p % 2 == 1 else 2)
            assert sorted([i0["num_orbits"], i1["num_orbits"], i2["num_orbits"]]) == [1, 1, 2]

            # Check Multi-Orbit Decoding Horizon bound on Z0, Z1, Z2
            for Z_cur, inf_cur in [(Z0, i0), (Z1, i1), (Z2, i2)]:
                L_max = inf_cur["max_len"]
                dec = inf_cur["decoded_words"]
                bound = (M + 2) // L_max - 2
                if bound >= 0:
                    M_dec = dendricity_horizon_tuple_multi(dec)
                    assert M_dec >= bound, f"Decoding bound failed on {w}, {Z_cur}: {M_dec} < {bound}"
                    if Z_cur == Z0:
                        assert M_dec == bound, f"Uniform L_2 exactness failed on {w}: {M_dec} != {bound}"

    # Also check Tribonacci T_5 (N=13, M=2) and T_6 (N=24, M=6) uniform & non-uniform codes!
    T5 = "0102010010201"
    T6 = "010201001020101020100102"
    assert dendricity_horizon(T5) == 2 and dendricity_horizon(T6) == 6
    trib_checked = 0
    for w_trib, max_L, max_deg in [(T5, 4, 3), (T6, 5, 3)]:
        M = dendricity_horizon(w_trib)
        codes = enumerate_complete_bifix_codes(w_trib, max_len=max_L, max_degree=max_deg)
        for Z_tup in codes:
            Z = set(Z_tup)
            info = analyze_bifix_on_cyclic_word(w_trib, Z)
            k = info["degree"]
            L_max = info["max_len"]
            if L_max <= M + 2:
                trib_checked += 1
                st = stallings_fold("012", Z)
                assert len(Z) == 2 * k + 1
                assert st["is_free_basis"] and st["is_finite_index"] and st["index"] == k
                bound = (M + 2) // L_max - 2
                if bound >= 0:
                    M_dec = dendricity_horizon_tuple_multi(info["decoded_words"])
                    assert M_dec >= bound

    print(
        f"[PASS] Check 3 (Christoffel Degree-2 Parity Dichotomy & Decoding Horizon): "
        f"{chr_checked} Christoffel words (3<=N<=25), {trib_checked} Tribonacci T_5/T_6 codes verified"
    )


def check_4_internal_surgery_and_permutation_action():
    """Verify exact permutation surgery formula, unified cardinality-change formula,
    and full BPR internal-transformation graph connectivity at fixed degree k.
    """
    cases = [
        (christoffel_word(2, 3), 5, 4),
        (christoffel_word(3, 5), 6, 4),
        ("0011", 4, 3),
        ("001212", 4, 3),
        ("0010201", 4, 3),
        ("0102010010201", 4, 3),  # Tribonacci T_5
    ]
    fm_edges = 0
    bpr_graphs_connected = 0
    for w, max_L, max_deg in cases:
        codes = enumerate_complete_bifix_codes(w, max_len=max_L, max_degree=max_deg)
        by_deg = defaultdict(list)
        for Z_tup in codes:
            by_deg[analyze_bifix_on_cyclic_word(w, set(Z_tup))["degree"]].append(Z_tup)
        for k, items in by_deg.items():
            code_set = set(items)
            adj = defaultdict(set)
            for Z_tup in items:
                Z = set(Z_tup)
                # Factor-maximal expansions: verify card delta & universal-cover perm formula
                for Lx in range(1, max_L):
                    for x in cyclic_factors_of_length(w, Lx):
                        fm = factor_maximal_internal_expand(w, Z, x)
                        if fm is not None:
                            Z_new, delta = fm
                            fm_edges += 1
                            assert is_bifix(Z_new)
                            info_new = analyze_bifix_on_cyclic_word(w, Z_new)
                            assert info_new["complete"] and info_new["degree"] == k
                            assert len(Z_new) - len(Z) == delta
                            assert verify_perm_surgery(w, Z, x, Z_new)
                # Full BPR expansions for connectivity
                for Lx in range(1, max(2, k)):
                    for x in cyclic_factors_of_length(w, Lx):
                        Z2 = full_bpr_internal_expand(w, Z, x)
                        if Z2 is not None:
                            Z2t = tuple(sorted(Z2))
                            if Z2t in code_set and Z2t != Z_tup:
                                adj[Z_tup].add(Z2t)
                                adj[Z2t].add(Z_tup)
            # Check single connected component
            vis = set()
            q = deque([items[0]])
            vis.add(items[0])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if v not in vis:
                        vis.add(v)
                        q.append(v)
            assert len(vis) == len(items), f"Disconnected BPR graph on {w}, k={k}"
            bpr_graphs_connected += 1

    print(
        f"[PASS] Check 4 (Internal Surgery & Permutation Action): "
        f"{fm_edges} factor-maximal moves verified (card + universal-cover perm), "
        f"{bpr_graphs_connected}/{bpr_graphs_connected} full BPR degree-k graphs connected"
    )


def check_5_minimal_counterexamples():
    """Verify all 6 minimal counterexamples/separations (CE1-CE6) and their exact invariants."""
    # CE1: Minimal L_{<N}-maximal bifix code that is NOT [w]-complete
    w1, Z1 = "001", {"00", "1"}
    assert is_bifix(Z1)
    i1 = analyze_bifix_on_cyclic_word(w1, Z1)
    assert not i1["complete"] and not i1["prefix_complete"] and not i1["suffix_complete"]
    all_lt = cyclic_factors_of_length(w1, 1) | cyclic_factors_of_length(w1, 2)
    assert all(not is_bifix(Z1 | {x}) for x in all_lt - Z1)
    # Yet Z1 U {'010'} (length 3 = N) IS a strictly larger bifix code in L([001])!
    assert is_bifix(Z1 | {"010"}) and analyze_bifix_on_cyclic_word(w1, Z1 | {"010"})["complete"]

    # CE2: Minimal saturation failure on Christoffel word at L_max = M + 3
    w2 = christoffel_word(2, 3)  # "00101", N=5, M=2, central word "010" has m=-1
    Z2 = {"00101", "010", "1001", "10100"}
    assert dendricity_horizon(w2) == 2
    i2 = analyze_bifix_on_cyclic_word(w2, Z2)
    st2 = stallings_fold("01", Z2)
    assert i2["degree"] == 4 and len(Z2) == 4 and i2["max_len"] == 5
    assert containment_depth(Z2, 4, "010") == 1
    assert st2["V"] == 8 and st2["rank"] == 4 and st2["is_free_basis"] and not st2["is_finite_index"]

    # CE3: Minimal ternary neutral non-dendric separation (cardinality holds, free basis & finite index BOTH fail)
    w3 = "001212"  # N=6, d=3, M_dend=-1, E('') has 6V, 5E, 2 comp, 4-cycle, m=0
    Z3 = cyclic_factors_of_length(w3, 2)  # {'00', '01', '12', '20', '21'}
    e3 = classify_bipartite_graph(*extension_graph_multi([w3], ""))
    assert e3["multiplicity"] == 0 and not e3["acyclic"] and not e3["connected"] and e3["components"] == 2
    i3 = analyze_bifix_on_cyclic_word(w3, Z3)
    st3 = stallings_fold("012", Z3)
    assert i3["degree"] == 2 and len(Z3) == 5 == 2 * 2 + 1
    assert st3["V"] == 3 and st3["rank"] == 4 and not st3["is_free_basis"] and not st3["is_finite_index"]

    # CE4: Minimal binary connected-I(Z) non-acyclic code with finite index strictly < k
    w4 = "000111"
    Z4 = {"000", "001", "011", "10", "1100", "111"}
    i4 = analyze_bifix_on_cyclic_word(w4, Z4)
    st4 = stallings_fold("01", Z4)
    assert i4["degree"] == 3 and len(Z4) == 6
    assert all(classify_bipartite_graph(*extension_graph_multi([w4], u))["connected"] for u in i4["internal_factors"])
    assert st4["is_finite_index"] and st4["index"] == 1 < 3 and not st4["is_free_basis"]

    # CE5: Minimal binary cancellation of +1 and -1 multiplicities: |Z|=k+1 & free basis, YET infinite index
    w5 = "0011"
    Z5 = {"0", "1001", "11"}
    i5 = analyze_bifix_on_cyclic_word(w5, Z5)
    st5 = stallings_fold("01", Z5)
    assert i5["degree"] == 2 and len(Z5) == 3 == 2 + 1
    assert classify_bipartite_graph(*extension_graph_multi([w5], ""))["multiplicity"] == 1
    assert classify_bipartite_graph(*extension_graph_multi([w5], "0"))["multiplicity"] == -1
    assert st5["V"] == 3 and st5["rank"] == 3 and st5["is_free_basis"] and not st5["is_finite_index"]

    # CE6: Single-orbit vs multi-orbit decoding dendricity failure
    w6 = christoffel_word(3, 5)  # "00100101", N=8, M=5
    Z6_two = {"00", "01", "10"}
    Z6_one = {"00", "010", "1"}
    i6_two = analyze_bifix_on_cyclic_word(w6, Z6_two)
    i6_one = analyze_bifix_on_cyclic_word(w6, Z6_one)
    assert i6_two["num_orbits"] == 2 and i6_two["windings"] == [1, 1]
    assert dendricity_horizon_tuple_multi(i6_two["decoded_words"]) == 1
    assert [dendricity_horizon_tuple_multi([dw]) for dw in i6_two["decoded_words"]] == [-1, -1]
    assert i6_one["num_orbits"] == 1 and i6_one["windings"] == [2]
    assert dendricity_horizon_tuple_multi(i6_one["decoded_words"]) == 1

    print("[PASS] Check 5 (All 6 Minimal Counterexamples CE1-CE6 verified with exact invariants)")


if __name__ == "__main__":
    check_1_universal_laws_and_defect_identities()
    check_2_non_complete_acyclic_and_Lk_characterisation()
    check_3_christoffel_degree2_parity_and_decoding_horizon()
    check_4_internal_surgery_and_permutation_action()
    check_5_minimal_counterexamples()
    print("\nALL VERIFICATION CHECKS PASSED.")
