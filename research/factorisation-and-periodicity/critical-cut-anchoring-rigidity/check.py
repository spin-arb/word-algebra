#!/usr/bin/env python3
"""
Frozen verification suite K1-K7 for investigation:
  factorisation-and-periodicity--critical-cut-anchoring-rigidity

Oracles are brute force from definitions (no reuse of library/prior scripts).
"""
from collections import defaultdict
from itertools import permutations, product
from math import gcd
import sys


# ---------- Basic brute-force oracles ----------

def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def canon_necklace(w: str) -> str:
    n = len(w)
    return min(w[i:] + w[:i] for i in range(n))


def christoffel_lower(h: int, n: int) -> str:
    """Lower Christoffel word of length n with h ones, gcd(h, n) = 1."""
    return "".join("1" if (j * h) % n >= n - h else "0" for j in range(n))


def is_christoffel_class(w: str) -> bool:
    n = len(w)
    h = w.count("1")
    if h == 0 or h == n or gcd(h, n) != 1:
        return False
    return canon_necklace(w) == canon_necklace(christoffel_lower(h, n))


def has_periodic_square(w: str, i: int, r: int) -> bool:
    """True iff W = w^Z has a square of half-length r centred at cut i."""
    n = len(w)
    for t in range(r):
        if w[(i - r + t) % n] != w[(i + t) % n]:
            return False
    return True


def periodic_local_period(w: str, i: int) -> int:
    n = len(w)
    for r in range(1, n):
        if has_periodic_square(w, i, r):
            return r
    return n


def critical_residues(w: str) -> list[int]:
    n = len(w)
    return [i for i in range(n) if periodic_local_period(w, i) == n]


def finite_local_period(T: str, i: int) -> int:
    """Central local period rho(T, i) at cut i (1 <= i <= len(T)-1), letters outside T free."""
    N = len(T)
    for r in range(1, N + 1):
        ok = True
        for t in range(r):
            a = i - r + t
            b = i + t
            if 0 <= a < N and 0 <= b < N and T[a] != T[b]:
                ok = False
                break
        if ok:
            return r
    return N


def probe_L(T: str, i: int, n: int, q: int) -> bool:
    """4-letter lower critical-cut probe L_{n,q}(i) on finite string T (in-bounds only)."""
    if i - q < 0 or i + n - q - 1 >= len(T):
        return False
    return T[i - q] != T[i] and T[i - 1] != T[i + n - q - 1]


def probe_U(T: str, i: int, n: int, q: int) -> bool:
    """4-letter upper critical-cut probe U_{n,q}(i) on finite string T (in-bounds only)."""
    if i - (n - q) < 0 or i + q - 1 >= len(T):
        return False
    return T[i - (n - q)] != T[i] and T[i - 1] != T[i + q - 1]


def probe_L_periodic(w: str, q: int) -> list[int]:
    n = len(w)
    return [
        i for i in range(n)
        if w[(i - q) % n] != w[i] and w[(i - 1) % n] != w[(i + n - q - 1) % n]
    ]


def probe_U_periodic(w: str, q: int) -> list[int]:
    n = len(w)
    return [
        i for i in range(n)
        if w[(i - (n - q)) % n] != w[i] and w[(i - 1) % n] != w[(i + q - 1) % n]
    ]


def mu(x: str, w: str) -> str:
    return "".join(x if c == x else x + c for c in w)


def sigma(delta: str, z: str) -> str:
    w = z
    for x in reversed(delta):
        w = mu(x, w)
    return w


def least_conjugate_cuts(w: str) -> set[int]:
    alph = sorted(set(w))
    n = len(w)
    cuts = set()
    for perm in permutations(alph):
        rank = {c: idx for idx, c in enumerate(perm)}
        best = min(range(n), key=lambda i: [rank[w[(i + t) % n]] for t in range(n)])
        cuts.add(best)
    return cuts


def thue_morse(n: int) -> str:
    return "".join("1" if i.bit_count() % 2 else "0" for i in range(n))


def ternary_gap_word(length: int) -> str:
    tm = thue_morse(length * 4 + 20)
    ones = [i for i, c in enumerate(tm) if c == "1"]
    return "".join(str(ones[i + 1] - ones[i] - 1) for i in range(length))


def s_factorise_brute(w: str) -> list[tuple[int, int, bool]]:
    """Exact overlapping s-factorisation from definition, returning (start, end, forced)."""
    n = len(w)
    out = []
    i = 0
    while i < n:
        best_l = 0
        for s in range(i):
            l = 0
            while i + l < n and w[s + l] == w[i + l]:
                l += 1
            if l > best_l:
                best_l = l
        if best_l == 0:
            out.append((i, i + 1, False))
            i += 1
        else:
            forced = True
            for s in range(0, i - best_l + 1):
                if w[s : s + best_l] == w[i : i + best_l]:
                    forced = False
                    break
            out.append((i, i + best_l, forced))
            i += best_l
    return out


def s_factorise_sam(w: str) -> list[tuple[int, int, bool]]:
    """Exact overlapping s-factorisation via suffix automaton with earliest-end tracking."""
    n = len(w)
    nxt = [{}]
    link = [-1]
    length = [0]
    first_end = [-1]
    last = 0
    for idx, ch in enumerate(w):
        cur = len(nxt)
        nxt.append({})
        link.append(0)
        length.append(length[last] + 1)
        first_end.append(idx)
        p = last
        while p != -1 and ch not in nxt[p]:
            nxt[p][ch] = cur
            p = link[p]
        if p == -1:
            link[cur] = 0
        else:
            q = nxt[p][ch]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                clone = len(nxt)
                nxt.append(nxt[q].copy())
                link.append(link[q])
                length.append(length[p] + 1)
                first_end.append(first_end[q])
                while p != -1 and nxt[p].get(ch) == q:
                    nxt[p][ch] = clone
                    p = link[p]
                link[q] = link[cur] = clone
        last = cur

    out = []
    i = 0
    while i < n:
        v = 0
        l = 0
        best_v = 0
        while i + l < n and w[i + l] in nxt[v]:
            nv = nxt[v][w[i + l]]
            # Earliest start of w[i:i+l+1] is first_end[nv] - l
            if first_end[nv] - l < i:
                v = nv
                l += 1
                best_v = v
            else:
                break
        if l == 0:
            out.append((i, i + 1, False))
            i += 1
        else:
            # Forced iff earliest occurrence ends at >= i (so no non-overlapping copy ends by i-1)
            forced = first_end[best_v] >= i
            out.append((i, i + l, forced))
            i += l
    return out


def extend_copy(T: str, i1: int, i2: int) -> tuple[int, int, int]:
    """Maximal copy containing cut pair (i1, i2): returns (s1, s2, length)."""
    N = len(T)
    left = 0
    while i1 - left > 0 and i2 - left > 0 and T[i1 - left - 1] == T[i2 - left - 1]:
        left += 1
    right = 0
    while i1 + right < N and i2 + right < N and T[i1 + right] == T[i2 + right]:
        right += 1
    return i1 - left, i2 - left, left + right


def count_runs_ge2(w: str) -> int:
    """Count distinct squares (any run of exponent >= 2 exists iff a square exists)."""
    n = len(w)
    cnt = 0
    for i in range(n):
        for r in range(1, (n - i) // 2 + 1):
            if w[i : i + r] == w[i + r : i + 2 * r]:
                cnt += 1
    return cnt


def binary_primitive_necklaces(n: int) -> list[str]:
    seen = set()
    res = []
    for mask in range(1, (1 << n) - 1):
        w = format(mask, f"0{n}b")
        if not is_primitive(w):
            continue
        cn = canon_necklace(w)
        if cn not in seen:
            seen.add(cn)
            res.append(cn)
    return res


# ---------- Checks K1-K7 ----------

def run_K1() -> int:
    print("=== K1: One-arc & two-arc rigidity on primitive binary necklaces (3 <= n <= 15) ===")
    failures = 0
    total_classes = 0
    chr_classes = 0
    for n in range(3, 16):
        necks = binary_primitive_necklaces(n)
        total_classes += len(necks)
        for cn in necks:
            is_chr = is_christoffel_class(cn)
            if is_chr:
                chr_classes += 1
                h = cn.count("1")
                q = pow(h, -1, n)
                w = christoffel_lower(h, n)
                if not all(has_periodic_square(w, i, q) for i in range(1, n - q)):
                    failures += 1
                    print(f"  FAIL chr arc1: {w} q={q}")
                if not all(has_periodic_square(w, i, n - q) for i in range(n - q + 1, n)):
                    failures += 1
                    print(f"  FAIL chr arc2: {w} q={q}")
            else:
                for s in range(n):
                    ws = cn[s:] + cn[:s]
                    for q in range(1, n):
                        arc1 = all(has_periodic_square(ws, i, q) for i in range(1, n - q))
                        arc2 = all(has_periodic_square(ws, i, n - q) for i in range(n - q + 1, n))
                        if arc1 and arc2:
                            failures += 1
                            print(f"  FAIL non-chr two-arc: {cn} s={s} q={q}")
                        if q <= n - 2 and arc1:
                            failures += 1
                            print(f"  FAIL non-chr one-arc: {cn} s={s} q={q}")
    print(f"K1 summary: classes={total_classes}, christoffel={chr_classes}, failures={failures}")
    return failures


def run_K2(mutate_q_plus_1: bool = False) -> int:
    tag = "M1 (mutant q+1)" if mutate_q_plus_1 else "K2"
    print(f"\n=== {tag}: 4-letter rotation probes L_{{n,q}}, U_{{n,q}}, sharp L_min, and non-Christoffel census ===")
    failures = 0
    chr_checked = 0
    sharp_checked = 0
    for n in range(3, 121):
        for h in range(1, n):
            if gcd(h, n) != 1:
                continue
            chr_checked += 1
            q = pow(h, -1, n)
            q_use = (q % (n - 1)) + 1 if mutate_q_plus_1 else q
            w = christoffel_lower(h, n)
            L_hits = probe_L_periodic(w, q_use)
            U_hits = probe_U_periodic(w, q_use)
            if L_hits != [0] or U_hits != [n - q]:
                failures += 1
                if not mutate_q_plus_1:
                    print(f"  FAIL probe chr n={n} h={h} q={q}: L={L_hits} U={U_hits}")
            if not mutate_q_plus_1 and n <= 60:
                sharp_checked += 1
                L_min = n + max(q, n - q) - 1
                W_double = w * 4
                # At L_min: EVERY phase a in 0..n-1 must have an in-bounds L or U hit
                for a in range(n):
                    v = W_double[a : a + L_min]
                    hit = any(probe_L(v, i, n, q) or probe_U(v, i, n, q) for i in range(len(v) + 1))
                    if not hit:
                        failures += 1
                        print(f"  FAIL L_min miss: n={n} h={h} q={q} a={a}")
                # At L_min - 1: AT LEAST ONE phase must miss both L and U
                miss_found = False
                for a in range(n):
                    v = W_double[a : a + L_min - 1]
                    hit = any(probe_L(v, i, n, q) or probe_U(v, i, n, q) for i in range(len(v) + 1))
                    if not hit:
                        miss_found = True
                        break
                if not miss_found:
                    failures += 1
                    print(f"  FAIL L_min not sharp: n={n} h={h} q={q}")

    if mutate_q_plus_1:
        print(f"M1 summary: chr_checked={chr_checked}, failures={failures}")
        return failures

    # Explicit non-Christoffel witnesses
    # 1. 0011: gcd(2, 4) = 2 (q undefined)
    if gcd("0011".count("1"), 4) != 2:
        failures += 1
    # 2. 00011: n=5, h=2, q=3, crit=[0, 3], L_hits == []
    w2 = "00011"
    cr2 = critical_residues(w2)
    L2, U2 = probe_L_periodic(w2, 3), probe_U_periodic(w2, 3)
    if cr2 != [0, 3] or L2 != []:
        failures += 1
        print(f"  FAIL witness 00011: cr={cr2} L={L2} U={U2}")
    print(f"  witness 00011 (n=5,h=2,q=3): crit={cr2}, L_5_3={L2}, U_5_3={U2}")

    # 3. 0000101: n=7, h=2, q=4, non-Christoffel, unique L=[4], U=[0]
    w3 = "0000101"
    cr3 = critical_residues(w3)
    L3, U3 = probe_L_periodic(w3, 4), probe_U_periodic(w3, 4)
    if is_christoffel_class(w3) or cr3 != [0, 4] or L3 != [4] or U3 != [0]:
        failures += 1
        print(f"  FAIL witness 0000101: cr={cr3} L={L3} U={U3}")
    print(f"  witness 0000101 (n=7,h=2,q=4): crit={cr3}, L_7_4={L3}, U_7_4={U3}")

    # 4. 00001011: n=8, h=3, q=3, crit=[0,4,6], L=[2], U=[7], both local period 1!
    w4 = "00001011"
    cr4 = critical_residues(w4)
    L4, U4 = probe_L_periodic(w4, 3), probe_U_periodic(w4, 3)
    lp_L4 = periodic_local_period(w4, 2)
    lp_U4 = periodic_local_period(w4, 7)
    if cr4 != [0, 4, 6] or L4 != [2] or U4 != [7] or lp_L4 != 1 or lp_U4 != 1:
        failures += 1
        print(f"  FAIL witness 00001011: cr={cr4} L={L4} U={U4} lp=({lp_L4},{lp_U4})")
    print(f"  witness 00001011 (n=8,h=3,q=3): crit={cr4}, L_8_3={L4} (rho={lp_L4}), U_8_3={U4} (rho={lp_U4})")

    # Exhaustive census of non-Christoffel primitive necklaces n=3..14
    census = defaultdict(int)
    for n in range(3, 15):
        for cn in binary_primitive_necklaces(n):
            if is_christoffel_class(cn):
                continue
            h = cn.count("1")
            if gcd(h, n) != 1:
                census["gcd_gt_1"] += 1
                continue
            q = pow(h, -1, n)
            cr = set(critical_residues(cn))
            Lh = probe_L_periodic(cn, q)
            Uh = probe_U_periodic(cn, q)
            if len(Lh) == 0 or len(Uh) == 0:
                census["zero_hit"] += 1
            elif len(Lh) == 1 and len(Uh) == 1:
                if Lh[0] in cr and Uh[0] in cr and Lh[0] != Uh[0]:
                    census["unique_on_crit"] += 1
                else:
                    census["unique_non_crit_hijack"] += 1
            else:
                census["multi_hit"] += 1
    print(f"  non-Christoffel census (n=3..14): {dict(sorted(census.items()))}")
    print(f"K2 summary: chr_checked={chr_checked}, sharp_checked={sharp_checked}, failures={failures}")
    return failures


def run_K3(mutate_tighter: bool = False) -> int:
    tag = "M2 (mutant floor(n/2)-1)" if mutate_tighter else "K3"
    print(f"\n=== {tag}: Binary critical-cut ceiling floor(n/2) & pigeonhole collision (3 <= n <= 16) ===")
    failures = 0
    total = 0
    first_ge3 = None
    first_both = None
    for n in range(3, 17):
        necks = binary_primitive_necklaces(n)
        total += len(necks)
        max_c = 0
        max_w = ""
        count_2 = 0
        count_ge3 = 0
        for cn in necks:
            cr = critical_residues(cn)
            c = len(cr)
            if c > max_c:
                max_c = c
                max_w = cn
            if c == 2:
                count_2 += 1
            if c >= 3:
                count_ge3 += 1
            bound = (n // 2 - 1) if mutate_tighter else (n // 2)
            if n >= 4 and c > bound:
                failures += 1
                if not mutate_tighter:
                    print(f"  FAIL bound n={n} w={cn} c={c} > {bound}")
            # Transition check
            trans_types = [cn[(i - 1) % n] + "|" + cn[i] for i in cr]
            if any(t not in ("0|1", "1|0") for t in trans_types):
                failures += 1
                print(f"  FAIL non-transition critical cut: {cn} {cr} {trans_types}")
            n01 = trans_types.count("0|1")
            n10 = trans_types.count("1|0")
            if c >= 3 and max(n01, n10) < 2:
                failures += 1
                print(f"  FAIL pigeonhole: {cn} {cr} {trans_types}")
            if c >= 3 and first_ge3 is None:
                first_ge3 = (n, cn, cr, trans_types)
            if n01 >= 2 and n10 >= 2 and first_both is None:
                first_both = (n, cn, cr, trans_types)
        if not mutate_tighter:
            print(f"  n={n:2d}: classes={len(necks):5d}, c=2:{count_2:4d}, c>=3:{count_ge3:5d}, max_c={max_c:2d} (floor(n/2)={n//2}), ex={max_w}")
    if not mutate_tighter:
        print(f"  minimal c>=3: {first_ge3}")
        print(f"  minimal both-type collision: {first_both}")
        if first_ge3[:2] != (6, "001011") or first_both[:2] != (8, "00101101"):
            failures += 1
    print(f"{tag} summary: total_classes={total}, failures={failures}")
    return failures


def run_K4(mutate_equality: bool = False) -> int:
    tag = "M3 (mutant c == 2^(k-1))" if mutate_equality else "K4"
    print(f"\n=== {tag}: Standard episturmian |L(w)| = 2^(k-1), O5 lower bound, and 100%-critical families ===")
    failures = 0
    tested_by_k = {}
    for k, max_m in [(3, 6), (4, 4)]:
        alph = "".join(str(i) for i in range(k))
        tested = 0
        min_c = 10**9
        max_ratio = 0.0
        for m in range(k - 1, max_m + 1):
            for delta_t in product(alph, repeat=m):
                delta = "".join(delta_t)
                for z in alph:
                    if len(set(delta) | {z}) < k:
                        continue
                    w = sigma(delta, z)
                    if len(w) > 400:
                        continue
                    tested += 1
                    L = least_conjugate_cuts(w)
                    cr = critical_residues(w)
                    if len(L) != 2 ** (k - 1):
                        failures += 1
                        if not mutate_equality:
                            print(f"  FAIL |L| != 2^(k-1): k={k} delta={delta} z={z} |L|={len(L)}")
                    if not L.issubset(set(cr)):
                        failures += 1
                    if mutate_equality:
                        if len(cr) != 2 ** (k - 1):
                            failures += 1
                    else:
                        if len(cr) < 2 ** (k - 1):
                            failures += 1
                    if len(cr) < min_c:
                        min_c = len(cr)
                    if len(cr) / len(w) > max_ratio:
                        max_ratio = len(cr) / len(w)
        tested_by_k[k] = (tested, min_c, max_ratio)
        if not mutate_equality:
            print(f"  k={k}: tested={tested}, min_crit={min_c} (2^(k-1)={2**(k-1)}), max_density={max_ratio:.3f}")

    if mutate_equality:
        print(f"M3 summary: failures={failures}")
        return failures

    # Zimin-type w_k for k = 2, 3, 4, 5
    for k in range(2, 6):
        delta = "".join(str(i) for i in range(k - 1))
        z = str(k - 1)
        wk = sigma(delta, z)
        cr = critical_residues(wk)
        if len(wk) != 2 ** (k - 1) or len(cr) != len(wk):
            failures += 1
            print(f"  FAIL w_{k}: len={len(wk)} crit={len(cr)}")
        else:
            print(f"  Zimin-type w_{k}: len={len(wk)}, crit={len(cr)} (100% critical), prefix={wk[:20]}")

    # Isolated-letter square-free gap family u . '3' for 3 <= |u| <= 40
    tsf = ternary_gap_word(45)
    iso_checked = 0
    for L_u in range(3, 41):
        r = tsf[:L_u] + "3"
        cr = critical_residues(r)
        iso_checked += 1
        if len(cr) != len(r):
            failures += 1
            print(f"  FAIL isolated-letter sqfree gap |u|={L_u}: crit={len(cr)}/{len(r)}")
    print(f"  isolated-letter sqfree gap u.'3' (3<=|u|<=40): checked={iso_checked}, all 100% critical")
    print(f"K4 summary: failures={failures}")
    return failures


def run_K5() -> int:
    print("\n=== K5: Off-periodic & off-Fibonacci obstructions (square-free ternary & Thue-Morse) ===")
    failures = 0

    # 1. Ternary 1-gap word of length 300: 0 squares
    tsf = ternary_gap_word(300)
    sq_cnt = count_runs_ge2(tsf)
    if sq_cnt != 0:
        failures += 1
        print(f"  FAIL ternary 1-gap word has {sq_cnt} squares")
    print(f"  ternary 1-gap word (len 300): squares={sq_cnt}, prefix={tsf[:30]}")

    # 2. Brute-force vs SAM agreement on Thue-Morse shifts 0 <= k <= 10, len 200
    tm = thue_morse(3100)
    for k in range(11):
        b = s_factorise_brute(tm[k : k + 200])
        s = s_factorise_sam(tm[k : k + 200])
        if b != s:
            failures += 1
            print(f"  FAIL SAM vs brute at k={k}")
    print("  SAM vs brute-force agreement on TM shifts 0<=k<=10 (len 200): 0 mismatches")

    # 3. 0 forced phrases on TM shifts 0 <= k <= 50, len 3000; check boundary alignment with k=0
    ph0 = s_factorise_sam(tm[:3000])
    forced0 = sum(1 for _, _, f in ph0 if f)
    b0 = {e for _, e, _ in ph0 if e < 3000}
    if forced0 != 0:
        failures += 1
    print(f"  TM k=0 (len 3000): phrases={len(ph0)}, forced={forced0}, boundaries={sorted(b0)}")

    total_forced = forced0
    shared_beyond_20 = {}
    tail_sets = set()
    for k in range(1, 51):
        phk = s_factorise_sam(tm[k : k + 3000])
        fk = sum(1 for _, _, f in phk if f)
        total_forced += fk
        bk = [e + k for _, e, _ in phk if e < 3000]
        shared = [x for x in bk if x in b0 and x > k + 20]
        if shared:
            shared_beyond_20[k] = shared
        tail_sets.add(tuple(x for x in bk if x >= 256))
    if total_forced != 0:
        failures += 1
        print(f"  FAIL forced phrases in TM shifts: {total_forced}")
    print(f"  TM shifts 1<=k<=50 (len 3000): total_forced={total_forced}, shared_with_k0_beyond_k+20={shared_beyond_20}")
    print(f"  TM shifts 1<=k<=50 distinct boundary tails >=256: {sorted(tail_sets)}")
    print(f"K5 summary: failures={failures}")
    return failures


def verify_disjoint_grammar_parse(T: str, tokens: list[str], s: int, t: int, L: int) -> tuple[bool, set[int], set[int]]:
    assert "".join(tokens) == T, "Token expansion does not match T!"
    bounds = []
    pos = 0
    for tok in tokens:
        pos += len(tok)
        bounds.append(pos)
    occ1_internal = {b - s for b in bounds if s < b < s + L}
    occ2_internal = {b - t for b in bounds if t < b < t + L}
    return occ1_internal.isdisjoint(occ2_internal), occ1_internal, occ2_internal


def run_K6() -> int:
    print("\n=== K6: Explicit misaligned grammar-token copy witnesses W1-W4 ===")
    failures = 0

    # --- W1: Christoffel 00101 (n=5, h=2, q=3) ---
    T1 = "110010100101110001010010100"
    s1, t1, L1 = 2, 15, 10
    toks1 = ["110", "010", "100", "1011", "10", "00", "101", "001", "0100"]
    disj1, b1a, b1b = verify_disjoint_grammar_parse(T1, toks1, s1, t1, L1)
    assert T1[s1 : s1 + L1] == T1[t1 : t1 + L1] == "0010100101"
    assert T1[s1 - 1] != T1[t1 - 1] and T1[s1 + L1] != T1[t1 + L1]
    L1_occ1 = [i for i in range(s1 + 3, s1 + L1 - 1) if probe_L(T1, i, 5, 3)]
    L1_occ2 = [i for i in range(t1 + 3, t1 + L1 - 1) if probe_L(T1, i, 5, 3)]
    rho1_occ1 = [i for i in range(s1 + 4, s1 + L1 - 3) if finite_local_period(T1, i) >= 5]
    rho1_occ2 = [i for i in range(t1 + 4, t1 + L1 - 3) if finite_local_period(T1, i) >= 5]
    rec1_probe = extend_copy(T1, L1_occ1[0], L1_occ2[0])
    rec1_rho = extend_copy(T1, rho1_occ1[0], rho1_occ2[0])
    if not disj1 or rec1_probe != (s1, t1, L1) or rec1_rho != (s1, t1, L1):
        failures += 1
    print(f"  W1 (Christoffel 00101): |T|={len(T1)}, copy=({s1},{t1},L={L1}), disjoint_bounds=({sorted(b1a)} vs {sorted(b1b)}), L_probe=({L1_occ1},{L1_occ2})->rec={rec1_probe}, rho>=5=({rho1_occ1},{rho1_occ2})->rec={rec1_rho}")

    # --- W2: Non-Christoffel 2-cut 00011 (n=5, h=2, q=3) ---
    T2 = "100001100011000100011000110010"
    s2, t2, L2 = 2, 16, 12
    toks2 = ["100", "001", "100", "011", "000", "100", "011", "000", "110", "010"]
    disj2, b2a, b2b = verify_disjoint_grammar_parse(T2, toks2, s2, t2, L2)
    assert T2[s2 : s2 + L2] == T2[t2 : t2 + L2] == "000110001100"
    assert T2[s2 - 1] != T2[t2 - 1] and T2[s2 + L2] != T2[t2 + L2]
    L2_occ1 = [i for i in range(s2 + 3, s2 + L2 - 1) if probe_L(T2, i, 5, 3)]
    L2_occ2 = [i for i in range(t2 + 3, t2 + L2 - 1) if probe_L(T2, i, 5, 3)]
    rho2_occ1 = [i for i in range(s2 + 4, s2 + L2 - 3) if finite_local_period(T2, i) >= 5]
    rho2_occ2 = [i for i in range(t2 + 4, t2 + L2 - 3) if finite_local_period(T2, i) >= 5]
    rec2_rho = extend_copy(T2, rho2_occ1[0], rho2_occ2[0])
    if not disj2 or L2_occ1 != [] or L2_occ2 != [] or rec2_rho != (s2, t2, L2):
        failures += 1
    print(f"  W2 (Non-Chr 2-cut 00011): |T|={len(T2)}, copy=({s2},{t2},L={L2}), disjoint_bounds=({sorted(b2a)} vs {sorted(b2b)}), L_probe=({L2_occ1},{L2_occ2}) [MISS], rho>=5=({rho2_occ1},{rho2_occ2})->rec={rec2_rho}")

    # --- W3: Non-Christoffel 3-cut 001011 (n=6, crit=[0, 2, 4]) ---
    v3 = "0010110010110010"  # length 16
    T3 = "00" + v3 + "11" + v3 + "01"  # length 36
    s3, t3, L3 = 2, 20, 16
    toks3 = [T3[0:3], T3[3:6], T3[6:9], T3[9:12], T3[12:15], T3[15:18], T3[18:22], T3[22:25], T3[25:28], T3[28:31], T3[31:34], T3[34:36]]
    disj3, b3a, b3b = verify_disjoint_grammar_parse(T3, toks3, s3, t3, L3)
    assert T3[s3 : s3 + L3] == T3[t3 : t3 + L3] == v3
    assert T3[s3 - 1] != T3[t3 - 1] and T3[s3 + L3] != T3[t3 + L3]
    rho3_occ1 = [(i, T3[i - 1] + "|" + T3[i]) for i in range(s3 + 5, s3 + L3 - 4) if finite_local_period(T3, i) >= 6]
    rho3_occ2 = [(i, T3[i - 1] + "|" + T3[i]) for i in range(t3 + 5, t3 + L3 - 4) if finite_local_period(T3, i) >= 6]
    # Find 0|1 cuts in Occ1 and Occ2
    c01_1 = [i for i, tr in rho3_occ1 if tr == "0|1"]
    c01_2 = [i for i, tr in rho3_occ2 if tr == "0|1"]
    # Spurious pair: first 0|1 in Occ1 (offset 8) vs second 0|1 in Occ2 (offset 10)
    spurious_rec = extend_copy(T3, c01_1[0], c01_2[1])
    true_rec = extend_copy(T3, c01_1[0], c01_2[0])
    if not disj3 or len(c01_1) < 2 or len(c01_2) < 2 or spurious_rec[2] >= 4 or true_rec != (s3, t3, L3):
        failures += 1
    print(f"  W3 (Non-Chr 3-cut 001011): |T|={len(T3)}, copy=({s3},{t3},L={L3}), disjoint_bounds=({sorted(b3a)} vs {sorted(b3b)}), rho>=6_occ1={rho3_occ1}, 0|1_collision=({c01_1[0]},{c01_2[1]})->spurious_rec={spurious_rec} vs true_rec={true_rec}")

    # --- W4a: All-critical ternary episturmian 0102 (n=4) ---
    v4a = "010201020102"  # length 12
    T4a = "11" + v4a + "22" + v4a + "00"  # length 30
    s4a, t4a, L4a = 2, 16, 12
    toks4a = [T4a[0:3], T4a[3:6], T4a[6:9], T4a[9:12], T4a[12:15], T4a[15:18], T4a[18:21], T4a[21:24], T4a[24:27], T4a[27:30]]
    disj4a, b4aa, b4ab = verify_disjoint_grammar_parse(T4a, toks4a, s4a, t4a, L4a)
    safe4a = list(range(s4a + 3, s4a + L4a - 2))
    crit4a = [i for i in safe4a if finite_local_period(T4a, i) >= 4]
    if not disj4a or len(crit4a) != len(safe4a):
        failures += 1
    print(f"  W4a (All-crit ternary 0102): |T|={len(T4a)}, copy=({s4a},{t4a},L={L4a}), disjoint_bounds=({sorted(b4aa)} vs {sorted(b4ab)}), crit_in_safe={len(crit4a)}/{len(safe4a)} (100% density)")

    # --- W4b: Square-free ternary 1-gap word ---
    v4b = ternary_gap_word(14)  # "01202101210201"
    T4b = "2" + v4b + "0" + v4b + "2"  # length 31
    s4b, t4b, L4b = 1, 16, 14
    toks4b = [T4b[0:2], T4b[2:5], T4b[5:8], T4b[8:11], T4b[11:14], T4b[14:18], T4b[18:21], T4b[21:24], T4b[24:27], T4b[27:31]]
    disj4b, b4ba, b4bb = verify_disjoint_grammar_parse(T4b, toks4b, s4b, t4b, L4b)
    assert T4b[s4b : s4b + L4b] == T4b[t4b : t4b + L4b] == v4b
    assert T4b[s4b - 1] != T4b[t4b - 1] and T4b[s4b + L4b] != T4b[t4b + L4b]
    sq_v4b = count_runs_ge2(v4b)
    forced_v4b = sum(1 for _, _, f in s_factorise_brute(v4b) if f)
    if not disj4b or sq_v4b != 0 or forced_v4b != 0:
        failures += 1
    print(f"  W4b (Square-free ternary): |T|={len(T4b)}, v='{v4b}', copy=({s4b},{t4b},L={L4b}), disjoint_bounds=({sorted(b4ba)} vs {sorted(b4bb)}), runs_exp>=2={sq_v4b}, forced_phrases={forced_v4b}")

    print(f"K6 summary: failures={failures}")
    return failures


def main() -> int:
    f1 = run_K1()
    f2 = run_K2(mutate_q_plus_1=False)
    f3 = run_K3(mutate_tighter=False)
    f4 = run_K4(mutate_equality=False)
    f5 = run_K5()
    f6 = run_K6()

    print("\n=== K7: Mutants (each MUST produce failures > 0) ===")
    m1 = run_K2(mutate_q_plus_1=True)
    m2 = run_K3(mutate_tighter=True)
    m3 = run_K4(mutate_equality=True)
    mutants_ok = (m1 > 0 and m2 > 0 and m3 > 0)
    print(f"\n=== FINAL SUMMARY ===")
    print(f"K1={f1}, K2={f2}, K3={f3}, K4={f4}, K5={f5}, K6={f6}")
    print(f"Mutants caught: M1={m1}, M2={m2}, M3={m3} (all_caught={mutants_ok})")
    total_fail = f1 + f2 + f3 + f4 + f5 + f6 + (0 if mutants_ok else 1)
    return 0 if total_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
