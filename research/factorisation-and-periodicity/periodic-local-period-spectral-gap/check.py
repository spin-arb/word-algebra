#!/usr/bin/env python3
"""
Verification suite K1-K7 + K6b for investigation:
  factorisation-and-periodicity--periodic-local-period-spectral-gap
Frozen rules are in LOG.md (K6b is a labelled post-run-1 extension verifying
the newly proved exact binary Thue-Morse odd-cut theorem).
"""

from itertools import product
from math import gcd, floor, log2, ceil


# ---------- Primitives ----------

def is_primitive(w):
    n = len(w)
    for d in range(1, n // 2 + 1):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def primitive_necklaces(alpha_size, n):
    """Yield one canonical (lex-min) representative per primitive necklace of length n."""
    seen = set()
    for w in product(range(alpha_size), repeat=n):
        if not is_primitive(w):
            continue
        canon = min(w[i:] + w[:i] for i in range(n))
        if canon not in seen:
            seen.add(canon)
            yield canon


def has_periodic_square_w3(w3, n, i, p):
    """True iff W = w^Z has a centred square of half-length p at cut i (using w3 = w*3)."""
    c = n + i
    return w3[c - p:c] == w3[c:c + p]


def periodic_local_period(w, i):
    """Central local period rho(W, i) in W = w^Z."""
    n = len(w)
    w3 = w * 3
    c = n + i
    for p in range(1, n + 1):
        if w3[c - p:c] == w3[c:c + p]:
            return p
    return n


def periodic_all_local_periods(w):
    """Compute [rho(W, i) for i in range(len(w))] using w3 slice comparison."""
    n = len(w)
    w3 = w * 3
    out = []
    for i in range(n):
        c = n + i
        lp = n
        for p in range(1, n):
            if w3[c - p:c] == w3[c:c + p]:
                lp = p
                break
        out.append(lp)
    return out


def finite_least_period(w):
    n = len(w)
    for p in range(1, n + 1):
        if w[p:] == w[:-p]:
            return p
    return n


def finite_central_local_period(w, i):
    """Central local period rho(w, i) with letters outside w free (acow sec. 8.2)."""
    n = len(w)
    for p in range(1, n + 1):
        lo = max(0, p - i)
        hi = min(p, n - i)
        if w[i - p + lo:i - p + hi] == w[i + lo:i + hi]:
            return p
    return n


def christoffel(h, n):
    """Lower Christoffel word w_{h,n}: W[j] = 1 iff (j*h) mod n >= n - h.
    Also handles n=1 with h=0 -> (0,) and h=1 -> (1,)."""
    if n == 1:
        return (h,)
    return tuple(1 if (j * h) % n >= n - h else 0 for j in range(n))


def windowed_anchors(text, r):
    """A_r(T) = {i in [r, |T|-r] : no centred square of half-length <= r at i}."""
    n = len(text)
    out = []
    for i in range(r, n - r + 1):
        found = False
        for p in range(1, r + 1):
            if text[i - p:i] == text[i:i + p]:
                found = True
                break
        if not found:
            out.append(i)
    return out


def lce_lr(text, c1, c2):
    """Maximal left and right match lengths from cuts c1 and c2."""
    n = len(text)
    left = 0
    while c1 - left - 1 >= 0 and c2 - left - 1 >= 0 and text[c1 - left - 1] == text[c2 - left - 1]:
        left += 1
    right = 0
    while c1 + right < n and c2 + right < n and text[c1 + right] == text[c2 + right]:
        right += 1
    return left, right


def s_factorisation(w):
    """Exact Crochemore s-factorisation (overlapping copies), returning list of (start, end)."""
    n = len(w)
    phrases = []
    i = 0
    while i < n:
        best = 0
        for s in range(i):
            l = 0
            while i + l < n and w[s + l] == w[i + l]:
                l += 1
            if l > best:
                best = l
        step = max(1, best)
        phrases.append((i, i + step))
        i += step
    return phrases


def fibonacci_prefix(length):
    a, b = "0", "01"  # 0=a, 1=b
    while len(b) < length:
        a, b = b, b + a
    return tuple(int(c) for c in b[:length])


# ---------- K1: Universal half-period spectral gap & tightness ----------

def check_k1(bound_offset=0, max_ranges=None):
    failures = 0
    necklaces_checked = 0
    cuts_checked = 0
    reduction_instances = 0

    if max_ranges is None:
        max_ranges = [(2, 15), (3, 9), (4, 7)]

    for alpha, max_n in max_ranges:
        for n in range(2, max_n + 1):
            bound = (n - 1) // 2 + bound_offset
            for w in primitive_necklaces(alpha, n):
                necklaces_checked += 1
                w3 = w * 3
                lps = periodic_all_local_periods(w)
                for i in range(n):
                    cuts_checked += 1
                    rho = lps[i]
                    if rho < n and rho > bound:
                        failures += 1
                    for p in range(n // 2 + 1, n):
                        if has_periodic_square_w3(w3, n, i, p):
                            reduction_instances += 1
                            qp = n - p
                            rp = p % qp
                            target = rp if rp > 0 else qp
                            if not (target <= (n - 1) // 2 and has_periodic_square_w3(w3, n, i, target)):
                                failures += 1

    # Tightness family for n = 3..101
    tight_checked = 0
    for n in range(3, 102):
        if n % 2 == 1:
            w = christoffel(2, n)
        elif n == 4:
            w = (0, 0, 0, 1)
        else:
            k = n // 2
            w = (0,) * (k - 2) + (1,) + (0,) * (k - 2) + (1, 1, 0)
        assert len(w) == n
        if not is_primitive(w):
            failures += 1
        lps = periodic_all_local_periods(w)
        noncrit = [p for p in lps if p < n]
        if not noncrit or max(noncrit) != (n - 1) // 2:
            failures += 1
        tight_checked += 1

    return failures, necklaces_checked, cuts_checked, reduction_instances, tight_checked


# ---------- K2: Standard factorisation at cut q & reflection symmetry ----------

def check_k2(cut_shift=0, max_n=150):
    failures = 0
    cases = 0
    for n in range(3, max_n + 1):
        for h in range(1, n):
            if gcd(h, n) != 1:
                continue
            cases += 1
            w = christoffel(h, n)
            q = pow(h, -1, n)
            a = (q * h - 1) // n
            b = h - a
            cut = (q + cut_shift) % n
            left = w[:cut]
            right = w[cut:]
            if left != christoffel(a, q) or right != christoffel(b, n - q):
                failures += 1
            for j in range(n):
                if w[(n - q - 1 - j) % n] != w[j]:
                    failures += 1
    return failures, cases


# ---------- K3: Exact Christoffel non-critical maximum & short-arc bound ----------

def check_k3(cut_shift=0, max_n=150):
    failures = 0
    cases = 0
    for n in range(3, max_n + 1):
        max_over_h = 0
        for h in range(1, n):
            if gcd(h, n) != 1:
                continue
            cases += 1
            w = christoffel(h, n)
            q = pow(h, -1, n)
            m = min(q, n - q)
            M = max(q, n - q)
            lps = periodic_all_local_periods(w)
            crits = [i for i, p in enumerate(lps) if p == n]
            if crits != sorted([0, n - q]):
                failures += 1
            arc1 = list(range(1, n - q))
            arc2 = list(range(n - q + 1, n))
            long_arc = arc1 if len(arc1) >= len(arc2) else arc2
            short_arc = arc2 if len(arc1) >= len(arc2) else arc1
            for i in long_arc:
                if lps[i] > m:
                    failures += 1
            if m >= 2:
                rem = M % m
                for i in short_arc:
                    if lps[i] > rem:
                        failures += 1
            noncrit = [lps[i] for i in range(n) if i not in (0, n - q)]
            mx = max(noncrit)
            if mx != m:
                failures += 1
            if lps[(q + cut_shift) % n] != m:
                failures += 1
            if lps[(n - 2 * q) % n] != m:
                failures += 1
            if mx > max_over_h:
                max_over_h = mx
        expected_max = (n // 2 - 2) if (n >= 6 and n % 4 == 2) else ((n - 1) // 2)
        if max_over_h != expected_max:
            failures += 1
    return failures, cases


# ---------- K4: Dyadic operating window, sharp thresholds & rotation recovery ----------

def check_k4(len_delta=0, max_chris_n=80, univ_ranges=None):
    failures = 0
    christoffel_cases = 0
    r2 = 1 << int(floor(log2(2 - 1)))
    if r2 != 1:
        failures += 1

    for n in range(3, max_chris_n + 1):
        r_star = 1 << int(floor(log2(n - 1)))
        for h in range(1, n):
            if gcd(h, n) != 1:
                continue
            christoffel_cases += 1
            w = christoffel(h, n)
            q = pow(h, -1, n)
            m = min(q, n - q)
            M = max(q, n - q)
            r_dyad = 1 << int(ceil(log2(m))) if m > 1 else 1
            if not (m <= r_dyad <= n - 1 and m <= r_star <= n - 1):
                failures += 1
            crit_res = {0, n - q}
            radii = sorted({m, r_dyad, r_star})
            for r in radii:
                L1 = 2 * r + M - 1 + len_delta
                buf1 = w * ((L1 + n) // n + 2)
                # Compute anchor bitmap on buf1 (exact match to windowed_anchors(buf1[s:s+L1], r))
                is_anc1 = [False] * len(buf1)
                for idx in range(r, len(buf1) - r + 1):
                    found = False
                    for p in range(1, r + 1):
                        if buf1[idx - p:idx] == buf1[idx:idx + p]:
                            found = True
                            break
                    if not found:
                        is_anc1[idx] = True
                if n <= 20:
                    # Direct cross-check against windowed_anchors on shift 0
                    u0 = buf1[0:L1]
                    if windowed_anchors(u0, r) != [t for t in range(r, L1 - r + 1) if is_anc1[t]]:
                        failures += 1
                for s in range(n):
                    anc = [t for t in range(r, L1 - r + 1) if is_anc1[s + t]]
                    expected = [t for t in range(r, L1 - r + 1) if (s + t) % n in crit_res]
                    if anc != expected or len(anc) == 0:
                        failures += 1
                if len_delta == 0:
                    L_short = L1 - 1
                    saw_empty = False
                    for s in range(n):
                        if not any(is_anc1[s + t] for t in range(r, L_short - r + 1)):
                            saw_empty = True
                            break
                    if not saw_empty:
                        failures += 1

                L3 = 2 * r + 2 * n - m - 1 + len_delta
                buf3 = w * ((L3 + n) // n + 2)
                is_anc3 = [False] * len(buf3)
                for idx in range(r, len(buf3) - r + 1):
                    found = False
                    for p in range(1, r + 1):
                        if buf3[idx - p:idx] == buf3[idx:idx + p]:
                            found = True
                            break
                    if not found:
                        is_anc3[idx] = True
                for s in range(n):
                    anc = [t for t in range(r, L3 - r + 1) if is_anc3[s + t]]
                    if len(anc) < 3:
                        failures += 1
                        continue
                    c1, c2, c3 = anc[0], anc[1], anc[2]
                    rec_n = c3 - c1
                    if buf3[s + c1] == 0 and buf3[s + c2] == 1:
                        rec_nq = c2 - c1
                        rec_q = c3 - c2
                    elif buf3[s + c1] == 1 and buf3[s + c2] == 0:
                        rec_q = c2 - c1
                        rec_nq = c3 - c2
                    else:
                        failures += 1
                        continue
                    rec_h = pow(rec_q, -1, rec_n)
                    if (rec_n, rec_q, rec_nq, rec_h) != (n, q, n - q, h):
                        failures += 1
                if len_delta == 0:
                    saw_le2 = False
                    for s in range(n):
                        cnt = sum(1 for t in range(r, L3 - 1 - r + 1) if is_anc3[s + t])
                        if cnt <= 2:
                            saw_le2 = True
                            break
                    if not saw_le2:
                        failures += 1

    univ_checked = 0
    if univ_ranges is None:
        univ_ranges = [(2, 13), (3, 8)]
    for alpha, max_n in univ_ranges:
        for n in range(2, max_n + 1):
            r_star = 1 << int(floor(log2(n - 1)))
            for w in primitive_necklaces(alpha, n):
                univ_checked += 1
                lps = periodic_all_local_periods(w)
                crits = {i for i, p in enumerate(lps) if p == n}
                noncrit = [p for p in lps if p < n]
                rho_max = max(noncrit) if noncrit else 0
                if not (max(1, rho_max) <= r_star <= n - 1):
                    failures += 1
                L = 2 * r_star + n
                u = (w * (L // n + 2))[:L]
                anc = windowed_anchors(u, r_star)
                expected = [t for t in range(r_star, L - r_star + 1) if t % n in crits]
                if anc != expected:
                    failures += 1

    return failures, christoffel_cases, univ_checked


# ---------- K5: Small cross-phrase worked examples ----------

def check_k5():
    failures = 0
    info = {}

    # Example A: Christoffel w_{3,8} = 00100101, u = w_{3,8}^2 (len 16)
    # Fixed prefix "10", separator "111", trailing "0" so:
    # - greedy codebook parse places disjoint interior boundaries in Occ 1 (p1=2) and Occ 2 (p2=21),
    # - exact maximal LCE copy is [2, 18) = [21, 37) of length 16.
    w38 = christoffel(3, 8)
    u = w38 * 2  # length 16
    T_str = "10" + "0010010100100101" + "111" + "0010010100100101" + "0"
    T = tuple(int(c) for c in T_str)
    p1, p2, L = 2, 21, 16
    if T[p1:p1 + L] != u or T[p2:p2 + L] != u:
        failures += 1

    codebook = ["001", "010", "100", "101", "111", "0", "1"]
    def greedy_parse(s, cb):
        out = []
        i = 0
        while i < len(s):
            for tok in cb:
                if s.startswith(tok, i):
                    out.append((i, i + len(tok), tok))
                    i += len(tok)
                    break
        return out

    toks = greedy_parse(T_str, codebook)
    b1 = {a - p1 for (a, b, _) in toks if p1 < a < p1 + L}
    b2 = {a - p2 for (a, b, _) in toks if p2 < a < p2 + L}
    tok1_rel = {(a - p1, b - p1, t) for (a, b, t) in toks if a >= p1 and b <= p1 + L}
    tok2_rel = {(a - p2, b - p2, t) for (a, b, t) in toks if a >= p2 and b <= p2 + L}
    aligned_whole_tokens = tok1_rel & tok2_rel
    if len(b1 & b2) != 0 or len(aligned_whole_tokens) != 0:
        failures += 1

    # Parameter-free dyadic anchor locator at r = 4 on T
    anc4 = windowed_anchors(T, 4)
    anc_occ1 = [c for c in anc4 if p1 + 4 <= c <= p1 + L - 4]
    anc_occ2 = [c for c in anc4 if p2 + 4 <= c <= p2 + L - 4]
    rel1 = [c - p1 for c in anc_occ1]
    rel2 = [c - p2 for c in anc_occ2]
    if rel1 != rel2 or rel1 != [5, 8]:
        failures += 1
    c1, c2 = anc_occ1[0], anc_occ2[0]
    if T[c1] != T[c2]:
        failures += 1
    left, right = lce_lr(T, c1, c2)
    rec_start1, rec_end1 = c1 - left, c1 + right
    rec_start2, rec_end2 = c2 - left, c2 + right
    if (rec_start1, rec_end1) != (p1, p1 + L) or (rec_start2, rec_end2) != (p2, p2 + L):
        failures += 1

    info["exA"] = {
        "T": T_str,
        "len_T": len(T_str),
        "p1": p1,
        "p2": p2,
        "L": L,
        "toks": toks,
        "b1": sorted(b1),
        "b2": sorted(b2),
        "aligned_whole_tokens": sorted(aligned_whole_tokens),
        "anc4_all": anc4,
        "anc_occ1": anc_occ1,
        "anc_occ2": anc_occ2,
        "rel_offsets": rel1,
        "recovered_occ1": (rec_start1, rec_end1),
        "recovered_occ2": (rec_start2, rec_end2),
        "recovered_len": rec_end1 - rec_start1,
    }

    # Example B: Fibonacci shift T^7 f vs f (#159 worked example: k=7, M=11, B(12)=142)
    fib = fibonacci_prefix(200)
    k = 7
    f_pref = fib[:160]
    tk_pref = fib[k:160]
    sf_f = s_factorisation(f_pref)
    sf_tk = s_factorisation(tk_pref)
    f_bounds = sorted({a for (a, b) in sf_f if 24 <= a <= 142})
    tk_bounds = sorted({a + k for (a, b) in sf_tk if 24 <= a + k <= 142})
    if set(b for b in f_bounds if 24 < b < 142) & set(b for b in tk_bounds if 24 < b < 142):
        failures += 1
    f_phrases_in = {(a, b) for (a, b) in sf_f if 24 <= a and b <= 142}
    tk_phrases_in = {(a + k, b + k) for (a, b) in sf_tk if 24 <= a + k and b + k <= 142}
    if f_phrases_in & tk_phrases_in:
        failures += 1

    fib_anc = {}
    # Use separator (1, 1, 1, 0) where fib[6]=1 != 0 so LCE starts at exact k=7
    sep = (1, 1, 1, 0)
    sep_pos = len(f_pref) + len(sep)
    comb = f_pref + sep + tk_pref
    for r in (4, 8, 16):
        af = [c for c in windowed_anchors(f_pref, r) if 24 + r <= c <= 142 - r]
        atk = [c + k for c in windowed_anchors(tk_pref, r) if 24 + r <= c + k <= 142 - r]
        if af != atk or len(af) == 0:
            failures += 1
        c1 = af[0]
        c2 = sep_pos + (af[0] - k)
        l, rg = lce_lr(comb, c1, c2)
        if (c1 - l, c1 + rg) != (k, 160):
            failures += 1
        fib_anc[r] = {"count": len(af), "first_5": af[:5], "lce_span_f": (c1 - l, c1 + rg)}

    info["exB"] = {
        "k": k,
        "f_bounds_24_142": f_bounds,
        "tk_bounds_24_142": tk_bounds,
        "dyadic_anchors": fib_anc,
    }
    return failures, info


# ---------- K6 & K6b: Exact failure modes O1, O2, O3 + Thue-Morse odd-cut theorem ----------

def check_k6():
    failures = 0
    stats = {}

    # O1: Finite-word truncation w_p = 0^{p-1} 1 0^{p-2} has least period p and rho(w_p, p) = p - 1
    for p in range(4, 61):
        w = (0,) * (p - 1) + (1,) + (0,) * (p - 2)
        lp = finite_least_period(w)
        rho = finite_central_local_period(w, p)
        if lp != p or rho != p - 1:
            failures += 1
    stats["O1_checked_range"] = "4..60"

    # O2: Binary off-Christoffel critical-cut density and single-bit collision; ternary all-critical
    bin_max_crit = {}
    first_bin_collision = None
    for n in range(3, 16):
        best_c = 0
        best_w = None
        for w in primitive_necklaces(2, n):
            lps = periodic_all_local_periods(w)
            crits = [i for i, p in enumerate(lps) if p == n]
            if len(crits) > best_c:
                best_c = len(crits)
                best_w = "".join(map(str, w))
            if first_bin_collision is None and len(crits) >= 3:
                letters = [w[i] for i in crits]
                if len(letters) > len(set(letters)):
                    first_bin_collision = (n, "".join(map(str, w)), crits, letters)
        bin_max_crit[n] = (best_c, best_w)
    stats["O2_bin_max_crit"] = bin_max_crit
    stats["O2_first_bin_collision"] = first_bin_collision
    if first_bin_collision is None or first_bin_collision[0] != 6:
        failures += 1

    w0102 = (0, 1, 0, 2)
    if periodic_all_local_periods(w0102) != [4, 4, 4, 4]:
        failures += 1
    tern_all_crit = {}
    for n in range(3, 10):
        cnt = 0
        ex = None
        for w in primitive_necklaces(3, n):
            if len(set(w)) < 3:
                continue
            if all(p == n for p in periodic_all_local_periods(w)):
                cnt += 1
                if ex is None:
                    ex = "".join(map(str, w))
        tern_all_crit[n] = (cnt, ex)
    stats["O2_tern_all_crit"] = tern_all_crit

    # O3: Ternary square-free & binary Thue-Morse
    tm_bin = tuple(bin(i).count("1") % 2 for i in range(4096))
    ones = [i for i, b in enumerate(tm_bin) if b == 1]
    tm_sqfree = tuple(ones[j + 1] - ones[j] - 1 for j in range(len(ones) - 1))[:2000]
    if len(tm_sqfree) != 2000:
        failures += 1
    sqfree_densities = {}
    for r in (1, 2, 4, 8, 16, 32):
        anc = windowed_anchors(tm_sqfree, r)
        total = len(tm_sqfree) - 2 * r + 1
        sqfree_densities[r] = (len(anc), total)
        if len(anc) != total:
            failures += 1
    stats["O3_sqfree_densities"] = sqfree_densities

    tm_bin_densities = {}
    for r in (1, 2, 4, 8, 16, 32, 64):
        anc = windowed_anchors(tm_bin, r)
        total = len(tm_bin) - 2 * r + 1
        tm_bin_densities[r] = (len(anc), total, round(len(anc) / total, 6))
    stats["O3_tm_bin_densities"] = tm_bin_densities

    # K6b (post-run-1 extension): Exact binary Thue-Morse odd-cut theorem
    k6b_failures = 0
    for r in (2, 4, 8, 16, 32, 64, 128):
        anc = windowed_anchors(tm_bin, r)
        expected_odd = [i for i in range(r, len(tm_bin) - r + 1) if i % 2 == 1]
        if anc != expected_odd:
            k6b_failures += 1
    # Also verify every even cut 2 <= 2k <= 4094 has a centred square of half-length 1 or 2
    for i in range(2, 4095, 2):
        if not (tm_bin[i - 1:i] == tm_bin[i:i + 1] or tm_bin[i - 2:i] == tm_bin[i:i + 2]):
            k6b_failures += 1
    stats["K6b_thue_morse_odd_cut_failures"] = k6b_failures

    return failures, k6b_failures, stats


# ---------- K7: Mutant tests ----------

def check_k7():
    # Run mutants on bounded slices so K7 executes in <1s while testing every mutant class
    m1_fail, *_ = check_k1(bound_offset=-1, max_ranges=[(2, 10), (3, 6)])
    m2_fail, _ = check_k3(cut_shift=1, max_n=40)
    m3_fail, _, _ = check_k4(len_delta=-1, max_chris_n=25, univ_ranges=[(2, 8)])
    caught = (m1_fail > 0) and (m2_fail > 0) and (m3_fail > 0)
    return (0 if caught else 1), (m1_fail, m2_fail, m3_fail)


if __name__ == "__main__":
    f1, nc1, cc1, red1, tc1 = check_k1()
    print(f"K1: failures={f1} necklaces={nc1} cuts={cc1} reduction_instances={red1} tightness_n={tc1}")

    f2, c2 = check_k2()
    print(f"K2: failures={f2} christoffel_cases={c2}")

    f3, c3 = check_k3()
    print(f"K3: failures={f3} christoffel_cases={c3}")

    f4, cc4, uc4 = check_k4()
    print(f"K4: failures={f4} christoffel_cases={cc4} universal_necklaces={uc4}")

    f5, info5 = check_k5()
    print(f"K5: failures={f5}")
    print("  ExA:", info5["exA"])
    print("  ExB:", info5["exB"])

    f6, f6b, stats6 = check_k6()
    print(f"K6: failures={f6} K6b_failures={f6b}")
    for k, v in stats6.items():
        print(f"  {k}: {v}")

    f7, muts = check_k7()
    print(f"K7: failures={f7} mutant_failures={muts}")

    total_fail = f1 + f2 + f3 + f4 + f5 + f6 + f6b + f7
    print(f"TOTAL_FAILURES={total_fail}")
    raise SystemExit(0 if total_fail == 0 else 1)
