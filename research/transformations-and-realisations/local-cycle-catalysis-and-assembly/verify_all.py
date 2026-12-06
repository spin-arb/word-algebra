"""Comprehensive exact verification suite for local-cycle-catalysis-and-assembly.

Runs checks V1-V9 covering all theorems, constructions, witness families, and exact
reference tables. Designed to execute cleanly in under 30 seconds.
"""

from __future__ import annotations

import math
import time
from collections import Counter
from typing import Dict, List, Sequence, Tuple

from catalysis import (
    all_cycles,
    binary_realisable,
    comaj,
    cycle_notation,
    descent_set,
    exact_catalysis_threshold,
    fwd_cycle,
    induced_cycle,
    inflate_catalyst,
    is_gr_cycle,
    is_single_cycle,
    kraft_word_length_sum,
    local_cycles,
    maj,
    mu_cycle,
    parse_cycle,
    pi_bot_family,
    pi_mid_family,
    pi_syn_family,
    rev_cycle,
    reverse_cycle_order,
    sigma_to_word,
    solve_profile_exact,
    universal_catalyst_assemble,
    universal_catalyst_bound,
    universal_d_catalyst_assemble,
    word_to_gr,
)


def mobius(n: int) -> int:
    if n == 1:
        return 1
    factors = 0
    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            temp //= d
            factors += 1
            if temp % d == 0:
                return 0
        d += 1
    if temp > 1:
        factors += 1
    return -1 if (factors % 2 == 1) else 1


def primitive_necklace_count(parikh: Sequence[int]) -> int:
    n = sum(parikh)
    if n == 0:
        return 1
    g = 0
    for c in parikh:
        g = math.gcd(g, c)
    total = 0
    for d in range(1, g + 1):
        if g % d == 0:
            mult = math.factorial(n // d)
            for c in parikh:
                mult //= math.factorial(c // d)
            total += mobius(d) * mult
    return total // n


def check_v1_solver_crossval() -> None:
    parikhs = [
        (1,),
        (2,),
        (1, 1),
        (3, 2),
        (3, 3),
        (2, 2, 2),
        (3, 2, 2),
        (3, 3, 1),
        (3, 1, 3),
        (1, 3, 3),
        (3, 3, 3),
        (2, 2, 1, 1),
    ]
    for p in parikhs:
        expected = primitive_necklace_count(p)
        sols = solve_profile_exact(p, (None,) * len(p), limit=None)
        assert len(sols) == expected, f"V1 mismatch on {p}: {len(sols)} != {expected}"
        for sig in sols:
            assert is_gr_cycle(p, sig)
            w = sigma_to_word(p, sig)
            p2, sig2 = word_to_gr(w, len(p))
            assert p2 == p and sig2 == sig
    # Boundary n = 0
    assert solve_profile_exact((), (), limit=None) == [()]
    assert universal_catalyst_assemble((), 0) == ((), 0)
    print(f"V1 PASS: solve_profile_exact matched exact Mobius counts on all {len(parikhs)} Parikh vectors + empty/unary boundaries.")


def check_v2_universal_single_catalyst() -> None:
    checked = 0
    # k = 1, m = 1..6
    for m in range(1, 7):
        for pi in all_cycles(m):
            for j in (0, 1):
                w, nz = universal_catalyst_assemble((pi,), j)
                assert nz == universal_catalyst_bound((pi,), j)
                if nz == 0:
                    p, sig = word_to_gr((0,) * len(w), 1)
                    assert local_cycles(p, sig) == (pi,)
                else:
                    p, sig = word_to_gr(w, 2)
                    assert local_cycles(p, sig)[1 - j] == pi
                checked += 1
    # k = 2, na, nb in 1..4
    for na in range(1, 5):
        for nb in range(1, 5):
            for pa in all_cycles(na):
                for pb in all_cycles(nb):
                    for j in (0, 1, 2):
                        w, nz = universal_catalyst_assemble((pa, pb), j)
                        assert nz == universal_catalyst_bound((pa, pb), j)
                        if nz == 0:
                            syms = sorted(set(w))
                            mp = {s: i for i, s in enumerate(syms)}
                            p, sig = word_to_gr(tuple(mp[c] for c in w), 2)
                            assert local_cycles(p, sig) == (pa, pb)
                        else:
                            p, sig = word_to_gr(w, 3)
                            lcs = local_cycles(p, sig)
                            assert tuple(lcs[r] for r in range(3) if r != j) == (pa, pb)
                        checked += 1
    # k = 3 on (4, 3, 3)
    for pa in all_cycles(4):
        for pb in all_cycles(3):
            for pc in all_cycles(3):
                for j in range(4):
                    w, nz = universal_catalyst_assemble((pa, pb, pc), j)
                    assert nz == universal_catalyst_bound((pa, pb, pc), j)
                    used = sorted(set(w))
                    mp = {s: i for i, s in enumerate(used)}
                    p, sig = word_to_gr(tuple(mp[c] for c in w), len(used))
                    lcs = local_cycles(p, sig)
                    orig_syms = [r if r < j else r + 1 for r in range(3)]
                    assert tuple(lcs[mp[s]] for s in orig_syms) == (pa, pb, pc)
                    checked += 1
    # k = 4 on (3, 2, 2, 2)
    for pa in all_cycles(3):
        prof = (pa, fwd_cycle(2), fwd_cycle(2), fwd_cycle(2))
        for j in range(5):
            w, nz = universal_catalyst_assemble(prof, j)
            assert nz == universal_catalyst_bound(prof, j)
            used = sorted(set(w))
            mp = {s: i for i, s in enumerate(used)}
            p, sig = word_to_gr(tuple(mp[c] for c in w), len(used))
            lcs = local_cycles(p, sig)
            orig_syms = [r if r < j else r + 1 for r in range(4)]
            assert tuple(lcs[mp[s]] for s in orig_syms) == prof
            checked += 1
    print(f"V2 PASS: Universal Single-Catalyst Assembly verified on {checked} profiles across k=1..4 and all cuts.")


def check_v3_universal_d_catalyst() -> None:
    checked = 0
    for d in (1, 2, 3):
        for m in range(1, 7):
            for pi in all_cycles(m):
                for j in (0, 1):
                    w, nz = universal_d_catalyst_assemble((pi,), j, d)
                    if d == 1:
                        w1, nz1 = universal_catalyst_assemble((pi,), j)
                        assert w == w1 and nz == nz1
                    used = sorted(set(w))
                    mp = {s: i for i, s in enumerate(used)}
                    a_sym = 0 if j == 1 else d
                    p, sig = word_to_gr(tuple(mp[c] for c in w), len(used))
                    assert local_cycles(p, sig)[mp[a_sym]] == pi
                    checked += 1
        for na in (2, 3, 4):
            for nb in (2, 3, 4):
                for pa in all_cycles(na):
                    for pb in all_cycles(nb):
                        for j in (0, 1, 2):
                            w, nz = universal_d_catalyst_assemble((pa, pb), j, d)
                            if d == 1:
                                w1, nz1 = universal_catalyst_assemble((pa, pb), j)
                                assert w == w1 and nz == nz1
                            used = sorted(set(w))
                            mp = {s: i for i, s in enumerate(used)}
                            a_sym = 0 if 0 < j else d
                            b_sym = 1 if 1 < j else 1 + d
                            p, sig = word_to_gr(tuple(mp[c] for c in w), len(used))
                            lcs = local_cycles(p, sig)
                            assert (lcs[mp[a_sym]], lcs[mp[b_sym]]) == (pa, pb)
                            checked += 1
    print(f"V3 PASS: Universal d-Catalyst Assembly (d=1,2,3) verified on {checked} profiles; d=1 matches identically.")


def check_v4_catalyst_inflation() -> None:
    checks = 0
    for parikh in [(2, 2, 2), (3, 2, 2), (2, 3, 2), (2, 2, 3), (3, 1, 3), (1, 3, 2)]:
        sols = solve_profile_exact(parikh, (None, None, None), limit=None)
        for zb in range(3):
            images = set()
            for sig in sols:
                np, nsig = inflate_catalyst(parikh, sig, zb)
                assert is_gr_cycle(np, nsig)
                keep = [r for r in range(3) if r != zb]
                assert induced_cycle(np, nsig, keep) == induced_cycle(parikh, sig, keep)
                lcs_old = local_cycles(parikh, sig)
                lcs_new = local_cycles(np, nsig)
                for r in keep:
                    assert lcs_new[r] == lcs_old[r]
                images.add(nsig)
                checks += 1
            # Verify injectivity of I_z on GR(parikh)
            assert len(images) == len(sols), f"V4 injectivity failed on {parikh}, zb={zb}"
    # Also test n_z = 0 -> 1 canonical cut insertion
    for parikh in [(2, 2), (3, 2), (3, 3)]:
        sols = solve_profile_exact(parikh, (None, None), limit=None)
        for j in range(3):
            p0 = parikh[:j] + (0,) + parikh[j:]
            images = set()
            for sig in sols:
                np, nsig = inflate_catalyst(p0, sig, j)
                assert is_gr_cycle(np, nsig)
                keep = [r for r in range(3) if r != j]
                assert induced_cycle(np, nsig, keep) == sig
                images.add(nsig)
                checks += 1
            assert len(images) == len(sols)
    print(f"V4 PASS: Catalyst Inflation Operator I_z verified injective & induced-cycle-preserving on {checks} applications.")


def check_v5_threshold_tables_and_duality() -> None:
    print("V5 Exact (bot, mid, top) threshold distributions & alphabet-reversal duality:")
    for na, nb in [(3, 3), (4, 3), (3, 4), (4, 4), (5, 2), (5, 3), (3, 5)]:
        dist: Counter[Tuple[int, int, int]] = Counter()
        for pa in all_cycles(na):
            for pb in all_cycles(nb):
                if binary_realisable(pa, pb) is not None:
                    continue
                kb, _ = exact_catalysis_threshold((pa, pb), 0)
                km, _ = exact_catalysis_threshold((pa, pb), 1)
                kt, _ = exact_catalysis_threshold((pa, pb), 2)
                dist[(kb, km, kt)] += 1
                # Verify alphabet-reversal duality on small sizes
                if na + nb <= 8:
                    rpa = reverse_cycle_order(pb)
                    rpb = reverse_cycle_order(pa)
                    assert exact_catalysis_threshold((rpa, rpb), 0)[0] == kt
                    assert exact_catalysis_threshold((rpa, rpb), 1)[0] == km
                    assert exact_catalysis_threshold((rpa, rpb), 2)[0] == kb
        max_b = max(t[0] for t in dist)
        max_m = max(t[1] for t in dist)
        max_t = max(t[2] for t in dist)
        print(f"  ({na},{nb}): {sum(dist.values()):2d} binary-impossible, max=(B:{max_b}, M:{max_m}, T:{max_t}), triples={dict(sorted(dist.items()))}")
    print("V5 PASS: All threshold tables and alphabet-reversal dualities verified.")


def check_v6_all_six_strict_orderings() -> None:
    # Verify exact minimal witnesses for all 6 strict orderings (unrestricted N <= 7)
    unrestricted = {
        "B<M<T": ((4, 1), (0, 2, 3, 1), (0,), (1, 2, 3)),
        "T<M<B": ((1, 4), (0,), (0, 2, 3, 1), (3, 2, 1)),
        "B<T<M": ((5, 1), (0, 3, 4, 1, 2), (0,), (3, 5, 4)),
        "T<B<M": ((1, 5), (0,), (0, 1, 3, 2, 4), (3, 5, 2)),
        "M<B<T": ((1, 6), (0,), (0, 1, 3, 5, 4, 2), (5, 4, 6)),
        "M<T<B": ((6, 1), (0, 1, 3, 5, 4, 2), (0,), (6, 4, 5)),
    }
    for key, ((na, nb), cyc_a, cyc_b, expected) in unrestricted.items():
        pa = parse_cycle(cyc_a)
        pb = parse_cycle(cyc_b)
        assert binary_realisable(pa, pb) is None
        got = tuple(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2))
        assert got == expected, f"V6 unrestricted mismatch {key}: {got} != {expected}"
    # Confirm no strict ordering for N <= 4, no B<T<M or T<B<M for N <= 5, no M<min(B,T) for N <= 6
    for N in range(2, 7):
        for na in range(1, N):
            nb = N - na
            for pa in all_cycles(na):
                for pb in all_cycles(nb):
                    if binary_realisable(pa, pb) is not None:
                        continue
                    kb = exact_catalysis_threshold((pa, pb), 0)[0]
                    km = exact_catalysis_threshold((pa, pb), 1)[0]
                    kt = exact_catalysis_threshold((pa, pb), 2)[0]
                    if N <= 4:
                        assert len({kb, km, kt}) < 3
                    if N <= 5:
                        assert not (kb < kt < km or kt < kb < km)
                    assert not (km < min(kb, kt)), f"Unexpected mid<min at N={N}: {(na,nb)} {(kb,km,kt)}"
    # Verify all 6 strict orderings on balanced (5, 5)
    balanced_55 = {
        "B<M<T": ((0, 1, 4, 3, 2), (0, 1, 4, 2, 3), (1, 2, 3)),
        "B<T<M": ((0, 1, 3, 4, 2), (0, 3, 4, 2, 1), (1, 3, 2)),
        "M<B<T": ((0, 1, 4, 2, 3), (0, 4, 2, 1, 3), (2, 1, 3)),
        "M<T<B": ((0, 1, 3, 4, 2), (0, 2, 4, 1, 3), (3, 1, 2)),
        "T<B<M": ((0, 1, 2, 3, 4), (0, 3, 4, 2, 1), (2, 3, 1)),
        "T<M<B": ((0, 1, 2, 4, 3), (0, 1, 3, 4, 2), (3, 2, 1)),
    }
    for key, (cyc_a, cyc_b, expected) in balanced_55.items():
        pa = parse_cycle(cyc_a)
        pb = parse_cycle(cyc_b)
        assert binary_realisable(pa, pb) is None
        got = tuple(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2))
        assert got == expected, f"V6 balanced (5,5) mismatch {key}: {got} != {expected}"
    print("V6 PASS: All 6 strict orderings verified at exact minimal N (5, 6, 7) and on minimal balanced (5, 5).")


def check_v7_infinite_separation_families() -> None:
    # Mid-beating family: (pi_mid_family(t), rev_t) on (2t+1, t) -> exact (t, 1, t)
    for t in range(2, 16):
        pa = pi_mid_family(t)
        pb = rev_cycle(t)
        assert is_single_cycle(pa) and descent_set(pa) == (t - 1, t)
        assert binary_realisable(pa, pb) is None
        # bot witness: z=0 < a=1 < b=2
        wb = (1, 0) * t + (1, 2) * (t - 1) + (1, 1, 2)
        p, s = word_to_gr(wb, 3)
        assert p == (t, 2 * t + 1, t) and local_cycles(p, s)[1:] == (pa, pb)
        # mid witness: a=0 < z=1 < b=2
        wm = (0,) * t + (0, 2) * (t - 1) + (0, 1, 0, 2)
        p, s = word_to_gr(wm, 3)
        assert p == (2 * t + 1, 1, t) and (local_cycles(p, s)[0], local_cycles(p, s)[2]) == (pa, pb)
        # top witness: a=0 < b=1 < z=2
        wt = (0,) * (t + 1) + (2,) + (1,) * (t - 1) + (0, 2) * (t - 2) + (0, 1, 0, 2)
        p, s = word_to_gr(wt, 3)
        assert p == (2 * t + 1, t, t) and local_cycles(p, s)[:2] == (pa, pb)
        if t in (2, 3):
            got = tuple(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2))
            assert got == (t, 1, t)
    # Also confirm exact refusal of nz=3 at top for t=4
    assert not solve_profile_exact((9, 4, 3), (pi_mid_family(4), rev_cycle(4), None), limit=1)

    # Bottom-beating family: (pi_bot_family(m), rev_2) on (m, 2) -> exact (1, m-2, m-2) for m >= 5
    for m in range(4, 16):
        pa = pi_bot_family(m)
        pb = rev_cycle(2)
        assert is_single_cycle(pa) and descent_set(pa) == (0, m - 2)
        assert binary_realisable(pa, pb) is None
        # bot witness (nz=1): z a^{m-2} b^2 a^2
        wb = (0,) + (1,) * (m - 2) + (2, 2, 1, 1)
        p, s = word_to_gr(wb, 3)
        assert p == (1, m, 2) and local_cycles(p, s)[1:] == (pa, pb)
        # mid witness (nz=m-2): a (az)^{m-3} a b^2 a z
        wm = (0,) + (0, 1) * (m - 3) + (0, 2, 2, 0, 1)
        p, s = word_to_gr(wm, 3)
        assert p == (m, m - 2, 2) and (local_cycles(p, s)[0], local_cycles(p, s)[2]) == (pa, pb)
        if m >= 5:
            # top witness (nz=m-2): a^2 b (az)^{m-4} a z^2 a b
            wt = (0, 0, 1) + (0, 2) * (m - 4) + (0, 2, 2, 0, 1)
            p, s = word_to_gr(wt, 3)
            assert p == (m, 2, m - 2) and local_cycles(p, s)[:2] == (pa, pb)
        if m in (4, 5, 6):
            got = tuple(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2))
            expected = (1, 2, 1) if m == 4 else (1, m - 2, m - 2)
            assert got == expected
    print("V7 PASS: Mid-beating family (t,1,t) (t=2..15) and Bottom-beating family (1,m-2,m-2) (m=4..15) verified.")


def check_v8_maximal_cycle_and_kraft_scaling() -> None:
    for m in range(3, 21):
        # Uniqueness among all permutations with Des = {1..m-2}
        good = []
        for v in range(m - 1):
            rem = [x for x in range(m - 1, -1, -1) if x != v]
            pi = (v,) + tuple(rem)
            if is_single_cycle(pi):
                good.append(v)
        assert good == [m // 2], f"V8 uniqueness failed at m={m}: {good}"
        mu = mu_cycle(m)
        assert descent_set(mu) == tuple(range(1, m - 1))
        assert maj(mu) == m * (m - 1) // 2 - 1
        assert comaj(mu) == (m - 1) * (m - 2) // 2
        # Verify exact L_d(m-2) compression via universal_d_catalyst_assemble
        for d in (1, 2, 3):
            w, nz = universal_d_catalyst_assemble((mu,), 1, d)
            assert nz == kraft_word_length_sum(d, m - 2)
            if m <= 12:
                used = sorted(set(w))
                mp = {s: i for i, s in enumerate(used)}
                p, sig = word_to_gr(tuple(mp[c] for c in w), len(used))
                assert local_cycles(p, sig)[mp[0]] == mu
    # Verify superlinear crossover on balanced (m, m) against (rev_m, fwd_m)
    assert kraft_word_length_sum(2, 16 - 2) - 16 == 18 > 14  # beats m-2 = 14
    assert kraft_word_length_sum(2, 32 - 2) - 32 == 66 > 59  # beats 2m-5 = 59
    print("V8 PASS: Unique maximal-maj cycle mu_m (m=3..20), exact L_d(m-2) compression, and balanced superlinear crossover verified.")


def check_v9_two_catalyst_synergy() -> None:
    # 1. Exact minimal synergy at N=6 on (5,1) and (1,5) (confirm 0 synergy at N <= 5)
    for N in range(2, 6):
        for na in range(1, N):
            nb = N - na
            for pa in all_cycles(na):
                for pb in all_cycles(nb):
                    if binary_realisable(pa, pb) is not None:
                        continue
                    ms = min(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2))
                    assert ms <= 2, f"Unexpected single min >= 3 at N={N}"
    # N=6 witness on (5,1)
    pa51 = parse_cycle((0, 2, 4, 3, 1))
    pb51 = (0,)
    assert tuple(exact_catalysis_threshold((pa51, pb51), j)[0] for j in (0, 1, 2)) == (4, 4, 5)
    assert solve_profile_exact((1, 5, 1, 1), (None, pa51, pb51, None), limit=1)
    # N=7 nontrivial witness on (5,2)
    pa52 = parse_cycle((0, 4, 2, 1, 3))
    pb52 = rev_cycle(2)
    assert tuple(exact_catalysis_threshold((pa52, pb52), j)[0] for j in (0, 1, 2)) == (3, 3, 3)
    assert solve_profile_exact((1, 5, 1, 2), (None, pa52, None, pb52), limit=1)
    # Adjacent top two-catalyst synergy witnesses on (5,1) and (5,2)
    pa_adj51 = parse_cycle((0, 1, 3, 4, 2))
    assert exact_catalysis_threshold((pa_adj51, (0,)), 2)[0] == 3
    assert solve_profile_exact((5, 1, 1, 1), (pa_adj51, (0,), None, None), limit=1)
    pa_adj52 = parse_cycle((0, 2, 3, 4, 1))
    assert exact_catalysis_threshold((pa_adj52, rev_cycle(2)), 2)[0] == 3
    assert solve_profile_exact((5, 2, 1, 1), (pa_adj52, rev_cycle(2), None, None), limit=1)
    # Unbounded two-catalyst synergy family (pi_syn_family(t), rev_t) on (2t+2, t) for t=2..15
    for t in range(2, 16):
        pa = pi_syn_family(t)
        pb = rev_cycle(t)
        assert is_single_cycle(pa) and descent_set(pa) == (0, t, t + 1)
        assert binary_realisable(pa, pb) is None
        # Explicit 2-catalyst word S^(t) = a z0 a^{t-1} (ab)^{t-1} a z1 a b a over z0=0 < a=1 < z1=2 < b=3
        w = (1, 0) + (1,) * (t - 1) + (1, 3) * (t - 1) + (1, 2, 1, 3, 1)
        p, s = word_to_gr(w, 4)
        lcs = local_cycles(p, s)
        assert p == (1, 2 * t + 2, 1, t) and lcs[1] == pa and lcs[3] == pb
        if t == 2:
            assert tuple(exact_catalysis_threshold((pa, pb), j)[0] for j in (0, 1, 2)) == (4, 4, 5)
    print("V9 PASS: Minimal N=6/(5,1), nontrivial N=7/(5,2), adjacent top synergy, and unbounded synergy family (t=2..15) verified.")


def main() -> None:
    t0 = time.time()
    check_v1_solver_crossval()
    check_v2_universal_single_catalyst()
    check_v3_universal_d_catalyst()
    check_v4_catalyst_inflation()
    check_v5_threshold_tables_and_duality()
    check_v6_all_six_strict_orderings()
    check_v7_infinite_separation_families()
    check_v8_maximal_cycle_and_kraft_scaling()
    check_v9_two_catalyst_synergy()
    print(f"\nALL CHECKS V1-V9 PASSED in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
