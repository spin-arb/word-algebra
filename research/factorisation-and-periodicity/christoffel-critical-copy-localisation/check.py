#!/usr/bin/env python3
"""Frozen verification suite K1-K6 and mutants m1-m4 for
factorisation-and-periodicity--christoffel-critical-copy-localisation.

All oracles are computed directly from the definitions (free-boundary and
interior central local periods, brute-force LCE, LZ78, s-factorisation,
maximal runs, and FKM Lyndon enumeration).
"""

from __future__ import annotations

import math
import random
import sys
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# From-definitions oracles
# ---------------------------------------------------------------------------

def christoffel_word(n: int, h: int) -> bytes:
    """Lower Christoffel word w_{h,n}: W[j] = 1 iff (j*h mod n) >= n - h."""
    return bytes(1 if (j * h) % n >= n - h else 0 for j in range(n))


def rho_free(v: Sequence[int], i: int, max_r: Optional[int] = None) -> int:
    """Central local period at cut i of v with letters outside v free."""
    L = len(v)
    limit = L if max_r is None else min(max_r, L)
    for r in range(1, limit + 1):
        k_lo = r - i if r > i else 0
        k_hi = L - i if L - i < r else r
        if v[i - r + k_lo : i - r + k_hi] == v[i + k_lo : i + k_hi]:
            return r
    return limit + 1


def rho_int(v: Sequence[int], i: int, max_r: Optional[int] = None) -> Optional[int]:
    """Least r <= min(i, |v| - i) with complete interior square v[i-r:i] == v[i:i+r]."""
    L = len(v)
    limit = i if i < L - i else L - i
    if max_r is not None and max_r < limit:
        limit = max_r
    for r in range(1, limit + 1):
        if v[i - r : i] == v[i : i + r]:
            return r
    return None


def all_rho_periodic(root: Sequence[int]) -> List[int]:
    """Central local periods at all cuts 0..n-1 of bi-infinite word root^Z."""
    b = bytes(root)
    n = len(b)
    ext = b * 3
    out = [n] * n
    for i in range(n):
        c = n + i
        for r in range(1, n):
            if ext[c - r : c] == ext[c : c + r]:
                out[i] = r
                break
    return out


def rho_periodic(root: Sequence[int], i: int) -> int:
    """Central local period at cut i of bi-infinite word root^Z."""
    b = bytes(root)
    n = len(b)
    ext = b * 3
    center = n + i
    for r in range(1, n):
        if ext[center - r : center] == ext[center : center + r]:
            return r
    return n


def has_period(v: Sequence[int], p: int) -> bool:
    return all(v[j] == v[j + p] for j in range(len(v) - p))


def lce_lr(T: Sequence[int], t1: int, t2: int) -> Tuple[int, int]:
    """Brute-force longest common extension left and right from cuts t1, t2."""
    N = len(T)
    left = 0
    while t1 - left - 1 >= 0 and t2 - left - 1 >= 0 and T[t1 - left - 1] == T[t2 - left - 1]:
        left += 1
    right = 0
    while t1 + right < N and t2 + right < N and T[t1 + right] == T[t2 + right]:
        right += 1
    return left, right


def lz78(T: str) -> List[Tuple[int, int, str]]:
    """Dictionary factorisation (appcw sec. 1.8.5)."""
    d = {"": 0}
    phrases: List[Tuple[int, int, str]] = []
    i = 0
    N = len(T)
    while i < N:
        j = i + 1
        while j <= N and T[i:j] in d:
            j += 1
        if j <= N:
            tok = T[i:j]
            d[tok] = len(d)
            phrases.append((i, j, tok))
            i = j
        else:
            phrases.append((i, N, T[i:N]))
            break
    return phrases


def s_factorise(T: str) -> List[Tuple[int, int, str]]:
    """Crochemore / s-factorisation with overlap (appcw pp. 410-411)."""
    N = len(T)
    phrases: List[Tuple[int, int, str]] = []
    i = 0
    while i < N:
        best = 0
        for s in range(i):
            l = 0
            while i + l < N and T[s + l] == T[i + l]:
                l += 1
            if l > best:
                best = l
        step = max(1, best)
        phrases.append((i, i + step, T[i : i + step]))
        i += step
    return phrases


def is_christoffel_conjugate(r: Tuple[int, ...]) -> Optional[Tuple[int, int, int, int]]:
    """If r is a conjugate of a lower Christoffel word w_{h,n} (n >= 3),
    return (n, h, q, c0) where c0 in [0, n) is the cut in r starting 0 z 1."""
    n = len(r)
    if n < 3 or any(x not in (0, 1) for x in r):
        return None
    h = sum(r)
    if h == 0 or h == n or math.gcd(h, n) != 1:
        return None
    w = christoffel_word(n, h)
    for shift in range(n):
        if all(r[(shift + j) % n] == w[j] for j in range(n)):
            q = pow(h, -1, n)
            return (n, h, q, shift)
    return None


def maximal_christoffel_runs(T: Sequence[int], min_period: int = 3) -> List[Dict]:
    """Brute-force extraction of maximal runs R = T[l:r) of least period p >= min_period
    with length >= p + max(q, p - q) - 1 whose root is Christoffel-conjugate."""
    N = len(T)
    runs: List[Dict] = []
    seen = set()
    for p in range(min_period, N):
        i = 0
        while i + p < N:
            if T[i] == T[i + p]:
                l = i
                r = i + p
                while r < N and T[r] == T[r - p]:
                    r += 1
                # Check minimality of period p on T[l:r) and Christoffel root
                if (l, r, p) not in seen and r - l >= p + 1:
                    root = tuple(T[l : l + p])
                    info = is_christoffel_conjugate(root)
                    if info is not None:
                        n, h, q, shift = info
                        M = max(q, n - q)
                        if r - l >= n + M - 1:
                            # Confirm least period of T[l:r) is p (true by Theorem 1, checked directly)
                            if not any(has_period(T[l:r], d) for d in range(1, p)):
                                c0 = (l + shift) % p
                                c1 = (c0 + p - q) % p
                                # Collect critical cuts strictly inside (l, r)
                                crit_10 = [t for t in range(l + 1, r) if t % p == c0]
                                crit_01 = [t for t in range(l + 1, r) if t % p == c1]
                                runs.append({
                                    "l": l, "r": r, "n": n, "h": h, "q": q, "M": M,
                                    "c0": c0, "c1": c1,
                                    "crit_10": crit_10, "crit_01": crit_01,
                                })
                                seen.add((l, r, p))
                i = r - p + 1
            else:
                i += 1
    return runs


def construction_a_anchors(T: Sequence[int], n: int) -> List[Tuple[int, Tuple[int, int]]]:
    """Construction A: typed threshold-n local-period anchors A_n^type(T)."""
    N = len(T)
    out = []
    for t in range(1, N):
        if rho_free(T, t, max_r=n - 1) >= n:
            out.append((t, (T[t - 1], T[t])))
    return out


def construction_a_locate(T: Sequence[int], n: int, t2_range: Tuple[int, int],
                          target_span: Tuple[int, int, int]) -> List[Tuple[int, int, int, int, int]]:
    """Using Construction A anchors of T at scale n, pair earlier same-type anchors
    t1 < t2 (with t2 in t2_range) and extend via LCE. Return hits covering target_span
    (i1, i2, L)."""
    anchors = construction_a_anchors(T, n)
    i1, i2, L = target_span
    hits = []
    by_type: Dict[Tuple[int, int], List[int]] = {}
    for t, tp in anchors:
        if t2_range[0] <= t <= t2_range[1]:
            for t1 in by_type.get(tp, []):
                if t1 < i2:
                    left, right = lce_lr(T, t1, t)
                    if t1 - left <= i1 and t1 + right >= i1 + L and t - left <= i2 and t + right >= i2 + L and (t - t1) == (i2 - i1):
                        hits.append((t1, t, left, right, left + right))
        by_type.setdefault(tp, []).append(t)
    return hits


def construction_b_locate(T: Sequence[int], target_span: Tuple[int, int, int]) -> List[Tuple[int, int, int, int, int, int]]:
    """Using Construction B (maximal Christoffel runs -> boundary-pinned typed critical cuts),
    pair runs with matching signature (n, h) via their first/last typed critical cuts and extend."""
    runs = maximal_christoffel_runs(T, min_period=3)
    i1, i2, L = target_span
    hits = []
    for idx_a, ra in enumerate(runs):
        for idx_b, rb in enumerate(runs):
            if idx_a >= idx_b:
                continue
            if ra["n"] != rb["n"] or ra["h"] != rb["h"]:
                continue
            # Match boundary-pinned cuts (first and last of each type)
            pairs = []
            for key in ("crit_10", "crit_01"):
                if ra[key] and rb[key]:
                    pairs.append((ra[key][0], rb[key][0]))
                    if len(ra[key]) > 1 or len(rb[key]) > 1:
                        pairs.append((ra[key][-1], rb[key][-1]))
            for t1, t2 in pairs:
                left, right = lce_lr(T, t1, t2)
                if t1 - left <= i1 and t1 + right >= i1 + L and t2 - left <= i2 and t2 + right >= i2 + L and (t2 - t1) == (i2 - i1):
                    hits.append((ra["n"], t1, t2, left, right, left + right))
    return hits


def binary_lyndon_words(n: int):
    """FKM generator for primitive binary necklaces (Lyndon words) of length n."""
    a = [0] * (n + 1)
    def gen(t: int, p: int):
        if t > n:
            if p == n:
                yield tuple(a[1:])
        else:
            a[t] = a[t - p]
            yield from gen(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                yield from gen(t + 1, t)
    yield from gen(1, 1)


def fib_word(L: int) -> str:
    a, b = "1", "0"
    while len(b) < L:
        a, b = b, b + a
    return b[:L]


def ternary_squarefree_prefix(L: int) -> Tuple[int, ...]:
    """Leech / Hall / Thue-Morse-derived ternary square-free word:
    Thue-Morse morphism on {0,1} -> run-lengths of 1s between 0s, or direct
    Leech-style / Thue morphism: 0->012, 1->02, 2->1 (wait: use Thue's 1912
    square-free morphism 0->012, 1->02, 2->1? No, check directly!).
    Use Hall/Istrail morphism on Thue-Morse: differences between consecutive 1s,
    Wait: 0->012, 1->02, 2->1 has 0202? Let's use Berstel's classical morphism:
    0 -> 012, 1 -> 021? No, classic Thue 1912: 0->01201, 1->020121, 2->0212021?
    Simplest classical uniform/short Thue 1912 morphism:
    a -> abc, b -> ac, c -> b gives square-free? Let's use backtracking/verified Thue-Morse
    delta coding (between consecutive 0s in Thue-Morse, the gaps are 1, 2, 3, which is
    guaranteed square-free by Thue 1912!) and ASSERT square-freeness directly!"""
    # Generate Thue-Morse word of length 4*L
    tm = [0]
    while len(tm) < 4 * L + 20:
        tm.extend([1 - x for x in tm])
    # Positions of 0s in Thue-Morse; differences minus 1 lie in {0, 1, 2} and are square-free!
    zeros = [idx for idx, val in enumerate(tm) if val == 0]
    sqf = tuple(zeros[k + 1] - zeros[k] - 1 for k in range(L))
    # Directly verify square-freeness!
    for i in range(L):
        for r in range(1, (L - i) // 2 + 1):
            assert sqf[i : i + r] != sqf[i + r : i + 2 * r], f"Not square-free at {i}, r={r}"
    return sqf


# ---------------------------------------------------------------------------
# Checks K1-K6
# ---------------------------------------------------------------------------

def run_K1(mutate_minus_one: bool = False) -> Tuple[int, int, int]:
    """K1: Visibility threshold L = n + M - 1 and exact witness at n + M - 2, 3 <= n <= 80."""
    classes = 0
    fails_a = 0
    fails_b = 0
    for n in range(3, 81):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            classes += 1
            q = pow(h, -1, n)
            M = max(q, n - q)
            w = christoffel_word(n, h)
            w4 = w * 4
            L = n + M - 2 if mutate_minus_one else n + M - 1
            # K1(a): every phase has a cut with rho_free >= n, and every such cut is in {0, n-q} mod n
            for a in range(n):
                v = w4[a : a + L]
                crit_cuts = [i for i in range(1, L) if rho_free(v, i, max_r=n - 1) >= n]
                if not crit_cuts:
                    fails_a += 1
                else:
                    for i in crit_cuts:
                        if (a + i) % n not in (0, n - q):
                            fails_a += 1
            # K1(b): explicit witness at L = n + M - 2 has global period M < n and max rho_free <= M
            Lw = n + M - 2
            start_w = (n - q + 1) if q >= n - q else 1
            vw = w4[start_w : start_w + Lw]
            if not has_period(vw, M):
                fails_b += 1
            if any(rho_free(vw, i, max_r=M) > M for i in range(1, Lw)):
                fails_b += 1
    return classes, fails_a, fails_b


def run_K2(mutate_margin_minus_one: bool = False) -> Tuple[int, int, int, int]:
    """K2: Exact M-margin protection and suppression, 3 <= n <= 80, and interior existence 3 <= n <= 40."""
    classes = 0
    fails_prot = 0
    fails_supp = 0
    fails_exist = 0
    for n in range(3, 81):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            classes += 1
            q = pow(h, -1, n)
            M = max(q, n - q)
            w = christoffel_word(n, h)
            w4 = w * 4
            # K2(a): both critical cuts protected at M, both fail at M - 1
            m_test = M - 1 if mutate_margin_minus_one else M
            for c in (0, n - q):
                v_m = w4[n + c - m_test : n + c + m_test]
                if rho_free(v_m, m_test, max_r=n - 1) < n:
                    fails_prot += 1
                if not mutate_margin_minus_one:
                    v_mm = w4[n + c - (M - 1) : n + c + (M - 1)]
                    if M > 1 and rho_free(v_mm, M - 1, max_r=M) > M:
                        fails_prot += 1
            # K2(b): every non-critical cut suppressed within M
            for j in range(n):
                if j in (0, n - q):
                    continue
                v_nc = w4[n + j - M : n + j + M]
                ri = rho_int(v_nc, M, max_r=M)
                if ri is None or ri > M:
                    fails_supp += 1
            # K2(c): clean interior existence at 3M-1 and both types at 2M+n-1 (n <= 40)
            if n <= 40:
                L1 = 3 * M - 1
                L2 = 2 * M + n - 1
                w5 = w * 5
                for a in range(n):
                    v1 = w5[a : a + L1]
                    found1 = []
                    for i in range(M, L1 - M + 1):
                        res = (a + i) % n
                        rf = rho_free(v1, i, max_r=n - 1)
                        ri = rho_int(v1, i, max_r=M)
                        if res in (0, n - q):
                            exp_tp = (1, 0) if res == 0 else (0, 1)
                            if rf < n or (v1[i - 1], v1[i]) != exp_tp:
                                fails_exist += 1
                            found1.append(exp_tp)
                        else:
                            if ri is None or ri > M:
                                fails_exist += 1
                    if not found1:
                        fails_exist += 1
                    v2 = w5[a : a + L2]
                    types2 = set()
                    for i in range(M, L2 - M + 1):
                        res = (a + i) % n
                        if res in (0, n - q):
                            types2.add((v2[i - 1], v2[i]))
                    if types2 != {(1, 0), (0, 1)}:
                        fails_exist += 1
    return classes, fails_prot, fails_supp, fails_exist


def run_K3() -> Tuple[int, int, int]:
    """K3: Adversarial flanking context stress test for 3 <= n <= 15, L = 3M - 1."""
    rng = random.Random(20261209)
    instances = 0
    fails_bijection = 0
    fails_recovery = 0
    for n in range(3, 16):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            M = max(q, n - q)
            w = christoffel_word(n, h)
            L = 3 * M - 1
            w5 = w * 5
            for a in range(n):
                v = w5[a : a + L]
                p_left = bytes(v[k % M] for k in range(-n, 0))
                p_right = bytes(v[L - M + (k % M)] for k in range(n))
                contexts = [
                    (p_left, p_right),
                    (bytes([0] * n), bytes([0] * n)),
                    (bytes([1] * n), bytes([1] * n)),
                    (bytes(k % 2 for k in range(n)), bytes(k % 2 for k in range(n))),
                ]
                for _ in range(10):
                    contexts.append((bytes(rng.randint(0, 1) for _ in range(n)),
                                     bytes(rng.randint(0, 1) for _ in range(n))))
                for idx in range(len(contexts)):
                    x1, y1 = contexts[idx]
                    x2, y2 = contexts[(idx + 1) % len(contexts)]
                    T = x1 + v + y1 + x2 + v + y2
                    s1 = len(x1)
                    s2 = len(x1) + L + len(y1) + len(x2)
                    instances += 1
                    for s in (s1, s2):
                        for i in range(M, L - M + 1):
                            is_crit = ((a + i) % n) in (0, n - q)
                            r_val = rho_free(T, s + i, max_r=n - 1)
                            if is_crit and r_val < n:
                                fails_bijection += 1
                            if (not is_crit) and r_val >= n:
                                fails_bijection += 1
                    hits_a = construction_a_locate(T, n, (s2 + M, s2 + L - M), (s1, s2, L))
                    if not hits_a:
                        fails_recovery += 1
    return instances, fails_bijection, fails_recovery


def run_K4(mutate_shift: bool = False) -> Tuple[int, int, int]:
    """K4: Sturmian standard-word bridge (625 prefixes in {1..5}^4 + Fibonacci s_2..s_12)."""
    checked = 0
    fails_bridge = 0
    fails_fib_ineq = 0
    for d1 in range(1, 6):
        for d2 in range(1, 6):
            for d3 in range(1, 6):
                for d4 in range(1, 6):
                    s_prev, s_cur = b"\x01", b"\x00"
                    for level, d in enumerate((d1, d2, d3, d4), start=1):
                        s_next = s_cur * d + s_prev
                        s_prev, s_cur = s_cur, s_next
                        p_n = len(s_cur)
                        p_prev = len(s_prev)
                        if p_n >= 3:
                            checked += 1
                            rhos = all_rho_periodic(s_cur)
                            crits = [i for i in range(p_n) if rhos[i] == p_n]
                            shift = 1 if mutate_shift else 0
                            c_pn = (p_n - 1 + shift) % p_n
                            c_prev = (p_prev - 1 + shift) % p_n
                            if crits != sorted([c_pn, c_prev]):
                                fails_bridge += 1
                            else:
                                t_pn = (s_cur[(c_pn - 1) % p_n], s_cur[c_pn])
                                t_prev = (s_cur[(c_prev - 1) % p_n], s_cur[c_prev])
                                exp_pn = (0, 1) if level % 2 == 1 else (1, 0)
                                exp_prev = (1, 0) if level % 2 == 1 else (0, 1)
                                if t_pn != exp_pn or t_prev != exp_prev:
                                    fails_bridge += 1
    # Fibonacci standard words s_2..s_12 (p_n = F_4..F_14 = 3..377)
    s_prev, s_cur = b"\x01", b"\x00"
    for level in range(1, 13):
        s_next = s_cur + s_prev
        s_prev, s_cur = s_cur, s_next
        p_n = len(s_cur)
        p_prev = len(s_prev)
        if p_n >= 3:
            checked += 1
            info = is_christoffel_conjugate(tuple(s_cur))
            shift = 1 if mutate_shift else 0
            c_pn = (p_n - 1 + shift) % p_n
            c_prev = (p_prev - 1 + shift) % p_n
            if info is None:
                fails_bridge += 1
            else:
                _, _, q, c0 = info
                c1 = (c0 + p_n - q) % p_n
                if sorted([c0, c1]) != sorted([c_pn, c_prev]):
                    fails_bridge += 1
                if p_n <= 89:
                    rhos = all_rho_periodic(s_cur)
                    crits = [i for i in range(p_n) if rhos[i] == p_n]
                    if crits != sorted([c_pn, c_prev]):
                        fails_bridge += 1
    # Fibonacci prefix-run inequalities for m = 4..30
    F = [0, 1, 1]
    for _ in range(35):
        F.append(F[-1] + F[-2])
    for m in range(4, 31):
        if F[m + 2] - 2 < 3 * F[m - 1] - 1:
            fails_fib_ineq += 1
        if m >= 5 and F[m + 2] - 2 < 2 * F[m - 1] + F[m] - 1:
            fails_fib_ineq += 1
    return checked, fails_bridge, fails_fib_ineq


def run_K5(mutate_drop_type: bool = False) -> Dict:
    """K5: Worked Example 1 (len 30, LZ78) and Worked Example 2 (len 106, Fibonacci shift)."""
    res: Dict = {"fails": 0}

    # --- Worked Example 1 ---
    u = "1100101001011"  # len 13; core v = u[1:12] = 10010100101 (len 11, period 5, root 00101)
    T1_str = "0" + u + "00" + u + "0"  # len 30; T1[0:15] == T1[15:30]
    T1 = bytes(int(ch) for ch in T1_str)
    assert len(T1) == 30
    assert T1[:15] == T1[15:30]
    i1, i2, L = 1, 16, 13
    lz = lz78(T1_str)
    occ1_toks = [(a, b, tok) for a, b, tok in lz if b > i1 and a < i1 + L]
    occ2_toks = [(a, b, tok) for a, b, tok in lz if b > i2 and a < i2 + L]
    shared_toks = set(tok for _, _, tok in occ1_toks) & set(tok for _, _, tok in occ2_toks)
    occ1_cuts = {b - i1 for a, b, _ in occ1_toks if i1 < b < i1 + L}
    occ2_cuts = {b - i2 for a, b, _ in occ2_toks if i2 < b < i2 + L}
    shared_cuts = occ1_cuts & occ2_cuts
    if shared_toks or shared_cuts:
        res["fails"] += 1

    # Construction A at n = 5 inside core interior [4, 9] of u -> [5, 10] and [20, 25] of T1
    anc1 = [(t, (T1[t - 1], T1[t])) for t in range(5, 11) if rho_free(T1, t, max_r=4) >= 5]
    anc2 = [(t, (T1[t - 1], T1[t])) for t in range(20, 26) if rho_free(T1, t, max_r=4) >= 5]
    if mutate_drop_type:
        t_a = [t for t, tp in anc1 if tp == (0, 1)][0]
        t_b = [t for t, tp in anc2 if tp == (1, 0)][0]
        left, right = lce_lr(T1, t_a, t_b)
        if (t_b - t_a) != (i2 - i1) or left + right < 15:
            res["fails"] += 1
        res["mutant_pair"] = (t_a, t_b, t_b - t_a, left, right)
    else:
        hits_a1 = construction_a_locate(T1, 5, (20, 25), (0, 15, 15))
        hits_b1 = construction_b_locate(T1, (0, 15, 15))
        if not hits_a1 or not hits_b1:
            res["fails"] += 1
        res["ex1"] = {
            "T": T1_str, "len": len(T1_str),
            "lz_occ1": occ1_toks, "lz_occ2": occ2_toks,
            "shared_toks": sorted(shared_toks), "shared_cuts": sorted(shared_cuts),
            "anc1_interior": anc1, "anc2_interior": anc2,
            "hits_a": hits_a1, "hits_b": hits_b1,
        }

    # --- Worked Example 2 (#159 Fibonacci shift) ---
    f = fib_word(60)
    assert "11" not in f
    T2_str = f[:53] + "11" + f[2:53]
    T2 = bytes(int(ch) for ch in T2_str)
    assert len(T2) == 106
    assert T2[2:53] == T2[55:106]
    sf1 = s_factorise(f[:53])
    sf2 = s_factorise(f[2:53])
    spans1 = {(a, b) for a, b, _ in sf1 if a >= 2 and b - a >= 2}
    spans2 = {(a + 2, b + 2) for a, b, _ in sf2 if b - a >= 2}
    aligned_multi = spans1 & spans2
    cuts1 = {b for a, b, _ in sf1 if 3 < b < 53}
    cuts2 = {b + 2 for a, b, _ in sf2 if 3 < b + 2 < 53}
    shared_fib_cuts = cuts1 & cuts2
    if aligned_multi or shared_fib_cuts:
        res["fails"] += 1

    hits_a2_8 = construction_a_locate(T2, 8, (55 + 5, 55 + 17 - 5), (2, 55, 51))
    hits_a2_13 = construction_a_locate(T2, 13, (55 + 8, 55 + 30 - 8), (2, 55, 51))
    hits_b2 = construction_b_locate(T2, (2, 55, 51))
    if not hits_a2_8 or not hits_a2_13 or not hits_b2:
        res["fails"] += 1
    res["ex2"] = {
        "len": len(T2_str),
        "sf1_phrases": [(a, b) for a, b, _ in sf1],
        "sf2_phrases_fcoords": [(a + 2, b + 2) for a, b, _ in sf2],
        "aligned_multi": sorted(aligned_multi),
        "shared_cuts_gt3": sorted(shared_fib_cuts),
        "hits_a_n8": hits_a2_8,
        "hits_a_n13": hits_a2_13,
        "hits_b_count": len(hits_b2),
        "hits_b_sample": hits_b2[:4],
    }
    return res


def run_K6() -> Dict:
    """K6: Failure witnesses off the Christoffel family."""
    fails = 0
    # (a) Below-threshold blindness on w_{2,5} = 00101 (n=5, h=2, q=3, M=3, L=6)
    w5 = christoffel_word(5, 2)
    v_below = bytes(w5[(3 + j) % 5] for j in range(6))
    T_below = bytes(v_below[j % 3] for j in range(18))
    assert T_below[3:9] == v_below and T_below[9:15] == v_below
    anc_below = [t for t in range(3, 15) if rho_free(T_below, t, max_r=4) >= 5]
    if anc_below:
        fails += 1

    # (b) All primitive binary Lyndon classes 4 <= n <= 14
    cnt_2crit = 0
    cnt_2crit_nonchrist = 0
    cnt_2crit_rprot_fail = 0
    cnt_multicrit = 0
    cnt_multicrit_rprot_gt_mg = 0
    cnt_multicrit_duptype = 0
    named_witnesses = {}

    for n in range(4, 15):
        for r in binary_lyndon_words(n):
            rb = bytes(r)
            rb3 = rb * 3
            rhos = all_rho_periodic(rb)
            crits = [i for i in range(n) if rhos[i] == n]
            gaps = [(crits[(k + 1) % len(crits)] - crits[k]) % n for k in range(len(crits))]
            mg = max(gaps)
            s = "".join(map(str, r))
            if len(crits) == 2:
                cnt_2crit += 1
                if is_christoffel_conjugate(r) is None:
                    cnt_2crit_nonchrist += 1
                for c in crits:
                    v_m = rb3[n + c - mg : n + c + mg]
                    if rho_free(v_m, mg, max_r=n - 1) < n:
                        cnt_2crit_rprot_fail += 1
                        fails += 1
            else:
                cnt_multicrit += 1
                types = [(r[(c - 1) % n], r[c]) for c in crits]
                if len(set(types)) < len(types):
                    cnt_multicrit_duptype += 1
                r_prots = []
                for c in crits:
                    rp = None
                    for m in range(1, n + 1):
                        v_m = rb3[n + c - m : n + c + m]
                        if rho_free(v_m, m, max_r=n - 1) >= n:
                            rp = m
                            break
                    r_prots.append(rp)
                if max(r_prots) > mg:
                    cnt_multicrit_rprot_gt_mg += 1
                if s in ("001011", "00101101", "00001011"):
                    named_witnesses[s] = {
                        "n": n, "crits": crits, "types": types,
                        "max_gap": mg, "r_prots": r_prots,
                    }
            if s in ("0011", "0000111"):
                named_witnesses[s] = {
                    "n": n, "h": sum(r), "crits": crits, "rhos": rhos, "max_gap": mg,
                }

    if named_witnesses["0000111"]["rhos"][2] != 1 or named_witnesses["0000111"]["crits"] != [0, 4]:
        fails += 1
    if named_witnesses["001011"]["r_prots"] != [4, 4, 4]:
        fails += 1
    if named_witnesses["00001011"]["r_prots"] != [4, 4, 6]:
        fails += 1
    if len(named_witnesses["00101101"]["crits"]) != 4:
        fails += 1

    # (c) Ternary episturmian 0102 and all-distinct 0..k-1 (k=3..8)
    epi_0102 = bytes((0, 1, 0, 2))
    rhos_0102 = all_rho_periodic(epi_0102)
    crits_0102 = [i for i in range(4) if rhos_0102[i] == 4]
    if crits_0102 != [0, 1, 2, 3]:
        fails += 1
    distinct_ok = True
    for k in range(3, 9):
        rk = bytes(range(k))
        rhosk = all_rho_periodic(rk)
        if [i for i in range(k) if rhosk[i] == k] != list(range(k)):
            distinct_ok = False
            fails += 1

    # (d) Square-free ternary word of length 200
    sqf = bytes(ternary_squarefree_prefix(200))
    sqf_anc = [t for t in range(5, 196) if rho_free(sqf, t, max_r=4) >= 5]
    if len(sqf_anc) != 191:
        fails += 1
    sqf_runs = maximal_christoffel_runs(sqf, min_period=3)
    if sqf_runs:
        fails += 1

    return {
        "fails": fails,
        "below_threshold_anchors": len(anc_below),
        "cnt_2crit": cnt_2crit,
        "cnt_2crit_nonchrist": cnt_2crit_nonchrist,
        "cnt_2crit_rprot_fail": cnt_2crit_rprot_fail,
        "cnt_multicrit": cnt_multicrit,
        "cnt_multicrit_duptype": cnt_multicrit_duptype,
        "cnt_multicrit_rprot_gt_mg": cnt_multicrit_rprot_gt_mg,
        "named_witnesses": named_witnesses,
        "crits_0102": crits_0102,
        "distinct_k3_8_all_crit": distinct_ok,
        "sqf_interior_anchors": f"{len(sqf_anc)}/191",
        "sqf_runs": len(sqf_runs),
    }


def main() -> int:
    if "--mutants" in sys.argv:
        print("=== MUTANTS ===")
        c1, m1_a, _ = run_K1(mutate_minus_one=True)
        print(f"m1 (L = n+M-2 in K1a, {c1} classes): fails_a={m1_a} (expected >0; CAUGHT={m1_a > 0})")
        c2, m2_p, _, _ = run_K2(mutate_margin_minus_one=True)
        print(f"m2 (margin M-1 in K2a, {c2} classes): fails_prot={m2_p} (expected >0; CAUGHT={m2_p > 0})")
        c4, m3_b, _ = run_K4(mutate_shift=True)
        print(f"m3 (+1 residue shift in K4, {c4} words): fails_bridge={m3_b} (expected >0; CAUGHT={m3_b > 0})")
        m4 = run_K5(mutate_drop_type=True)
        print(f"m4 (drop transition typing in K5 Ex1): fails={m4['fails']}, pair={m4.get('mutant_pair')} (CAUGHT={m4['fails'] > 0})")
        ok = (m1_a > 0 and m2_p > 0 and m3_b > 0 and m4["fails"] > 0)
        print(f"ALL_MUTANTS_CAUGHT={ok}")
        return 0 if ok else 1

    print("=== FROZEN CHECKS K1-K6 ===")
    c1, f1a, f1b = run_K1()
    print(f"K1 (3<=n<=80, {c1} classes): fails_a={f1a}, fails_b={f1b}")

    c2, f2p, f2s, f2e = run_K2()
    print(f"K2 (3<=n<=80, {c2} classes; exist 3<=n<=40): fails_prot={f2p}, fails_supp={f2s}, fails_exist={f2e}")

    inst3, f3b, f3r = run_K3()
    print(f"K3 (3<=n<=15 adversarial contexts, {inst3} instances): fails_bijection={f3b}, fails_recovery={f3r}")

    c4, f4b, f4i = run_K4()
    print(f"K4 (Sturmian bridge {c4} standard words + Fib ineq m=4..30): fails_bridge={f4b}, fails_fib_ineq={f4i}")

    r5 = run_K5()
    print(f"K5 (Worked Examples 1 & 2): fails={r5['fails']}")
    print(f"  Ex1 T={r5['ex1']['T']} (len {r5['ex1']['len']})")
    print(f"  Ex1 LZ78 occ1={r5['ex1']['lz_occ1']}")
    print(f"  Ex1 LZ78 occ2={r5['ex1']['lz_occ2']}")
    print(f"  Ex1 shared_toks={r5['ex1']['shared_toks']} shared_cuts={r5['ex1']['shared_cuts']}")
    print(f"  Ex1 interior anchors occ1={r5['ex1']['anc1_interior']} occ2={r5['ex1']['anc2_interior']}")
    print(f"  Ex1 Construction A hits={r5['ex1']['hits_a']}")
    print(f"  Ex1 Construction B hits={r5['ex1']['hits_b']}")
    print(f"  Ex2 len={r5['ex2']['len']} aligned_multi={r5['ex2']['aligned_multi']} shared_cuts_gt3={r5['ex2']['shared_cuts_gt3']}")
    print(f"  Ex2 sf1={r5['ex2']['sf1_phrases']}")
    print(f"  Ex2 sf2(f-coords)={r5['ex2']['sf2_phrases_fcoords']}")
    print(f"  Ex2 Construction A (n=8) hits={r5['ex2']['hits_a_n8']}")
    print(f"  Ex2 Construction A (n=13) hits={r5['ex2']['hits_a_n13']}")
    print(f"  Ex2 Construction B hits count={r5['ex2']['hits_b_count']} sample={r5['ex2']['hits_b_sample']}")

    r6 = run_K6()
    print(f"K6 (Off-family failures): fails={r6['fails']}")
    print(f"  (a) below-threshold anchors={r6['below_threshold_anchors']}")
    print(f"  (b) binary Lyndon 4<=n<=14: 2-crit={r6['cnt_2crit']} (non-Christoffel={r6['cnt_2crit_nonchrist']}, r_prot>mg fails={r6['cnt_2crit_rprot_fail']})")
    print(f"      multi-crit={r6['cnt_multicrit']} (duptype={r6['cnt_multicrit_duptype']}, r_prot>mg={r6['cnt_multicrit_rprot_gt_mg']})")
    for k, v in r6["named_witnesses"].items():
        print(f"      witness {k}: {v}")
    print(f"  (c) episturmian 0102 crits={r6['crits_0102']}; distinct k=3..8 all critical={r6['distinct_k3_8_all_crit']}")
    print(f"  (d) square-free len 200: Construction A interior anchors={r6['sqf_interior_anchors']}, Construction B runs={r6['sqf_runs']}")

    total_fails = f1a + f1b + f2p + f2s + f2e + f3b + f3r + f4b + f4i + r5["fails"] + r6["fails"]
    print(f"\nTOTAL_FAILURES={total_fails}")
    return 0 if total_fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
