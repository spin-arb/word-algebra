"""Exhaustive and constructive verification suite for:
  - library/laws/context-family-fibres-and-enrichment.md
  - library/constructions/context-family-enrichment-reconstruction.md

Run:
  python3 research/transformations-and-realisations/context-family-fibres-enrichment/verify_all.py

Standard library only. Zero mismatches expected across every theorem, bijection,
boundary case, minimal witness, and census table.
"""
from __future__ import annotations

import itertools
import math
import time
from collections import Counter, defaultdict

from context_fibres import (
    ascent_cut_set,
    bwt_from_periodic_word,
    bwt_from_primitive_word,
    column_from_pi_and_cuts,
    descent_set,
    ebwt_invariants,
    enumerate_level2_or_3_fibre,
    extract_PT_from_I2_tree,
    is_primitive,
    lyndon_rep,
    primitive_necklaces,
    primitive_necklaces_parikh,
    reconstruct_from_k_minus_1_blocks,
    reconstruct_from_lambda_enrichment,
    reconstruct_section_from_depth_one,
    reconstruct_sparse_indegree,
    reconstruct_tree_from_I2_PT,
)


def main() -> None:
    t0 = time.time()
    print("=== Context-Family Four-Level Fibres & Enrichment Verification Suite ===")

    # ------------------------------------------------------------------
    # 0. Boundary cases (N=0, N=1, k=1, unary, periodic blocks U^m)
    # ------------------------------------------------------------------
    print("\n[0] Boundary cases (N=0, N=1, k=1, unary, periodic blocks U^m)...")
    inv0 = ebwt_invariants("", "abc", compute_full_family=True)
    assert inv0["parikh"] == (0, 0, 0) and inv0["tree"] == () and inv0["I2"] == ((), (), ())
    assert reconstruct_tree_from_I2_PT(inv0["I2"], inv0["PT"], inv0["parikh"]) == ()
    assert extract_PT_from_I2_tree(inv0["I2"], inv0["tree"], inv0["parikh"]) == inv0["PT"]
    assert reconstruct_from_k_minus_1_blocks(3, 0, (), {1: (), 2: ()}) == ((), ())

    inv1 = ebwt_invariants("a", "a", compute_full_family=True)
    assert inv1["I1"] == ((0,),) and inv1["I2"] == ((0,),) and inv1["tree"] == ((0,),)
    assert reconstruct_tree_from_I2_PT(inv1["I2"], inv1["PT"], inv1["parikh"]) == inv1["tree"]
    assert extract_PT_from_I2_tree(inv1["I2"], inv1["tree"], inv1["parikh"]) == inv1["PT"]

    # Periodic blocks U^m (m=2, 3) on binary & ternary primitive roots U
    per_checked = 0
    for U, alph in [("a", "a"), ("ab", "ab"), ("aab", "ab"), ("aabb", "ab"),
                    ("abc", "abc"), ("aabbcc", "abc"), ("abacbc", "abc"), ("aacbac", "abc")]:
        for m in (2, 3):
            Lm = bwt_from_periodic_word(U, m)
            inv = ebwt_invariants(Lm, alph, compute_full_family=True)
            assert inv["cycles"] == tuple([U] * m)
            # Check Depth-One Sufficiency on every section W
            for rows, (w, col) in inv["family"].items():
                c_idx = alph.index(w[0])
                rec_col = reconstruct_section_from_depth_one(inv["I2"][c_idx], inv["blocks"][c_idx], rows)
                assert rec_col == col, f"Periodic depth-1 mismatch on ({U})^{m}, w={w}"
            # Check Theorem 1 mutual inverse (I2, PT) <-> (I2, tree)
            rec_tree = reconstruct_tree_from_I2_PT(inv["I2"], inv["PT"], inv["parikh"])
            assert rec_tree == inv["tree"], f"Periodic H1 mismatch on ({U})^{m}"
            rec_pt = extract_PT_from_I2_tree(inv["I2"], inv["tree"], inv["parikh"])
            assert rec_pt == inv["PT"], f"Periodic extract_PT mismatch on ({U})^{m}"
            # Check Theorem 3 unconditional (k-1)-Block Determinacy for every omitted_c
            for omitted_c in range(len(alph)):
                lam_other = {d: inv["lambdas"][d] for d in range(len(alph)) if d != omitted_c}
                L_rec, sig_rec = reconstruct_from_lambda_enrichment(inv["I2"], omitted_c, lam_other)
                assert L_rec == inv["L_int"] and sig_rec == inv["sigma"]
            per_checked += 1
    print(f"  PASS: N=0, N=1, k=1, and {per_checked} periodic block U^m checks (0 mismatches)")

    # ------------------------------------------------------------------
    # 1. Exhaustive primitive necklace checks: Theorems 1, 2, 3, 5, Census
    # ------------------------------------------------------------------
    print("\n[1] Exhaustive primitive necklaces (abc n<=9, abcd n<=8): Theorems 1, 2, 3 & Census...")
    tot_necks = 0
    tot_cols_d1 = 0
    tot_k1_recon = 0
    tot_sparse = 0
    for alph, max_n in [("abc", 9), ("abcd", 8)]:
        k = len(alph)
        print(f"\n  Alphabet {alph}:")
        print(f"  {'n':>2} | {'N_prim':>6} | {'I1':>6} | {'I2':>6} | {'I3':>6} | {'I3+M':>6} | {'I2+M':>6} | {'I1+M':>6} | {'maxF12':>6} | {'maxF23':>6} | {'maxF34':>6} | {'maxF3M':>6}")
        for n in range(k, max_n + 1):
            necks = primitive_necklaces(alph, n)
            invs = []
            for T in necks:
                L = bwt_from_primitive_word(T)
                inv = ebwt_invariants(L, alph, compute_full_family=True)
                invs.append(inv)
                tot_necks += 1

                # Theorem 1: exact mutual inverse (I2, PT) <-> (I2, tree)
                assert reconstruct_tree_from_I2_PT(inv["I2"], inv["PT"], inv["parikh"]) == inv["tree"]
                assert extract_PT_from_I2_tree(inv["I2"], inv["tree"], inv["parikh"]) == inv["PT"]

                # Theorem 2: exact mutual inverse LC <-> (pi_c, D_c)
                for pi_c, LC, cuts in zip(inv["I1"], inv["I2"], inv["cuts"]):
                    assert set(descent_set(pi_c)).issubset(set(cuts))
                    assert column_from_pi_and_cuts(pi_c, cuts) == LC

                # Depth-One Sufficiency on every section
                for rows, (w, col) in inv["family"].items():
                    c_idx = alph.index(w[0])
                    assert reconstruct_section_from_depth_one(inv["I2"][c_idx], inv["blocks"][c_idx], rows) == col
                    tot_cols_d1 += 1

                # Theorem 3: exact O(N) (k-1)-Block Determinacy via lambda_d for EVERY omitted_c
                for omitted_c in range(k):
                    lam_other = {d: inv["lambdas"][d] for d in range(k) if d != omitted_c}
                    L_rec, sig_rec = reconstruct_from_lambda_enrichment(inv["I2"], omitted_c, lam_other)
                    assert L_rec == inv["L_int"] and sig_rec == inv["sigma"]
                    tot_k1_recon += 1

                # Theorem 5: Sparse-Indegree O(N) reconstruction whenever at most 1 column has off-diag indeg >= 2
                high = [d for d in range(k) if sum(1 for c in range(k) if c != d and inv["M"][c][d] > 0) >= 2]
                if len(high) <= 1:
                    L_rec, sig_rec = reconstruct_sparse_indegree(inv["I1"], inv["M"])
                    assert L_rec == inv["L_int"] and sig_rec == inv["sigma"]
                    tot_sparse += 1

            # Census counts
            c_I1 = Counter(x["I1"] for x in invs)
            c_I2 = Counter(x["I2"] for x in invs)
            c_I2PT = Counter((x["I2"], x["PT"]) for x in invs)
            c_I3 = Counter((x["I2"], x["tree"]) for x in invs)
            c_I3M = Counter((x["I2"], x["tree"], x["M"]) for x in invs)
            c_I2M = Counter((x["I2"], x["M"]) for x in invs)
            c_I1M = Counter((x["I1"], x["M"]) for x in invs)
            assert len(c_I2PT) == len(c_I3)

            by_12 = defaultdict(set)
            by_23 = defaultdict(set)
            for x in invs:
                by_12[x["I1"]].add(x["I2"])
                by_23[x["I2"]].add(x["PT"])
            max12 = max(len(v) for v in by_12.values())
            max23 = max(len(v) for v in by_23.values())
            max34 = max(c_I3.values())
            max3M = max(c_I3M.values())
            print(f"  {n:2d} | {len(necks):6d} | {len(c_I1):6d} | {len(c_I2):6d} | {len(c_I3):6d} | {len(c_I3M):6d} | {len(c_I2M):6d} | {len(c_I1M):6d} | {max12:6d} | {max23:6d} | {max34:6d} | {max3M:6d}")

    print(f"  PASS: {tot_necks} primitive necklaces, {tot_cols_d1} section columns, {tot_k1_recon} (k-1)-block reconstructions, {tot_sparse} sparse-indegree reconstructions (0 mismatches)")

    # ------------------------------------------------------------------
    # 2. Verify exact return-rank Level-2 / Level-3 fibre enumerator
    # ------------------------------------------------------------------
    print("\n[2] Exact return-rank Level-2 & Level-3 fibre enumerator vs exhaustive enumeration...")
    e2_checked = e3_checked = 0
    for alph, max_n in [("abc", 8), ("abcd", 7)]:
        for n in range(len(alph), max_n + 1):
            necks = primitive_necklaces(alph, n)
            by_I2 = defaultdict(list)
            by_I3 = defaultdict(list)
            for T in necks:
                inv = ebwt_invariants(bwt_from_primitive_word(T), alph, compute_full_family=False)
                by_I2[inv["I2"]].append(T)
                by_I3[(inv["I2"], inv["PT"])].append(T)
            for I2, exp in by_I2.items():
                got = enumerate_level2_or_3_fibre(I2, alph, PT=None, single_cycle_only=True)
                assert got == sorted(exp), f"L2 enum mismatch: {I2}"
                e2_checked += 1
            for (I2, PT), exp in by_I3.items():
                got = enumerate_level2_or_3_fibre(I2, alph, PT=PT, single_cycle_only=True)
                assert got == sorted(exp), f"L3 enum mismatch: {I2}"
                e3_checked += 1
    print(f"  PASS: {e2_checked} Level-2 fibres and {e3_checked} Level-3 fibres matched 100% exhaustively")

    # ------------------------------------------------------------------
    # 3. Theorem 4: Universal {1,2}^k Collapse & Super-Factorial Fibre Bound
    # ------------------------------------------------------------------
    print("\n[3] Theorem 4: Universal {1,2}^k Collapse (2^k double-factorial formula)...")
    for k, alph in [(3, "abc"), (4, "abcd")]:
        ws = primitive_necklaces_parikh([2] * k, alph)
        formula = math.factorial(2 * k - 1) // (2 ** k) - math.factorial(k - 1) // 2
        assert len(ws) == formula, f"Formula mismatch for 2^{k}: {len(ws)} != {formula}"
        invs = [ebwt_invariants(bwt_from_primitive_word(w), alph, compute_full_family=True) for w in ws]
        assert len(set((x["I2"], x["tree"]) for x in invs)) == 1
        print(f"  k={k}, n={tuple([2]*k)}: ALL {len(ws)} primitive necklaces (formula={formula}, vs doublet (k-1)!={math.factorial(k-1)}) collapse into 1 Level-3 fibre")
    # Also check mixed {1,2}^k: (2, 2, 1, 1) -> exact size 6!/(2^2 * 6) = 30
    ws2211 = primitive_necklaces_parikh([2, 2, 1, 1], "abcd")
    assert len(ws2211) == 30
    assert len(set((x["I2"], x["tree"]) for x in (ebwt_invariants(bwt_from_primitive_word(w), "abcd") for w in ws2211))) == 1
    print("  k=4, n=(2,2,1,1): ALL 30 primitive necklaces collapse into 1 Level-3 fibre")

    # ------------------------------------------------------------------
    # 4. Theorem 2: Unbounded fixed-k=3 Level 1->2 family w_r & tightness
    # ------------------------------------------------------------------
    print("\n[4] Theorem 2: Unbounded fixed-k=3 Level 1->2 family w_r & ascent-cut tightness...")
    for m in (2, 3, 4, 5, 6, 8, 10):
        words = [lyndon_rep("a" * (m + 1 - r) + "ab" * r + "b" * (m - r) + "c") for r in range(1, m)]
        invs = [ebwt_invariants(bwt_from_primitive_word(w), "abc", compute_full_family=False) for w in words]
        assert len(set(words)) == m - 1
        assert len(set(x["I1"] for x in invs)) == 1
        assert len(set(x["I2"] for x in invs)) == m - 1
    # Tightness at (3, 4, 2): all 2^1 * 2^2 * 2^0 = 8 ascent cuts realised for (fwd_3, fwd_4, fwd_2)
    ws342 = primitive_necklaces_parikh([3, 4, 2], "abc")
    target_pi = ((1, 2, 0), (1, 2, 3, 0), (1, 0))
    cols_342 = {ebwt_invariants(bwt_from_primitive_word(w), "abc", False)["I2"]
                for w in ws342
                if ebwt_invariants(bwt_from_primitive_word(w), "abc", False)["I1"] == target_pi}
    assert len(cols_342) == 8
    print("  PASS: w_r verified for m in {2,3,4,5,6,8,10} (|I1|=1, |I2|=m-1); exact 8/8 ascent-cut tightness at (3,4,2)")

    # ------------------------------------------------------------------
    # 5. Theorem 5: Sentinel binary BWT / ternary min(n_c)=1 injectivity of (I1, M)
    # ------------------------------------------------------------------
    print("\n[5] Theorem 5: Sentinel binary BWT aW (W in {b,c}^m, m<=10) -> (I1, M) strict injectivity...")
    sent_tot = 0
    for m in range(2, 11):
        for tup in itertools.product("bc", repeat=m):
            if len(set(tup)) < 2:
                continue
            T = "a" + "".join(tup)
            inv = ebwt_invariants(bwt_from_primitive_word(T), "abc", compute_full_family=False)
            L_rec, sig_rec = reconstruct_sparse_indegree(inv["I1"], inv["M"])
            assert L_rec == inv["L_int"] and sig_rec == inv["sigma"]
            sent_tot += 1
    print(f"  PASS: {sent_tot} sentinel binary words aW (m<=10) uniquely reconstructed in O(N) from (I1, M)")

    # ------------------------------------------------------------------
    # 6. Sharp Minimal Witnesses & Refutations
    # ------------------------------------------------------------------
    print("\n[6] Sharp minimal witnesses & refutations...")
    # (a) Minimal I1 != I2 (abc n=5): aaabc vs aabac
    i_aaabc = ebwt_invariants(bwt_from_primitive_word("aaabc"), "abc")
    i_aabac = ebwt_invariants(bwt_from_primitive_word("aabac"), "abc")
    assert i_aaabc["I1"] == i_aabac["I1"] and i_aaabc["I2"] != i_aabac["I2"]

    # (b) Minimal (I1, tree) != I2 (abc n=6): aacbac vs abacac
    i_aacbac = ebwt_invariants(bwt_from_primitive_word("aacbac"), "abc")
    i_abacac = ebwt_invariants(bwt_from_primitive_word("abacac"), "abc")
    assert i_aacbac["I1"] == i_abacac["I1"] and i_aacbac["tree"] == i_abacac["tree"]
    assert i_aacbac["I2"][0] == (1, 2, 0) and i_abacac["I2"][0] == (1, 1, 0)

    # (c) Minimal (I3, M) collision + 1-letter branching label refutation + (k-1)-block tightness (abc n=6)
    triple = [ebwt_invariants(bwt_from_primitive_word(w), "abc") for w in ("abacbc", "abcacb", "abcbac")]
    assert len({(x["I2"], x["tree"], x["M"]) for x in triple}) == 1
    # Check pairwise block agreement (each pair shares a different 1 of the 3 blocks of L)
    assert triple[0]["L"][:2] == triple[2]["L"][:2] == "cb"
    assert triple[1]["L"][2:4] == triple[2]["L"][2:4] == "ca"
    assert triple[0]["L"][4:6] == triple[1]["L"][4:6] == "ba"

    # (d) Minimal (I1, M) != (I2, M) (abc n=8): ababacbc vs ababcacb
    i_8a = ebwt_invariants(bwt_from_primitive_word("ababacbc"), "abc")
    i_8b = ebwt_invariants(bwt_from_primitive_word("ababcacb"), "abc")
    assert i_8a["I1"] == i_8b["I1"] and i_8a["M"] == i_8b["M"] and i_8a["I2"] != i_8b["I2"]

    # (e) Refutation of (I3, M, return-word lengths) injectivity (abcd n=8): aabbacbd vs aabdacbb
    i_l1 = ebwt_invariants(bwt_from_primitive_word("aabbacbd"), "abcd")
    i_l2 = ebwt_invariants(bwt_from_primitive_word("aabdacbb"), "abcd")
    assert i_l1["I2"] == i_l2["I2"] and i_l1["tree"] == i_l2["tree"] and i_l1["M"] == i_l2["M"]
    lens1 = tuple(tuple(len(w) - 1 for w in rw) for rw in i_l1["ret_words"])
    lens2 = tuple(tuple(len(w) - 1 for w in rw) for rw in i_l2["ret_words"])
    assert lens1 == lens2

    # (f) Refutation of (I2, M) => PT: quaternary N=11 (ababcabcdbd vs abcabcdabdb) & ternary N=13 (abcacbacbbacc vs abacacbbacbcc)
    q1 = ebwt_invariants(bwt_from_primitive_word("ababcabcdbd"), "abcd")
    q2 = ebwt_invariants(bwt_from_primitive_word("abcabcdabdb"), "abcd")
    assert q1["I2"] == q2["I2"] and q1["M"] == q2["M"] and q1["PT"] != q2["PT"] and q1["tree"] != q2["tree"]
    t1 = ebwt_invariants(bwt_from_primitive_word("abcacbacbbacc"), "abc")
    t2 = ebwt_invariants(bwt_from_primitive_word("abacacbbacbcc"), "abc")
    assert t1["I2"] == t2["I2"] and t1["M"] == t2["M"] and t1["PT"] != t2["PT"] and t1["tree"] != t2["tree"]
    print("  PASS: all 6 minimal separation & refutation witnesses verified")

    # ------------------------------------------------------------------
    # 7. Theorem 7: Exhaustive eBWT Delimitation (binary N<=8, ternary N<=6)
    # ------------------------------------------------------------------
    print("\n[7] Theorem 7: Exhaustive eBWT delimitation (binary N<=8, ternary N<=6)...")
    ebwt_words = 0
    ebwt_d1_cols = 0
    ebwt_k1 = 0
    for alph, max_n in [("ab", 8), ("abc", 6)]:
        k = len(alph)
        for N in range(1, max_n + 1):
            by_I1 = defaultdict(list)
            by_I2 = defaultdict(list)
            by_I3 = defaultdict(list)
            for tup in itertools.product(alph, repeat=N):
                L = "".join(tup)
                inv = ebwt_invariants(L, alph, compute_full_family=True)
                ebwt_words += 1
                # Depth-One Sufficiency on every section
                for rows, (w, col) in inv["family"].items():
                    c_idx = alph.index(w[0])
                    assert reconstruct_section_from_depth_one(inv["I2"][c_idx], inv["blocks"][c_idx], rows) == col
                    ebwt_d1_cols += 1
                # Theorem 1 mutual inverse (I2, PT) <-> (I2, tree)
                assert reconstruct_tree_from_I2_PT(inv["I2"], inv["PT"], inv["parikh"]) == inv["tree"]
                assert extract_PT_from_I2_tree(inv["I2"], inv["tree"], inv["parikh"]) == inv["PT"]
                # Unconditional (k-1)-Block Determinacy for EVERY omitted block
                for omitted_c in range(k):
                    lam_other = {d: inv["lambdas"][d] for d in range(k) if d != omitted_c}
                    L_rec, sig_rec = reconstruct_from_lambda_enrichment(inv["I2"], omitted_c, lam_other)
                    assert L_rec == inv["L_int"] and sig_rec == inv["sigma"]
                    ebwt_k1 += 1
                if alph == "ab":
                    by_I1[inv["I1"]].append(inv)
                    by_I2[inv["I2"]].append(inv)
                    by_I3[(inv["I2"], inv["tree"])].append(inv)
            if alph == "ab":
                c1 = [v for v in by_I1.values() if len(v) > 1]
                c2 = [v for v in by_I2.values() if len(v) > 1]
                c3 = [v for v in by_I3.values() if len(v) > 1]
                assert len(c1) == max(0, N - 1)
                if N % 2 == 1:
                    assert len(c2) == 0 and len(c3) == 0
                else:
                    m = N // 2
                    assert len(c2) == 1 and len(c3) == 1 and len(c2[0]) == 2 and len(c3[0]) == 2
                    pair_L = sorted(x["L"] for x in c2[0])
                    assert pair_L == ["a" * m + "b" * m, "b" * m + "a" * m]
                    # Check periodic-block injectivity: among single periodic blocks U^m, zero collisions!
                    per_only = [x for x in c2[0] if len(set(x["cycles"])) == 1]
                    assert len(per_only) == 1 and per_only[0]["cycles"] == tuple(["ab"] * m)
    print(f"  PASS: {ebwt_words} eBWT multisets (binary N<=8, ternary N<=6), {ebwt_d1_cols} section columns, {ebwt_k1} (k-1)-block reconstructions; exact binary eBWT Level-2/3 exception verified (0 mismatches)")

    print(f"\nALL CHECKS PASSED IN {time.time() - t0:.2f}s (0 mismatches).")


if __name__ == "__main__":
    main()
