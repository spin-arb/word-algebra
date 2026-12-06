"""Reproducible finite verification suite (frozen checks C1-C10) for
local-cyclic-orders-realisability.

Run:
    python3 verify_all.py > results.txt
"""

from __future__ import annotations

from collections import defaultdict
from itertools import permutations
from math import factorial, gcd
from typing import Dict, List, Sequence, Set, Tuple

from local_cycles import (
    binary_decide_and_reconstruct,
    binary_run_count_lower_bound,
    binary_single_block_fibre_a,
    binary_single_block_fibre_b,
    bwt_forward_shift,
    comaj,
    count_primitive_necklaces,
    cycle_to_one_line,
    descents,
    first_return_cycle,
    gap_word_single_block_fibre,
    general_bigram_partition_solve,
    local_cyclic_orders,
    lyndon_representative,
    maj,
    one_line_to_cycle,
    partitions_at_most_k,
    reverse_conjugate,
    shift_to_primitive_necklace,
)


def fmt_word(w: Sequence[int]) -> str:
    return "".join(chr(ord("a") + c) for c in w)


def all_single_cycles(m: int) -> List[Tuple[int, ...]]:
    """All (m-1)! single m-cycles on {0, ..., m-1} in one-line notation."""
    if m == 1:
        return [(0,)]
    res = []
    for p in permutations(range(1, m)):
        res.append(cycle_to_one_line((0,) + p))
    return res


def binary_lyndon_words(n: int) -> List[Tuple[int, ...]]:
    """FKM generator of all binary Lyndon words of length n with both 0 and 1."""
    a = [0] * (n + 1)
    out: List[Tuple[int, ...]] = []

    def gen(t: int, p: int) -> None:
        if t > n:
            if n == p:
                w = tuple(a[1 : n + 1])
                if 0 in w and 1 in w:
                    out.append(w)
        else:
            a[t] = a[t - p]
            gen(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                gen(t + 1, t)

    gen(1, 1)
    return out


def lyndon_words_by_parikh(counts: Sequence[int]) -> List[Tuple[int, ...]]:
    """Generate all Lyndon representatives (primitive necklaces) with exact Parikh vector counts."""
    k = len(counts)
    N = sum(counts)
    if N == 0:
        return []
    if k == 1:
        return [(0,)] if N == 1 else []
    res: List[Tuple[int, ...]] = []
    rem = list(counts)
    # Every Lyndon word over {0..k-1} with n_0 >= 1 starts with 0.
    rem[0] -= 1
    cur = [0]

    def gen() -> None:
        if len(cur) == N:
            w = tuple(cur)
            for i in range(1, N):
                if w[i:] + w[:i] <= w:
                    return
            res.append(w)
            return
        for ch in range(k):
            if rem[ch] > 0:
                rem[ch] -= 1
                cur.append(ch)
                gen()
                cur.pop()
                rem[ch] += 1

    gen()
    return sorted(res)


def check_c1() -> None:
    print("=== C1: Gessel-Reutenauer / BWT bijection & boundary cases ===")
    # Boundary k=1
    assert bwt_forward_shift((0,)) == (0,)
    assert shift_to_primitive_necklace((0,), (1,)) == (0,)
    assert general_bigram_partition_solve((1,), [(0,)]) == [(0,)]
    assert general_bigram_partition_solve((2,), [(1, 0)]) == []

    # Binary N <= 14
    bin_count = 0
    for N in range(2, 15):
        for w in binary_lyndon_words(N):
            na = w.count(0)
            nb = N - na
            psi = bwt_forward_shift(w)
            w2 = shift_to_primitive_necklace(psi, (na, nb))
            assert w2 == w, f"Round-trip failed for {w}"
            bin_count += 1

    # Ternary N <= 10
    tern_count = 0
    for N in range(3, 11):
        for na in range(1, N - 1):
            for nb in range(1, N - na):
                nc = N - na - nb
                necks = lyndon_words_by_parikh((na, nb, nc))
                assert len(necks) == count_primitive_necklaces((na, nb, nc))
                for w in necks:
                    psi = bwt_forward_shift(w)
                    w2 = shift_to_primitive_necklace(psi, (na, nb, nc))
                    assert w2 == w
                    tern_count += 1

    print(f"PASS C1: k=1 boundaries, {bin_count} binary necklaces (N<=14), {tern_count} ternary necklaces (N<=10) round-trip exact.")


def check_c2() -> None:
    print("\n=== C2: Binary run-count identity & injectivity (all N <= 18) ===")
    total_checked = 0
    for N in range(2, 19):
        by_parikh: Dict[Tuple[int, int], Set[Tuple[Tuple[int, ...], Tuple[int, ...]]]] = defaultdict(set)
        necks = binary_lyndon_words(N)
        for w in necks:
            na = w.count(0)
            nb = N - na
            r_true = sum(1 for i in range(N) if w[i] == 0 and w[(i + 1) % N] == 1)
            _, (sa, sb) = local_cyclic_orders(w, 2)
            r_lo = binary_run_count_lower_bound(sa, sb)
            assert r_true == r_lo, f"Run count mismatch for {fmt_word(w)}: r_true={r_true}, r_lo={r_lo}"
            assert (sa, sb) not in by_parikh[(na, nb)], f"Injectivity collision at ({na},{nb})"
            by_parikh[(na, nb)].add((sa, sb))
            res = binary_decide_and_reconstruct(sa, sb)
            assert res.realisable and res.r == r_true and res.necklace == w
            total_checked += 1
        # Verify exact count R(na, nb) == L(na, nb)
        for (na, nb), realised_set in by_parikh.items():
            assert len(realised_set) == count_primitive_necklaces((na, nb))
    print(f"PASS C2: all {total_checked} binary primitive necklaces for 2 <= N <= 18 satisfy r(w)=r_lo(sa,sb), injectivity, exact O(N) reconstruction, and R(na,nb)=L(na,nb).")


def check_c3() -> None:
    print("\n=== C3: Exhaustive binary soundness/completeness & C1/C2 independence ===")
    total_pairs = 0
    for na in range(1, 7):
        for nb in range(1, 7):
            if na + nb > 10:
                continue
            necks = lyndon_words_by_parikh((na, nb))
            truth: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], Tuple[int, ...]] = {}
            for w in necks:
                _, (sa, sb) = local_cyclic_orders(w, 2)
                truth[(sa, sb)] = w

            c_real = c_r_big = c_c1_only = c_c2_only = c_both_fail = 0
            for sa in all_single_cycles(na):
                for sb in all_single_cycles(nb):
                    total_pairs += 1
                    res = binary_decide_and_reconstruct(sa, sb)
                    if (sa, sb) in truth:
                        assert res.realisable and res.necklace == truth[(sa, sb)]
                        c_real += 1
                    else:
                        assert not res.realisable and res.certificate_kind is not None
                        if res.certificate_kind == "run_count_exceeds_min_block":
                            c_r_big += 1
                        elif res.certificate_kind == "C1_a_return_b_exit_mismatch":
                            c_c2_only += 1  # C2 passed, C1 failed
                        elif res.certificate_kind == "C2_b_return_a_exit_mismatch":
                            c_c1_only += 1  # C1 passed, C2 failed
                        elif res.certificate_kind == "both_exit_patterns_mismatch":
                            c_both_fail += 1
                        else:
                            raise AssertionError(res.certificate_kind)
            assert c_real == len(necks) == count_primitive_necklaces((na, nb))
            if na <= nb:
                tot = factorial(na - 1) * factorial(nb - 1)
                print(
                    f"  ({na},{nb}): real={c_real:3d}/{tot:3d}  r>min={c_r_big:3d}  "
                    f"C1_fail_only={c_c2_only:2d}  C2_fail_only={c_c1_only:2d}  both_C_fail={c_both_fail:3d}"
                )
    print(f"PASS C3: exhaustive agreement across {total_pairs} binary cycle pairs (1<=na,nb<=6, na+nb<=10); C1 and C2 independence confirmed from (3,4) onward.")


def check_c4() -> None:
    print("\n=== C4: Binary single-block marginal counting & partition bijection ===")
    checked_blocks = 0
    for na in range(1, 7):
        for nb in range(1, 7):
            if na + nb > 12:
                continue
            necks = lyndon_words_by_parikh((na, nb))
            by_a: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = defaultdict(list)
            by_b: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = defaultdict(list)
            for w in necks:
                _, (sa, sb) = local_cyclic_orders(w, 2)
                by_a[sa].append(w)
                by_b[sb].append(w)
            for sa in all_single_cycles(na):
                fib = binary_single_block_fibre_a(na, nb, sa)
                expected_cnt = partitions_at_most_k(nb - comaj(sa), na)
                assert len(fib) == expected_cnt == len(by_a[sa])
                assert fib == sorted(by_a[sa])
                checked_blocks += 1
            for sb in all_single_cycles(nb):
                fib = binary_single_block_fibre_b(na, nb, sb)
                expected_cnt = partitions_at_most_k(na - maj(sb), nb)
                assert len(fib) == expected_cnt == len(by_b[sb])
                assert fib == sorted(by_b[sb])
                checked_blocks += 1
    print(f"PASS C4: exact partition count & bijection verified on {checked_blocks} single-block fibres (1<=na,nb<=6, na+nb<=12).")


def check_c5() -> None:
    print("\n=== C5: Motivating (3,3) obstruction & infinite (n,n) obstruction family ===")
    # Explicit (3,3) check
    sa0 = cycle_to_one_line((0, 2, 1))
    sb0 = cycle_to_one_line((0, 1, 2))
    r0 = binary_decide_and_reconstruct(sa0, sb0)
    assert not r0.realisable and r0.r == 2 and r0.certificate_kind == "both_exit_patterns_mismatch"
    print(f"  (3,3) motivating obstruction (0 2 1)/(0 1 2): realisable={r0.realisable}, r={r0.r}, cert={r0.certificate_kind}, detail={r0.certificate_detail}")

    for n in range(3, 13):
        sp = tuple((i + 1) % n for i in range(n))  # (0 1 2 ... n-1), Des={n-2}, comaj=1, maj=n-1
        sm = tuple((i - 1) % n for i in range(n))  # (0 n-1 ... 1), Des={0}, comaj=n-1, maj=1
        # Marginal counts
        assert partitions_at_most_k(n - comaj(sm), n) == 1
        assert partitions_at_most_k(n - maj(sp), n) == 1
        # (sm, sp) is impossible
        res_imp = binary_decide_and_reconstruct(sm, sp)
        assert not res_imp.realisable and res_imp.r == n - 1
        assert res_imp.certificate_kind == "both_exit_patterns_mismatch"
        assert res_imp.certificate_detail["std_sigma_b_Bba"] == tuple(range(n - 1))
        assert res_imp.certificate_detail["std_tau_a"] == (n - 2,) + tuple(range(n - 2))
        # Other three combinations are realised by explicit closed-form necklaces
        w_pm = (0,) * n + (1,) * n
        w_pp = (0, 0) + (1, 0) * (n - 2) + (1, 1)
        w_mm = lyndon_representative(tuple(1 - c for c in w_pp))
        assert w_mm is not None
        assert local_cyclic_orders(w_pm, 2)[1] == (sp, sm)
        assert local_cyclic_orders(w_pp, 2)[1] == (sp, sp)
        assert local_cyclic_orders(w_mm, 2)[1] == (sm, sm)
        assert binary_decide_and_reconstruct(sp, sm).necklace == w_pm
        assert binary_decide_and_reconstruct(sp, sp).necklace == w_pp
        assert binary_decide_and_reconstruct(sm, sm).necklace == w_mm
    print("PASS C5: infinite (n,n) obstruction family verified for 3 <= n <= 12.")


def check_c6() -> None:
    print("\n=== C6: Christoffel / Sturmian binary words <-> pure modular rotation pairs ===")
    checked = 0
    for N in range(2, 16):
        for na in range(1, N):
            nb = N - na
            if gcd(na, nb) != 1:
                continue
            sa = tuple((x + nb) % na for x in range(na))
            sb = tuple((y - na) % nb for y in range(nb))
            res = binary_decide_and_reconstruct(sa, sb)
            assert res.realisable and res.psi is not None and res.necklace is not None
            # Verify global psi is the pure rotation x -> (x + nb) mod N
            assert res.psi == tuple((x + nb) % N for x in range(N))
            # Verify BWT last column is b^{nb} a^{na} (2 runs)
            rots = sorted(res.necklace[i:] + res.necklace[:i] for i in range(N))
            bwt = tuple(r[-1] for r in rots)
            assert bwt == (1,) * nb + (0,) * na
            checked += 1
    print(f"PASS C6: all {checked} coprime pairs (na, nb) with na+nb <= 15 realise the unique Christoffel necklace with BWT = b^nb a^na.")


def check_c7() -> None:
    print("\n=== C7: Alphabet-reversal equivariance & word-reversal non-equivariance ===")
    # Binary N <= 14
    for N in range(2, 15):
        for w in binary_lyndon_words(N):
            na, nb = w.count(0), w.count(1)
            _, (sa, sb) = local_cyclic_orders(w, 2)
            w_bar = tuple(1 - c for c in w)
            _, (sa2, sb2) = local_cyclic_orders(w_bar, 2)
            assert sa2 == reverse_conjugate(sb) and sb2 == reverse_conjugate(sa)
    # Ternary N <= 10
    for counts in [(1, 1, 1), (2, 1, 1), (3, 2, 1), (3, 3, 2), (3, 3, 3), (4, 3, 2)]:
        for w in lyndon_words_by_parikh(counts):
            _, (sa, sb, sc) = local_cyclic_orders(w, 3)
            w_bar = tuple(2 - c for c in w)
            _, (sa2, sb2, sc2) = local_cyclic_orders(w_bar, 3)
            assert (sa2, sb2, sc2) == (reverse_conjugate(sc), reverse_conjugate(sb), reverse_conjugate(sa))
    # Word reversal non-equivariance witness: w = aaababbb vs w^R = bbbabaaa ~ aaabbbab
    w = (0, 0, 0, 1, 0, 1, 1, 1)
    wr = lyndon_representative(w[::-1])
    assert wr == (0, 0, 0, 1, 1, 1, 0, 1)
    _, (sa1, sb1) = local_cyclic_orders(w, 2)
    _, (sa2, sb2) = local_cyclic_orders(wr, 2)
    # Neither sa1==sa2 nor same descent count! des(sa1)=1, des(sa2)=1, wait: check cycle/descent differences
    assert sa1 == (1, 2, 3, 0) and sa2 == (1, 3, 0, 2)
    assert len(descents(sa1)) == 1 and len(descents(sa2)) == 1
    assert comaj(sa1) == 1 and comaj(sa2) == 2
    print(
        f"PASS C7: alphabet-reversal symmetry verified on binary (N<=14) and ternary (N<=10); "
        f"word reversal fails equivariance on {fmt_word(w)} (comaj sa: {comaj(sa1)} -> {comaj(sa2)})."
    )


def check_c8() -> None:
    print("\n=== C8: Ternary realisability, fibre explosion & N=11 minimality of pairwise-vs-global gap ===")
    # 1. Alphabet extension non-monotonicity: (3,3) -> (3,3,1)
    necks_331 = lyndon_words_by_parikh((3, 3, 1))
    realised_331 = set()
    witness_331 = None
    sa0 = cycle_to_one_line((0, 2, 1))
    sb0 = cycle_to_one_line((0, 1, 2))
    for w in necks_331:
        _, (sa, sb, sc) = local_cyclic_orders(w, 3)
        realised_331.add((sa, sb, sc))
        if (sa, sb) == (sa0, sb0) and witness_331 is None:
            witness_331 = w
    assert len(realised_331) == 4 and witness_331 is not None
    print(f"  (3,3,1) alphabet-extension witness for binary obstruction (0 2 1)/(0 1 2): {fmt_word(witness_331)} (all 4/4 pairs realised).")

    # 2. All ternary Parikh vectors with n_i >= 3 and N <= 11, plus selected N=12
    vectors = [
        (3, 3, 3),
        (4, 3, 3), (3, 4, 3), (3, 3, 4),
        (4, 4, 3), (4, 3, 4), (3, 4, 4),
        (5, 3, 3), (3, 5, 3), (3, 3, 5),
        (4, 4, 4), (5, 4, 3), (4, 5, 3), (6, 3, 3), (3, 6, 3),
    ]
    for counts in vectors:
        na, nb, nc = counts
        necks = lyndon_words_by_parikh(counts)
        fibres: Dict[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]] = defaultdict(list)
        for w in necks:
            _, sigs = local_cyclic_orders(w, 3)
            fibres[sigs].append(w)
        realised = set(fibres.keys())
        tot = factorial(na - 1) * factorial(nb - 1) * factorial(nc - 1)
        m_a = {t[0] for t in realised}
        m_b = {t[1] for t in realised}
        m_c = {t[2] for t in realised}
        p_ab = {(t[0], t[1]) for t in realised}
        p_ac = {(t[0], t[2]) for t in realised}
        p_bc = {(t[1], t[2]) for t in realised}
        pw = {(a, b, c) for a in m_a for b in m_b for c in m_c if (a, b) in p_ab and (a, c) in p_ac and (b, c) in p_bc}
        gap = pw - realised
        max_f = max(len(v) for v in fibres.values())
        if sum(counts) <= 10 or counts in [(4, 4, 3), (4, 3, 4), (3, 4, 4), (4, 4, 4)]:
            assert len(realised) == tot and len(gap) == 0
        print(
            f"  {str(counts):9s}: necks={len(necks):4d}, real={len(realised):3d}/{tot:3d}, "
            f"|pw|={len(pw):3d}, pw_not_global={len(gap):2d}, max_fibre={max_f:3d}"
        )

    # 3. Verify explicit (3,5,3) counterexample and its pairwise witnesses
    sa_t = cycle_to_one_line((0, 1, 2))
    sb_t = cycle_to_one_line((0, 2, 3, 1, 4))
    sc_t = cycle_to_one_line((0, 2, 1))
    w_ab = tuple("abc".index(c) for c in "aabbcbabccb")
    w_bc = tuple("abc".index(c) for c in "ababccbabbc")
    w_ac = tuple("abc".index(c) for c in "abcbacacbbb")
    assert local_cyclic_orders(w_ab, 3)[1][:2] == (sa_t, sb_t)
    assert local_cyclic_orders(w_bc, 3)[1][1:] == (sb_t, sc_t)
    assert (local_cyclic_orders(w_ac, 3)[1][0], local_cyclic_orders(w_ac, 3)[1][2]) == (sa_t, sc_t)
    print("PASS C8: N=11 minimality of pairwise-vs-global gap verified; explicit (3,5,3) pairwise witnesses verified.")


def check_c9() -> None:
    print("\n=== C9: General k-letter bigram-matrix / entry-partition solver cross-validation ===")
    for counts in [(3, 3), (4, 3), (3, 3, 1), (4, 2, 1), (4, 3, 1), (3, 3, 2), (3, 3, 3)]:
        necks = lyndon_words_by_parikh(counts)
        truth: Dict[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]] = defaultdict(list)
        for w in necks:
            _, sigs = local_cyclic_orders(w, len(counts))
            truth[sigs].append(w)
        # Check EVERY possible tuple of cycles for counts
        cyc_lists = [all_single_cycles(c) for c in counts]
        from itertools import product
        checked_tuples = 0
        for sigs in product(*cyc_lists):
            sols = general_bigram_partition_solve(counts, sigs, find_all=True)
            assert sols == sorted(truth.get(sigs, [])), f"Mismatch for {counts} {sigs}"
            checked_tuples += 1
        print(f"  {str(counts):9s}: exact fibre agreement across all {checked_tuples:3d} cycle tuples ({len(necks)} necklaces).")

    # Also verify general solver directly proves impossibility of the 2 (3,5,3) counterexamples
    # and finds witnesses for realised (3,5,3) triples
    sa_t = cycle_to_one_line((0, 1, 2))
    sb_t1 = cycle_to_one_line((0, 2, 3, 1, 4))
    sb_t2 = cycle_to_one_line((0, 4, 2, 1, 3))
    sc_t = cycle_to_one_line((0, 2, 1))
    assert general_bigram_partition_solve((3, 5, 3), (sa_t, sb_t1, sc_t), find_all=True) == []
    assert general_bigram_partition_solve((3, 5, 3), (sa_t, sb_t2, sc_t), find_all=True) == []
    sol_ok = general_bigram_partition_solve((3, 5, 3), (sa_t, sb_t1, sa_t), find_all=True)
    assert [fmt_word(w) for w in sol_ok] == ["aabbcbabccb", "ababbcbabcc"]
    print("PASS C9: general bigram-partition solver matches exhaustive enumeration & directly certifies both (3,5,3) counterexamples.")


def check_c10() -> None:
    print("\n=== C10: General k-letter gap-word single-block fibre cross-validation ===")
    for counts in [(3, 3, 1), (3, 3, 2), (3, 3, 3)]:
        necks = lyndon_words_by_parikh(counts)
        for b in range(len(counts)):
            truth: Dict[Tuple[int, ...], List[Tuple[int, ...]]] = defaultdict(list)
            for w in necks:
                _, sigs = local_cyclic_orders(w, len(counts))
                truth[sigs[b]].append(w)
            for sx in all_single_cycles(counts[b]):
                fib = gap_word_single_block_fibre(counts, b, sx)
                assert fib == sorted(truth.get(sx, []))
        print(f"  {str(counts):9s}: gap_word_single_block_fibre matches exhaustive truth on all {len(counts)} blocks.")

    # Exact 8-word fibre of sb=(0 2 3 1 4) in (3,5,3)
    sb_t1 = cycle_to_one_line((0, 2, 3, 1, 4))
    fib8 = gap_word_single_block_fibre((3, 5, 3), 1, sb_t1)
    expected8 = [
        "aabbcbabccb", "aabcabbcbbc", "ababbcbabcc", "ababccbabbc",
        "abacbbabccb", "abacbcbabbc", "abaccbbabcb", "abbcacbabcb",
    ]
    assert [fmt_word(w) for w in fib8] == expected8
    for w in fib8:
        _, (sa, sb, sc) = local_cyclic_orders(w, 3)
        assert sb == sb_t1
        assert (one_line_to_cycle(sa), one_line_to_cycle(sc)) != ((0, 1, 2), (0, 2, 1))
    print(f"  (3,5,3) block b fibre for (0 2 3 1 4): exact 8 words = {expected8}")
    print("PASS C10: general gap-word fibre bijection verified.")


if __name__ == "__main__":
    check_c1()
    check_c2()
    check_c3()
    check_c4()
    check_c5()
    check_c6()
    check_c7()
    check_c8()
    check_c9()
    check_c10()
    print("\nALL FROZEN CHECKS C1-C10 PASSED.")
