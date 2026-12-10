#!/usr/bin/env python3
"""Frozen Run 2 verification script implementing K7-K9 from LOG.md."""

import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import (
    build_sturmian,
    s_factorise_sam,
    repair_grammar,
    all_grammar_node_spans,
    anchor_and_extend_runs,
)


def run_K7():
    t0 = time.time()
    f, p, i_arr, d_used = build_sturmian([1], 55000)
    # B(m) = F_m - 2 = i_{m-3} for m >= 4
    B = {m: i_arr[m - 3] for m in range(4, len(i_arr) + 3) if m - 3 < len(i_arr)}
    failures = 0

    for label, pref, init_phrases, parity, m_start in [
        ("ab+f", "ab", [(-2, -1, False), (-1, 0, False), (0, 3, True)], 1, 5),
        ("ba+f", "ba", [(-2, -1, False), (-1, 0, False), (0, 1, False), (1, 6, True)], 0, 6),
    ]:
        w = pref + f[:50000]
        ov = s_factorise_sam(w, non_overlapping=False)
        no = s_factorise_sam(w, non_overlapping=True)
        ov_f = [(a - 2, b - 2, fr) for a, b, fr in ov if b < len(w)]
        no_f = [(a - 2, b - 2) for a, b, _ in no if b < len(w)]

        expected = list(init_phrases)
        m = m_start
        while m + 2 in B and B[m + 2] < 50000:
            expected.append((B[m], B[m + 2], True))
            m += 2

        if ov_f != expected:
            failures += 1
            print(f"K7 FAIL {label} phrases: got={ov_f}\n  exp={expected}")

        # Verify Sturmian language equality for n = 1..40 on prefix 5000
        lang_ok = True
        for n in range(1, 41):
            fw = {w[j:j + n] for j in range(5000 - n)}
            ff = {f[j:j + n] for j in range(5000 - n)}
            if len(fw) != n + 1 or fw != ff:
                lang_ok = False
                failures += 1
                print(f"K7 FAIL {label} lang at n={n}")
                break

        n_forced = sum(1 for _, _, fr in ov_f if fr)
        # Check non-overlapping exact end alignment with the same last complete boundary
        last_end = ov_f[-1][1]
        no_upto = [ph for ph in no_f if ph[1] <= last_end]
        print(f"K7 [{label}]: exact_ov_phrases={len(ov_f)} (forced={n_forced}, last_end={last_end}), no_upto_last_end={len(no_upto)}, gap={len(no_upto)-len(ov_f)}, lang_eq_1..40={lang_ok}")

    print(f"K7 (Theorem 3, Conjecture 6 refutation): failures={failures}, time={time.time()-t0:.2f}s", flush=True)
    return failures


def run_K8():
    t0 = time.time()
    # Part 1: exact witness family d_1 in {3..7}, d_n = 1 (n>=2), 1 <= k <= d_1 - 2
    p1_failures = 0
    p1_cases = 0
    for d1 in range(3, 8):
        c, p, i_arr, d_used = build_sturmian([d1, 1], 22000)
        for k in range(1, d1 - 1):
            p1_cases += 1
            u = c[k:20000]
            no = [(a + k, b + k) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + k < 20000]
            target_start = i_arr[3] - k
            idx = next((idx for idx, (a, b) in enumerate(no) if a == target_start), None)
            if idx is None:
                p1_failures += 1
                print(f"K8 P1 FAIL missing i_3-k: d1={d1} k={k} target={target_start} no[:10]={no[:10]}")
                continue
            m = 3
            for a, b in no[idx:]:
                if m + 1 >= len(i_arr) or i_arr[m + 1] - k >= 20000:
                    break
                if (a, b) != (i_arr[m] - k, i_arr[m + 1] - k):
                    p1_failures += 1
                    print(f"K8 P1 FAIL at m={m}: d1={d1} k={k} got={(a,b)} exp={(i_arr[m]-k, i_arr[m+1]-k)}")
                    break
                m += 1

    # Part 2: Complete accounting of all 25 directives x 0 <= k <= 40 (1025 pairs)
    directives = [
        [1], [2, 1], [3, 1], [4, 1], [5, 1],
        [1, 2, 1], [1, 3, 1], [2, 2, 1], [1, 1, 2, 1], [1, 1, 3, 1],
        [2, 2], [3, 3], [1, 2], [2, 1, 2, 1], [1, 3, 1, 3],
        [3, 1, 2, 1], [1, 1, 2, 1, 1, 2], [1, 2, 3, 1, 2, 3], [3, 1, 4, 1, 5, 1, 2],
        [4, 2, 1, 3, 2, 1, 4], [2, 3, 1, 4, 2, 1], [1, 1, 1, 2, 1, 1, 1, 2],
        [5, 2, 1, 1, 3, 1], [2, 1, 1, 4, 1, 1, 2], [1, 4, 1, 1, 2, 3],
    ]
    p2_unaccounted = 0
    synced_no = 0
    shifted_no = 0
    shifted_on_inf_d2 = 0
    for d_seq in directives:
        eventually_1 = (d_seq[-1] == 1)
        # Build sufficiently long prefix (at least 10 levels past k=40)
        c, p, i_arr, d_used = build_sturmian(d_seq, 60000)
        no0 = [(a, b) for a, b, _ in s_factorise_sam(c[:50000], non_overlapping=True) if b < 50000]
        no0_set = set(no0)
        for k in range(41):
            u = c[k:50000]
            no = [(a + k, b + k) for a, b, _ in s_factorise_sam(u, non_overlapping=True) if b + k < 50000]
            # Check if last 3 complete phrases are in no0_set
            if len(no) >= 3 and all(ph in no0_set for ph in no[-3:]):
                synced_no += 1
            else:
                # Check if last 3 complete phrases are [i_m - r, i_{m+1} - r) for a constant r >= 1
                matched_r = None
                last3 = no[-3:]
                # Match lengths b - a against p_m
                for m in range(2, len(i_arr) - 3):
                    r = i_arr[m] - last3[0][0]
                    if r >= 1 and all((i_arr[m + j] - r, i_arr[m + j + 1] - r) == last3[j] for j in range(3)):
                        matched_r = r
                        break
                if matched_r is not None:
                    shifted_no += 1
                    if not eventually_1:
                        shifted_on_inf_d2 += 1
                else:
                    p2_unaccounted += 1
                    if p2_unaccounted <= 5:
                        print(f"K8 P2 UNACCOUNTED: dir={d_seq} k={k} last3={last3}")

    print(f"K8 (Theorem 4): P1_cases={p1_cases}, P1_failures={p1_failures}; P2_total=1025 (synced={synced_no}, permanent_shift={shifted_no}, shifted_on_non_ev1={shifted_on_inf_d2}, unaccounted={p2_unaccounted}), time={time.time()-t0:.2f}s", flush=True)
    return p1_failures + p2_unaccounted + shifted_on_inf_d2


def run_K9():
    t0 = time.time()
    found_any = 0
    for label, d_seq in [("(1,2,1,2,...)", [1, 2]), ("(2,1,2,1,...)", [2, 1])]:
        c, p, i_arr, _ = build_sturmian(d_seq, 100)
        best = None
        for copy_len in range(18, 28):
            for k_shift in range(2, 12):
                for pref_len in range(k_shift + copy_len, k_shift + copy_len + 12):
                    u = c[k_shift:k_shift + copy_len]
                    sep = "bb"
                    T = c[:pref_len] + sep + u
                    if len(T) > 65:
                        continue
                    y = k_shift
                    x = pref_len + len(sep)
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
                    if (y, x, copy_len) in copies:
                        cand = (max_nt, len(T), y, x, copy_len, T, u, s_c, s_u, rules, top1, top2, copies[(y, x, copy_len)])
                        if best is None or cand[:2] < best[:2]:
                            best = cand
        if best:
            found_any += 1
            max_nt, nT, y, x, L, T, u, s_c, s_u, rules, top1, top2, anc = best
            print(f"K9 [{label}]: |T|={nT}, y={y}, x={x}, L={L}, max_aligned_NT={max_nt}")
            print(f"  T = {T}")
            print(f"  u = {u}")
            print(f"  c-phrases inside u: {[(a,b) for a,b,_ in s_c if b > y and a < y+L]}")
            print(f"  u-phrases (c-coords): {[(a+y,b+y) for a,b,_ in s_u]}")
            print(f"  Re-Pair rules: {rules}")
            print(f"  top1={top1}, top2={top2}, aligned_top=[]")
            print(f"  run-break anchors (p>=2): {anc[:6]}")
    print(f"K9 (Non-Fibonacci small examples): found={found_any}/2, time={time.time()-t0:.2f}s", flush=True)
    return 0 if found_any >= 1 else 1


if __name__ == "__main__":
    f7 = run_K7()
    f8 = run_K8()
    f9 = run_K9()
    print(f"\nSUMMARY RUN 2: K7={f7}, K8={f8}, K9={f9}", flush=True)
