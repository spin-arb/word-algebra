#!/usr/bin/env python3
"""
Verification and exploration script for word-structures--sturmian-shift-copy-synchronisation.
Implements frozen checks K1-K6 from LOG.md.
Uses sam.c (compiled into a temporary directory) for fast linear-time s-factorisation,
cross-checked against quadratic brute force in K3.
"""

from collections import Counter, defaultdict
import ctypes
import itertools
import os
import random
import subprocess
import tempfile
import time


# ---------------------------------------------------------------------------
# 0. Compile sam.c into a temp shared library
# ---------------------------------------------------------------------------

_TMPDIR = tempfile.TemporaryDirectory()
_SAM_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sam.c")
_SAM_SO = os.path.join(_TMPDIR.name, "sam.so")
subprocess.check_call(["gcc", "-O3", "-shared", "-fPIC", _SAM_SRC, "-o", _SAM_SO])
_LIB = ctypes.CDLL(_SAM_SO)
_LIB.s_factorise_c.argtypes = [
    ctypes.c_char_p,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.POINTER(ctypes.c_int),
    ctypes.POINTER(ctypes.c_int),
    ctypes.POINTER(ctypes.c_int),
]
_LIB.s_factorise_c.restype = ctypes.c_int


def s_factorise_sam(w, non_overlapping=False):
    """Return list of (start, end, forced_bool) via compiled C suffix automaton."""
    n = len(w)
    if n == 0:
        return []
    wb = w.encode("ascii")
    starts = (ctypes.c_int * n)()
    ends = (ctypes.c_int * n)()
    forced = (ctypes.c_int * n)()
    cnt = _LIB.s_factorise_c(wb, n, 1 if non_overlapping else 0, starts, ends, forced)
    if cnt < 0:
        raise RuntimeError(f"s_factorise_c failed with {cnt}")
    return [(starts[i], ends[i], bool(forced[i])) for i in range(cnt)]


def s_factorise_bruteforce(w, non_overlapping=False):
    """Direct definition-based s-factoriser for cross-checking."""
    n = len(w)
    phrases = []
    pos = 0
    while pos < n:
        best = 0
        for L in range(1, n - pos + 1):
            sub = w[pos:pos + L]
            limit = pos if non_overlapping else pos + L - 1
            idx = w.find(sub, 0, limit)
            if idx != -1 and idx < pos:
                best = L
            else:
                break
        if best == 0:
            phrases.append((pos, pos + 1, False))
            pos += 1
        else:
            no_idx = w.find(w[pos:pos + best], 0, pos)
            forced = (no_idx == -1)
            phrases.append((pos, pos + best, forced))
            pos += best
    return phrases


# ---------------------------------------------------------------------------
# 1. Sturmian words and prefix least periods
# ---------------------------------------------------------------------------

def build_sturmian(directive, min_len):
    """Build standard sequence s_{-1}=b, s_0=a, s_n = s_{n-1}^{d_n} s_{n-2}.
    Returns (word_prefix, p_list, i_list, d_list).
    """
    s_prev2 = "b"
    s_prev1 = "a"
    p = [1]
    i_arr = [None]
    d_used = [None]
    idx = 0
    while len(s_prev1) < min_len or len(p) < 6:
        d = directive[idx] if idx < len(directive) else directive[-1]
        idx += 1
        d_used.append(d)
        s_curr = s_prev1 * d + s_prev2
        p_curr = len(s_curr)
        p.append(p_curr)
        i_arr.append(p_curr + p[-2] - 2)
        s_prev2, s_prev1 = s_prev1, s_curr
    return s_prev1[:min_len], p, i_arr, d_used


def kmp_prefix_function(w):
    """Return pi array: least period of w[:N] is N - pi[N-1] for all 1 <= N <= len(w)."""
    n = len(w)
    pi = [0] * n
    k = 0
    for j in range(1, n):
        while k > 0 and w[k] != w[j]:
            k = pi[k - 1]
        if w[k] == w[j]:
            k += 1
        pi[j] = k
    return pi


def least_period(w):
    if not w:
        return 0
    pi = kmp_prefix_function(w)
    return len(w) - pi[-1]


# ---------------------------------------------------------------------------
# 2. Maximal runs enumerator & run-break copy locator
# ---------------------------------------------------------------------------

def maximal_runs(w):
    """Find all maximal runs (a, b, p) in w:
    b - a >= 2*p, p is the LEAST period of w[a:b],
    a == 0 or w[a-1] != w[a-1+p], and b == len(w) or w[b] != w[b-p].
    """
    n = len(w)
    runs = []
    seen = set()
    for p in range(1, n // 2 + 1):
        i = 0
        while i < n - p:
            if w[i] == w[i + p]:
                a = i
                while i < n - p and w[i] == w[i + p]:
                    i += 1
                b = i + p
                if b - a >= 2 * p:
                    if least_period(w[a:b]) == p:
                        key = (a, b, p)
                        if key not in seen:
                            seen.add(key)
                            runs.append(key)
            else:
                i += 1
    runs.sort()
    return runs


def anchor_and_extend_runs(T, min_period=1):
    """Match same-period left-broken or right-broken maximal runs in T and extend left/right."""
    n = len(T)
    runs = maximal_runs(T)
    left_by_p = defaultdict(list)
    right_by_p = defaultdict(list)
    for a, b, p in runs:
        if p < min_period:
            continue
        if a > 0:
            left_by_p[p].append((a, b))
        if b < n:
            right_by_p[p].append((a, b))

    copies = defaultdict(list)
    seen_pairs = set()

    def try_anchor(pos1, pos2, tag):
        if pos1 >= pos2:
            return
        l = 0
        while pos1 - l - 1 >= 0 and T[pos1 - l - 1] == T[pos2 - l - 1]:
            l += 1
        r = 0
        while pos2 + r < n and T[pos1 + r] == T[pos2 + r]:
            r += 1
        y = pos1 - l
        x = pos2 - l
        L = l + r
        if L > 0:
            copies[(y, x, L)].append(tag)

    for p, lst in left_by_p.items():
        m = len(lst)
        for i in range(m):
            a1, _ = lst[i]
            for j in range(i + 1, m):
                a2, _ = lst[j]
                if (a1, a2) not in seen_pairs:
                    seen_pairs.add((a1, a2))
                    try_anchor(a1, a2, ("L", p, a1, a2))

    for p, lst in right_by_p.items():
        m = len(lst)
        for i in range(m):
            _, b1 = lst[i]
            for j in range(i + 1, m):
                _, b2 = lst[j]
                if (b1, b2) not in seen_pairs:
                    seen_pairs.add((b1, b2))
                    try_anchor(b1, b2, ("R", p, b1, b2))

    return copies, runs


# ---------------------------------------------------------------------------
# 3. Greedy Re-Pair straight-line grammar parser
# ---------------------------------------------------------------------------

def repair_grammar(w):
    seq = list(w)
    rules = {}
    nxt_id = 0
    while True:
        counts = Counter()
        first_pos = {}
        i = 0
        while i < len(seq) - 1:
            pair = (seq[i], seq[i + 1])
            counts[pair] += 1
            if pair not in first_pos:
                first_pos[pair] = i
            if i + 2 < len(seq) and seq[i] == seq[i + 1] == seq[i + 2]:
                i += 2
            else:
                i += 1
        if not counts:
            break
        best_pair, best_cnt = max(counts.items(), key=lambda kv: (kv[1], -first_pos[kv[0]]))
        if best_cnt < 2:
            break
        sym = f"X{nxt_id}"
        nxt_id += 1
        rules[sym] = best_pair
        new_seq = []
        i = 0
        while i < len(seq):
            if i < len(seq) - 1 and (seq[i], seq[i + 1]) == best_pair:
                new_seq.append(sym)
                i += 2
            else:
                new_seq.append(seq[i])
                i += 1
        seq = new_seq

    lengths = {}
    def sym_len(s):
        if s not in rules:
            return 1
        if s not in lengths:
            a, b = rules[s]
            lengths[s] = sym_len(a) + sym_len(b)
        return lengths[s]

    spans = []
    pos = 0
    for s in seq:
        L = sym_len(s)
        spans.append((pos, pos + L, s))
        pos += L
    return seq, rules, spans


def all_grammar_node_spans(seq, rules):
    nodes = []
    def expand(s, pos):
        if s not in rules:
            nodes.append((pos, pos + 1, s))
            return pos + 1
        a, b = rules[s]
        mid = expand(a, pos)
        end = expand(b, mid)
        nodes.append((pos, end, s))
        return end
    pos = 0
    for s in seq:
        pos = expand(s, pos)
    return nodes


# ---------------------------------------------------------------------------
# K1: General Lemma P'
# ---------------------------------------------------------------------------

def run_K1():
    t0 = time.time()
    failures = 0
    checked_N = 0
    checked_dirs = 0
    for pref in itertools.product([1, 2, 3, 4], repeat=5):
        checked_dirs += 1
        directive = list(pref) + [1]
        c, p, i_arr, d_used = build_sturmian(directive, 520)
        pi = kmp_prefix_function(c[:500])
        for n in range(1, len(p) - 1):
            if i_arr[n + 1] > 500:
                break
            for N in range(i_arr[n] + 1, i_arr[n + 1] + 1):
                checked_N += 1
                lp = N - pi[N - 1]
                if lp != p[n]:
                    failures += 1
                    if failures <= 5:
                        print(f"K1 FAIL: pref={pref} n={n} N={N} lp={lp} expected={p[n]}")
    print(f"K1 (General Lemma P'): dirs={checked_dirs}, N_checked={checked_N}, failures={failures}, time={time.time()-t0:.2f}s", flush=True)
    return failures


# ---------------------------------------------------------------------------
# K2: General Lemma P
# ---------------------------------------------------------------------------

def run_K2():
    t0 = time.time()
    failures = 0
    checked_cases = 0
    for pref in itertools.product([1, 2, 3, 4], repeat=5):
        directive = list(pref) + [1]
        c, p, i_arr, d_used = build_sturmian(directive, 2100)
        for n in range(1, len(p) - 1):
            if p[n + 1] + p[n] > 2000:
                break
            checked_cases += 1
            w = c[:p[n] - 1]
            expected = [r * p[n] for r in range(1, d_used[n + 1] + 1)]
            found = []
            start = 1
            while start < p[n + 1]:
                idx = c.find(w, start, p[n + 1] + len(w) - 1)
                if idx == -1 or idx >= p[n + 1]:
                    break
                found.append(idx)
                start = idx + 1
            if found != expected:
                failures += 1
                if failures <= 5:
                    print(f"K2 FAIL: pref={pref} n={n} found={found} expected={expected}")
    print(f"K2 (General Lemma P): cases={checked_cases}, failures={failures}, time={time.time()-t0:.2f}s", flush=True)
    return failures


# ---------------------------------------------------------------------------
# K3: General Sturmian Shift Synchronisation + Brute-Force Cross-Check
# ---------------------------------------------------------------------------

def run_K3():
    t0 = time.time()
    bf_failures = 0
    bf_cases = 0
    for directive in [[1], [2, 1], [1, 2, 1, 2], [3, 2, 1], [1, 3, 2, 1]]:
        c, p, i_arr, d_used = build_sturmian(directive, 500)
        for k in range(26):
            u = c[k:k + 400]
            for no in (False, True):
                bf_cases += 1
                p_sam = s_factorise_sam(u, non_overlapping=no)
                p_bf = s_factorise_bruteforce(u, non_overlapping=no)
                if p_sam != p_bf:
                    bf_failures += 1
                    print(f"K3 BF FAIL: dir={directive} k={k} no={no}")

    directives = [
        [1],
        [2, 1],
        [3, 1],
        [4, 1],
        [5, 1],
        [1, 2, 1],
        [1, 3, 1],
        [2, 2, 1],
        [1, 1, 2, 1],
        [1, 1, 3, 1],
        [2, 2],
        [3, 3],
        [1, 2],
        [2, 1, 2, 1],
        [1, 3, 1, 3],
        [3, 1, 2, 1],
        [1, 1, 2, 1, 1, 2],
        [1, 2, 3, 1, 2, 3],
        [3, 1, 4, 1, 5, 1, 2],
        [4, 2, 1, 3, 2, 1, 4],
        [2, 3, 1, 4, 2, 1],
        [1, 1, 1, 2, 1, 1, 1, 2],
        [5, 2, 1, 1, 3, 1],
        [2, 1, 1, 4, 1, 1, 2],
        [1, 4, 1, 1, 2, 3],
    ]
    assert len(directives) == 25

    sync_failures = 0
    no_failures = 0
    total_shifts = 0
    tight_hits = 0
    d_ge2_level_m0_hits = 0

    for d_seq in directives:
        p_tmp = [1]
        i_tmp = [None]
        d_tmp = [None]
        idx = 0
        while True:
            d = d_seq[idx] if idx < len(d_seq) else d_seq[-1]
            idx += 1
            d_tmp.append(d)
            p_curr = d * p_tmp[-1] + (p_tmp[-2] if len(p_tmp) >= 2 else 1)
            p_tmp.append(p_curr)
            i_tmp.append(p_curr + p_tmp[-2] - 2)
            m0_500 = next((m for m in range(3, len(p_tmp)) if p_tmp[m - 2] >= 502), None)
            if m0_500 is not None and len(p_tmp) > m0_500 + 3:
                break
        M_500 = m0_500 if d_tmp[m0_500 + 1] >= 2 else m0_500 + 1
        need_len = i_tmp[M_500 + 2] + 10
        c, p, i_arr, d_used = build_sturmian(d_seq, need_len)

        for k in range(501):
            total_shifts += 1
            m0 = next(m for m in range(3, len(p)) if p[m - 2] >= k + 2)
            M_bound = m0 if d_used[m0 + 1] >= 2 else m0 + 1
            end_c = min(len(c), i_arr[min(M_bound + 2, len(i_arr) - 1)] + 5)
            u = c[k:end_c]
            phrases = s_factorise_sam(u, non_overlapping=False)
            c_phrases = [(a + k, b + k, forced) for a, b, forced in phrases]
            complete = [ph for ph in c_phrases if ph[1] < end_c]

            m_star = None
            hit_idx = None
            for m in range(2, len(p) - 1):
                if p[m] < k + 2:
                    continue
                lo_w = k + p[m]
                hi_w = p[m + 1] - 2
                for pidx, (a, b, forced) in enumerate(complete):
                    if lo_w <= a <= hi_w:
                        m_star = m
                        hit_idx = pidx
                        break
                if m_star is not None:
                    break

            if m_star is None or m_star > M_bound:
                sync_failures += 1
                if sync_failures <= 5:
                    print(f"K3 FAIL bound: dir={d_seq} k={k} m0={m0} M_bound={M_bound} m_star={m_star}")
                continue
            if m_star == M_bound:
                tight_hits += 1
                if d_used[m0 + 1] >= 2:
                    d_ge2_level_m0_hits += 1

            if complete[hit_idx][1] != i_arr[m_star + 1]:
                sync_failures += 1
                if sync_failures <= 5:
                    print(f"K3 FAIL end: dir={d_seq} k={k} m_star={m_star} got={complete[hit_idx]} expected_end={i_arr[m_star+1]}")
                continue

            n_cur = m_star + 1
            for a, b, forced in complete[hit_idx + 1:]:
                if n_cur + 1 >= len(i_arr):
                    break
                exp_forced = (d_used[n_cur + 1] >= 2)
                if (a, b, forced) != (i_arr[n_cur], i_arr[n_cur + 1], exp_forced):
                    sync_failures += 1
                    if sync_failures <= 5:
                        print(f"K3 FAIL tail: dir={d_seq} k={k} n={n_cur} got={(a,b,forced)} exp={(i_arr[n_cur], i_arr[n_cur+1], exp_forced)}")
                    break
                n_cur += 1

            if k <= 40:
                no_phrases = s_factorise_sam(u, non_overlapping=True)
                no_c = [(a + k, b + k) for a, b, _ in no_phrases if b + k < end_c]
                sync_pt = i_arr[m_star + 1]
                start_no = next((idx for idx, (a, b) in enumerate(no_c) if a == sync_pt), None)
                if start_no is None:
                    if m_star + 2 < len(i_arr) and i_arr[m_star + 2] < end_c:
                        no_failures += 1
                        if no_failures <= 5:
                            print(f"K3 NO FAIL missing sync_pt: dir={d_seq} k={k} sync_pt={sync_pt}")
                else:
                    idx_no = start_no
                    n_cur = m_star + 1
                    while n_cur + 1 < len(i_arr) and i_arr[n_cur + 1] < end_c:
                        x_pos = i_arr[n_cur]
                        e_pos = i_arr[n_cur + 1]
                        if d_used[n_cur + 1] == 1:
                            if idx_no >= len(no_c) or no_c[idx_no] != (x_pos, e_pos):
                                no_failures += 1
                                if no_failures <= 5:
                                    print(f"K3 NO FAIL unforced: dir={d_seq} k={k} n={n_cur}")
                                break
                            idx_no += 1
                        else:
                            step = p[n_cur]
                            cur = x_pos
                            while cur < e_pos:
                                nxt = min(cur + step, e_pos)
                                if idx_no >= len(no_c) or no_c[idx_no] != (cur, nxt):
                                    no_failures += 1
                                    if no_failures <= 5:
                                        print(f"K3 NO FAIL forced: dir={d_seq} k={k} n={n_cur}")
                                    break
                                idx_no += 1
                                cur = nxt
                                step *= 2
                            if no_failures > 0:
                                break
                        n_cur += 1

    print(f"K3 (BF check): cases={bf_cases}, failures={bf_failures}", flush=True)
    print(f"K3 (General Sync): shifts={total_shifts} (25 dirs x 501 k), sync_failures={sync_failures}, no_failures={no_failures}, tight_hits(m*==M_bound)={tight_hits} (d>=2 hits={d_ge2_level_m0_hits}), time={time.time()-t0:.2f}s", flush=True)
    return bf_failures + sync_failures + no_failures


# ---------------------------------------------------------------------------
# K4: Interior Run-Break Invariance & Sturmian Run-Break Copy Locator
# ---------------------------------------------------------------------------

def run_K4():
    t0 = time.time()
    rng = random.Random(20261209)
    inv_failures = 0
    loc_failures = 0
    cases = 0
    non_spanning_cases = 0

    dirs = [[1], [2, 1], [1, 2], [2, 2], [1, 3, 1, 2], [3, 1, 2]]
    words = [build_sturmian(d, 300)[0] for d in dirs]

    for _ in range(500):
        c = rng.choice(words)
        L = rng.randint(12, 45)
        k = rng.randint(0, 150)
        u = c[k:k + L]
        pre = "".join(rng.choice("ab") for _ in range(rng.randint(3, 15)))
        mid = "".join(rng.choice("ab") for _ in range(rng.randint(3, 15)))
        suf = "".join(rng.choice("ab") for _ in range(rng.randint(3, 15)))
        T = pre + u + mid + u + suf
        y = len(pre)
        x = len(pre) + L + len(mid)
        cases += 1

        ext_l = 0
        while y - ext_l - 1 >= 0 and T[y - ext_l - 1] == T[x - ext_l - 1]:
            ext_l += 1
        ext_r = L
        while x + ext_r < len(T) and T[y + ext_r] == T[x + ext_r]:
            ext_r += 1
        true_max = (y - ext_l, x - ext_l, ext_r + ext_l)

        runs_u = maximal_runs(u)
        copies, runs_T = anchor_and_extend_runs(T)
        runs_T_left = {(a, p) for a, b, p in runs_T}
        runs_T_right = {(b, p) for a, b, p in runs_T}

        has_non_spanning = False
        for a, b, p in runs_u:
            if a >= 1:
                has_non_spanning = True
                if (y + a, p) not in runs_T_left or (x + a, p) not in runs_T_left:
                    inv_failures += 1
                    if inv_failures <= 5:
                        print(f"K4 INV LEFT FAIL: u={u} run={(a,b,p)} T={T}")
            if b <= L - 1:
                has_non_spanning = True
                if (y + b, p) not in runs_T_right or (x + b, p) not in runs_T_right:
                    inv_failures += 1
                    if inv_failures <= 5:
                        print(f"K4 INV RIGHT FAIL: u={u} run={(a,b,p)} T={T}")

        if has_non_spanning:
            non_spanning_cases += 1
            if true_max not in copies:
                loc_failures += 1
                if loc_failures <= 5:
                    print(f"K4 LOC FAIL: true_max={true_max} not in copies")

    T_bleed = "babab" + "b" + "ababa"
    assert T_bleed[1:5] == "abab" and T_bleed[6:10] == "abab"
    bleed_copies, bleed_runs = anchor_and_extend_runs(T_bleed)
    mutant_bleed_caught = ((1, 6, 4) not in bleed_copies)

    print(f"K4 (Run-Break Invariance & Locator): cases={cases}, non_spanning={non_spanning_cases}, inv_failures={inv_failures}, loc_failures={loc_failures}, bleed_counterexample_caught={mutant_bleed_caught} (runs={bleed_runs}), time={time.time()-t0:.2f}s", flush=True)
    return inv_failures + loc_failures + (0 if mutant_bleed_caught else 1)


# ---------------------------------------------------------------------------
# K5: Small Explicit Example Missed by Whole Grammar Tokens & s-Phrases
# ---------------------------------------------------------------------------

def run_K5():
    print("\n--- K5: Small Explicit Example ---", flush=True)
    for label, d_seq, pref_len, k_shift, copy_len in [
        ("Sturmian (1,2,1,2,...)", [1, 2], 30, 3, 21),
        ("Fibonacci (1,1,1,...)", [1], 32, 3, 22),
    ]:
        c, p, i_arr, d_used = build_sturmian(d_seq, 80)
        u = c[k_shift:k_shift + copy_len]
        sep = "bb"
        T = c[:pref_len] + sep + u
        y = k_shift
        x = pref_len + len(sep)
        assert T[y:y + copy_len] == T[x:x + copy_len] == u

        s_c = s_factorise_sam(c[:pref_len])
        s_u = s_factorise_sam(u)

        seq, rules, spans = repair_grammar(T)
        nodes = all_grammar_node_spans(seq, rules)

        top_occ1 = [(a, b, s) for a, b, s in spans if a >= y and b <= y + copy_len]
        top_occ2 = [(a, b, s) for a, b, s in spans if a >= x and b <= x + copy_len]
        aligned_top = [(a1, b1, s1) for a1, b1, s1 in top_occ1
                       for a2, b2, s2 in top_occ2
                       if a2 - a1 == x - y and b2 - b1 == x - y and s1 == s2]

        nt_occ1 = [(a, b, s) for a, b, s in nodes if a >= y and b <= y + copy_len and b - a >= 2]
        nt_occ2 = [(a, b, s) for a, b, s in nodes if a >= x and b <= x + copy_len and b - a >= 2]
        aligned_nt = [(a1, b1, s1) for a1, b1, s1 in nt_occ1
                      for a2, b2, s2 in nt_occ2
                      if a2 - a1 == x - y and b2 - b1 == x - y and s1 == s2]
        max_aligned_nt = max((b - a for a, b, _ in aligned_nt), default=0)

        sc_bounds = {a for a, b, _ in s_c if y < a < y + copy_len}
        su_bounds = {y + a for a, b, _ in s_u if 0 < a < copy_len}
        shared_s_bounds = sc_bounds & su_bounds

        copies, runs_T = anchor_and_extend_runs(T, min_period=2)
        ext_l = 0
        while y - ext_l - 1 >= 0 and T[y - ext_l - 1] == T[x - ext_l - 1]:
            ext_l += 1
        ext_r = copy_len
        while x + ext_r < len(T) and T[y + ext_r] == T[x + ext_r]:
            ext_r += 1
        true_max = (y - ext_l, x - ext_l, ext_r + ext_l)
        found_anchors = copies.get(true_max, [])

        print(f"[{label}] |T|={len(T)}, y={y}, x={x}, copy_len={copy_len}, true_max={true_max}")
        print(f"  T = {T}")
        print(f"  u = {u}")
        print(f"  c-phrases inside u: {[(a, b) for a, b, _ in s_c if b > y and a < y + copy_len]}")
        print(f"  u-phrases (in c-coords): {[(a + y, b + y) for a, b, _ in s_u]}")
        print(f"  shared interior s-phrase boundaries: {sorted(shared_s_bounds)}")
        print(f"  Re-Pair rules: {rules}")
        print(f"  Re-Pair top tokens in occ1: {top_occ1}")
        print(f"  Re-Pair top tokens in occ2: {top_occ2}")
        print(f"  aligned Re-Pair top tokens: {aligned_top} (count={len(aligned_top)})")
        print(f"  max aligned Re-Pair nonterminal length: {max_aligned_nt} (vs copy_len={copy_len})")
        print(f"  run-break locator (p>=2) recovered true_max={true_max}: {bool(found_anchors)}, anchors={found_anchors[:5]}", flush=True)


# ---------------------------------------------------------------------------
# K6: Exploratory Off-Family Failure Modes (E1-E5)
# ---------------------------------------------------------------------------

def run_K6():
    print("\n--- K6: Off-Family Exploration (E1-E5) ---", flush=True)

    print("\n[E1] Non-shift Sturmian intercepts a*c and b*c:")
    for name, d_seq in [("Fib (1,1,...)", [1]), ("(1,2,1,2,...)", [1, 2]), ("(2,2,...)", [2])]:
        c, p, i_arr, d_used = build_sturmian(d_seq, 6000)
        for pref in ("a", "b", "aa", "ab", "ba"):
            w = pref + c[:5000]
            ph = s_factorise_sam(w)
            off = len(pref)
            bounds_c = [b - off for a, b, _ in ph if b < len(w)]
            forced_c = [(a - off, b - off) for a, b, f in ph if f and b < len(w)]
            tail = bounds_c[-6:]
            i_set = set(i_arr[1:])
            diffs = [b - min(i_set, key=lambda x: abs(x - b)) for b in tail]
            print(f"  {name} {pref}+c: tail_c_bounds={tail}, diffs_from_i_n={diffs}, #forced={len(forced_c)}, last_forced={forced_c[-2:]}")

    print("\n[E2] Tribonacci shifts T^k tau:")
    tau = "0"
    while len(tau) < 8000:
        tau = "".join({"0": "01", "1": "02", "2": "0"}[ch] for ch in tau)
    tau = tau[:8000]
    ph0 = s_factorise_sam(tau)
    b0 = [b for a, b, _ in ph0 if b < len(tau)]
    f0 = [(a, b) for a, b, f in ph0 if f and b < len(tau)]
    print(f"  tau (k=0): tail_bounds={b0[-8:]}, #forced={len(f0)}")
    synced_trib = 0
    unsynced_examples = []
    b0_set = set(b0)
    for k in range(1, 51):
        u = tau[k:k + 6000]
        phk = s_factorise_sam(u)
        bk = [b + k for a, b, _ in phk if b < len(u)]
        fk = [(a + k, b + k) for a, b, f in phk if f and b < len(u)]
        if len(bk) >= 4 and all(x in b0_set for x in bk[-4:]):
            synced_trib += 1
        elif len(unsynced_examples) < 5:
            unsynced_examples.append((k, bk[-5:], len(fk)))
    print(f"  Tribonacci k=1..50 (prefix 6000): synced_tail={synced_trib}/50, unsynced_samples={unsynced_examples}")

    print("\n[E3] Thue-Morse shifts T^k t:")
    tm = "0"
    while len(tm) < 8192:
        tm = "".join("01" if ch == "0" else "10" for ch in tm)
    ph_tm0 = s_factorise_sam(tm[:6000])
    b_tm0 = [b for a, b, _ in ph_tm0 if b < 6000]
    f_tm0 = [1 for _, _, f in ph_tm0 if f]
    print(f"  t (k=0): tail_bounds={b_tm0[-8:]}, #forced={len(f_tm0)}")
    synced_tm = 0
    tm_samples = []
    b_tm0_set = set(b_tm0)
    for k in range(1, 51):
        u = tm[k:k + 5000]
        phk = s_factorise_sam(u)
        bk = [b + k for a, b, _ in phk if b < len(u)]
        fk = sum(1 for _, _, f in phk if f)
        if len(bk) >= 4 and all(x in b_tm0_set for x in bk[-4:]):
            synced_tm += 1
        elif len(tm_samples) < 5:
            tm_samples.append((k, bk[-5:], fk))
    tm_runs = maximal_runs(tm[:500])
    max_exp_tm = max(((b - a) / p for a, b, p in tm_runs), default=0)
    print(f"  Thue-Morse k=1..50 (prefix 5000): synced_tail={synced_tm}/50, max_run_exp(500)={max_exp_tm}, samples={tm_samples}")

    print("\n[E4] Ternary square-free word (delta-coding of Thue-Morse):")
    zeros = [i for i, ch in enumerate(tm) if ch == "0"]
    sqf = "".join(str(zeros[i + 1] - zeros[i]) for i in range(len(zeros) - 1))[:2000]
    sqf_runs = maximal_runs(sqf)
    print(f"  |sqf|={len(sqf)}, prefix={sqf[:40]}, #maximal_runs={len(sqf_runs)}")
    u_sqf = sqf[5:55]
    T_sqf = sqf[:80] + "9" + u_sqf
    copies_sqf, runs_T_sqf = anchor_and_extend_runs(T_sqf)
    print(f"  T_sqf (|T|={len(T_sqf)}, copy_len=50): #runs_in_T={len(runs_T_sqf)}, copies_found={len(copies_sqf)}")

    print("\n[E5] High-quotient Sturmian periodic regime (d=(1,1,1,5,1,...)):")
    c_hi, p_hi, i_hi, d_hi = build_sturmian([1, 1, 1, 5, 1], 100)
    u_per = c_hi[2:27]
    runs_per = maximal_runs(u_per)
    interior_p5 = [(a, b, p) for a, b, p in runs_per if p == 5 and (a >= 1 or b <= len(u_per) - 1)]
    print(f"  d=(1,1,1,5,1), p_3={p_hi[3]}, i_4={i_hi[4]}, u_per=c[2:27] (len={len(u_per)}): all_p5_runs={[r for r in runs_per if r[2]==5]}, interior_p5_breaks={interior_p5}", flush=True)


if __name__ == "__main__":
    f1 = run_K1()
    f2 = run_K2()
    f3 = run_K3()
    f4 = run_K4()
    run_K5()
    run_K6()
    print(f"\nSUMMARY: K1={f1}, K2={f2}, K3={f3}, K4={f4}", flush=True)
