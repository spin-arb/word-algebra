#!/usr/bin/env python3
"""Frozen Run 3 verification script implementing K10 (Theorem 4: Mersenne Persistence & Reset Law)."""

import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import build_sturmian, s_factorise_sam


def is_mersenne(d):
    return d >= 1 and ((d + 1) & d) == 0


def expected_no_pieces_shifted(i_arr, p, d_used, m, r):
    """For Mersenne d_{m+1} = 2^t - 1, return the t doubling pieces starting at i_m - r."""
    d = d_used[m + 1]
    assert is_mersenne(d)
    t = (d + 1).bit_length() - 1
    out = []
    cur = i_arr[m] - r
    step = p[m]
    for _ in range(t):
        out.append((cur, cur + step))
        cur += step
        step *= 2
    assert cur == i_arr[m + 1] - r
    return out


def run_K10():
    t0 = time.time()
    failures = 0

    # 1. Exact witness family: d_1 in 3..10, d_n = 1 (n>=2), k = 1 -> [i_m - 1, i_{m+1} - 1) for m >= 3
    p1_ok = 0
    for d1 in range(3, 11):
        c, p, i_arr, d_used = build_sturmian([d1, 1], 22000)
        u = c[1:20000]
        no = [(a + 1, b + 1) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + 1 < 20000]
        idx = next((idx for idx, (a, b) in enumerate(no) if a == i_arr[3] - 1), None)
        if idx is None:
            failures += 1
            print(f"K10.1 FAIL d1={d1}: missing i_3-1")
            continue
        m = 3
        ok = True
        for a, b in no[idx:]:
            if m + 1 >= len(i_arr) or i_arr[m + 1] - 1 >= 20000:
                break
            if (a, b) != (i_arr[m] - 1, i_arr[m + 1] - 1):
                failures += 1
                ok = False
                print(f"K10.1 FAIL d1={d1} m={m}: got={(a,b)} exp={(i_arr[m]-1, i_arr[m+1]-1)}")
                break
            m += 1
        if ok:
            p1_ok += 1
    print(f"K10.1 (d1=3..10, k=1 permanent r=1): passed={p1_ok}/8")

    # 2. Mersenne-tail directives with d = 3 and d = 7
    for label, d_seq, k, r_exp, m_from in [
        ("[1,3,1,3] k=1 (d=3)", [1, 3, 1, 3], 1, 2, 4),
        ("[1,3,1,3] k=2 (d=3)", [1, 3, 1, 3], 2, 2, 4),
        ("[3,7,1,7] k=1 (d=7)", [3, 7, 1, 7], 1, 1, 3),
    ]:
        c, p, i_arr, d_used = build_sturmian(d_seq, 60000)
        u = c[k:50000]
        no = [(a + k, b + k) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + k < 50000]
        # Check from m_from onward
        # First check what r actually occurs at m_from (or verify expected r_exp)
        target = i_arr[m_from] - r_exp
        idx = next((idx for idx, (a, b) in enumerate(no) if a == target), None)
        if idx is None:
            # Also inspect nearby boundary in case r differs for [3,7,1,7]
            failures += 1
            print(f"K10.2 FAIL {label}: target={target} not in no; i={i_arr[:8]}, no[:12]={no[:12]}")
            continue
        cur_idx = idx
        m = m_from
        checked_levels = 0
        while m + 1 < len(i_arr) and i_arr[m + 1] - r_exp < 50000:
            exp_pieces = expected_no_pieces_shifted(i_arr, p, d_used, m, r_exp)
            got_pieces = no[cur_idx:cur_idx + len(exp_pieces)]
            if got_pieces != exp_pieces:
                failures += 1
                print(f"K10.2 FAIL {label} m={m}: got={got_pieces} exp={exp_pieces}")
                break
            cur_idx += len(exp_pieces)
            m += 1
            checked_levels += 1
        print(f"K10.2 [{label}]: verified {checked_levels} Mersenne levels with permanent r={r_exp}")

    # 3. Non-Mersenne reset witnesses: [3, 1, 1, 2, 1] and [3, 1, 1, 4, 1] at k = 1
    for d_seq in ([3, 1, 1, 2, 1], [3, 1, 1, 4, 1]):
        c, p, i_arr, d_used = build_sturmian(d_seq, 20000)
        no0 = [(a, b) for a, b, _ in s_factorise_sam(c[:15000], non_overlapping=True) if b < 15000]
        no1 = [(a + 1, b + 1) for a, b, _ in s_factorise_sam(c[1:15000], non_overlapping=True) if b + 1 < 15000]
        # Check r=1 at level 3 (d_3=1, i_3 -> i_4 shifted by -1? Wait: d_used = [None, 3, 1, 1, 2, 1...])
        # Level 2 -> 3 has d_3 = 1; level 3 -> 4 has d_4 = 2 (non-Mersenne!) so phrase starts at i_3 - 1 and resets at i_4!
        has_i3_m1 = any(a == i_arr[3] - 1 for a, b in no1)
        idx_i4_0 = next((idx for idx, (a, b) in enumerate(no0) if a == i_arr[4]), None)
        idx_i4_1 = next((idx for idx, (a, b) in enumerate(no1) if a == i_arr[4]), None)
        tail_eq = (idx_i4_0 is not None and idx_i4_1 is not None and no0[idx_i4_0:] == no1[idx_i4_1:])
        if not (has_i3_m1 and tail_eq):
            failures += 1
            print(f"K10.3 FAIL {d_seq}: has_i3_m1={has_i3_m1}, tail_eq={tail_eq}, i={i_arr[:7]}, no1[:12]={no1[:12]}")
        else:
            print(f"K10.3 [{d_seq}] k=1: defect r=1 at i_3-1={i_arr[3]-1}, resets at i_4={i_arr[4]}, tail identical ({len(no1)-idx_i4_1} phrases)")

    # 4. Complete accounting of all 25 directives x 0 <= k <= 40 (1025 pairs)
    directives = [
        [1], [2, 1], [3, 1], [4, 1], [5, 1],
        [1, 2, 1], [1, 3, 1], [2, 2, 1], [1, 1, 2, 1], [1, 1, 3, 1],
        [2, 2], [3, 3], [1, 2], [2, 1, 2, 1], [1, 3, 1, 3],
        [3, 1, 2, 1], [1, 1, 2, 1, 1, 2], [1, 2, 3, 1, 2, 3], [3, 1, 4, 1, 5, 1, 2],
        [4, 2, 1, 3, 2, 1, 4], [2, 3, 1, 4, 2, 1], [1, 1, 1, 2, 1, 1, 1, 2],
        [5, 2, 1, 1, 3, 1], [2, 1, 1, 4, 1, 1, 2], [1, 4, 1, 1, 2, 3],
    ]
    synced = 0
    mersenne_shifted = 0
    non_mersenne_shifted = 0
    unaccounted = 0

    for d_seq in directives:
        tail_mersenne = is_mersenne(d_seq[-1])
        c, p, i_arr, d_used = build_sturmian(d_seq, 60000)
        no0 = [(a, b) for a, b, _ in s_factorise_sam(c[:50000], non_overlapping=True) if b < 50000]
        no0_set = set(no0)
        for k in range(41):
            u = c[k:50000]
            no = [(a + k, b + k) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + k < 50000]
            if len(no) >= 3 and all(ph in no0_set for ph in no[-3:]):
                synced += 1
            else:
                # Check shifted Mersenne doubling tail against no0 (every phrase in no[-3:] equals a phrase in no0 shifted by -r!)
                matched_r = None
                last3 = no[-3:]
                for idx0 in range(len(no0) - 2):
                    r = no0[idx0][0] - last3[0][0]
                    if r >= 1 and all((no0[idx0 + j][0] - r, no0[idx0 + j][1] - r) == last3[j] for j in range(3)):
                        matched_r = r
                        break
                if matched_r is not None:
                    if tail_mersenne:
                        mersenne_shifted += 1
                    else:
                        non_mersenne_shifted += 1
                        failures += 1
                else:
                    unaccounted += 1
                    failures += 1
                    print(f"K10.4 UNACCOUNTED: dir={d_seq} k={k} last3={last3}")

    print(f"K10.4 (1025 pairs): synced={synced}, mersenne_shifted={mersenne_shifted}, non_mersenne_shifted={non_mersenne_shifted}, unaccounted={unaccounted}")
    print(f"SUMMARY RUN 3: K10 failures={failures}, time={time.time()-t0:.2f}s", flush=True)
    return failures


if __name__ == "__main__":
    run_K10()
