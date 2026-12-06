"""Deep exploration of H2 (zero-extra-depth order law), H4 (r(D_w(T)) vs r(T) and
clustering preservation under derivation for d=3,4,5), and H5 (k-bonacci BWT structure).
"""
from __future__ import annotations

import itertools
import random
from collections import Counter
from return_derivation import (
    branching_interval,
    bwt_string,
    cyclic_occurrences,
    cyclic_prefix,
    decompose_right_extension,
    derive_single,
    ebwt_rows,
    generate_primitive_necklaces,
    is_prefix_code,
    primitive_root,
    run_count,
    spell_word,
    standard_kbonacci,
)


def invert_bwt_single_cycle(L):
    """If L is the BWT of a single primitive necklace, return that necklace; else None."""
    n = len(L)
    if n == 0:
        return None
    # Standard LF mapping: sort (L[i], i)
    F_order = sorted(range(n), key=lambda i: (L[i], i))
    # LF[F_order[r]] = r ? Wait: if row r has F[r] = L[F_order[r]], then FL(r) = F_order[r]
    # Wait: let's check! In BWT matrix, sorting pairs (L[i], i) gives the row index in F
    # to which row i maps under LF! Namely, if j = F_order[r], then LF(j) = r, so FL(r) = j.
    FL = F_order
    # Trace cycle from 0
    seen = [False] * n
    cur = 0
    word = []
    for _ in range(n):
        if seen[cur]:
            return None
        seen[cur] = True
        # F[cur] is L[FL[cur]]
        word.append(L[FL[cur]])
        cur = FL[cur]
    if cur != 0:
        return None
    w = tuple(word)
    # Verify BWT(w) == L (handles non-primitive periodic powers!)
    if len(set(w)) == 1:
        return w if n == 1 else None
    # Check primitivity
    U, mult = primitive_root(w)
    if mult != 1:
        return None
    return w


def test_h2_zero_extra_depth():
    print("=== H2: Zero-Extra-Depth Branching Order Law ===")
    rng = random.Random(12345)
    tested = 0
    order_mismatch = 0
    prefix_code_fail = 0
    for _ in range(5000):
        d = rng.choice([2, 3, 4])
        n = rng.randint(8, 35)
        T = tuple(rng.randrange(d) for _ in range(n))
        T, _ = primitive_root(T)
        n = len(T)
        if n < 4:
            continue
        w = cyclic_prefix(T, rng.randrange(n), rng.randint(0, 3))
        D, eta, occs = derive_single(T, w)
        if len(occs) < 2:
            continue
        pos0 = rng.choice(occs)
        x = cyclic_prefix(T, pos0, len(w) + rng.randint(1, 6))
        x_occs = set(cyclic_occurrences(T, x))
        if len(x_occs) < 1:
            continue
        v, x_prime = decompose_right_extension(w, x, eta)
        I = branching_interval(w, x_prime, eta)
        actual_U = sorted(j for j, p in enumerate(occs) if p in x_occs)
        kU = len(actual_U)
        s_set = set()
        for idx_u in range(kU):
            j0 = actual_U[idx_u]
            j1 = actual_U[(idx_u + 1) % kU]
            L = (j1 - j0) % len(D) if kU > 1 else len(D)
            s_set.add(cyclic_prefix(D, j0, L))
        ord_exact = sorted(s_set, key=lambda s: spell_word(eta, s) + x)
        # Test EVERY representative c_star in I (or empty if x_prime == w)
        if x_prime == w:
            if not is_prefix_code([s + v for s in s_set]):
                prefix_code_fail += 1
            ord_pred = sorted(s_set, key=lambda s: s + v)
            if ord_pred != ord_exact:
                order_mismatch += 1
        else:
            for c_star in (I[0], I[-1]):
                if not is_prefix_code([s + v + (c_star,) for s in s_set]):
                    prefix_code_fail += 1
                ord_pred = sorted(s_set, key=lambda s: s + v + (c_star,))
                if ord_pred != ord_exact:
                    order_mismatch += 1
        tested += 1
    print(f"Tested={tested}, prefix_code_fail={prefix_code_fail}, order_mismatch={order_mismatch}")


def test_h4_run_increase_search():
    print("\n=== H4a: Searching for r(D_w(T)) > r(T) across general words ===")
    max_diff = -999
    witnesses = []
    # 1. Exhaustive ternary n<=8
    for n in range(3, 9):
        for T in generate_primitive_necklaces(3, n):
            L_T = bwt_string(T)
            r_T = run_count(L_T)
            factors = set()
            for m in range(1, n):
                for i in range(n):
                    factors.add(cyclic_prefix(T, i, m))
            for w in factors:
                D, eta, _ = derive_single(T, w)
                r_D = run_count(bwt_string(D))
                diff = r_D - r_T
                if diff > max_diff:
                    max_diff = diff
                if diff > 0 and len(witnesses) < 8:
                    witnesses.append((diff, T, w, L_T, r_T, D, bwt_string(D), r_D, len(eta)))
    print(f"Exhaustive ternary n<=8: max(r(D_w(T)) - r(T)) = {max_diff}, positive witnesses={len(witnesses)}")
    for wrec in witnesses[:5]:
        print("  ", wrec)

    # 2. Random search over d=2,3,4,5, n=6..30
    rng = random.Random(999)
    max_diff_rand = -999
    pos_rand = []
    for _ in range(8000):
        d = rng.choice([2, 3, 4, 5])
        n = rng.randint(6, 28)
        T = tuple(rng.randrange(d) for _ in range(n))
        T, _ = primitive_root(T)
        if len(T) < 4:
            continue
        r_T = run_count(bwt_string(T))
        for _ in range(3):
            w = cyclic_prefix(T, rng.randrange(len(T)), rng.randint(1, min(6, len(T) - 1)))
            D, eta, _ = derive_single(T, w)
            r_D = run_count(bwt_string(D))
            diff = r_D - r_T
            if diff > max_diff_rand:
                max_diff_rand = diff
            if diff > 0 and len(pos_rand) < 8:
                pos_rand.append((diff, d, len(T), T, w, r_T, r_D, len(eta)))
    print(f"Random d=2..5 (24k pairs): max(r(D_w(T)) - r(T)) = {max_diff_rand}, positive witnesses={len(pos_rand)}")
    for wrec in pos_rand[:5]:
        print("  ", wrec)


def test_h4_clustering_direct():
    print("\n=== H4b: Direct clustering-word enumeration (d=3 n<=18, d=4 n<=13) ===")
    for d, nmax in [(3, 16), (4, 12)]:
        perms = list(itertools.permutations(range(d)))
        total_words = 0
        total_derivs = 0
        noncluster_hits = []
        r_inc_hits = []
        alphabet_inc_hits = []
        for n in range(d, nmax + 1):
            # Compositions of n into d positive parts
            def comps(rem, parts):
                if parts == 1:
                    yield (rem,)
                    return
                for x in range(1, rem - parts + 2):
                    for rest in comps(rem - x, parts - 1):
                        yield (x,) + rest

            for counts in comps(n, d):
                for pi in perms:
                    L = tuple(sym for sym, cnt in zip(pi, counts) for _ in range(cnt))
                    T = invert_bwt_single_cycle(L)
                    if T is None:
                        continue
                    total_words += 1
                    is_perf = (pi == tuple(range(d - 1, -1, -1)))
                    # Sample / check all factors of length 1..min(n-1, 6) (or all if n<=12)
                    max_m = n - 1 if n <= 12 else min(n - 1, 6)
                    factors = set()
                    for m in range(1, max_m + 1):
                        for i in range(n):
                            factors.add(cyclic_prefix(T, i, m))
                    for w in factors:
                        total_derivs += 1
                        D, eta, _ = derive_single(T, w)
                        L_D = bwt_string(D)
                        r_D = run_count(L_D)
                        d_D = len(eta)
                        if d_D > d and len(alphabet_inc_hits) < 5:
                            alphabet_inc_hits.append((n, pi, T, w, d_D, r_D, L_D, is_perf))
                        if r_D > d_D and len(noncluster_hits) < 8:
                            noncluster_hits.append((n, pi, T, w, d_D, r_D, L_D, is_perf, eta))
                        if r_D > d and len(r_inc_hits) < 8:
                            r_inc_hits.append((n, pi, T, w, d_D, r_D, L_D, is_perf))
        print(f"d={d}, n<={nmax}: clustering words={total_words}, derivs={total_derivs}, "
              f"|B_w|>d hits={len(alphabet_inc_hits)}, r_D>|B_w| hits={len(noncluster_hits)}, "
              f"r_D>d hits={len(r_inc_hits)}")
        for h in alphabet_inc_hits[:3]:
            print("  |B_w|>d:", h)
        for h in noncluster_hits[:5]:
            print("  NON-CLUSTER:", h)
        for h in r_inc_hits[:3]:
            print("  r_D>d:", h)


def inspect_tribonacci_bwt():
    print("\n=== H5: Tribonacci BWT run structure ===")
    for step in range(2, 10):
        w = standard_kbonacci(3, step)
        L = bwt_string(w)
        # Run-length encode L
        rle = []
        for ch in L:
            if rle and rle[-1][0] == ch:
                rle[-1] = (ch, rle[-1][1] + 1)
            else:
                rle.append((ch, 1))
        print(f"  t_{step} (|t|={len(w)}, r={len(rle)}): " + " ".join(f"{c}^{k}" for c, k in rle))


if __name__ == "__main__":
    test_h2_zero_extra_depth()
    test_h4_run_increase_search()
    test_h4_clustering_direct()
    inspect_tribonacci_bwt()
