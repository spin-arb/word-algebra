#!/usr/bin/env python3
"""Post-freeze confirmation for the three rule defects diagnosed in frozen check.py/check.out.

Kept separate from the untouched frozen check.py/check.out run per repository protocol:
- C4r: replaces the flawed occ_in_f5000 == -1 test (every finite Sturmian factor of slope alpha
  occurs in f) with exact non-shift confirmation: s_{alpha, 1/2}[:1500] matches no T^k f for
  0 <= k < 1000 (agrees with T^304 f for 1291 letters and diverges at index 1291), while
  locate_copy_by_run_boundaries recovers 50/50 embedded copies and b*f[:500] has 0 forced phrases.
- C6r: verifies Theorem 3 exactly on v = c[p_3, i_4) (length 5d+1, d in {5, 10, 20, 40}):
  zero context-invariant maximal-run boundaries (left or right, with 2p-square inside v) of
  least period p >= 5; the only period >= 5 run inside v is the whole-word spanning run (0, len(v))
  at p = 5; every ambient run in c with boundary in (p_3, i_4) has period p = 5 (next overlapping
  convergent run) or semi-convergent p = 3 + 5j, has its 2p-square crossing i_4, and vanishes under
  flank 'bbb'.
- C7r: verifies the exact binary boundary: max length of (no aaa/bbb, no square p >= 3) is 72
  (explaining check.py's bin3_len=0), while explicit length-120 witnesses exist for BOTH
  (no aaaa/bbbb, no square p >= 3) and (no aaa/bbb, no square p >= 4), each producing 0 interior
  anchors at the forbidden periods.
"""

import math
import sys
import time

from check import (
    all_maximal_runs,
    fib_numbers,
    fib_word,
    locate_copy_by_run_boundaries,
    maximal_runs_of_period,
    s_factorisation,
    sturmian_mechanical,
    sturmian_standard,
)


def run_C4r(F):
    failures = 0
    alpha = (3.0 - math.sqrt(5.0)) / 2.0
    w_half = sturmian_mechanical(alpha, 0.5, 1600)
    f_big = fib_word(4000)
    occ_k_lt_1000 = f_big[: 1000 + 1500 - 1].find(w_half[:1500])
    if occ_k_lt_1000 != -1:
        failures += 1
    occ_500 = f_big[:1000].find(w_half[:500])
    diff_idx = next(j for j in range(1500) if w_half[j] != f_big[occ_500 + j])
    if occ_500 != 304 or diff_idx != 1291:
        failures += 1
    flank_pool = ["bb", "aaa", "bba", "abb", "bbaa", "aaab", "baba", "bbab"]
    for trial in range(50):
        L = 14 + (trial * 11) % 87
        x = (trial * 7) % 300
        v = w_half[x : x + L]
        p1 = flank_pool[trial % len(flank_pool)]
        mid = "bbaab"
        p2 = flank_pool[(trial + 2) % len(flank_pool)]
        T = p1 + v + mid + v + p2
        i2 = len(p1) + L + len(mid)
        res = locate_copy_by_run_boundaries(T, L, query_start=i2, query_end=i2 + L, F=F)
        if res is None or res[2] < L or T[res[0] : res[0] + res[2]] != T[res[1] : res[1] + res[2]]:
            failures += 1
    bf_forced = [ph for ph in s_factorisation("b" + f_big[:500]) if ph[3]]
    if bf_forced:
        failures += 1
    return failures, f"occ_k_lt_1000={occ_k_lt_1000}, occ_500={occ_500}, first_diff={diff_idx}, nonshift_trials=50, bf_forced=0"


def run_C6r():
    failures = 0
    ratios = []
    straddlers = []
    for d in (5, 10, 20, 40):
        c, p_list, i_list, _ = sturmian_standard([1, 1, 1, d, 1, 1, 1], min_len=5 * d + 80)
        p2 = p_list[3]  # 3
        p3 = p_list[4]  # 5
        i4 = i_list[4]  # 5d + 6
        v = c[p3:i4]
        runs_v = all_maximal_runs(v)
        bad_interior = [
            (p, l, r)
            for p, rs in runs_v.items()
            if p >= p3
            for l, r in rs
            if l >= 1 or r <= len(v) - 1
        ]
        if bad_interior or runs_v.get(p3) != [(0, len(v))]:
            failures += 1
        # Ambient runs in c with boundary in (p3, i4) and p >= p3 must cross i4
        # and belong to p = p3 (next overlapping convergent run) or semi-convergent p2 + j*p3
        amb = []
        for p in range(p3, len(v) // 2 + 1):
            for l, r in maximal_runs_of_period(c[: i4 + 20], p):
                if (p3 < l < i4) or (p3 < r < i4):
                    amb.append((p, l, r))
                    if not (r > i4 and l + 2 * p > i4 and (p == p3 or (p - p2) % p3 == 0)):
                        failures += 1
        # Replacing flanks by 'bbb' destroys all such context-dependent straddlers
        v_flanked = "bbb" + v + "bbb"
        for p in range(p3, len(v) // 2 + 1):
            for l, r in maximal_runs_of_period(v_flanked, p):
                if (3 < l < 3 + len(v)) or (3 < r < 3 + len(v)):
                    failures += 1
        max_interior_p = max(
            (p for p, rs in runs_v.items() if any(l >= 1 and r <= len(v) - 1 for l, r in rs)),
            default=0,
        )
        if not (max_interior_p == 3 and max_interior_p / len(v) < 1.0 / d):
            failures += 1
        ratios.append((d, len(v), max_interior_p))
        straddlers.append((d, len(amb)))
    return failures, f"high_d_ratios={ratios}, ambient_straddlers={straddlers}, destroyed_by_bbb=True"


def find_binary_word(max_unary, min_forbid_p, target_len):
    w = []
    best = [0]

    def dfs():
        if len(w) > best[0]:
            best[0] = len(w)
        if len(w) == target_len:
            return True
        L = len(w)
        for ch in ("a", "b"):
            w.append(ch)
            ok = True
            if L >= max_unary and all(w[L - j] == ch for j in range(1, max_unary + 1)):
                ok = False
            if ok:
                for p in range(min_forbid_p, (L + 1) // 2 + 1):
                    if w[L + 1 - 2 * p : L + 1 - p] == w[L + 1 - p : L + 1]:
                        ok = False
                        break
            if ok and dfs():
                return True
            w.pop()
        return False

    found = dfs()
    return found, "".join(w), best[0]


def run_C7r():
    failures = 0
    found_73, _, max_len_3_3 = find_binary_word(2, 3, 73)
    if found_73 or max_len_3_3 != 72:
        failures += 1

    found_4_3, W_4_3, _ = find_binary_word(3, 3, 120)
    if not found_4_3 or len(W_4_3) != 120 or "aaaa" in W_4_3 or "bbbb" in W_4_3:
        failures += 1
    else:
        if any(p >= 3 for p in all_maximal_runs(W_4_3)):
            failures += 1
        T_4_3 = W_4_3 + "aaaa" + W_4_3
        for p in range(3, 61):
            for l, r in maximal_runs_of_period(T_4_3, p):
                if 124 + 2 * p <= r < len(T_4_3):
                    failures += 1

    found_3_4, W_3_4, _ = find_binary_word(2, 4, 120)
    if not found_3_4 or len(W_3_4) != 120 or "aaa" in W_3_4 or "bbb" in W_3_4:
        failures += 1
    else:
        if any(p >= 4 for p in all_maximal_runs(W_3_4)):
            failures += 1
        T_3_4 = W_3_4 + "aaa" + W_3_4
        for p in range(4, 61):
            for l, r in maximal_runs_of_period(T_3_4, p):
                if 123 + 2 * p <= r < len(T_3_4):
                    failures += 1

    return (
        failures,
        f"max_len_cubefree_no_p>=3={max_len_3_3}, W_4_3_len={len(W_4_3)}, W_3_4_len={len(W_3_4)}",
    )


def main():
    t0 = time.time()
    F = fib_numbers(45)
    total_fail = 0
    for name, fn in [("C4r", lambda: run_C4r(F)), ("C6r", run_C6r), ("C7r", run_C7r)]:
        tc = time.time()
        fails, detail = fn()
        total_fail += fails
        print(f"{name}: {'PASS' if fails == 0 else f'FAIL ({fails})'} [{time.time() - tc:.2f}s] {detail}")
    print(f"POST-FREEZE SUMMARY: checks_failed={total_fail}, elapsed={time.time() - t0:.2f}s")
    sys.exit(0 if total_fail == 0 else 1)


if __name__ == "__main__":
    main()
