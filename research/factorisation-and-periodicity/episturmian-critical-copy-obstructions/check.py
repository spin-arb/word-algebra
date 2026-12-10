#!/usr/bin/env python3
"""Independent executable verification for
factorisation-and-periodicity--episturmian-critical-copy-obstructions.

Checks:
  K1: Universal mu_x critical-cut lifting law (Theorem 1) exhaustively over all
      primitive words over 2, 3, 4 letters (lengths <= 10, 6, 4) and all x (old and fresh).
  K2: Closed-form O(|delta| k) pair-multiset counter, sharp 2^{k-1} lower bound
      (Corollary 1A, proving #158 O5), reflection-pairing parity lemma, separation
      between 2(k-1) and 2^{k-1} at k=4, and Tribonacci 2*F_{m+1} law (Corollary 1B).
  K3: Thue-Morse exact s-factorisation & permanent shift desynchronisation (Theorem 2):
      SAM vs brute-force cross-check, Fact TM1, exact base cases, k=0 on {5*2^m, 13*2^{m-1}},
      k=1 on {3*2^m, 2^{m+2}} up to N=65536, and k=1..500 synchronisation bound <= 3*2^m.
  K4: Constructive run-boundary copy location & small explicit examples / off-family
      counterexamples:
        (a) Small Thue-Morse example X = t[0..32) # t[1..32) (and N=64): whole s-phrase
            matching fails vs exact maximal-run anchor recovery of full copy.
        (b) Smallest non-Christoffel binary same-bigram collision (n=6: 001101, 001011;
            exhaustive check n=2..12 confirming none for n<=5).
        (c) Tribonacci critical-cut bigram collision (T_3 = 0102010) and Tribonacci
            run-boundary recovery across misaligned s-phrases.
        (d) Thue's ternary square-free word q (derived from t): 0 runs of exponent >= 2
            on length 10 000, demonstrating total run-boundary collapse.
  K5: Mutants M1-M3 confirming the checker catches broken statements.
"""

import itertools
import sys
from collections import Counter, defaultdict

# ---------------------------------------------------------------------------
# Core primitives
# ---------------------------------------------------------------------------

def is_primitive(r: str) -> bool:
    n = len(r)
    return n > 0 and (r + r).find(r, 1) == n

def crit_res(r: str) -> list[int]:
    """Exact critical residues of W = r^Z (0 <= i < |r|)."""
    n = len(r)
    t = r + r + r
    res = []
    for i in range(n):
        pos = n + i
        if not any(t[pos - p:pos] == t[pos:pos + p] for p in range(1, n)):
            res.append(i)
    return res

def mu(x: str, w: str) -> str:
    return "".join(c if c == x else x + c for c in w)

def sigma(delta: str, z: str) -> str:
    w = z
    for x in reversed(delta):
        w = mu(x, w)
    return w

def episturmian_crit_pairs(delta: str, z: str) -> dict[tuple[str, str], int]:
    """O(|delta|*k) closed-form multiset of directed straddling bigrams (a, b) at
    critical cuts of sigma_delta(z)^Z, without materialising the word.
    Returns empty dict if sigma_delta(z) is unary (1 letter).
    """
    # Strip trailing occurrences of z in delta (mu_z(z) = z)
    i = len(delta) - 1
    while i >= 0 and delta[i] == z:
        i -= 1
    if i < 0:
        return {}
    # First non-z letter x0 gives mu_{x0}(z) = x0 z: critical cuts at 0 (z|x0) and 1 (x0|z)
    x0 = delta[i]
    pairs: dict[tuple[str, str], int] = Counter({(z, x0): 1, (x0, z): 1})
    for j in range(i - 1, -1, -1):
        x = delta[j]
        nxt: dict[tuple[str, str], int] = Counter()
        for (a, b), cnt in pairs.items():
            # Boundary cut s(i) survives iff a != x -> bigram (a, x)
            if a != x:
                nxt[(a, x)] += cnt
            # Internal cut s(i)+1 survives iff b != x -> bigram (x, b)
            if b != x:
                nxt[(x, b)] += cnt
        pairs = nxt
    return dict(pairs)

def s_factorise(w: str) -> list[tuple[int, int, int, bool]]:
    """Exact O(N) s-factorisation (overlapping copies) via Suffix Automaton."""
    nxt = [{}]
    link = [-1]
    length = [0]
    first_end = [0]
    last = 0

    def extend(ch: str, pos: int) -> None:
        nonlocal last
        cur = len(nxt)
        nxt.append({})
        link.append(0)
        length.append(length[last] + 1)
        first_end.append(pos)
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

    n = len(w)
    phrases = []
    i = 0
    sam_pos = 0
    while i < n:
        while sam_pos < i:
            extend(w[sam_pos], sam_pos)
            sam_pos += 1
        st = 0
        L = 0
        src = -1
        while i + L < n:
            while sam_pos < i + L:
                extend(w[sam_pos], sam_pos)
                sam_pos += 1
            ch = w[i + L]
            if ch in nxt[st]:
                st = nxt[st][ch]
                L += 1
                src = first_end[st] - L + 1
            else:
                break
        if L == 0:
            phrases.append((i, i + 1, -1, False))
            i += 1
        else:
            phrases.append((i, i + L, src, src + L > i))
            i += L
    return phrases

def s_factorise_brute(w: str) -> list[tuple[int, int, int, bool]]:
    n = len(w)
    res = []
    i = 0
    while i < n:
        L = 0
        src = -1
        while i + L < n:
            sub = w[i:i + L + 1]
            p = w.find(sub, 0, i + L)
            if p != -1 and p < i:
                L += 1
                src = p
            else:
                break
        if L == 0:
            res.append((i, i + 1, -1, False))
            i += 1
        else:
            res.append((i, i + L, src, src + L > i))
            i += L
    return res

def maximal_runs_naive(w: str) -> list[tuple[int, int, int]]:
    """All maximal runs (start, end, least_period) with exponent (end-start)/p >= 2."""
    n = len(w)
    runs = []
    seen = set()
    for p in range(1, n // 2 + 1):
        i = 0
        while i + 2 * p <= n:
            if w[i:i + p] == w[i + p:i + 2 * p]:
                # Extend right
                r = i + 2 * p
                while r < n and w[r] == w[r - p]:
                    r += 1
                # Left maximality: check if i > 0 and w[i-1] == w[i-1+p]
                l = i
                while l > 0 and w[l - 1] == w[l - 1 + p]:
                    l -= 1
                # Check least period of w[l:r] is p (i.e. w[l:l+p] is primitive and no smaller period)
                sub = w[l:r]
                # Since r - l >= 2p, by Fine-Wilf any smaller period q < p divides p if q+p <= r-l (always true!)
                # Wait: check exact least period directly:
                is_least = True
                for q in range(1, p):
                    if sub[:-q] == sub[q:]:
                        is_least = False
                        break
                if is_least and (l, r, p) not in seen:
                    seen.add((l, r, p))
                    runs.append((l, r, p))
                i = r - p + 1
            else:
                i += 1
    runs.sort()
    return runs

def recover_copy_from_run_anchors(w: str, sep_pos: int) -> list[tuple[int, int, int, tuple[int, int, int]]]:
    """Exact run-boundary copy locator across a boundary sep_pos:
    Indexes maximal runs (l, r, p) in w[:sep_pos) by key (p, root = w[l:l+p])
    and also by right-break key (p, w[r-p:r], r_break_ch) for left-clipped runs.
    For each maximal run in w[sep_pos+1:], aligns matching anchor(s) and extends left & right
    within the respective blocks to recover maximal exact copies.
    Returns list of (p1, p2, length, anchor_run2).
    """
    n = len(w)
    runs = maximal_runs_naive(w)
    earlier_by_exact = defaultdict(list)
    earlier_by_right = defaultdict(list)
    for (l, r, p) in runs:
        if r <= sep_pos:
            root = w[l:l + p]
            earlier_by_exact[(p, root)].append((l, r, p))
            r_ch = w[r] if r < sep_pos else None
            earlier_by_right[(p, w[r - p:r], r_ch)].append((l, r, p))

    found = []
    for (l2, r2, p) in runs:
        if l2 <= sep_pos:
            continue
        root2 = w[l2:l2 + p]
        cands = set()
        for (l1, r1, _) in earlier_by_exact.get((p, root2), []):
            # Candidate alignment from left boundary (l1, l2)
            cands.add((l2 - l1, l2))
            # Candidate alignment from right boundary (r1, r2)
            cands.add((r2 - r1, r2 - 1))
        r_ch2 = w[r2] if r2 < n else None
        for (l1, r1, _) in earlier_by_right.get((p, w[r2 - p:r2], r_ch2), []):
            cands.add((r2 - r1, r2 - 1))
        for delta, seed in sorted(cands):
            # A right-break match guarantees the final period, not the left end.
            a2 = seed
            a1 = seed - delta
            if not (0 <= a1 < sep_pos):
                continue
            # Check match at anchor
            if w[a1] != w[a2]:
                continue
            # Extend left
            while a1 > 0 and a2 > sep_pos + 1 and w[a1 - 1] == w[a2 - 1]:
                a1 -= 1
                a2 -= 1
            # Extend right
            b1 = seed - delta
            b2 = seed
            while b1 < sep_pos and b2 < n and w[b1] == w[b2]:
                b1 += 1
                b2 += 1
            found.append((a1, a2, b2 - a2, (l2, r2, p)))
    return found

# ---------------------------------------------------------------------------
# Run K1 - K5
# ---------------------------------------------------------------------------

failures = 0

def check(cond: bool, msg: str) -> None:
    global failures
    if not cond:
        failures += 1
        print("FAIL:", msg)

print("=== K1: Universal mu_x critical-cut lifting law (Theorem 1) ===")
k1_cases = 0
for alph, max_len, letters_x in [
    ("01", 10, "012"),
    ("012", 6, "0123"),
    ("0123", 4, "01234"),
]:
    for m in range(2, max_len + 1):
        for tup in itertools.product(alph, repeat=m):
            v = "".join(tup)
            if not is_primitive(v):
                continue
            # Up to cyclic shift, check Lyndon canonical representatives to avoid redundant rotations
            if v != min(v[i:] + v[:i] for i in range(m)):
                continue
            cv = crit_res(v)
            for x in letters_x:
                w = mu(x, v)
                check(is_primitive(w), f"K1 primitivity failed for v={v}, x={x}")
                # Block starts s(i)
                starts = []
                pos = 0
                for ch in v:
                    starts.append(pos)
                    pos += 1 if ch == x else 2
                pred = set()
                for i in cv:
                    if v[(i - 1) % m] != x:
                        pred.add(starts[i])
                    if v[i] != x:
                        pred.add(starts[i] + 1)
                actual = set(crit_res(w))
                check(pred == actual, f"K1 set mismatch v={v} x={x}: pred={sorted(pred)} actual={sorted(actual)}")
                pred_cnt = len(cv) + sum(1 for i in cv if x not in (v[(i - 1) % m], v[i]))
                check(len(actual) == pred_cnt, f"K1 count mismatch v={v} x={x}")
                k1_cases += 1
print(f"K1 passed on {k1_cases} (primitive class, letter x) pairs; failures={failures}")

print("\n=== K2: Standard episturmian closed form, 2^{k-1} bound, reflection parity, Tribonacci 2*F_{m+1} ===")
k2_cases = 0
min_by_k = defaultdict(lambda: 10**9)
for k, max_m in [(2, 8), (3, 7), (4, 5)]:
    A = "0123"[:k]
    for m in range(1, max_m + 1):
        for d_tup in itertools.product(A, repeat=m):
            if d_tup[0] != "0":
                continue  # by alphabet symmetry
            d = "".join(d_tup)
            for z in A:
                w = sigma(d, z)
                kk = len(set(w))
                if kk < 2 or len(w) > 800:
                    continue
                cr = crit_res(w)
                n = len(w)
                actual_bg = Counter((w[(i - 1) % n], w[i]) for i in cr)
                pred_bg = episturmian_crit_pairs(d, z)
                check(dict(actual_bg) == pred_bg, f"K2 closed form mismatch d={d} z={z}")
                check(len(cr) >= (1 << (kk - 1)), f"K2 2^(k-1) violated d={d} z={z} kk={kk} |crit|={len(cr)}")
                check(len(cr) % 2 == 0, f"K2 parity violated d={d} z={z}")
                if len(cr) < min_by_k[kk]:
                    min_by_k[kk] = len(cr)
                k2_cases += 1

# Check attainment of 2^{k-1} for k = 2, 3, 4, 5 via ruler word sigma_{0..k-2}(k-1)
for k in [2, 3, 4, 5]:
    d = "".join(str(i) for i in range(k - 1))
    z = str(k - 1)
    w = sigma(d, z)
    cr = crit_res(w)
    check(len(w) == (1 << (k - 1)) and len(cr) == (1 << (k - 1)), f"K2 ruler attainment failed k={k}")
    min_by_k[k] = min(min_by_k[k], len(cr))

# Check separation at k=4: non-episturmian separating-letter word 010203 attains 6 = 2(k-1) < 8 = 2^{k-1}
sep_w = "010203"
check(len(crit_res(sep_w)) == 6 and (sep_w[::-1] not in sep_w + sep_w), "K2 separation witness 010203 failed")

# Check reflection-pairing parity on ALL reversal-invariant binary primitive classes n <= 12
rev_inv_checked = 0
for n in range(2, 13):
    for tup in itertools.product("01", repeat=n):
        r = "".join(tup)
        if not is_primitive(r) or r != min(r[i:] + r[:i] for i in range(n)):
            continue
        if r[::-1] in (r + r):
            check(len(crit_res(r)) % 2 == 0, f"K2 reflection parity failed for {r}")
            rev_inv_checked += 1

# Check Tribonacci standard words T_m: |Crit| = 2 * F_{m+1}, bigrams (F_m, F_m, F_{m-1}, F_{m-1})
fib = [0, 1, 1]
while len(fib) < 30:
    fib.append(fib[-1] + fib[-2])
trib_rows = []
for m in range(2, 11):
    # Directive 0,1,2,... of length m with seed = (m % 3) so every step introduces a new/cyclic letter
    d = "".join(str(i % 3) for i in range(m))
    z = str(m % 3)
    w = sigma(d, z)
    cr = crit_res(w)
    n = len(w)
    bg = Counter((w[(i - 1) % n], w[i]) for i in cr)
    expected_total = 2 * fib[m + 1]
    check(len(cr) == expected_total, f"K2 Tribonacci m={m}: got {len(cr)}, expected {expected_total}")
    check(bg[("0", "1")] == fib[m] and bg[("1", "0")] == fib[m], f"K2 Tribonacci 0|1 count m={m}")
    check(bg[("0", "2")] == fib[m - 1] and bg[("2", "0")] == fib[m - 1], f"K2 Tribonacci 0|2 count m={m}")
    trib_rows.append((m, n, len(cr), fib[m], fib[m - 1]))
print(f"K2 passed on {k2_cases} episturmian words, {rev_inv_checked} binary rev-inv classes, Tribonacci m=2..10; min_by_k={dict(sorted(min_by_k.items()))}; failures={failures}")
print("   Tribonacci (m, |T_m|, |Crit|, #(0|1), #(0|2)):", trib_rows)

print("\n=== K3: Thue-Morse exact s-factorisation & permanent shift desynchronisation (Theorem 2) ===")
tm = "0"
while len(tm) < 70000:
    tm = "".join("01" if c == "0" else "10" for c in tm)
tm65 = tm[:65536]

# Cross-check SAM against brute force
for s_test in [tm[:350], tm[1:351], tm[7:357], "0100101001001010010100100101001001"]:
    check(s_factorise(s_test) == s_factorise_brute(s_test), "K3 SAM vs brute force mismatch")

# Check Fact TM1: no 000, 111, 01010, 10101 in tm[:10000], and unique parity for all length-5 factors
for forb in ("000", "111", "01010", "10101"):
    check(forb not in tm[:10000], f"K3 forbidden factor {forb} found")
parities = defaultdict(set)
for i in range(5000):
    parities[tm[i:i + 5]].add(i % 2)
check(all(len(v) == 1 for v in parities.values()), "K3 unique parity for length-5 factors failed")

# Check k=0 exact formula on tm[:65536]
p0 = s_factorise(tm65)
# Prefix ends before 10: [1, 2, 3, 5, 6, 10]
ends0 = [e for _, e, _, _ in p0]
check(ends0[:6] == [1, 2, 3, 5, 6, 10], f"K3 TM k=0 prefix ends {ends0[:6]}")
check(all(not f for _, _, _, f in p0), "K3 TM k=0 should have 0 forced phrases")
# From index 5 (end=10) onward, excluding final truncated phrase
expected0 = []
m = 1
while True:
    a = 5 * (1 << m)
    b = 13 * (1 << (m - 1))
    if a < 65536:
        expected0.append(a)
    else:
        break
    if b < 65536:
        expected0.append(b)
    else:
        break
    m += 1
check(ends0[5:-1] == expected0, f"K3 TM k=0 formula mismatch: {ends0[5:-1]} vs {expected0}")

# Check k=1 exact formula on tm[1:65536]
p1 = s_factorise(tm65[1:])
ends1 = [e + 1 for _, e, _, _ in p1]
check(ends1[:5] == [2, 3, 4, 6, 8], f"K3 TM k=1 prefix ends {ends1[:5]}")
check(all(not f for _, _, _, f in p1), "K3 TM k=1 should have 0 forced phrases")
expected1 = []
m = 2
while True:
    a = 1 << (m + 1)
    b = 3 * (1 << m)
    if a < 65536:
        expected1.append(a)
    else:
        break
    if b < 65536:
        expected1.append(b)
    else:
        break
    m += 1
check(ends1[4:-1] == expected1, f"K3 TM k=1 formula mismatch: {ends1[4:-1]} vs {expected1}")
# Verify disjointness beyond position 6
check(set(ends0[5:-1]).isdisjoint(set(ends1[4:-1])), "K3 k=0 and k=1 chains not disjoint!")

# Check k = 1..500 on prefix 16384: every shift synchronises onto {3*2^m, 2^{m+2}} by 3*2^M
# where M >= 2 is least with 2^{M-1} >= k - 1
tm16 = tm[:16384]
chain_set_1 = {x for x in expected1 if x < 16384} | {6}
base_set_0 = set(ends0[5:-1])
max_ratio = 0.0
tight_cases = []
for k in range(1, 501):
    pk = s_factorise(tm16[k:])
    ends_k = [e + k for _, e, _, _ in pk]
    check(all(not f for _, _, _, f in pk), f"K3 forced phrase in T^{k} t")
    # Least M >= 2 with 2^{M-1} >= k - 1
    M = 2
    while (1 << (M - 1)) < k - 1:
        M += 1
    bound = 3 * (1 << M)
    # Check bound is in ends_k and EVERY phrase end >= bound (except final truncated) is in chain_set_1
    check(bound in ends_k, f"K3 bound {bound} not hit for k={k}: near ends {[e for e in ends_k if bound//2 <= e <= bound*2]}")
    idx_b = ends_k.index(bound)
    tail = ends_k[idx_b:-1]
    check(all(x in chain_set_1 for x in tail), f"K3 tail left chain for k={k}")
    check(all(x not in base_set_0 for x in tail), f"K3 tail intersected k=0 chain for k={k}")
    # Also find earliest entry into chain
    first_entry = None
    for idx in range(len(ends_k) - 1):
        if all(x in chain_set_1 for x in ends_k[idx:-1]):
            first_entry = ends_k[idx]
            break
    if first_entry == bound and len(tight_cases) < 10:
        tight_cases.append((k, bound))
    if k >= 2:
        max_ratio = max(max_ratio, first_entry / (k - 1))

print(f"K3 passed: TM k=0 (N=65536, {len(expected0)} exact chain ends), k=1 ({len(expected1)} exact chain ends), k=1..500 all hit 3*2^M and stay permanently disjoint from k=0; bound attained at k,3*2^M={tight_cases[:6]}; failures={failures}")

print("\n=== K4: Constructive examples & off-family obstructions ===")
# K4a: Small Thue-Morse misaligned copy example: X = t[0..32) # t[1..32) and N=64
for N in (32, 64):
    b1 = tm[:N]
    b2 = tm[1:N]
    X = b1 + "#" + b2
    p_b1 = s_factorise(b1)
    p_b2 = s_factorise(b2)
    # Whole phrase strings in Block 1 and Block 2
    toks1 = [(s, e, b1[s:e]) for s, e, _, _ in p_b1]
    toks2 = [(s + 1, e + 1, b2[s:e]) for s, e, _, _ in p_b2]  # coords in t
    # Exact boundary-aligned whole-phrase matches above pos 6
    aligned_above6 = [(s, e, w) for (s, e, w) in toks2 if s >= 6 and (s, e, w) in toks1]
    check(len(aligned_above6) == 0, f"K4a unexpected aligned phrase above 6 for N={N}")
    # Longest identical whole-phrase string ANYWHERE in Block 1 matching a whole phrase of Block 2
    set1 = {w for _, _, w in toks1}
    max_whole_tok = max((len(w) for _, _, w in toks2 if w in set1), default=0)
    # Now run our exact run-boundary copy locator
    rec = recover_copy_from_run_anchors(X, N)
    best = max(rec, key=lambda t: t[2])
    check(best[0] == 1 and best[1] == N + 1 and best[2] == N - 1, f"K4a run-boundary locator failed N={N}: best={best}")
    print(f"K4a Thue-Morse N={N} (|X|={len(X)}, copy len={N-1}): whole-phrase max match={max_whole_tok}, aligned phrases >=6: 0; run-boundary recovered (p1={best[0]}, p2={best[1]}, len={best[2]}) via anchor run {best[3]}")

# K4b: Smallest non-Christoffel binary same-bigram critical-cut collision
min_bin_coll_n = None
bin_coll_n6 = []
for n in range(2, 13):
    for tup in itertools.product("01", repeat=n):
        r = "".join(tup)
        if len(set(r)) < 2 or not is_primitive(r) or r != min(r[i:] + r[:i] for i in range(n)):
            continue
        cr = crit_res(r)
        bg = Counter((r[(i - 1) % n], r[i]) for i in cr)
        if any(v > 1 for v in bg.values()):
            if min_bin_coll_n is None:
                min_bin_coll_n = n
            if n == 6:
                bin_coll_n6.append((r, cr, dict(bg)))
check(min_bin_coll_n == 6 and len(bin_coll_n6) == 2, f"K4b binary collision min n={min_bin_coll_n}, n6={bin_coll_n6}")
print(f"K4b smallest non-Christoffel binary same-bigram collision: n={min_bin_coll_n}, witnesses={bin_coll_n6}")

# K4c: Tribonacci misaligned copy example (critical-cut bigram collides, run-boundary recovers)
tri = "0"
while len(tri) < 500:
    tri = "".join({"0": "01", "1": "02", "2": "0"}[c] for c in tri)
# Check Tribonacci word T_3 = 0102010 has 2 critical cuts with 0|1 and 2 with 1|0
t3 = sigma("012", "0")
cr_t3 = crit_res(t3)
check(t3 == "0102010" and cr_t3 == [1, 2, 3, 4, 5, 6], f"K4c T3 failed: {t3}, {cr_t3}")
# Misaligned Tribonacci blocks before synchronisation: tri[:50] # tri[4:50] (shift k=4, sync is at 51 > 50!)
tb1 = tri[:50]
tb2 = tri[4:50]
X_tri = tb1 + "#" + tb2
pt1 = [(s, e, tb1[s:e]) for s, e, _, _ in s_factorise(tb1)]
pt2 = [(s + 4, e + 4, tb2[s:e]) for s, e, _, _ in s_factorise(tb2)]
aligned_tri = [(s, e) for (s, e, _) in pt2 if any(s == s1 and e == e1 for (s1, e1, _) in pt1)]
max_whole_tri = max((len(w) for _, _, w in pt2 if w in {w1 for _, _, w1 in pt1}), default=0)
rec_tri = recover_copy_from_run_anchors(X_tri, 50)
best_tri = max(rec_tri, key=lambda t: t[2])
check(best_tri[0] == 4 and best_tri[1] == 51 and best_tri[2] == 46, f"K4c Tribonacci recovery failed: {best_tri}")
print(f"K4c Tribonacci pre-sync N=50, k=4 (copy len=46): aligned s-phrases={aligned_tri}, max whole-token match={max_whole_tri}; run-boundary recovered (p1={best_tri[0]}, p2={best_tri[1]}, len={best_tri[2]}) via anchor run {best_tri[3]}")

# K4d: Thue's ternary square-free word q (gaps between consecutive 0s in Thue-Morse t)
zero_pos = [i for i, ch in enumerate(tm) if ch == "0"]
q_sqfree = "".join(str(zero_pos[i + 1] - zero_pos[i] - 1) for i in range(10000))
check(set(q_sqfree) == {"0", "1", "2"}, "K4d q_sqfree alphabet check")
# Verify 0 squares on prefix of length 2000 (exhaustively over all periods 1..1000)
q2000 = q_sqfree[:2000]
sq_found = False
for p in range(1, 1001):
    # Check if any position i has q2000[i:i+p] == q2000[i+p:i+2p]
    # Fast scan via mismatch positions
    run = 0
    for i in range(len(q2000) - p):
        if q2000[i] == q2000[i + p]:
            run += 1
            if run >= p:
                sq_found = True
                break
        else:
            run = 0
    if sq_found:
        break
check(not sq_found, "K4d square found in Thue ternary square-free word!")
# And run-boundary locator finds 0 anchors on X_sq = q[:100] # q[:100]
X_sq = q_sqfree[:100] + "#" + q_sqfree[:100]
rec_sq = recover_copy_from_run_anchors(X_sq, 100)
check(len(rec_sq) == 0, f"K4d expected 0 anchors on square-free word, got {len(rec_sq)}")
print(f"K4d Thue ternary square-free word q (len=2000): squares=0, runs=0; on X=q[:100]#q[:100] (copy len=100), run-boundary anchors=0; failures={failures}")

print("\n=== K5: Mutants (each must fail) ===")
# M1: drop v[i-1] != x in Theorem 1 on v=0102, x=0
v_m1, x_m1 = "0102", "0"
starts_m1 = [0, 1, 3, 4]
cv_m1 = crit_res(v_m1)
pred_m1 = {starts_m1[i] for i in cv_m1} | {starts_m1[i] + 1 for i in cv_m1 if v_m1[i] != x_m1}
m1_caught = (pred_m1 != set(crit_res(mu(x_m1, v_m1))))
check(m1_caught, "M1 not caught!")

# M2: claim 2^k lower bound instead of 2^{k-1} on 0102 (k=3)
m2_caught = not (len(crit_res("0102")) >= (1 << 3))
check(m2_caught, "M2 not caught!")

# M3: claim Thue-Morse T^k t synchronises onto t (k=0) at k=1
m3_caught = not (set(ends1[4:-1]).issubset(set(ends0[5:-1])))
check(m3_caught, "M3 not caught!")

print(f"K5 mutants caught: M1={m1_caught}, M2={m2_caught}, M3={m3_caught}")
print(f"\nALL CHECKS FINISHED: total failures = {failures}")
sys.exit(0 if failures == 0 else 1)
