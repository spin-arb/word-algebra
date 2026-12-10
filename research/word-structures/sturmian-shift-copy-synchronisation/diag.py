#!/usr/bin/env python3
"""Diagnostic script following frozen check.py run:
1. Diagnose K3 non-overlapping s-factorisation sync behaviour (why sync_pt = i_{m*+1} was missed on 269 cases).
2. Verify exact phrase sequence of ab*f and ba*f (Conjecture 6 counterexamples!) and test a general lemma for pair_m * f.
3. Find a clean non-Fibonacci Sturmian small example with 0 shared s-phrase boundaries AND 0 aligned Re-Pair top tokens.
4. Check Thue-Morse T^k t vs t out to length 20000.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import (
    build_sturmian,
    s_factorise_sam,
    repair_grammar,
    all_grammar_node_spans,
    anchor_and_extend_runs,
)


def diag_1_non_overlapping():
    print("=== DIAG 1: Non-overlapping s-factorisation in K3 ===")
    for d_seq, k in [([3, 1], 1), ([4, 1], 1), ([5, 1], 1), ([5, 1], 2), ([1, 2], 5), ([2, 2], 7)]:
        c, p, i_arr, d_used = build_sturmian(d_seq, 2000)
        u = c[k:1500]
        ov = [(a + k, b + k, f) for a, b, f in s_factorise_sam(u, non_overlapping=False) if b + k < 1500]
        no = [(a + k, b + k) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + k < 1500]
        no0 = [(a, b) for a, b, _ in s_factorise_sam(c[:1500], non_overlapping=True) if b < 1500]
        print(f"dir={d_seq}, k={k}, p={p[:8]}, i={i_arr[:8]}")
        print(f"  ov (c-coords)[:12]: {ov[:12]}")
        print(f"  no (c-coords)[:14]: {no[:14]}")
        print(f"  no0(k=0)     [:14]: {no0[:14]}")
        # Find where no and no0 share a tail
        no0_set = set(no0)
        shared_tail = [x for x in no[-6:] if x in no0_set]
        print(f"  no last 6 in no0: {len(shared_tail)}/6 -> {no[-6:]}")


def diag_2_conj6_counterexamples():
    print("\n=== DIAG 2: Conjecture 6 counterexamples ab*f and ba*f ===")
    f, p, i_arr, d_used = build_sturmian([1], 20000)
    # B(m) = F_m - 2 = i_{m-3} for m >= 4 (since p_n = F_{n+2}, i_n = F_{n+3} - 2)
    B = {m: i_arr[m - 3] for m in range(4, len(i_arr) + 3) if m - 3 < len(i_arr)}
    for pref, parity in [("ab", 1), ("ba", 0)]:
        w = pref + f[:18000]
        ov = s_factorise_sam(w, non_overlapping=False)
        no = s_factorise_sam(w, non_overlapping=True)
        # Convert to f-coords (subtract 2)
        ov_f = [(a - 2, b - 2, fr) for a, b, fr in ov if b < len(w)]
        no_f = [(a - 2, b - 2) for a, b, _ in no if b < len(w)]
        print(f"w = {pref} + f (f-coords, so w starts at -2):")
        print(f"  ov_f = {ov_f}")
        print(f"  #ov={len(ov_f)}, #no={len(no_f)}, z_s^no - z_s = {len(no_f) - len(ov_f)}")
        # Check exact match with [B(m), B(m+2)) for m >= 5 (or 6) with m % 2 == parity
        # Find first phrase starting at B(m)
        m_list = [m for m in sorted(B) if m % 2 == parity and m >= 5]
        expected_tail = [(B[m], B[m + 2], True) for m in m_list if m + 2 in B and B[m + 2] < 18000]
        # Find where expected_tail starts in ov_f
        for idx in range(len(ov_f)):
            if ov_f[idx:] == expected_tail[-len(ov_f) + idx:]:
                print(f"  EXACT TAIL MATCH from phrase #{idx}: {ov_f[idx]} onward ({len(ov_f) - idx} consecutive forced phrases!)")
                break
        # Verify Sturmian property: p_w(n) == n + 1 for n = 1..30 on prefix 5000
        sub_ok = True
        for n in range(1, 31):
            factors_w = {w[j:j + n] for j in range(5000 - n)}
            factors_f = {f[j:j + n] for j in range(5000 - n)}
            if len(factors_w) != n + 1 or factors_w != factors_f:
                sub_ok = False
                print(f"  STURMIAN CHECK FAIL at n={n}: |w|={len(factors_w)}, |f|={len(factors_f)}")
                break
        print(f"  Sturmian language check (n=1..30): L_n(w) == L_n(f) and |L_n| = n+1: {sub_ok}")


def diag_3_small_nonfib_example():
    print("\n=== DIAG 3: Small non-Fibonacci Sturmian example with 0 shared s-bounds & 0 aligned Re-Pair top tokens ===")
    for label, d_seq in [("(1,2,1,2,...)", [1, 2]), ("(2,1,2,1,...)", [2, 1]), ("(2,2,2,...)", [2])]:
        c, p, i_arr, _ = build_sturmian(d_seq, 100)
        found = None
        for copy_len in range(18, 28):
            for k_shift in range(2, 10):
                for pref_len in range(k_shift + copy_len, k_shift + copy_len + 12):
                    u = c[k_shift:k_shift + copy_len]
                    sep = "bb"
                    T = c[:pref_len] + sep + u
                    if len(T) > 65:
                        continue
                    y = k_shift
                    x = pref_len + len(sep)
                    # Ensure maximal match is exact (y, x, copy_len)
                    if y > 0 and T[y - 1] == T[x - 1]:
                        continue
                    s_c = s_factorise_sam(c[:pref_len])
                    s_u = s_factorise_sam(u)
                    sc_b = {a for a, b, _ in s_c if y < a < y + copy_len}
                    su_b = {y + a for a, b, _ in s_u if 0 < a < copy_len}
                    if sc_b & su_b:
                        continue
                    seq, rules, spans = repair_grammar(T)
                    top1 = [(a, b, s) for a, b, s in spans if a >= y and b <= y + copy_len]
                    top2 = [(a, b, s) for a, b, s in spans if a >= x and b <= x + copy_len]
                    aligned_top = [(a1, b1, s1) for a1, b1, s1 in top1
                                   for a2, b2, s2 in top2
                                   if a2 - a1 == x - y and b2 - b1 == x - y and s1 == s2]
                    if aligned_top:
                        continue
                    nodes = all_grammar_node_spans(seq, rules)
                    nt1 = [(a, b, s) for a, b, s in nodes if a >= y and b <= y + copy_len and b - a >= 2]
                    nt2 = [(a, b, s) for a, b, s in nodes if a >= x and b <= x + copy_len and b - a >= 2]
                    max_nt = max((b1 - a1 for a1, b1, s1 in nt1 for a2, b2, s2 in nt2
                                  if a2 - a1 == x - y and b2 - b1 == x - y and s1 == s2), default=0)
                    copies, _ = anchor_and_extend_runs(T, min_period=2)
                    if (y, x, copy_len) in copies and max_nt <= 6:
                        found = (len(T), y, x, copy_len, max_nt, T, u, s_c, s_u, rules, top1, top2, copies[(y, x, copy_len)])
                        break
                if found:
                    break
            if found:
                break
        if found:
            nT, y, x, L, max_nt, T, u, s_c, s_u, rules, top1, top2, anc = found
            print(f"[{label}] |T|={nT}, y={y}, x={x}, L={L}, max_aligned_NT={max_nt}")
            print(f"  T = {T}")
            print(f"  u = {u}")
            print(f"  c-phrases inside u: {[(a,b) for a,b,_ in s_c if b > y and a < y+L]}")
            print(f"  u-phrases (c-coords): {[(a+y,b+y) for a,b,_ in s_u]}")
            print(f"  Re-Pair rules: {rules}")
            print(f"  top1={top1}, top2={top2}, aligned_top=[]")
            print(f"  run-break anchors (p>=2): {anc[:6]}")
        else:
            print(f"[{label}] none found with max_nt <= 6")


def diag_4_thue_morse():
    print("\n=== DIAG 4: Thue-Morse shifts T^k t vs t and vs T^1 t (len 20000) ===")
    tm = "0"
    while len(tm) < 32768:
        tm = "".join("01" if ch == "0" else "10" for ch in tm)
    b0 = [b for a, b, _ in s_factorise_sam(tm[:20000]) if b < 20000]
    b1 = [b + 1 for a, b, _ in s_factorise_sam(tm[1:20001]) if b < 20000]
    print(f"  t (k=0)   tail: {b0[-10:]}")
    print(f"  T^1 t     tail: {b1[-10:]}")
    b0_set = set(b0)
    b1_set = set(b1)
    sync0, sync1, other = 0, 0, []
    for k in range(1, 33):
        bk = [b + k for a, b, _ in s_factorise_sam(tm[k:k + 20000]) if b < 20000]
        if all(x in b0_set for x in bk[-4:]):
            sync0 += 1
        elif all(x in b1_set for x in bk[-4:]):
            sync1 += 1
        else:
            other.append((k, bk[-5:]))
    print(f"  k=1..32: sync_with_t={sync0}, sync_with_T1t={sync1}, other={other[:5]}")


if __name__ == "__main__":
    diag_1_non_overlapping()
    diag_2_conj6_counterexamples()
    diag_3_small_nonfib_example()
    diag_4_thue_morse()
