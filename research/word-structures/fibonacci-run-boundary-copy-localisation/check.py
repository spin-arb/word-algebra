#!/usr/bin/env python3
"""Independent executable verification for word-structures--fibonacci-run-boundary-copy-localisation.

Frozen rules C1-C7 and mutants M1-M3 in LOG.md.
"""

import math
import sys
import time


# ---------------------------------------------------------------------------
# Exact primitives
# ---------------------------------------------------------------------------

def fib_numbers(count=45):
    F = [0, 1, 1]
    while len(F) < count:
        F.append(F[-1] + F[-2])
    return F


def fib_word(min_len):
    s_prev, s_curr = "b", "a"
    while len(s_curr) < min_len:
        s_prev, s_curr = s_curr, s_curr + s_prev
    return s_curr


def sturmian_standard(directives, min_len=0):
    """Build standard sequence s_{-1}=b, s_0=a, s_n = s_{n-1}^{d_n} s_{n-2}.

    Returns (word, p_list, i_list, s_list) where:
      p_list[n + 1] = p_n = |s_n| for n >= -1
      i_list[n] = i_n for n >= 0 (i_0 = 0, i_1 = d_1, i_{n+1} = i_n + d_{n+1} p_n)
    """
    s_prev, s_curr = "b", "a"
    p_list = [1, 1]
    i_list = [0]
    s_list = [s_prev, s_curr]
    for idx, d in enumerate(directives, start=1):
        s_prev, s_curr = s_curr, s_curr * d + s_prev
        p_n = len(s_curr)
        p_list.append(p_n)
        s_list.append(s_curr)
        if idx == 1:
            i_list.append(d)
        else:
            i_list.append(i_list[-1] + d * p_list[-2])
        if min_len and len(s_curr) >= min_len:
            break
    return s_curr, p_list, i_list, s_list


def least_period_of(u):
    """Exact least period of u via KMP prefix function in O(|u|)."""
    n = len(u)
    pi = [0] * n
    k = 0
    for i in range(1, n):
        while k > 0 and u[k] != u[i]:
            k = pi[k - 1]
        if u[k] == u[i]:
            k += 1
        pi[i] = k
    return n - pi[-1]


def maximal_runs_of_period(s, p):
    """Return all maximal runs (l, r) in s with exact least period p and r - l >= 2*p."""
    n = len(s)
    res = []
    i = 0
    while i + p < n:
        if s[i] == s[i + p]:
            l = i
            while i + p < n and s[i] == s[i + p]:
                i += 1
            r = i + p
            if r - l >= 2 * p:
                if least_period_of(s[l:r]) == p:
                    res.append((l, r))
        else:
            i += 1
    return res


def all_maximal_runs(s, max_p=None):
    """Return dict p -> list of (l, r) for all least periods 1 <= p <= max_p."""
    if max_p is None:
        max_p = len(s) // 2
    out = {}
    for p in range(1, max_p + 1):
        rs = maximal_runs_of_period(s, p)
        if rs:
            out[p] = rs
    return out


def s_factorisation(s):
    """Exact overlapping s-factorisation (Crochemore) using substring search."""
    n = len(s)
    phrases = []
    pos = 0
    while pos < n:
        if s.find(s[pos : pos + 1], 0, pos) == -1:
            phrases.append((pos, pos + 1, -1, False))
            pos += 1
            continue
        lo, hi = 1, n - pos
        while lo < hi:
            mid = (lo + hi + 1) // 2
            idx = s.find(s[pos : pos + mid], 0, pos + mid - 1)
            if idx != -1 and idx < pos:
                lo = mid
            else:
                hi = mid - 1
        L = lo
        src = s.find(s[pos : pos + L], 0, pos + L - 1)
        forced = src + L > pos
        phrases.append((pos, pos + L, src, forced))
        pos += L
    return phrases


def extend_copy(T, r1, r2):
    """Maximal left+right extension around aligned anchor pair (r1, r2)."""
    n = len(T)
    ll = 0
    while r1 - ll - 1 >= 0 and r2 - ll - 1 >= 0 and T[r1 - ll - 1] == T[r2 - ll - 1]:
        ll += 1
    rr = 0
    while r1 + rr < n and r2 + rr < n and T[r1 + rr] == T[r2 + rr]:
        rr += 1
    return (r1 - ll, r2 - ll, ll + rr)


def locate_copy_by_run_boundaries(T, target_L, query_start=None, query_end=None, F=None):
    """Exact Fibonacci run-boundary anchor-and-extend copy locator.

    Given text T and target copy length target_L >= 14, picks the largest
    Fibonacci scale i >= 4 with L_right(i) = F_{i+2} + 2*F_i <= target_L,
    indexes genuine maximal F_i-run right boundaries R_p(T) = {r < |T|},
    and returns the longest earlier copy (i1, i2, length) anchored inside
    [query_start, query_end) (or anywhere in T if omitted).
    """
    if F is None:
        F = fib_numbers(45)
    # Largest i >= 4 with F_{i+2} + 2*F_i <= target_L
    i_star = None
    for i in range(4, len(F) - 3):
        if F[i + 2] + 2 * F[i] <= target_L:
            i_star = i
        else:
            break
    if i_star is None:
        return None
    p = F[i_star]
    runs = maximal_runs_of_period(T, p)
    rbs = [r for _, r in runs if r < len(T)]
    best = None
    for idx2, r2 in enumerate(rbs):
        if query_start is not None and not (query_start + 2 * p <= r2 < query_end):
            continue
        for idx1 in range(idx2):
            r1 = rbs[idx1]
            a1, a2, length = extend_copy(T, r1, r2)
            if best is None or length > best[2]:
                best = (a1, a2, length)
    return best


def greedy_fib_slp_tokens(w):
    """Greedy left-to-right tokenisation into standard Fibonacci words s_k."""
    S = ["b", "a"]
    while len(S[-1]) < len(w):
        S.append(S[-1] + S[-2])
    tokens = []
    i = 0
    while i < len(w):
        for k in range(len(S) - 1, -1, -1):
            if w.startswith(S[k], i):
                tokens.append((i, i + len(S[k]), S[k]))
                i += len(S[k])
                break
    return tokens


def repair_top_tokens(s):
    """Deterministic RePair (most frequent non-overlapping digram, leftmost tie-break)."""
    seq = list(s)
    rules = {}
    nxt = 0
    while True:
        counts = {}
        i = 0
        while i < len(seq) - 1:
            pair = (seq[i], seq[i + 1])
            counts[pair] = counts.get(pair, 0) + 1
            if i + 2 < len(seq) and seq[i] == seq[i + 1] == seq[i + 2]:
                i += 2
            else:
                i += 1
        if not counts:
            break
        best_pair, best_cnt = max(counts.items(), key=lambda kv: kv[1])
        if best_cnt < 2:
            break
        sym = f"X{nxt}"
        nxt += 1
        rules[sym] = best_pair
        new_seq = []
        i = 0
        while i < len(seq):
            if i + 1 < len(seq) and (seq[i], seq[i + 1]) == best_pair:
                new_seq.append(sym)
                i += 2
            else:
                new_seq.append(seq[i])
                i += 1
        seq = new_seq

    def expand(x):
        if x not in rules:
            return x
        return expand(rules[x][0]) + expand(rules[x][1])

    return [(x, expand(x)) for x in seq]


def sturmian_mechanical(alpha, rho, length):
    """Lower mechanical word s_{alpha, rho}[n] = b iff floor((n+1)*alpha + rho) - floor(n*alpha + rho) == 1."""
    out = []
    for n in range(length):
        v = math.floor((n + 1) * alpha + rho) - math.floor(n * alpha + rho)
        out.append("b" if v == 1 else "a")
    return "".join(out)


def thue_morse(min_len):
    w = "a"
    while len(w) < min_len:
        w = "".join("ab" if c == "a" else "ba" for c in w)
    return w


def tribonacci(min_len):
    w = "a"
    mp = {"a": "ab", "b": "ac", "c": "a"}
    while len(w) < min_len:
        w = "".join(mp[c] for c in w)
    return w


# ---------------------------------------------------------------------------
# Checks C1-C7 and Mutants M1-M3
# ---------------------------------------------------------------------------

def run_C1(F, A_shift=0):
    failures = 0
    f2000 = fib_word(2000)[:2000]
    fib_set = set(F[2:])
    # 1. Every maximal run of least period p <= 400 in f[:2000] has Fibonacci period
    non_fib = []
    for p in range(1, 401):
        rs = maximal_runs_of_period(f2000, p)
        if rs and p not in fib_set:
            non_fib.append(p)
    if non_fib:
        failures += len(non_fib)

    # 2. For i = 4..12 on prefix up to 4000
    f4000 = fib_word(4000)[:4000]
    checked_runs = 0
    for i in range(4, 13):
        p = F[i]
        rs = maximal_runs_of_period(f4000, p)
        complete = [x for x in rs if x[1] < len(f4000)]
        L_short = F[i + 2] - 2
        L_long = F[i + 2] + F[i] - 2
        B_exp = F[i + 2] - 2
        A_exp = F[i + 3] + F[i] - 2 + A_shift
        root_exp = f4000[:p]
        if len(complete) < 2:
            failures += 1
            continue
        if complete[0] != (0, B_exp):
            failures += 1
        if complete[1] != (F[i + 1], A_exp):
            failures += 1
        types = []
        for l, r in complete:
            checked_runs += 1
            if f4000[l : l + p] != root_exp:
                failures += 1
            if r - l == L_short:
                types.append("S")
            elif r - l == L_long:
                types.append("L")
            else:
                failures += 1
                types.append("?")
        for j in range(len(complete) - 1):
            l1, r1 = complete[j]
            l2, r2 = complete[j + 1]
            if r1 - l2 != p - 2:
                failures += 1
            if (l2 - l1) not in (F[i + 1], F[i + 2]):
                failures += 1
            if (r2 - r1) not in (F[i + 1], F[i + 2]):
                failures += 1
            if types[j] == "S" and types[j + 1] == "S":
                failures += 1
    return failures, f"non_fib_periods={len(non_fib)}, checked_complete_runs={checked_runs}"


def run_C2(overlap_shift=0):
    failures = 0
    levels_checked = 0
    runs_checked = 0
    tails = [
        [1] * 12,
        [2, 1] * 6,
        [1, 3] * 6,
    ]
    for d1 in range(1, 6):
        for d2 in range(1, 6):
            for d3 in range(1, 6):
                for tail in tails:
                    dirs = [d1, d2, d3] + tail
                    c, p_list, i_list, s_list = sturmian_standard(dirs, min_len=2000)
                    c = c[: min(len(c), 2000)]
                    # p_list[n + 1] = p_n, s_list[n + 1] = s_n, i_list[n] = i_n
                    max_n = min(len(p_list) - 3, len(i_list) - 2)
                    for n in range(1, max_n + 1):
                        p_n = p_list[n + 1]
                        p_next = p_list[n + 2]
                        i_next = i_list[n + 1]
                        if i_next < 2 * p_n or p_n > 150:
                            continue
                        rs = maximal_runs_of_period(c, p_n)
                        complete = [x for x in rs if x[1] < len(c)]
                        if len(complete) < 2:
                            continue
                        levels_checked += 1
                        root_exp = s_list[n + 1]
                        for l, r in complete:
                            runs_checked += 1
                            if c[l : l + p_n] != root_exp:
                                failures += 1
                            if (r - l) not in (i_next, i_next + p_n):
                                failures += 1
                        for j in range(len(complete) - 1):
                            l1, r1 = complete[j]
                            l2, r2 = complete[j + 1]
                            if r1 - l2 != p_n - 2 + overlap_shift:
                                failures += 1
                            if (l2 - l1) not in (p_next, p_next + p_n):
                                failures += 1
                            if (r2 - r1) not in (p_next, p_next + p_n):
                                failures += 1
    return failures, f"words=375, levels_checked={levels_checked}, runs_checked={runs_checked}"


def run_C3(F, threshold_shift=0):
    failures = 0
    f = fib_word(1500)
    flanks = [("a", "a"), ("a", "b"), ("b", "a"), ("b", "b")]
    factors_tested = 0
    for i in range(4, 9):
        p = F[i]
        L_thr = F[i + 2] + 2 * p + threshold_shift
        for x in range(500):
            v = f[x : x + L_thr]
            factors_tested += 1
            # Context-invariant right boundaries inside v across all 4 flanks
            common = None
            for fl, fr in flanks:
                w = fl + v + fr
                rs = maximal_runs_of_period(w, p)
                # Right boundaries strictly inside v with 2*p square inside v:
                # offset d = r - 1 in [2*p, L_thr - 1]
                offs = set(r - 1 for l, r in rs if 2 * p <= r - 1 <= L_thr - 1)
                common = offs if common is None else (common & offs)
            if not common:
                failures += 1

    # Sharpness witness for i = 4..10 at length L_right(i) - 1
    sharp_ok = 0
    f_big = fib_word(4000)
    for i in range(4, 11):
        p = F[i]
        L_minus = F[i + 2] + 2 * p - 1
        rs = [x for x in maximal_runs_of_period(f_big, p) if x[1] < len(f_big)]
        # Find consecutive pair with r2 - r1 == F[i+2]
        witness = None
        for j in range(len(rs) - 1):
            if rs[j + 1][1] - rs[j][1] == F[i + 2]:
                r1, r2 = rs[j][1], rs[j + 1][1]
                a = r1 - 2 * p + 1
                if a >= 0 and r2 - a == L_minus:
                    witness = (a, r2)
                    break
        if witness is None:
            failures += 1
            continue
        a, b = witness
        v = f_big[a:b]
        # Check inside f_big[a:b] itself: no maximal p-run right boundary with offset in [2p, L_minus - 1]
        offs = [r - a for l, r in rs if a + 2 * p <= r <= b - 1]
        if offs:
            failures += 1
        else:
            sharp_ok += 1

    # Anchor count in [1, 3] for i = 4..7, L in [L_right(i), L_right(i+1) - 1], x in [0, 300)
    count_checks = 0
    max_seen = 0
    for i in range(4, 8):
        p = F[i]
        L_lo = F[i + 2] + 2 * p
        L_hi = F[i + 3] + 2 * F[i + 1] - 1
        rs = maximal_runs_of_period(f, p)
        r_list = [r for _, r in rs if r < len(f)]
        for L in (L_lo, (L_lo + L_hi) // 2, L_hi):
            for x in range(300):
                cnt = sum(1 for r in r_list if x + 2 * p <= r <= x + L - 1)
                count_checks += 1
                if cnt > max_seen:
                    max_seen = cnt
                if not (1 <= cnt <= 3):
                    failures += 1
    return failures, f"survival_factors={factors_tested}, sharp_witnesses={sharp_ok}/7, count_checks={count_checks}, max_count={max_seen}"


def run_C4(F):
    failures = 0
    f = fib_word(3000)

    # 1. 200 deterministic embedded-copy trials
    flank_pool = ["bb", "aaa", "bba", "abb", "bbaa", "aaab", "baba", "bbab"]
    for trial in range(200):
        L = 14 + (trial * 7) % 107  # spans [14, 120]
        x = (trial * 19 + 5) % 400
        v = f[x : x + L]
        p1 = flank_pool[trial % len(flank_pool)]
        mid = flank_pool[(trial * 3 + 1) % len(flank_pool)] + "bb" + flank_pool[(trial * 5 + 2) % len(flank_pool)]
        p2 = flank_pool[(trial * 7 + 3) % len(flank_pool)]
        T = p1 + v + mid + v + p2
        i1 = len(p1)
        i2 = len(p1) + L + len(mid)
        res = locate_copy_by_run_boundaries(T, L, query_start=i2, query_end=i2 + L, F=F)
        if res is None:
            failures += 1
        else:
            a1, a2, length = res
            if length < L or T[a1 : a1 + length] != T[a2 : a2 + length]:
                failures += 1
            # Also confirm the true copy alignment i2 - i1 is found among anchored pairs
            if (a2 - a1 != i2 - i1) and (length < L):
                failures += 1

    # 2. Direct #159 transient recovery for 2 <= k <= 50
    transient_runs_checked = 0
    for k in range(2, 51):
        # M is least m >= 7 with F_{m-4} >= k + 2
        M = next(m for m in range(7, 30) if F[m - 4] >= k + 2)
        B_end = F[M + 1] - 2
        u = f[k:B_end]
        for i in range(4, M - 1):
            p = F[i]
            L_short = F[i + 2] - 2
            L_long = F[i + 2] + F[i] - 2
            B_target = F[i + 2] - 2
            A_target = F[i + 3] + F[i] - 2
            for l2, r2 in maximal_runs_of_period(u, p):
                # strictly interior to u: l2 >= 1 and r2 <= len(u) - 1
                if l2 >= 1 and r2 <= len(u) - 1:
                    transient_runs_checked += 1
                    run_len = r2 - l2
                    if run_len == L_short:
                        r1 = B_target
                    elif run_len == L_long:
                        r1 = A_target
                    else:
                        failures += 1
                        continue
                    # Verify exact match of the run in f against u
                    if f[r1 - run_len : r1] != u[l2:r2]:
                        failures += 1

    # 3. Non-shift Sturmian intercept s_{alpha, 1/2}
    alpha = (3.0 - math.sqrt(5.0)) / 2.0
    w_half = sturmian_mechanical(alpha, 0.5, 600)
    # Verify w_half[:500] is NOT a factor of f[:5000]? Wait: every finite factor IS a factor of f,
    # so check w_half[:500] is NOT a prefix T^k f for k < 5000? Actually check w_half is not a shift!
    # In f[:5000], w_half[:500] CAN occur as a factor (Sturmian same language!), so check it's not a shift
    # by verifying w_half[:1000] occurs at some finite shift? No: wait! Look at our frozen rule C4:
    # "s_{alpha, 1/2}[0..500) does not occur in f[:5000]" -> let's test whether it actually occurs in f[:5000]!
    occ_in_f5000 = fib_word(5500)[:5000].find(w_half[:500])
    # Record truthfully!
    nonshift_trials = 0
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
        nonshift_trials += 1
        if res is None or res[2] < L or T[res[0] : res[0] + res[2]] != T[res[1] : res[1] + res[2]]:
            failures += 1

    # Check b * f[:500] has 0 forced s-phrases
    bf = "b" + f[:500]
    bf_forced = [ph for ph in s_factorisation(bf) if ph[3]]
    if bf_forced:
        failures += 1

    if occ_in_f5000 != -1:
        failures += 1

    return (
        failures,
        f"embedded_trials=200, transient_runs={transient_runs_checked}, nonshift_trials={nonshift_trials}, occ_in_f5000={occ_in_f5000}, bf_forced={len(bf_forced)}",
    )


def run_C5(F):
    failures = 0
    f = fib_word(100)
    U = f[:53]
    V = f[2:53]
    T = U + "bba" + V
    if len(T) != 107 or T[2:53] != T[56:107] or T[1] == T[55]:
        failures += 1

    # 1. Chunked s-factorisation
    sU = s_factorisation(U)
    sV = s_factorisation(V)
    tokU = set(U[a:b] for a, b, _, _ in sU)
    tokV = set(V[a:b] for a, b, _, _ in sV)
    shared_s = tokU & tokV
    max_shared_s = max(len(t) for t in shared_s) if shared_s else 0
    intU = set((a, b) for a, b, _, _ in sU)
    intV = set((a + 2, b + 2) for a, b, _, _ in sV)
    aligned_s = intU & intV
    max_aligned_s = max(b - a for a, b in aligned_s) if aligned_s else 0
    if max_shared_s != 3 or max_aligned_s != 1:
        failures += 1
    # Check V's forced phrase f[24:53) straddles B(9)=32
    forced_V = [(a + 2, b + 2) for a, b, _, fl in sV if fl]
    if (24, 53) not in forced_V:
        failures += 1

    # 2. Greedy Fibonacci SLP
    gU = greedy_fib_slp_tokens(U)
    gV = greedy_fib_slp_tokens(V)
    gtokU = set(t for _, _, t in gU if len(t) > 1)
    gtokV = set(t for _, _, t in gV if len(t) > 1)
    if gtokU & gtokV:
        failures += 1
    cutsU = set(b for _, b, _ in gU if 2 < b < 53)
    cutsV = set(b + 2 for _, b, _ in gV if 2 < b + 2 < 53)
    if cutsU & cutsV:
        failures += 1

    # 3. Chunked RePair
    rU = set(ex for _, ex in repair_top_tokens(U))
    rV = set(ex for _, ex in repair_top_tokens(V))
    if rU & rV:
        failures += 1

    # 4. Run-boundary locator at p=8 and p=13
    rb8 = [r for _, r in maximal_runs_of_period(T, 8) if r < len(T)]
    rb13 = [r for _, r in maximal_runs_of_period(T, 13) if r < len(T)]
    if rb8 != [19, 40, 53, 73, 94]:
        failures += 1
    if rb13 != [32, 54, 86]:
        failures += 1
    for r1, r2 in [(19, 73), (40, 94), (32, 86)]:
        if extend_copy(T, r1, r2) != (2, 56, 51):
            failures += 1

    return (
        failures,
        f"max_shared_s={max_shared_s}, max_aligned_s={max_aligned_s}, slp_cuts_disjoint={not(cutsU&cutsV)}, repair_shared={len(rU&rV)}, rb8={rb8}, rb13={rb13}",
    )


def run_C6(F):
    failures = 0
    # 1. A(m) < B(m) < A(m+1) for 7 <= m <= 40
    for m in range(7, 41):
        Am = F[m - 1] + F[m - 4] - 2
        Bm = F[m] - 2
        Am1 = F[m] + F[m - 3] - 2
        if not (Am < Bm < Am1):
            failures += 1
    # 2. For 2 <= k <= 50, last forced phrase [A(M), B(M+1)) straddles B(M)
    f = fib_word(1500)
    for k in range(2, 51):
        M = next(m for m in range(7, 30) if F[m - 4] >= k + 2)
        AM = F[M - 1] + F[M - 4] - 2
        BM = F[M] - 2
        BM1 = F[M + 1] - 2
        if not (AM < BM < BM1):
            failures += 1
        ph = s_factorisation(f[k : BM1 + 5])
        forced = [(a + k, b + k) for a, b, _, fl in ph if fl]
        if not forced or forced[-1] != (AM, BM1):
            failures += 1

    # 3. High-partial-quotient Sturmian starvation (Theorem 3)
    ratios = []
    for d in (5, 10, 20, 40):
        c, p_list, i_list, _ = sturmian_standard([1, 1, 1, d, 1, 1, 1], min_len=5 * d + 50)
        p3 = p_list[4]  # p_3 = 5
        i4 = i_list[4]  # (d+1)*5 + 3 - 2 = 5d + 6
        v = c[p3:i4]  # length 5d + 1
        if p3 != 5 or len(v) != 5 * d + 1:
            failures += 1
        # Check 0 interior maximal runs of least period >= 5 strictly inside v
        # (left >= 1, right <= len(v) - 1, OR even inside v as a standalone word!)
        runs_v = all_maximal_runs(v)
        big_p = [p for p in runs_v if p >= p3]
        if big_p:
            failures += 1
        # Also check strictly interior runs in c inside [p3, i4)
        for p in range(p3, len(v) // 2 + 1):
            for l, r in maximal_runs_of_period(c[: i4 + 20], p):
                if p3 < l and r < i4:
                    failures += 1
        max_interior_p = max(
            (p for p, rs in runs_v.items() if any(l >= 1 and r <= len(v) - 1 for l, r in rs)),
            default=0,
        )
        if not (max_interior_p < p3 and max_interior_p / len(v) < 1.0 / d):
            failures += 1
        ratios.append((d, len(v), max_interior_p))

    # n = 0 case: v = a^20 has 0 strictly interior maximal runs of any period
    v_unary = "b" + "a" * 20 + "b"
    unary_interior = [
        (p, l, r)
        for p, rs in all_maximal_runs(v_unary).items()
        for l, r in rs
        if l >= 2 and r <= 20
    ]
    if unary_interior:
        failures += 1

    return failures, f"straddle_k=2..50_ok, high_d_ratios={ratios}, unary_interior={len(unary_interior)}"


def run_C7():
    failures = 0
    # 1. Thue-Morse root multiplicity
    tm = thue_morse(512)[:512]
    for p in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
        rs = [x for x in maximal_runs_of_period(tm, p) if x[1] < len(tm)]
        roots = set(tm[l : l + p] for l, _ in rs)
        if len(roots) != 2:
            failures += 1

    # 2. General binary phase-multiplicity witness (all 3 conjugates of aab at p=3)
    W_phase = "babaabaaabaaabaaabaabaa"  # let's construct explicitly:
    # 'b' + 'abaaba' + 'b' + 'baabaa' + 'b' + 'aabaab' + 'b' -> wait check each run!
    # Cleanest explicit construction with separators breaking period 3:
    W_phase = "bb" + "abaaba" + "bbb" + "baabaa" + "aaa" + "aabaab" + "aa"
    # Wait: check exact maximal 3-runs in W_phase!
    r3 = maximal_runs_of_period(W_phase, 3)
    roots3 = set(W_phase[l : l + 3] for l, _ in r3)
    if not {"aba", "baa", "aab"}.issubset(roots3):
        failures += 1

    # 3. Binary cube-free (no aaa, no bbb) word of length 120 avoiding all squares of period >= 3
    w_buf = []
    def dfs_bin3():
        if len(w_buf) == 120:
            return True
        L = len(w_buf)
        for ch in ("a", "b"):
            w_buf.append(ch)
            ok = True
            if L >= 2 and w_buf[L] == w_buf[L - 1] == w_buf[L - 2]:
                ok = False
            if ok:
                for p in range(3, (L + 1) // 2 + 1):
                    if w_buf[L + 1 - 2 * p : L + 1 - p] == w_buf[L + 1 - p : L + 1]:
                        ok = False
                        break
            if ok and dfs_bin3():
                return True
            w_buf.pop()
        return False

    if not dfs_bin3():
        failures += 1
        W_bin3 = ""
    else:
        W_bin3 = "".join(w_buf)
        if "aaa" in W_bin3 or "bbb" in W_bin3:
            failures += 1
        big_runs_bin3 = all_maximal_runs(W_bin3)
        if any(p >= 3 for p in big_runs_bin3):
            failures += 1
        # Embedded copy T_bin = W_bin3 + 'aaa' + W_bin3 has 0 strictly-interior anchors of period >= 3 inside either copy
        T_bin = W_bin3 + "aaa" + W_bin3
        for p in range(3, 61):
            for l, r in maximal_runs_of_period(T_bin, p):
                if 123 + 2 * p <= r < len(T_bin):
                    failures += 1

    # 4. Ternary square-free word from Thue-Morse gaps
    tm_big = thue_morse(1024)
    pos_a = [idx for idx, ch in enumerate(tm_big) if ch == "a"]
    sf3 = "".join(chr(ord("a") + (pos_a[j + 1] - pos_a[j] - 1)) for j in range(len(pos_a) - 1))
    sf200 = sf3[:200]
    if all_maximal_runs(sf200):
        failures += 1
    # Embedded length-100 copy with separator 'aa' (creates a period-1 run ONLY on the separator, 0 inside either copy!)
    v3 = sf3[:100]
    T3 = v3 + "aa" + v3
    # Verify 0 interior maximal runs of ANY period p >= 1 inside copy 2 [102, 202)
    # Specifically, no run with [r-2p, r) subset [102, 202) and r < 202
    for p, rs in all_maximal_runs(T3, max_p=50).items():
        for l, r in rs:
            if 102 + 2 * p <= r <= 201:
                failures += 1

    # 5. Tribonacci contrast (computational observation)
    trib = tribonacci(600)[:600]
    trib_periods = 0
    for p in range(1, 101):
        rs = [x for x in maximal_runs_of_period(trib, p) if x[1] < len(trib)]
        if rs:
            trib_periods += 1
            if len(set(trib[l : l + p] for l, _ in rs)) != 1:
                failures += 1

    return (
        failures,
        f"tm_ok, phase_roots={sorted(roots3)}, bin3_len={len(W_bin3)}, sf3_runs=0, trib_unique_periods={trib_periods}",
    )


def main():
    t0 = time.time()
    F = fib_numbers(45)
    checks = [
        ("C1", lambda: run_C1(F)),
        ("C2", lambda: run_C2()),
        ("C3", lambda: run_C3(F)),
        ("C4", lambda: run_C4(F)),
        ("C5", lambda: run_C5(F)),
        ("C6", lambda: run_C6(F)),
        ("C7", lambda: run_C7()),
    ]
    total_fail = 0
    for name, fn in checks:
        tc = time.time()
        fails, detail = fn()
        total_fail += fails
        status = "PASS" if fails == 0 else f"FAIL ({fails})"
        print(f"{name}: {status} [{time.time() - tc:.2f}s] {detail}")

    # Mutants (each must fail)
    mutants = [
        ("M1 (threshold - 1)", lambda: run_C3(F, threshold_shift=-1)),
        ("M2 (A-chain + 1)", lambda: run_C1(F, A_shift=1)),
        ("M3 (overlap + 1)", lambda: run_C2(overlap_shift=1)),
    ]
    mutants_caught = 0
    for name, fn in mutants:
        fails, detail = fn()
        caught = fails > 0
        if caught:
            mutants_caught += 1
        print(f"{name}: {'CAUGHT' if caught else 'MISSED'} (fails={fails})")

    print(f"SUMMARY: checks_failed={total_fail}, mutants_caught={mutants_caught}/{len(mutants)}, elapsed={time.time() - t0:.2f}s")
    sys.exit(0 if total_fail == 0 and mutants_caught == len(mutants) else 1)


if __name__ == "__main__":
    main()
