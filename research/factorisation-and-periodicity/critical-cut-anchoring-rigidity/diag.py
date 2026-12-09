#!/usr/bin/env python3
"""
Follow-up diagnostic and completion script for:
  factorisation-and-periodicity--critical-cut-anchoring-rigidity

Keeps frozen check.py / check.out untouched and:
  1. Diagnoses the two defects caught in the frozen run:
     - K2 witness defect: 00011 misses critical cut 0 and multi-hits [2, 3, 4]
       (rather than zero-hitting); identifies the minimal genuine zero-hit
       blackout witness 000000101 (n=9, h=2, q=5, crit=[0, 6], L=[], U=[]).
     - K6 W3 token-slice typo (len(T3) == 38, frozen code sliced to 36).
  2. Runs all misaligned grammar-token witnesses W1, W2a, W2b, W3, W4a, W4b.
  3. Runs K7 mutants M1, M2, M3 (which were skipped after the W3 assertion).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check


def run_diag_K2() -> int:
    print("=== Diag K2: Minimal zero-hit blackout & 00011 miss+multi-hit ===")
    failures = 0

    # 00011: n=5, h=2, q=3
    w = "00011"
    cr = check.critical_residues(w)
    Lh, Uh = check.probe_L_periodic(w, 3), check.probe_U_periodic(w, 3)
    if cr != [0, 3] or 0 in Lh or Lh != [2, 3, 4] or Uh != [0, 1, 4]:
        failures += 1
    print(f"  00011 (n=5,h=2,q=3): crit={cr}, L={Lh} (misses cut 0 & multi-hits), U={Uh}")

    # Minimal zero-hit across all non-Christoffel primitive necklaces n=3..11
    first_zero = None
    for n in range(3, 12):
        for cn in check.binary_primitive_necklaces(n):
            if check.is_christoffel_class(cn):
                continue
            h = cn.count("1")
            if check.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            L0 = check.probe_L_periodic(cn, q)
            U0 = check.probe_U_periodic(cn, q)
            if len(L0) == 0 or len(U0) == 0:
                first_zero = (n, cn, h, q, check.critical_residues(cn), L0, U0)
                break
        if first_zero is not None:
            break
    if first_zero != (9, "000000101", 2, 5, [0, 6], [], []):
        failures += 1
    print(f"  minimal zero-hit: n={first_zero[0]}, w={first_zero[1]}, h={first_zero[2]}, q={first_zero[3]}, crit={first_zero[4]}, L={first_zero[5]}, U={first_zero[6]}")
    return failures


def run_diag_K6() -> int:
    print("\n=== Diag K6: Complete misaligned grammar-token witnesses W1, W2a, W2b, W3, W4a, W4b ===")
    failures = 0

    # W1: Christoffel 00101 (n=5, h=2, q=3)
    T1 = "110010100101110001010010100"
    s1, t1, L1 = 2, 15, 10
    toks1 = ["110", "010", "100", "1011", "10", "00", "101", "001", "0100"]
    disj1, b1a, b1b = check.verify_disjoint_grammar_parse(T1, toks1, s1, t1, L1)
    assert T1[s1 : s1 + L1] == T1[t1 : t1 + L1] == "0010100101"
    assert T1[s1 - 1] != T1[t1 - 1] and T1[s1 + L1] != T1[t1 + L1]
    L1_occ1 = [i for i in range(s1 + 3, s1 + L1 - 1) if check.probe_L(T1, i, 5, 3)]
    L1_occ2 = [i for i in range(t1 + 3, t1 + L1 - 1) if check.probe_L(T1, i, 5, 3)]
    rho1_occ1 = [i for i in range(s1 + 4, s1 + L1 - 3) if check.finite_local_period(T1, i) >= 5]
    rho1_occ2 = [i for i in range(t1 + 4, t1 + L1 - 3) if check.finite_local_period(T1, i) >= 5]
    rec1_p = check.extend_copy(T1, L1_occ1[0], L1_occ2[0])
    rec1_r = check.extend_copy(T1, rho1_occ1[0], rho1_occ2[0])
    if not disj1 or rec1_p != (s1, t1, L1) or rec1_r != (s1, t1, L1):
        failures += 1
    print(f"  W1  (Chr 00101):        |T|={len(T1)}, copy=({s1},{t1},L={L1}), disjoint=({sorted(b1a)} vs {sorted(b1b)}), L={L1_occ1}/{L1_occ2}->rec={rec1_p}, rho>=5={rho1_occ1}/{rho1_occ2}->rec={rec1_r}")

    # W2a: Non-Christoffel 2-cut 00011 (n=5, h=2, q=3) - probe misses cut 0 and multi-hits
    T2a = "100001100011000100011000110010"
    s2a, t2a, L2a = 2, 16, 12
    toks2a = ["100", "001", "100", "011", "000", "100", "011", "000", "110", "010"]
    disj2a, b2aa, b2ab = check.verify_disjoint_grammar_parse(T2a, toks2a, s2a, t2a, L2a)
    assert T2a[s2a : s2a + L2a] == T2a[t2a : t2a + L2a] == "000110001100"
    assert T2a[s2a - 1] != T2a[t2a - 1] and T2a[s2a + L2a] != T2a[t2a + L2a]
    L2a_occ1 = [i for i in range(s2a + 3, s2a + L2a - 1) if check.probe_L(T2a, i, 5, 3)]
    L2a_occ2 = [i for i in range(t2a + 3, t2a + L2a - 1) if check.probe_L(T2a, i, 5, 3)]
    rho2a_occ1 = [i for i in range(s2a + 4, s2a + L2a - 3) if check.finite_local_period(T2a, i) >= 5]
    rho2a_occ2 = [i for i in range(t2a + 4, t2a + L2a - 3) if check.finite_local_period(T2a, i) >= 5]
    rec2a_r = check.extend_copy(T2a, rho2a_occ1[0], rho2a_occ2[0])
    # Spurious L_5_3 pair: offset 3 (i=5) vs offset 4 (i=20) -> wrong displacement!
    spurious_L2a = check.extend_copy(T2a, L2a_occ1[0], L2a_occ2[1])
    if not disj2a or (s2a + 5) in L2a_occ1 or len(L2a_occ1) < 2 or rec2a_r != (s2a, t2a, L2a):
        failures += 1
    print(f"  W2a (NonChr 00011):     |T|={len(T2a)}, copy=({s2a},{t2a},L={L2a}), disjoint=({sorted(b2aa)} vs {sorted(b2ab)}), L_5_3={L2a_occ1} (misses cut 7 & multi-hits; spurious={spurious_L2a}), rho>=5={rho2a_occ1}/{rho2a_occ2}->rec={rec2a_r}")

    # W2b: Non-Christoffel 2-cut 000000101 (n=9, h=2, q=5) - COMPLETE BLACKOUT (L=[], U=[])
    v2b = "000000101000000101000000"  # length 24 (safe interior [s+8, s+16] has 9 cuts -> covers both crit residues)
    T2b = "11" + v2b + "10" + v2b + "11"  # wait: check left/right context mismatch!
    # T2b[1]='1', T2b[27]='0' (left differ!); T2b[26]='1', T2b[52]='1' (same! change right!)
    T2b = "11" + v2b + "10" + v2b + "01"  # length 54
    s2b, t2b, L2b = 2, 28, 24
    # Token boundaries of length 3: Occ1 internal offsets {1,4,7,10,13,16,19,22}; Occ2 internal offsets {2,5,8,11,14,17,20,23}
    cuts2b = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54]
    toks2b = [T2b[cuts2b[j] : cuts2b[j + 1]] for j in range(len(cuts2b) - 1)]
    disj2b, b2ba, b2bb = check.verify_disjoint_grammar_parse(T2b, toks2b, s2b, t2b, L2b)
    assert T2b[s2b : s2b + L2b] == T2b[t2b : t2b + L2b] == v2b
    assert T2b[s2b - 1] != T2b[t2b - 1] and T2b[s2b + L2b] != T2b[t2b + L2b]
    L2b_occ1 = [i for i in range(s2b + 5, s2b + L2b - 3) if check.probe_L(T2b, i, 9, 5)]
    U2b_occ1 = [i for i in range(s2b + 4, s2b + L2b - 4) if check.probe_U(T2b, i, 9, 5)]
    rho2b_occ1 = [i for i in range(s2b + 8, s2b + L2b - 7) if check.finite_local_period(T2b, i) >= 9]
    rho2b_occ2 = [i for i in range(t2b + 8, t2b + L2b - 7) if check.finite_local_period(T2b, i) >= 9]
    rec2b_r = check.extend_copy(T2b, rho2b_occ1[0], rho2b_occ2[0])
    if not disj2b or L2b_occ1 != [] or U2b_occ1 != [] or rec2b_r != (s2b, t2b, L2b):
        failures += 1
    print(f"  W2b (NonChr 000000101): |T|={len(T2b)}, copy=({s2b},{t2b},L={L2b}), disjoint=({sorted(b2ba)} vs {sorted(b2bb)}), L_9_5={L2b_occ1} U_9_5={U2b_occ1} [BLACKOUT], rho>=9={rho2b_occ1}/{rho2b_occ2}->rec={rec2b_r}")

    # W3: Non-Christoffel 3-cut 001011 (n=6, crit=[0, 2, 4]) - 1-bit phase collision
    v3 = "0010110010110010"  # length 16
    T3 = "00" + v3 + "11" + v3 + "01"  # length 38
    s3, t3, L3 = 2, 20, 16
    cuts3 = [0, 3, 6, 9, 12, 15, 18, 22, 25, 28, 31, 34, 38]
    toks3 = [T3[cuts3[j] : cuts3[j + 1]] for j in range(len(cuts3) - 1)]
    disj3, b3a, b3b = check.verify_disjoint_grammar_parse(T3, toks3, s3, t3, L3)
    assert T3[s3 : s3 + L3] == T3[t3 : t3 + L3] == v3
    assert T3[s3 - 1] != T3[t3 - 1] and T3[s3 + L3] != T3[t3 + L3]
    rho3_occ1 = [(i, T3[i - 1] + "|" + T3[i]) for i in range(s3 + 5, s3 + L3 - 4) if check.finite_local_period(T3, i) >= 6]
    rho3_occ2 = [(i, T3[i - 1] + "|" + T3[i]) for i in range(t3 + 5, t3 + L3 - 4) if check.finite_local_period(T3, i) >= 6]
    c01_1 = [i for i, tr in rho3_occ1 if tr == "0|1"]
    c01_2 = [i for i, tr in rho3_occ2 if tr == "0|1"]
    spurious_rec = check.extend_copy(T3, c01_1[0], c01_2[1])
    true_rec = check.extend_copy(T3, c01_1[0], c01_2[0])
    if not disj3 or len(c01_1) != 2 or len(c01_2) != 2 or spurious_rec[2] != 2 or true_rec != (s3, t3, L3):
        failures += 1
    print(f"  W3  (NonChr 001011):    |T|={len(T3)}, copy=({s3},{t3},L={L3}), disjoint=({sorted(b3a)} vs {sorted(b3b)}), rho>=6_occ1={rho3_occ1}, 0|1_collision=({c01_1[0]},{c01_2[1]})->spurious={spurious_rec} vs true={true_rec}")

    # W4a: All-critical ternary episturmian 0102 (n=4)
    v4a = "010201020102"  # length 12
    T4a = "11" + v4a + "22" + v4a + "00"  # length 30
    s4a, t4a, L4a = 2, 16, 12
    cuts4a = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
    toks4a = [T4a[cuts4a[j] : cuts4a[j + 1]] for j in range(len(cuts4a) - 1)]
    disj4a, b4aa, b4ab = check.verify_disjoint_grammar_parse(T4a, toks4a, s4a, t4a, L4a)
    safe4a = list(range(s4a + 3, s4a + L4a - 2))
    crit4a = [i for i in safe4a if check.finite_local_period(T4a, i) >= 4]
    if not disj4a or len(crit4a) != len(safe4a):
        failures += 1
    print(f"  W4a (All-crit 0102):    |T|={len(T4a)}, copy=({s4a},{t4a},L={L4a}), disjoint=({sorted(b4aa)} vs {sorted(b4ab)}), crit_in_safe={len(crit4a)}/{len(safe4a)} (100% density)")

    # W4b: Square-free ternary 1-gap word
    v4b = check.ternary_gap_word(14)  # "01202101210201"
    T4b = "2" + v4b + "0" + v4b + "2"  # length 31
    s4b, t4b, L4b = 1, 16, 14
    cuts4b = [0, 2, 5, 8, 11, 14, 18, 21, 24, 27, 31]
    toks4b = [T4b[cuts4b[j] : cuts4b[j + 1]] for j in range(len(cuts4b) - 1)]
    disj4b, b4ba, b4bb = check.verify_disjoint_grammar_parse(T4b, toks4b, s4b, t4b, L4b)
    assert T4b[s4b : s4b + L4b] == T4b[t4b : t4b + L4b] == v4b
    assert T4b[s4b - 1] != T4b[t4b - 1] and T4b[s4b + L4b] != T4b[t4b + L4b]
    sq_v4b = check.count_runs_ge2(v4b)
    forced_v4b = sum(1 for _, _, f in check.s_factorise_brute(v4b) if f)
    if not disj4b or sq_v4b != 0 or forced_v4b != 0:
        failures += 1
    print(f"  W4b (SqFree ternary):   |T|={len(T4b)}, v='{v4b}', copy=({s4b},{t4b},L={L4b}), disjoint=({sorted(b4ba)} vs {sorted(b4bb)}), runs_exp>=2={sq_v4b}, forced={forced_v4b}")

    return failures


def main() -> int:
    fd2 = run_diag_K2()
    fd6 = run_diag_K6()

    print("\n=== K7: Mutants M1-M3 (each MUST produce failures > 0) ===")
    m1 = check.run_K2(mutate_q_plus_1=True)
    m2 = check.run_K3(mutate_tighter=True)
    m3 = check.run_K4(mutate_equality=True)
    mutants_ok = (m1 > 0 and m2 > 0 and m3 > 0)

    print(f"\n=== DIAG SUMMARY ===")
    print(f"Diag_K2={fd2}, Diag_K6={fd6}, Mutants_caught=(M1={m1}, M2={m2}, M3={m3}, all={mutants_ok})")
    return 0 if (fd2 == 0 and fd6 == 0 and mutants_ok) else 1


if __name__ == "__main__":
    sys.exit(main())
