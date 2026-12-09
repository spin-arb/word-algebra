#!/usr/bin/env python3
"""
Diagnostics for the two frozen-rule findings from check.py:
  1. K4b: inspect all 109 failures of the unqualified H4b claim and verify the exact
     sharp condition (b1 - s1 >= n - 1, equivalently longest prefix >= n - 1).
  2. K6d: tabulate exact periods p hitting 2p + M - 3 and 3M - 1 in Thue-Morse (length 4096),
     and verify zero hits for M >= 4 (all p >= 7) on rho >= p and for all p >= 4 on Thue-Morse.
  3. Also verify H1b's non-Christoffel spread strictly > n - 1 vs non-primitive < n - 1.
"""

import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check


def diag_h4b() -> None:
    rng = random.Random(20261209 + 4)
    total = 0
    raw_fails = 0
    fails_when_bf_ge_n_minus_1 = 0
    fails_when_len1_ge_2n_minus_2 = 0
    max_bf_on_fail = 0
    max_pred_on_fail = 0
    sample_fails = []

    for n in range(2, 31):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            M = max(q, n - q)
            w = check.christoffel_word(h, n)
            # Advance rng identically to K4a
            for _ in range(3):
                rng.randrange(n)
                for _ in range(5):
                    rng.choice("01")
                for _ in range(5):
                    rng.choice("01")
                for _ in range(n + 3):
                    rng.choice("01")
                for _ in range(n + 4):
                    rng.choice("01")
                for _ in range(n + 3):
                    rng.choice("01")

            for _ in range(8):
                total += 1
                phi1 = rng.randrange(n)
                phi2 = rng.randrange(n)
                len1 = rng.randint(n, 4 * n)
                len2 = rng.randint(n, 3 * n)
                R1 = check.factor_of_W(w, phi1, len1)
                R2 = check.factor_of_W(w, phi2, len2)
                a1 = 3
                b1 = a1 + len1
                a2 = b1 + 5
                T = "000" + R1 + "11111" + R2 + "000"

                S1 = check.height_values(T[a1 : a1 + n], n, h)
                S2 = check.height_values(T[a2 : a2 + n], n, h)
                c0_1 = a1 + max(range(n), key=lambda k: S1[k])
                c0_2 = a2 + max(range(n), key=lambda k: S2[k])

                r = (a2 - c0_2) % n
                s1 = a1 + ((c0_1 + r - a1) % n)
                pred_len = min(len2, b1 - s1)

                bf_best = 0
                bf_pos = a1
                for pos in range(a1, b1):
                    k = 0
                    while pos + k < b1 and k < len2 and T[pos + k] == T[a2 + k]:
                        k += 1
                    if k > bf_best:
                        bf_best = k
                        bf_pos = pos

                if pred_len != bf_best:
                    raw_fails += 1
                    if bf_best >= n - 1:
                        fails_when_bf_ge_n_minus_1 += 1
                    if len1 >= 2 * n - 2:
                        fails_when_len1_ge_2n_minus_2 += 1
                    max_bf_on_fail = max(max_bf_on_fail, bf_best)
                    max_pred_on_fail = max(max_pred_on_fail, pred_len)
                    if len(sample_fails) < 5:
                        sample_fails.append(
                            dict(n=n, h=h, len1=len1, len2=len2,
                                 b1_minus_s1=b1 - s1, pred_len=pred_len,
                                 bf_best=bf_best,
                                 phase_diff=(bf_pos - s1) % n)
                        )

    print("=== DIAG H4b ===")
    print(f"total={total}, raw_fails={raw_fails}")
    print(f"fails_when_bf_ge_n_minus_1={fails_when_bf_ge_n_minus_1}")
    print(f"fails_when_len1_ge_2n_minus_2={fails_when_len1_ge_2n_minus_2}")
    print(f"all raw fails have bf_best <= n - 2 and b1 - s1 < n - 1? {fails_when_bf_ge_n_minus_1 == 0}")
    print("sample fails:")
    for sf in sample_fails:
        print(" ", sf)
    assert fails_when_bf_ge_n_minus_1 == 0
    assert fails_when_len1_ge_2n_minus_2 == 0


def diag_thue_morse() -> None:
    tm = "".join(str(bin(i).count("1") % 2) for i in range(4096))
    rho_by_p = {}
    two_sq_by_p = {}
    max_len_by_p = {}
    for p in range(2, 100):
        j = 0
        while j < 4096 - p:
            if tm[j] == tm[j + p]:
                start = j
                while j < 4096 - p and tm[j] == tm[j + p]:
                    j += 1
                end = j + p
                length = end - start
                root = tm[start : start + p]
                if check.is_primitive(root):
                    h_r = root.count("1")
                    if 1 <= h_r < p and math.gcd(h_r, p) == 1:
                        S_r = check.height_values(root, p, h_r)
                        if max(S_r) - min(S_r) == p - 1:
                            q_r = pow(h_r, -1, p)
                            M_r = max(q_r, p - q_r)
                            max_len_by_p[p] = max(max_len_by_p.get(p, 0), length)
                            if p >= 3 and length >= 2 * p + M_r - 3:
                                rho_by_p[p] = rho_by_p.get(p, 0) + 1
                            if M_r >= 2 and length >= 3 * M_r - 1:
                                two_sq_by_p[p] = two_sq_by_p.get(p, 0) + 1
            else:
                j += 1

    print("\n=== DIAG THUE-MORSE (prefix 4096, Christoffel runs p=2..99) ===")
    print("max_len_by_p (Christoffel runs present):", sorted(max_len_by_p.items()))
    print("rho >= p hits (length >= 2p + M - 3, p >= 3) by p:", sorted(rho_by_p.items()))
    print("P_{q, p-q} hits (length >= 3M - 1, M >= 2) by p:", sorted(two_sq_by_p.items()))
    # Check that NO period p >= 4 appears at all in Thue-Morse as a Christoffel run of length >= 2p + M - 3 or >= 3M - 1!
    print("any rho hit for p >= 4:", any(p >= 4 for p in rho_by_p))
    print("any two_sq hit for p >= 4:", any(p >= 4 for p in two_sq_by_p))


def diag_spread_primitive() -> None:
    """Check H1b spread spectrum for primitive vs non-primitive binary words n <= 14."""
    prim_lt = 0
    prim_eq = 0
    prim_gt = 0
    nonprim_lt = 0
    nonprim_eq = 0
    nonprim_gt = 0
    for n in range(2, 15):
        for mask in range(1, (1 << n) - 1):
            r = format(mask, f"0{n}b")
            h = r.count("1")
            S = check.height_values(r, n, h)
            sp = max(S) - min(S)
            if check.is_primitive(r):
                if sp < n - 1:
                    prim_lt += 1
                elif sp == n - 1:
                    prim_eq += 1
                else:
                    prim_gt += 1
            else:
                if sp < n - 1:
                    nonprim_lt += 1
                elif sp == n - 1:
                    nonprim_eq += 1
                else:
                    nonprim_gt += 1
    print("\n=== DIAG SPREAD SPECTRUM (2 <= n <= 14) ===")
    print(f"primitive:     spread < n-1: {prim_lt}, == n-1: {prim_eq}, > n-1: {prim_gt}")
    print(f"non-primitive: spread < n-1: {nonprim_lt}, == n-1: {nonprim_eq}, > n-1: {nonprim_gt}")
    assert prim_lt == 0 and nonprim_eq == 0


if __name__ == "__main__":
    diag_h4b()
    diag_thue_morse()
    diag_spread_primitive()
