#!/usr/bin/env python3
"""
Post-frozen check K7 (not frozen in advance, added after proof emerged during diagnostics):
Verifies the Two-Square-Free IFF Theorem on all coprime binary words of lengths 2 <= n <= 16:
  For every binary word r of length n >= 2 with gcd(|r|_1, n) = 1 and q = |r|_1^-1 mod n,
  the number of residues i in Z/n where P_{q, n-q}(r^Z, i) holds is:
    - exactly 2 iff r is a Christoffel conjugate;
    - at least 4 for every non-Christoffel coprime word (and equals n - sum_t (max(0, g_t-q) + max(0, g_t-(n-q)))).
Also runs K5, K6 and mutants m1-m3 into a single clean summary log for archival completeness.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check


def run_K7() -> dict:
    checked = 0
    ch_count = 0
    non_ch_count = 0
    min_non_ch_p_count = None
    fails = 0

    for n in range(2, 17):
        ch_necs = set()
        for h in range(1, n):
            if math.gcd(h, n) == 1:
                ch_necs.add(check.canonical_necklace(check.christoffel_word(h, n)))

        for nec in check.primitive_binary_necklaces(n):
            h = nec.count("1")
            if math.gcd(h, n) != 1:
                continue
            checked += 1
            q = pow(h, -1, n)
            n_minus_q = n - q
            is_ch = nec in ch_necs

            # Direct count of P_{q, n-q}(W, i) over i in Z/n
            W = nec * 5
            p_count = sum(
                1 for i in range(n) if check.P_two_square(W, 2 * n + i, q, n_minus_q)
            )

            # Gap formula check from D_q
            D = [j for j in range(n) if nec[j] != nec[(j + q) % n]]
            gaps = [(D[(t + 1) % len(D)] - D[t]) % n for t in range(len(D))]
            formula = n - sum(max(0, g - q) + max(0, g - n_minus_q) for g in gaps)
            if p_count != formula:
                fails += 1

            if is_ch:
                ch_count += 1
                if p_count != 2:
                    fails += 1
            else:
                non_ch_count += 1
                if p_count < 4:
                    fails += 1
                if min_non_ch_p_count is None or p_count < min_non_ch_p_count[0]:
                    min_non_ch_p_count = (p_count, n, nec)

    return {
        "checked_coprime_necklaces": checked,
        "christoffel": ch_count,
        "non_christoffel": non_ch_count,
        "min_non_ch_p_count": min_non_ch_p_count,
        "fails": fails,
    }


def main() -> None:
    print("=== K7 (post-frozen: Two-Square-Free IFF Theorem, 2 <= n <= 16) ===")
    r7 = run_K7()
    print(r7)
    assert r7["fails"] == 0

    print("\n=== K5 (exact output archived) ===")
    r5 = check.run_K5()
    for k, v in r5.items():
        print(f"  {k}: {v}")
    assert r5["fails"] == 0

    print("\n=== K6 (exact output archived) ===")
    r6 = check.run_K6()
    for k, v in r6.items():
        print(f"  {k}: {v}")
    assert r6["fails"] == 0

    print("\n=== MUTANTS (exact output archived) ===")
    m1 = check.run_K1(True)["fails_h1a"]
    m2 = check.run_K2(True)["fails_h2a"]
    m3 = check.run_K3(True)["fails_h3b"]
    print(f"  m1={m1}, m2={m2}, m3={m3}")
    assert m1 > 0 and m2 > 0 and m3 > 0


if __name__ == "__main__":
    main()
