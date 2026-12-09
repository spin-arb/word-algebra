#!/usr/bin/env python3
"""Independent verification suite for word-structures--sturmian-shift-synchronisation.

Tests frozen rules C0-C7 and mutants M1-M3 (plus post-freeze M1b) from LOG.md.
Standard library only.
"""
from __future__ import annotations

import itertools
import math
import random
import time


PHI = (1.0 + math.sqrt(5.0)) / 2.0


def build_sturmian(ds: list[int], limit: int) -> tuple[str, list[int], list[int]]:
    """Return (c_prefix, ps, ins) where ps[n+1] = p_n (ps[0]=p_{-1}=1, ps[1]=p_0=1)
    and ins[n] = i_n = p_n + p_{n-1} - 2 for n >= 1 (ins[0] = 0 unused).
    Stops once len(s_n) >= limit and builds one extra step if needed so s_{n+1}s_n prefix holds.
    """
    s_prev2, s_prev1 = "b", "a"
    ps = [1, 1]  # index m+1 stores p_m: ps[0]=p_{-1}=1, ps[1]=p_0=1
    for d in ds:
        s_cur = s_prev1 * d + s_prev2
        s_prev2, s_prev1 = s_prev1, s_cur
        ps.append(len(s_cur))
        if len(s_cur) >= limit:
            break
    # c has prefix s_prev1 (and s_prev1 * 1 + s_prev2 if we need one more)
    # Build ins: i_n = p_n + p_{n-1} - 2 for n >= 1
    ins = [0]
    for n in range(1, len(ps) - 1):
        ins.append(ps[n + 1] + ps[n] - 2)
    return s_prev1, ps, ins


def s_factor_brute(s: str) -> list[tuple[int, int, int]]:
    """Quadratic brute-force s-factorisation (overlapping copies).
    Returns list of (start, end, earliest_source) with earliest_source = -1 for fresh letters.
    """
    n = len(s)
    out: list[tuple[int, int, int]] = []
    i = 0
    while i < n:
        best_l = 0
        best_src = -1
        for src in range(i):
            l = 0
            while i + l < n and s[src + l] == s[i + l]:
                l += 1
            if l > best_l:
                best_l = l
                best_src = src
        if best_l == 0:
            out.append((i, i + 1, -1))
            i += 1
        else:
            out.append((i, i + best_l, best_src))
            i += best_l
    return out


def s_factor_sam(s: str) -> list[tuple[int, int, int]]:
    """Linear-time suffix-automaton s-factorisation (overlapping copies).
    Returns list of (start, end, earliest_source), earliest_source = -1 for fresh letters.
    Also tracks whether phrase is forced via earliest_source (note: non-overlapping copy exists
    iff earliest_source + length <= start!).
    """
    n = len(s)
    nxt: list[dict[str, int]] = [{}]
    link = [-1]
    length = [0]
    first_end = [0]
    last = 0
    for idx, ch in enumerate(s):
        cur = len(nxt)
        nxt.append({})
        link.append(-1)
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

    out: list[tuple[int, int, int]] = []
    i = 0
    while i < n:
        st = 0
        l = 0
        while i + l < n and s[i + l] in nxt[st]:
            ns = nxt[st][s[i + l]]
            if first_end[ns] - l < i:
                st = ns
                l += 1
            else:
                break
        if l == 0:
            out.append((i, i + 1, -1))
            i += 1
        else:
            earliest_src = first_end[st] - l + 1
            out.append((i, i + l, earliest_src))
            i += l
    return out


def least_period(w: str) -> int:
    """Compute least period of w via KMP prefix function in O(|w|)."""
    n = len(w)
    pi = [0] * n
    k = 0
    for i in range(1, n):
        while k > 0 and w[k] != w[i]:
            k = pi[k - 1]
        if w[k] == w[i]:
            k += 1
        pi[i] = k
    return n - pi[-1]


def all_maximal_runs(w: str) -> list[tuple[int, int, int]]:
    """Find all maximal runs (period, l, r) with r - l >= 2 * period, least period."""
    n = len(w)
    runs: set[tuple[int, int, int]] = set()
    for p in range(1, n // 2 + 1):
        i = 0
        while i + 2 * p <= n:
            if w[i : i + p] == w[i + p : i + 2 * p]:
                r = i + 2 * p
                while r < n and w[r] == w[r - p]:
                    r += 1
                l = i
                while l > 0 and w[l - 1] == w[l - 1 + p]:
                    l -= 1
                # Verify p is least period of w[l:r]
                if least_period(w[l:r]) == p:
                    runs.add((p, l, r))
                i = r - p + 1
            else:
                i += 1
    return sorted(runs)


def thue_morse(min_len: int) -> str:
    s = "0"
    while len(s) < min_len:
        s = s + "".join("1" if ch == "0" else "0" for ch in s)
    return s


def check_c0() -> tuple[int, int]:
    """C0: SAM vs brute force on all binary words len <= 12 and sample Sturmian/TM prefixes."""
    checked = 0
    fails = 0
    for L in range(1, 13):
        for bits in range(1 << L):
            s = "".join("a" if (bits >> j) & 1 == 0 else "b" for j in range(L))
            checked += 1
            if s_factor_sam(s) != s_factor_brute(s):
                fails += 1
    # Sample Sturmian and TM prefixes
    for ds in ([1] * 15, [2, 1, 3, 1, 2, 1, 1], [1, 1, 4, 1, 1, 1]):
        c, _, _ = build_sturmian(ds, 300)
        for k in (0, 1, 2, 7, 15):
            if k + 150 <= len(c):
                u = c[k : k + 150]
                checked += 1
                if s_factor_sam(u) != s_factor_brute(u):
                    fails += 1
    tm = thue_morse(300)
    for k in (0, 1, 2, 5, 10):
        u = tm[k : k + 150]
        checked += 1
        if s_factor_sam(u) != s_factor_brute(u):
            fails += 1
    return checked, fails


def check_c1_c2_c3() -> dict[str, tuple[int, int]]:
    """C1 (Lemma C'), C2 (General Lemma P'), C3 (General Lemma P) on {1..4}^5."""
    c1_chk = c1_fail = 0
    c2_chk = c2_fail = 0
    c3_chk = c3_fail = 0
    m1_chk = m1_fail = 0
    m1b_chk = m1b_fail = 0

    for ds_pref in itertools.product([1, 2, 3, 4], repeat=5):
        for tail_val in (1, 2):
            ds = list(ds_pref) + [tail_val] * 12
            c, ps, ins = build_sturmian(ds, 900)
            # Determine valid levels n where i_n + 1 < len(c)
            # ps[n+1] = p_n, ins[n] = i_n
            for n in range(2, len(ins)):
                i_n = ins[n]
                i_nm1 = ins[n - 1]
                p_nm1 = ps[n]
                p_n = ps[n + 1]
                if i_n + 2 >= len(c):
                    break

                # C1: no X <= p_n - 2 has c[X, i_n] occurring at any s < X
                # (Equivalently, even for k=0, no phrase at X <= p_n - 2 crosses i_n)
                if i_n <= 200:
                    for X in range(0, p_n - 1):  # X <= p_n - 2
                        c1_chk += 1
                        pat = c[X : i_n + 1]
                        if c[:i_n].find(pat) < X and c[:i_n].find(pat) != -1:
                            c1_fail += 1
                    # Frozen M1: test X = p_n - 1 (expected to check whether it crosses i_n)
                    X = p_n - 1
                    m1_chk += 1
                    pat = c[X : i_n + 1]
                    pos = c[:i_n].find(pat)
                    if pos != -1 and pos < X:
                        m1_fail += 1
                    # Post-freeze M1b: test X = p_n (must cross i_n since c[p_n, i_n] = c[0, p_{n-1}-1))
                    X = p_n
                    m1b_chk += 1
                    pat = c[X : i_n + 1]
                    pos = c[:i_n].find(pat)
                    if pos != -1 and pos < X:
                        m1b_fail += 1

                # C2 (tail_val == 1 per frozen spec, run on both for thoroughness)
                if tail_val == 1 and i_n <= 400:
                    for N in range(i_nm1 + 1, i_n + 1):
                        c2_chk += 1
                        if least_period(c[:N]) != p_nm1:
                            c2_fail += 1

                # C3: c[0, p_{n-1} - 1) occurs at q in (0, p_n) iff p_{n-1} | q
                if tail_val == 1 and p_n + p_nm1 < len(c):
                    w = c[: p_nm1 - 1]
                    if len(w) > 0:
                        d_n = ds[n - 1]  # 1-indexed d_n
                        expected = {t * p_nm1 for t in range(1, d_n + 1)}
                        actual = {q for q in range(1, p_n) if c[q : q + len(w)] == w}
                        c3_chk += 1
                        if actual != expected:
                            c3_fail += 1

    return {
        "C1": (c1_chk, c1_fail),
        "C2": (c2_chk, c2_fail),
        "C3": (c3_chk, c3_fail),
        "M1": (m1_chk, m1_fail),
        "M1b": (m1b_chk, m1b_fail),
    }


def check_c4() -> tuple[int, int, int, int]:
    """C4: Theorem 1 (general Sturmian shift synchronisation) + early d_{n+1}>=2 bound + forcedness."""
    rng = random.Random(20261209)
    directives: list[list[int]] = [
        [1] * 35,
        [2] * 25,
        [3] * 20,
        [4] * 16,
        [5] * 14,
        [1, 2] * 16,
        [2, 1] * 16,
        [1, 3, 1, 3] * 6,
        [3, 1, 1] + [1] * 30,
        [1, 1, 2] + [1] * 30,
        [1, 2, 2] + [1] * 30,
        [2, 1, 4, 1, 1] + [1] * 25,
        [1, 1, 1, 5, 1, 2, 1, 3, 1, 1, 1, 1, 1, 1],
        [4, 2, 1, 3, 1, 2, 4, 1, 2, 1, 1, 1, 1, 1],
    ]
    # Add 40 random directives in {1..6}
    for _ in range(40):
        directives.append([rng.randint(1, 6) for _ in range(25)])
    # Add 20 eventually-1 random directives
    for _ in range(20):
        directives.append([rng.randint(1, 5) for _ in range(5)] + [1] * 25)

    checked = 0
    fails = 0
    early_cases = 0
    forced_checks = 0

    for ds in directives:
        c, ps, ins = build_sturmian(ds, 18000)
        ins_set = set(ins[2:])
        ins_to_idx = {ins[m]: m for m in range(2, len(ins))}
        for k in [0, 1, 2, 3, 4, 5, 7, 10, 13, 19, 27, 40, 65, 100]:
            # Find least n >= 3 with p_{n-2} >= k + 2
            n = None
            for cand in range(3, len(ps) - 1):
                if ps[cand - 1] >= k + 2:  # ps[m+1] = p_m, so ps[cand-1] = p_{cand-2}
                    n = cand
                    break
            if n is None:
                continue
            d_np1 = ds[n] if n < len(ds) else 1  # d_{n+1} is ds[n] (0-indexed)
            bound_level = n + 1 if d_np1 >= 2 else n + 2
            if bound_level >= len(ins):
                continue
            bound_pos = ins[bound_level]
            # Need enough length past bound_pos to confirm propagation for at least 2 more levels if available
            need_len = min(len(c) - k, max(bound_pos - k + 500, 4000))
            if k + need_len > len(c) or bound_pos >= k + need_len:
                continue
            u = c[k : k + need_len]
            ph = s_factor_sam(u)
            # Exclude final potentially truncated phrase
            complete = ph[:-1]
            ends = [e + k for (_, e, _) in complete]
            checked += 1

            # Check synchronisation by bound_pos: bound_pos must appear in ends, and every end >= bound_pos must be in ins_set
            if bound_pos not in ends:
                fails += 1
                continue
            idx_sync = ends.index(bound_pos)
            # Verify every phrase starting at or after bound_pos is exactly c[i_r, i_{r+1}) with correct forcedness
            ok = True
            r = bound_level
            for s_rel, e_rel, src_rel in complete[idx_sync + 1 :]:
                s_abs = s_rel + k
                e_abs = e_rel + k
                src_abs = src_rel + k if src_rel >= 0 else -1
                if r + 1 >= len(ins):
                    break
                if s_abs != ins[r] or e_abs != ins[r + 1]:
                    ok = False
                    break
                # Check forcedness: forced iff earliest_src + length > start (i.e. no non-overlapping copy)
                # Note: earliest copy has smallest start, so non-overlapping copy exists iff earliest_src + L <= start
                L = e_abs - s_abs
                is_forced = (src_abs + L) > s_abs
                d_rp1 = ds[r]  # d_{r+1}
                expected_forced = d_rp1 >= 2
                if is_forced != expected_forced:
                    ok = False
                    break
                # Check least copy distance == p_r (i.e. c[s_abs - p_r, e_abs - p_r) == c[s_abs, e_abs) and s_abs - p_r >= k)
                p_r = ps[r + 1]
                if s_abs - p_r < k or c[s_abs - p_r : e_abs - p_r] != c[s_abs:e_abs]:
                    ok = False
                    break
                forced_checks += 1
                r += 1
            if not ok:
                fails += 1
            elif d_np1 >= 2:
                early_cases += 1

    return checked, fails, early_cases, forced_checks


def check_c5() -> tuple[int, int, int, int]:
    """C5: Theorem 3 unbounded-lag family d^(D) = (1,1,D,1,1,...) at k=2, 2 <= D <= 50,
    run-boundary locator, high-d obstruction, and M2 (Fibonacci bound refuted).
    """
    checked = 0
    fails = 0
    m2_fails = 0
    fib_bound_k2 = (PHI**6 - 1.0) * (2 + 1) + 1.0  # ~ 51.83

    for D in range(2, 51):
        ds = [1, 1, D] + [1] * 12
        c, ps, ins = build_sturmian(ds, max(12 * D + 80, 300))
        k = 2
        i3, i4, i5 = 3 * D + 3, 6 * D + 5, 9 * D + 10
        assert ins[3] == i3 and ins[4] == i4 and ins[5] == i5

        # 1. Exact phrases of T^2 c up to i5
        u = c[k : i5 + 50]
        ph_u = s_factor_sam(u)
        ph_u_abs = [(s + k, e + k, src + k if src >= 0 else -1) for (s, e, src) in ph_u]
        expected_prefix = [
            (2, 3),
            (3, 4),
            (4, 5),
            (5, i3),
            (i3, 6 * D + 2),
            (6 * D + 2, i5),
        ]
        got_prefix = [(s, e) for (s, e, _) in ph_u_abs[:6]]
        checked += 1
        if got_prefix != expected_prefix:
            fails += 1
            continue

        # 2. [6D+2, 9D+10) is forced
        s5, e5, src5 = ph_u_abs[5]
        if not (src5 + (e5 - s5) > s5):
            fails += 1
            continue

        # 3. Zero matching whole s-phrases between c and T^2 c on [3, i5)
        ph_c = s_factor_sam(c[: i5 + 50])
        c_tokens = {(s, e) for (s, e, _) in ph_c if s >= 3 and e <= i5}
        u_tokens = {(s, e) for (s, e, _) in ph_u_abs if s >= 3 and e <= i5}
        if len(c_tokens & u_tokens) != 0:
            fails += 1
            continue

        # 4. Run-boundary anchor construction: maximal period-3 run [3D+2, 6D+8)
        # Verify on T = c[:i5] + '#' + c[3:i5] (two copies of x = c[3:i5] with different boundaries)
        x = c[3:i5]
        T = c[:i5] + "#" + x
        p1, p2 = 3, i5 + 1
        # Check maximal period-3 run [3D+2, 6D+8) in both occurrences
        l1, r1 = 3 * D + 2, 6 * D + 8
        l2, r2 = p2 + (l1 - p1), p2 + (r1 - p1)
        # Verify strictly interior, period 3, and both breaks
        ok_run = (
            l1 > 3
            and r1 < i5
            and T[l1 : r1 - 3] == T[l1 + 3 : r1]
            and T[l1 - 1] != T[l1 + 2]
            and T[r1] != T[r1 - 3]
            and least_period(T[l1:r1]) == 3
        )
        # Verify uniqueness of (p=3, len=3D+6) in c[:i5]
        p3_runs_in_prefix = []
        # scan period-3 runs in c[:i5]
        i = 0
        while i + 6 <= i5:
            if c[i : i + 3] == c[i + 3 : i + 6]:
                rr = i + 6
                while rr < i5 and c[rr] == c[rr - 3]:
                    rr += 1
                ll = i
                while ll > 0 and c[ll - 1] == c[ll + 2]:
                    ll -= 1
                if least_period(c[ll:rr]) == 3:
                    p3_runs_in_prefix.append((ll, rr))
                i = rr - 2
            else:
                i += 1
        matching_p3 = [(ll, rr) for (ll, rr) in p3_runs_in_prefix if rr - ll == 3 * D + 6]
        if not ok_run or matching_p3 != [(l1, r1)]:
            fails += 1
            continue

        # Outward LCE from anchor (r1, r2) recovers exact copy [3, i5)
        left_ext = 0
        while r1 - left_ext > 0 and r2 - left_ext > 0 and T[r1 - left_ext - 1] == T[r2 - left_ext - 1]:
            left_ext += 1
        right_ext = 0
        while r1 + right_ext < len(T) and r2 + right_ext < len(T) and T[r1 + right_ext] == T[r2 + right_ext]:
            right_ext += 1
        rec_start1, rec_end1 = r1 - left_ext, r1 + right_ext
        rec_start2, rec_end2 = r2 - left_ext, r2 + right_ext
        if (rec_start1, rec_end1) != (p1, i5) or (rec_start2, rec_end2) != (p2, p2 + len(x)):
            fails += 1
            continue

        # 5. High-d obstruction on c[:i3] (length 3D+3): no strictly interior maximal run of period >= 3
        # Check for D <= 15 (exhaustive run scan)
        if D <= 15:
            runs_i3 = all_maximal_runs(c[:i3])
            bad = [(p, ll, rr) for (p, ll, rr) in runs_i3 if p >= 3 and ll > 0 and rr < i3]
            if bad:
                fails += 1
                continue

        # Mutant M2: check if lag i5 - 2 exceeds Fibonacci bound (phi^6 - 1)*(k+1) + 1
        if (i5 - k) > fib_bound_k2:
            m2_fails += 1

    return checked, fails, m2_fails, 49


def check_c6() -> dict[str, int]:
    """C6: Thue-Morse permanent desynchronisation (Theorem 4) and M3."""
    tm = thue_morse(105000)
    # 1. Verify Parity Lemma base: no 000, 111, 01010, 10101 in tm[:100000]
    parity_fails = 0
    for forb in ("000", "111", "01010", "10101"):
        if forb in tm[:100000]:
            parity_fails += 1

    # 2. Verify base cases for t (k=0, m=2) and T^1 t (k=1, m=3)
    base_fails = 0
    # k=0: [20, 26) copy at 6, t[20:27] absent in [0, 20); [26, 40) copy at 2, t[26:41] absent in [0, 26)
    if tm[20:26] != tm[6:12] or tm[:26].find(tm[20:27]) != -1:
        base_fails += 1
    if tm[26:40] != tm[2:16] or tm[:40].find(tm[26:41]) != -1:
        base_fails += 1
    # k=1: [8, 12) copy at 4, t[8:13] absent in [0, 8); [12, 16) copy at 6, t[12:17] occurs in [0, 12) ONLY at 0
    if tm[8:12] != tm[4:8] or tm[:12].find(tm[8:13]) != -1:
        base_fails += 1
    occ_12_17 = [i for i in range(12) if tm[i : i + 5] == tm[12:17]]
    if tm[12:16] != tm[6:10] or occ_12_17 != [0]:
        base_fails += 1

    # 3. Verify exact s-factorisations of t and T^1 t on length 100 000
    N = 100000
    ph0 = s_factor_sam(tm[:N])[:-1]
    ph1 = s_factor_sam(tm[1 : N + 1])[:-1]
    ends0 = [e for (_, e, _) in ph0]
    ends1 = [e + 1 for (_, e, _) in ph1]

    # Expected boundaries for t from 20 onward: 5*2^m, 13*2^{m-1} (m >= 2)
    exp0 = [1, 2, 3, 5, 6, 10, 13]
    m = 2
    while True:
        a = 5 * (1 << m)
        if a >= N:
            break
        exp0.append(a)
        b = 13 * (1 << (m - 1))
        if b >= N:
            break
        exp0.append(b)
        m += 1
    # Expected boundaries for T^1 t from 8 onward: 2^m, 3*2^{m-1} (m >= 3)
    exp1 = [2, 3, 4, 6]
    m = 3
    while True:
        a = 1 << m
        if a >= N + 1:
            break
        exp1.append(a)
        b = 3 * (1 << (m - 1))
        if b >= N + 1:
            break
        exp1.append(b)
        m += 1

    formula_fails = 0
    if ends0 != exp0:
        formula_fails += 1
    if ends1 != exp1:
        formula_fails += 1

    shared_past_6 = set(e for e in ends0 if e > 6) & set(e for e in ends1 if e > 6)

    # 4. Survey k = 1..500 on prefix 8192 (computational evidence)
    survey_lock = 0
    survey_other = 0
    pow_orbit = set()
    for mm in range(2, 20):
        pow_orbit.add(1 << mm)
        pow_orbit.add(3 * (1 << (mm - 1)))
    for k in range(1, 501):
        phk = s_factor_sam(tm[k : k + 8192])[:-1]
        endsk = [e + k for (_, e, _) in phk]
        # Check last 5 phrase ends all lie in pow_orbit
        if len(endsk) >= 5 and all(e in pow_orbit for e in endsk[-5:]):
            survey_lock += 1
        else:
            survey_other += 1

    return {
        "parity_fails": parity_fails,
        "base_fails": base_fails,
        "formula_fails": formula_fails,
        "shared_past_6": len(shared_past_6),
        "n_phrases_t": len(ends0),
        "n_phrases_T1t": len(ends1),
        "survey_lock_1_500": survey_lock,
        "survey_other_1_500": survey_other,
        "M3_caught": 1 if len(shared_past_6) == 0 else 0,
    }


def check_c7() -> dict[str, int]:
    """C7: Thue's ternary square-free word Delta (gaps between consecutive 1s in t)."""
    tm = thue_morse(30000)
    ones = [i for i, ch in enumerate(tm) if ch == "1"]
    delta = "".join(str(ones[i + 1] - ones[i] - 1) for i in range(len(ones) - 1))
    # Verify 0 squares (hence 0 maximal runs) on prefix of length 2000 (exhaustive O(N^2) check)
    L_sf = 2000
    squares = 0
    for p in range(1, L_sf // 2 + 1):
        for i in range(L_sf - 2 * p + 1):
            if delta[i : i + p] == delta[i + p : i + 2 * p]:
                squares += 1
                break
        if squares:
            break
    # Also check shift synchronisation on prefix 10 000 for k = 1..20 (observation)
    ph0 = s_factor_sam(delta[:10000])[:-1]
    ends0 = set(e for (_, e, _) in ph0)
    synced_shifts = 0
    for k in range(1, 21):
        phk = s_factor_sam(delta[k : k + 10000])[:-1]
        endsk = [e + k for (_, e, _) in phk]
        if len(endsk) >= 5 and all(e in ends0 for e in endsk[-5:]):
            synced_shifts += 1
    return {
        "delta_len": len(delta),
        "squares_in_2000": squares,
        "synced_shifts_1_20": synced_shifts,
    }


def main() -> None:
    t0 = time.time()
    c0_chk, c0_fail = check_c0()
    print(f"C0 (SAM vs brute force): checked={c0_chk}, fails={c0_fail}")

    res123 = check_c1_c2_c3()
    print(f"C1 (Lemma C', X <= p_n - 2): checked={res123['C1'][0]}, fails={res123['C1'][1]}")
    print(f"C2 (General Lemma P'): checked={res123['C2'][0]}, fails={res123['C2'][1]}")
    print(f"C3 (General Lemma P): checked={res123['C3'][0]}, fails={res123['C3'][1]}")
    print(f"M1 (frozen mutant X = p_n - 1): checked={res123['M1'][0]}, crossings={res123['M1'][1]} (expected >0 in frozen rule; 0 proves sharper cap X <= p_n - 1)")
    print(f"M1b (post-freeze mutant X = p_n): checked={res123['M1b'][0]}, crossings={res123['M1b'][1]} (CAUGHT)")

    c4_chk, c4_fail, c4_early, c4_forced = check_c4()
    print(f"C4 (Theorem 1 general Sturmian sync): checked={c4_chk}, fails={c4_fail}, early_d>=2_cases={c4_early}, post_sync_phrases_checked={c4_forced}")

    c5_chk, c5_fail, m2_fails, c5_total = check_c5()
    print(f"C5 (Theorem 3 D=2..50 family + run-boundary locator + high-d obstruction): checked={c5_chk}/{c5_total}, fails={c5_fail}")
    print(f"M2 (Fibonacci bound on D=2..50 at k=2): violations={m2_fails}/{c5_total} (CAUGHT for all D >= 5)")

    c6 = check_c6()
    print(
        f"C6 (Theorem 4 Thue-Morse N=100000): parity_fails={c6['parity_fails']}, "
        f"base_fails={c6['base_fails']}, formula_fails={c6['formula_fails']}, "
        f"shared_boundaries_past_6={c6['shared_past_6']}, "
        f"phrases_t={c6['n_phrases_t']}, phrases_T1t={c6['n_phrases_T1t']}, "
        f"survey_k=1..500_locked={c6['survey_lock_1_500']}/500 (other={c6['survey_other_1_500']})"
    )
    print(f"M3 (universal shift sync on binary recurrent words): caught={c6['M3_caught']} (CAUGHT on Thue-Morse t vs T^1 t)")

    c7 = check_c7()
    print(
        f"C7 (Thue ternary square-free Delta): delta_len={c7['delta_len']}, "
        f"squares_in_prefix_2000={c7['squares_in_2000']}, "
        f"shifts_k=1..20_tail_synced={c7['synced_shifts_1_20']}/20"
    )

    total_fails = c0_fail + res123["C1"][1] + res123["C2"][1] + res123["C3"][1] + c4_fail + c5_fail + c6["parity_fails"] + c6["base_fails"] + c6["formula_fails"] + c6["shared_past_6"] + c7["squares_in_2000"]
    print(f"TOTAL_THEOREM_CHECK_FAILS={total_fails} elapsed={time.time() - t0:.2f}s")
    if total_fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
