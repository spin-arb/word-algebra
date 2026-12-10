#!/usr/bin/env python3
"""
Independent exhaustive verification for:
  factorisation-and-periodicity--christoffel-critical-cut-copy-locator
Checks K1-K6 and mutants m1-m3 as frozen in LOG.md.
All oracles are built directly from definitions (no library code imported).
"""

import math
import random
from collections import defaultdict


# ---------------------------------------------------------------------------
# Definitions from first principles
# ---------------------------------------------------------------------------

def christoffel_word(h: int, n: int) -> str:
    """Lower Christoffel word w_{h,n} via rotation coding theta_j = j*h mod n."""
    assert n >= 2 and 1 <= h < n and math.gcd(h, n) == 1
    return "".join("1" if (j * h) % n >= n - h else "0" for j in range(n))


def factor_of_W(w: str, phi: int, length: int) -> str:
    n = len(w)
    return "".join(w[(phi + j) % n] for j in range(length))


def height_values(v: str, n: int, h: int) -> list[int]:
    """S_h(k) = n * |v[0..k)|_1 - h * k for k = 0..n-1 (uses only v[0..n-1))."""
    assert len(v) >= n - 1
    out = [0]
    ones = 0
    for k in range(1, n):
        if v[k - 1] == "1":
            ones += 1
        out.append(n * ones - h * k)
    return out


def local_period_finite(T: str, x: int) -> int:
    """
    Central local period rho(T, x) at cut x (1 <= x <= len(T) - 1),
    with letters outside T free (acow ch. 8, #149).
    """
    N = len(T)
    assert 1 <= x <= N - 1
    for r in range(1, N + 1):
        ok = True
        for t in range(r):
            left = x - r + t
            right = x + t
            if 0 <= left and right < N and T[left] != T[right]:
                ok = False
                break
        if ok:
            return r
    return N


def local_period_periodic(w: str, cut: int) -> int:
    """Central local period of W = w^Z at residue cut mod n."""
    n = len(w)
    for r in range(1, n + 1):
        ok = True
        for t in range(r):
            if w[(cut - r + t) % n] != w[(cut + t) % n]:
                ok = False
                break
        if ok:
            return r
    return n


def critical_residues_periodic(w: str) -> list[int]:
    n = len(w)
    return [i for i in range(n) if local_period_periodic(w, i) == n]


def has_internal_square(T: str, x: int, r: int) -> bool:
    """True iff T[x-r : x] == T[x : x+r] lies completely inside T."""
    if x - r < 0 or x + r > len(T):
        return False
    return T[x - r : x] == T[x : x + r]


def P_two_square(T: str, x: int, q: int, n_minus_q: int) -> bool:
    """Two-square-free predicate P_{q, n-q}(T, x)."""
    return (not has_internal_square(T, x, q)) and (
        not has_internal_square(T, x, n_minus_q)
    )


def lce_right(T: str, i: int, j: int) -> int:
    N = len(T)
    k = 0
    while i + k < N and j + k < N and T[i + k] == T[j + k]:
        k += 1
    return k


def lce_left(T: str, i: int, j: int) -> int:
    k = 0
    while i - k - 1 >= 0 and j - k - 1 >= 0 and T[i - k - 1] == T[j - k - 1]:
        k += 1
    return k


def is_primitive(w: str) -> bool:
    n = len(w)
    return (w + w).find(w, 1) == n


def canonical_necklace(w: str) -> str:
    n = len(w)
    return min(w[i:] + w[:i] for i in range(n))


def primitive_binary_necklaces(n: int) -> list[str]:
    seen = set()
    res = []
    for mask in range(1, (1 << n) - 1):
        w = format(mask, f"0{n}b")
        if is_primitive(w):
            c = canonical_necklace(w)
            if c not in seen:
                seen.add(c)
                res.append(c)
    res.sort()
    return res


def lz78_parse(T: str) -> list[tuple[int, int, str]]:
    """Dictionary (LZ78) factorisation of appcw p. 82."""
    seen = {""}
    phrases = []
    i = 0
    N = len(T)
    while i < N:
        j = i + 1
        while j <= N and T[i:j] in seen:
            j += 1
        end = min(j, N)
        tok = T[i:end]
        phrases.append((i, end, tok))
        seen.add(tok)
        i = end
    return phrases


# ---------------------------------------------------------------------------
# K1: H1a (height-extremum anchor) & H1b (spread == n - 1 iff Christoffel)
# ---------------------------------------------------------------------------

def run_K1(mutant_m1: bool = False) -> dict:
    fails_h1a = 0
    checked_h1a = 0
    for n in range(2, 121):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            w = christoffel_word(h, n)
            # Check L = n - 2 ambiguity witness z for n >= 3
            if n >= 3:
                z1 = factor_of_W(w, 1, n - 2)
                z2 = factor_of_W(w, (n - q + 1) % n, n - 2)
                if z1 != z2 or (1 % n) == ((n - q + 1) % n):
                    fails_h1a += 1
            for phi in range(n):
                checked_h1a += 1
                v = factor_of_W(w, phi, n - 1)
                S = height_values(v, n, h)
                theta_phi = (phi * h) % n
                # Check exact integer identity theta_{phi+k} = theta_phi - S(k)
                for k in range(n):
                    if ((phi + k) * h) % n != theta_phi - S[k]:
                        fails_h1a += 1
                        break
                max_val = max(S)
                min_val = min(S)
                max_idxs = [k for k, val in enumerate(S) if val == max_val]
                min_idxs = [k for k, val in enumerate(S) if val == min_val]
                if len(max_idxs) != 1 or len(min_idxs) != 1:
                    fails_h1a += 1
                    continue
                k0 = max_idxs[0]
                k1 = min_idxs[0]
                target_k1_res = (n - q + (1 if mutant_m1 else 0)) % n
                if (phi + k0) % n != 0:
                    fails_h1a += 1
                if (phi + k1) % n != target_k1_res:
                    fails_h1a += 1
                if max_val != theta_phi or (max_val - min_val) != n - 1:
                    fails_h1a += 1
                if (k0 - k1) % n != q:
                    fails_h1a += 1
                # Also verify h recovery from length n
                v_full = factor_of_W(w, phi, n)
                if v_full.count("1") != h:
                    fails_h1a += 1

    # Check L = n - 1 unknown-h ambiguity witnesses at n = 3, 5
    ambig_ok = (
        "01" in (christoffel_word(1, 3) * 2)
        and "01" in (christoffel_word(2, 3) * 2)
        and "0101" in (christoffel_word(2, 5) * 2)
        and "0101" in (christoffel_word(3, 5) * 2)
    )
    if not ambig_ok:
        fails_h1a += 1

    # H1b: Exhaustive check over ALL non-unary binary words 2 <= n <= 16
    fails_h1b = 0
    checked_h1b = 0
    christoffel_conj_count = 0
    if not mutant_m1:
        for n in range(2, 17):
            # Precompute set of all Christoffel conjugates of length n
            ch_set = set()
            for h in range(1, n):
                if math.gcd(h, n) == 1:
                    w = christoffel_word(h, n)
                    for phi in range(n):
                        ch_set.add(w[phi:] + w[:phi])
            for mask in range(1, (1 << n) - 1):
                r = format(mask, f"0{n}b")
                checked_h1b += 1
                h = r.count("1")
                S = height_values(r, n, h)
                spread = max(S) - min(S)
                is_ch = r in ch_set
                if is_ch:
                    christoffel_conj_count += 1
                if (spread == n - 1) != is_ch:
                    fails_h1b += 1

    return {
        "checked_h1a": checked_h1a,
        "fails_h1a": fails_h1a,
        "checked_h1b": checked_h1b,
        "christoffel_conj_count": christoffel_conj_count,
        "fails_h1b": fails_h1b,
    }


# ---------------------------------------------------------------------------
# K2: H2a (single-shift LCE mismatch) & H2b (adjacent two-mismatch shift IFF)
# ---------------------------------------------------------------------------

def run_K2(mutant_m2: bool = False) -> dict:
    fails_h2a = 0
    checked_h2a = 0
    for n in range(2, 121):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            n_minus_q = n - q
            s = min(q, n_minus_q)
            use_c0 = (s == n_minus_q)
            L_test = (n - 2 + s) if mutant_m2 else (n - 1 + s)

            w = christoffel_word(h, n)
            for phi in range(n):
                checked_h2a += 1
                v = factor_of_W(w, phi, L_test)
                # Compute LCE(v, v[s:])
                d = 0
                while d + s < len(v) and v[d] == v[d + s]:
                    d += 1
                if d + s >= len(v):
                    fails_h2a += 1
                    continue
                if d > n - 2:
                    fails_h2a += 1
                    continue
                pair = (v[d], v[d + s])
                if use_c0:
                    cut = d + 1 if pair == ("1", "0") else d
                    if pair not in {("1", "0"), ("0", "1")} or (phi + cut) % n != 0:
                        fails_h2a += 1
                else:
                    cut = d + 1 if pair == ("0", "1") else d
                    if pair not in {("0", "1"), ("1", "0")} or (phi + cut) % n != (n - q) % n:
                        fails_h2a += 1

            # Sharpness witness at L = n - 2 + s (non-mutant)
            if not mutant_m2:
                phi_sharp = 1 if use_c0 else (n - q + 1) % n
                v_sharp = factor_of_W(w, phi_sharp, n - 2 + s)
                mismatches = [j for j in range(len(v_sharp) - s) if v_sharp[j] != v_sharp[j + s]]
                if len(mismatches) != 0:
                    fails_h2a += 1

    # H2b: Exhaustive check over ALL primitive binary necklaces 2 <= n <= 16
    fails_h2b = 0
    checked_h2b = 0
    if not mutant_m2:
        for n in range(2, 17):
            ch_map = {}
            for h in range(1, n):
                if math.gcd(h, n) == 1:
                    w = christoffel_word(h, n)
                    q = pow(h, -1, n)
                    ch_map[canonical_necklace(w)] = {q, n - q}
            for nec in primitive_binary_necklaces(n):
                checked_h2b += 1
                adj_shifts = set()
                for s in range(1, n):
                    D = [j for j in range(n) if nec[j] != nec[(j + s) % n]]
                    if len(D) == 2 and ((D[1] - D[0]) % n == 1 or (D[0] - D[1]) % n == 1):
                        adj_shifts.add(s)
                expected = ch_map.get(nec, set())
                if adj_shifts != expected:
                    fails_h2b += 1

    return {
        "checked_h2a": checked_h2a,
        "fails_h2a": fails_h2a,
        "checked_h2b": checked_h2b,
        "fails_h2b": fails_h2b,
    }


# ---------------------------------------------------------------------------
# K3: H3a, H3b, H3c (ambient local-period & two-square parse-free anchoring)
# ---------------------------------------------------------------------------

def run_K3(mutant_m3: bool = False) -> dict:
    rng = random.Random(20261209)
    fails_h3a = 0
    fails_h3b = 0
    checked_cuts_a = 0
    checked_cuts_b = 0
    checked_classes = 0

    flanks_2 = [format(i, "02b") for i in range(4)]

    for n in range(2, 41):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            checked_classes += 1
            q = pow(h, -1, n)
            n_minus_q = n - q
            M = max(q, n_minus_q)
            w = christoffel_word(h, n)

            L_a = 2 * n + M - 3
            L_b = 3 * M - 1
            margin_b = (M - 1) if mutant_m3 else M

            # Check sharp miss at L_a - 1 and L_b - 1 (existence of a phase with 0 interior critical cuts)
            if not mutant_m3:
                found_miss_a = False
                for phi in range(n):
                    crit_in = [
                        x for x in range(n - 1, (L_a - 1) - (n - 1) + 1)
                        if (phi + x) % n in (0, n_minus_q % n)
                    ]
                    if len(crit_in) == 0:
                        found_miss_a = True
                        break
                if not found_miss_a:
                    fails_h3a += 1

                found_miss_b = False
                for phi in range(n):
                    crit_in = [
                        x for x in range(M, (L_b - 1) - M + 1)
                        if (phi + x) % n in (0, n_minus_q % n)
                    ]
                    if len(crit_in) == 0:
                        found_miss_b = True
                        break
                if not found_miss_b:
                    fails_h3b += 1

            # Check every phase with adversarial ambient flankings
            for phi in range(n):
                v_a = factor_of_W(w, phi, L_a)
                v_b = factor_of_W(w, phi, L_b)
                # Build flanking pairs: all 16 2-letter flankings for n <= 12,
                # plus 2 random length-n flankings for all n <= 40
                flank_pairs = []
                if n <= 12:
                    for fl in flanks_2:
                        for fr in flanks_2:
                            flank_pairs.append((fl, fr))
                for _ in range(2):
                    fl = "".join(rng.choice("01") for _ in range(n))
                    fr = "".join(rng.choice("01") for _ in range(n))
                    flank_pairs.append((fl, fr))

                for fl, fr in flank_pairs:
                    # Test H3a on T_a = fl + v_a + fr
                    if not mutant_m3:
                        T_a = fl + v_a + fr
                        a = len(fl)
                        b = a + L_a
                        hits_a = 0
                        for x in range(a + n - 1, b - (n - 1) + 1):
                            checked_cuts_a += 1
                            res = (phi + (x - a)) % n
                            is_crit = res in (0, n_minus_q % n)
                            rho = local_period_finite(T_a, x)
                            if (rho >= n) != is_crit:
                                fails_h3a += 1
                            if a + n <= x <= b - n:
                                if (rho == n) != is_crit:
                                    fails_h3a += 1
                            if is_crit:
                                hits_a += 1
                                expected_letter = "0" if res == 0 else "1"
                                if T_a[x] != expected_letter:
                                    fails_h3a += 1
                        if hits_a < 1:
                            fails_h3a += 1

                    # Test H3b on T_b = fl + v_b + fr
                    T_b = fl + v_b + fr
                    a = len(fl)
                    b = a + L_b
                    hits_b = 0
                    for x in range(a + margin_b, b - margin_b + 1):
                        if x <= 0 or x >= len(T_b):
                            continue
                        checked_cuts_b += 1
                        res = (phi + (x - a)) % n
                        is_crit = res in (0, n_minus_q % n)
                        pred = P_two_square(T_b, x, q, n_minus_q)
                        if pred != is_crit:
                            fails_h3b += 1
                        if is_crit:
                            hits_b += 1
                            expected_letter = "0" if res == 0 else "1"
                            if T_b[x] != expected_letter:
                                fails_h3b += 1
                    if hits_b < 1:
                        fails_h3b += 1

    # H3c: explicit margin-violation witnesses
    fails_h3c = 0
    if not mutant_m3:
        # False positive at margin M - 1 = 2 (actually distance 1 from a) for w_{2,5} = 00101 (q=3, n-q=2, M=3)
        # Cut 3 in W has (n-q)=2-square W[1..3)=01 | W[3..5)=01, no 1-square, no 3-square.
        # Put v = W[2..10) = 10100101, flanked on left by "01" (flipping W[1]=0 to '1' at T[1]).
        # Cut x = a + 1 = 3 corresponds to residue 3 in W, distance 1 = (n-q)-1 < M from a.
        w25 = christoffel_word(2, 5)
        v25 = factor_of_W(w25, 2, 8)
        T_fp = "01" + v25 + "11"  # T_fp[1] = '1' != W[1] = '0'
        x_fp = 3  # residue (2 + 1) % 5 = 3 (non-critical!)
        if not P_two_square(T_fp, x_fp, 3, 2):
            fails_h3c += 1
        # Also false positive at exact distance M - 1 = 2:
        # For w_{2,5} = 00101, cut 1 has q=3-square W[-2..1)=010 | W[1..4)=010 (and 1-square 0|0, no 2-square).
        # Wait: at cut 1, P_{3,2} only tests 3-square and 2-square!
        # Start v at phi = 4 (W[4..12) = 10010100), so cut x = a + 2 is residue 1, distance 2 = M - 1 from a!
        # Flipping letter at a - 1 (residue 3, W[3] = 0 -> '1') destroys the 3-square 010|010 while cut 1 has no 2-square!
        v25_m = factor_of_W(w25, 4, 9)
        T_fp_m = "111" + v25_m + "00"  # a = 3, T[a-1]=T[2]='1' != W[3]='0'
        x_fp_m = 5  # a + 2 = a + (M - 1), residue (4 + 2) % 5 = 1 (non-critical!)
        if not P_two_square(T_fp_m, x_fp_m, 3, 2):
            fails_h3c += 1

        # False negative for rho(T, x) >= n at exact distance n - 2 = 3 for w_{1,5} = 00001 (n=5, h=1, q=1, n-q=4):
        # Critical cut 0 has W[-4..0) = 0001, W[0..4) = 0000.
        # Put v = W[1..8) = 0001000 (length 7), cut x = a + 4 is residue 0 (critical!), distance b - x = 3 = n - 2 from b!
        # Setting T[b] = '1' (flipping W[3]='0' to '1') creates the 4-square 0001 | 0001 centred at x!
        w15 = christoffel_word(1, 5)
        v15 = factor_of_W(w15, 1, 7)
        T_fn = "0" + v15 + "1"  # a = 1, b = 8, x = 5 (residue 0, b - x = 3 = n - 2), T[8] = '1'
        if local_period_finite(T_fn, 5) >= 5:
            fails_h3c += 1

    return {
        "checked_classes": checked_classes,
        "checked_cuts_a": checked_cuts_a,
        "fails_h3a": fails_h3a,
        "checked_cuts_b": checked_cuts_b,
        "fails_h3b": fails_h3b,
        "fails_h3c": fails_h3c,
    }


# ---------------------------------------------------------------------------
# K4: H4a (parse-free copy recovery) & H4b (O(1) phase-aligned run recovery)
# ---------------------------------------------------------------------------

def run_K4() -> dict:
    rng = random.Random(20261209 + 4)
    fails_h4a = 0
    checked_h4a = 0
    fails_h4b = 0
    checked_h4b = 0

    for n in range(2, 31):
        for h in range(1, n):
            if math.gcd(h, n) != 1:
                continue
            q = pow(h, -1, n)
            n_minus_q = n - q
            M = max(q, n_minus_q)
            w = christoffel_word(h, n)

            # H4a: embed non-periodic copy u = X + v + Y twice in T with different ambient flanks
            # and test recovery via both rho >= n and P_{q, n-q}
            for _ in range(3):
                checked_h4a += 1
                phi = rng.randrange(n)
                L_v = 2 * n + M - 3
                v = factor_of_W(w, phi, L_v)
                X = "".join(rng.choice("01") for _ in range(5))
                Y = "".join(rng.choice("01") for _ in range(5))
                u = X + v + Y
                pre = "".join(rng.choice("01") for _ in range(n + 3))
                mid = "".join(rng.choice("01") for _ in range(n + 4))
                suf = "".join(rng.choice("01") for _ in range(n + 3))
                T = pre + u + mid + u + suf
                i1 = len(pre)
                i2 = len(pre) + len(u) + len(mid)

                # Index all labelled anchors in T using rho(T, x) >= n
                idx_a = defaultdict(list)
                for x in range(1, len(T)):
                    if local_period_finite(T, x) >= n:
                        idx_a[T[x]].append(x)
                # Verify an interior anchor of occ 2 matches occ 1 at exact offset i2 - i1
                a2 = i2 + len(X)
                b2 = a2 + L_v
                recovered_a = False
                for x2 in range(a2 + n - 1, b2 - (n - 1) + 1):
                    if local_period_finite(T, x2) >= n:
                        for x1 in idx_a[T[x2]]:
                            if x1 >= x2:
                                break
                            if x2 - x1 == i2 - i1:
                                l_ext = lce_left(T, x1, x2)
                                r_ext = lce_right(T, x1, x2)
                                if x1 - l_ext <= i1 and x1 + r_ext >= i1 + len(u):
                                    recovered_a = True
                                    break
                    if recovered_a:
                        break
                if not recovered_a:
                    fails_h4a += 1

                # Same via P_{q, n-q}
                idx_b = defaultdict(list)
                for x in range(1, len(T)):
                    if P_two_square(T, x, q, n_minus_q):
                        idx_b[T[x]].append(x)
                recovered_b = False
                for x2 in range(a2 + M, b2 - M + 1):
                    if P_two_square(T, x2, q, n_minus_q):
                        for x1 in idx_b[T[x2]]:
                            if x1 >= x2:
                                break
                            if x2 - x1 == i2 - i1:
                                l_ext = lce_left(T, x1, x2)
                                r_ext = lce_right(T, x1, x2)
                                if x1 - l_ext <= i1 and x1 + r_ext >= i1 + len(u):
                                    recovered_b = True
                                    break
                    if recovered_b:
                        break
                if not recovered_b:
                    fails_h4a += 1

            # H4b: two runs R1, R2 with arbitrary drift; check O(1) formula against brute force
            for _ in range(8):
                checked_h4b += 1
                phi1 = rng.randrange(n)
                phi2 = rng.randrange(n)
                len1 = rng.randint(n, 4 * n)
                len2 = rng.randint(n, 3 * n)
                R1 = factor_of_W(w, phi1, len1)
                R2 = factor_of_W(w, phi2, len2)
                # Build T with dummy separation
                a1 = 3
                b1 = a1 + len1
                a2 = b1 + 5
                b2 = a2 + len2
                T = "000" + R1 + "11111" + R2 + "000"

                # Compute c0(R1), c0(R2) via height-extremum on first n letters
                S1 = height_values(T[a1 : a1 + n], n, h)
                S2 = height_values(T[a2 : a2 + n], n, h)
                c0_1 = a1 + max(range(n), key=lambda k: S1[k])
                c0_2 = a2 + max(range(n), key=lambda k: S2[k])

                # O(1) alignment formula
                r = (a2 - c0_2) % n
                s1 = a1 + ((c0_1 + r - a1) % n)
                pred_len = min(len2, b1 - s1)

                # Verify copy actually matches
                if T[s1 : s1 + pred_len] != T[a2 : a2 + pred_len]:
                    fails_h4b += 1
                    continue

                # Brute-force longest prefix of R2 occurring inside R1 (starting in [a1, b1) and ending <= b1)
                bf_best = 0
                for pos in range(a1, b1):
                    k = 0
                    while pos + k < b1 and k < len2 and T[pos + k] == T[a2 + k]:
                        k += 1
                    if k > bf_best:
                        bf_best = k
                if pred_len != bf_best:
                    fails_h4b += 1

    return {
        "checked_h4a": checked_h4a,
        "fails_h4a": fails_h4a,
        "checked_h4b": checked_h4b,
        "fails_h4b": fails_h4b,
    }


# ---------------------------------------------------------------------------
# K5: Small explicit example missed by whole grammar tokens
# ---------------------------------------------------------------------------

def run_K5() -> dict:
    # Lower Christoffel word w_{2,5} = 00101 (n=5, h=2, q=3, n-q=2, M=3, s=2)
    # Non-periodic copy u of length 17 containing maximal run v = (00101)^3 (length 15)
    # flanked by period-5-breaking letters: '0' on left (W[-1]=1) and '1' on right (W[0]=0).
    w = "00101"
    u = "0" + w * 3 + "1"  # length 17: 0 00101 00101 00101 1
    assert len(u) == 17

    # Construct small text T of length 42 containing u at i1 = 2 and i2 = 23:
    # T = "10" + u + "1101" + u + "01"
    # Let's check both an explicit SLP/grammar parse AND the deterministic LZ78 parse!
    pre = "10"
    mid = "1101"
    suf = "01"
    T = pre + u + mid + u + suf
    i1 = len(pre)            # 2
    i2 = len(pre) + len(u) + len(mid)  # 23
    L = len(u)               # 17
    assert len(T) == 42
    assert T[i1 : i1 + L] == u and T[i2 : i2 + L] == u

    # 1. Explicit SLP / grammar parse of T (fixed-width 4-letter top-level tokens where possible,
    #    wait: let's design a clean SLP whose top-level parse cuts occ 1 and occ 2 with ZERO shared tokens!).
    #    Inspect T[0..42):
    #    T[0:2]   = "10"
    #    T[2:19]  = "00010100101001011"  (u, occ 1)
    #    T[19:23] = "1101"
    #    T[23:40] = "00010100101001011"  (u, occ 2)
    #    T[40:42] = "01"
    #    Choose explicit SLP top-level token boundaries (nonterminal yields of lengths 3..5):
    #    Occ 1 (2..19) covered by: [0,5)="10000", [5,10)="10100", [10,15)="10100", [15,20)="10111"
    #      Wait: inside occ 1, tokens are "10000" (crosses start), "10100", "10100", "10111" (crosses end).
    #      Better: use tokens cleanly of length 3..5:
    #      Let's check boundaries:
    #      0, 3, 8, 13, 18, 22, 26, 30, 34, 38, 42
    #      [0,3)="100", [3,8)="00101", [8,13)="00101", [13,18)="00101", [18,22)="1110",
    #      [22,26)="1000", [26,30)="1010", [30,34)="0101", [34,38)="0010", [38,42)="1101"
    #      CHECK THOSE TOKENS!
    #      Occ 1 tokens (overlapping [2,19)): "100", "00101", "00101", "00101", "1110"
    #      Occ 2 tokens (overlapping [23,40)): "1000", "1010", "0101", "0010", "1101"
    #      INTERSECTION OF TOKEN SETS: EMPTY!!
    #      AND aligned boundaries inside u:
    #        Occ 1 interior boundaries relative to i1=2: {1, 6, 11, 16}
    #        Occ 2 interior boundaries relative to i2=23: {3, 7, 11, 15} -> oops 11 collides!
    #      Shift occ 2 boundaries by +1:
    #      22, 27, 31, 35, 39, 42 -> relative to i2=23: {4, 8, 12, 16} -> 16 collides!
    #      Use 21, 25, 29, 33, 37, 42 -> relative to i2=23: {2, 6, 10, 14} -> 6 collides!
    #      Use 22, 25, 28, 32, 36, 40, 42 -> relative to i2=23: {2, 5, 9, 13, 17} -> DISJOINT from {1, 6, 11, 16}!!
    #      Check tokens for [0,3,8,13,18,22,25,28,32,36,40,42]:
    #        Occ 1 overlapping [2,19):
    #          [0,3)="100", [3,8)="00101", [8,13)="00101", [13,18)="00101", [18,22)="1110"
    #        Occ 2 overlapping [23,40):
    #          [22,25)="100", wait "100" repeats! Make [21,25)="0100"!
    #        Check [0,3,8,13,18,21,25,28,32,36,40,42]:
    #          [18,21)="111", [21,25)="0100", [25,28)="010", [28,32)="1001", [32,36)="0100", [36,40)="1011", [40,42)="01"
    #        Occ 1 boundaries rel i1=2 in [0,17]: {1, 6, 11, 16}
    #        Occ 2 boundaries rel i2=23 in [0,17]: {2, 5, 9, 13, 17}
    #        Intersection of interior boundaries: EMPTY!
    #        Occ 1 token strings (overlapping [2,19)): {"100", "00101", "111"}
    #        Occ 2 token strings (overlapping [23,40)): {"0100", "010", "1001", "1011"}
    #        Intersection of token string sets: EMPTY!!
    slp_bounds = [0, 3, 8, 13, 18, 21, 25, 28, 32, 36, 40, 42]
    slp_tokens = [(slp_bounds[k], slp_bounds[k + 1], T[slp_bounds[k] : slp_bounds[k + 1]]) for k in range(len(slp_bounds) - 1)]
    assert "".join(tok for _, _, tok in slp_tokens) == T

    occ1_slp = [t for t in slp_tokens if t[1] > i1 and t[0] < i1 + L]
    occ2_slp = [t for t in slp_tokens if t[1] > i2 and t[0] < i2 + L]
    slp_shared_strings = {t[2] for t in occ1_slp} & {t[2] for t in occ2_slp}
    slp_rel1 = {b - i1 for b in slp_bounds if i1 <= b <= i1 + L}
    slp_rel2 = {b - i2 for b in slp_bounds if i2 <= b <= i2 + L}
    slp_aligned_bounds = slp_rel1 & slp_rel2

    # 2. Deterministic LZ78 parse of the exact same T
    lz_tokens = lz78_parse(T)
    assert "".join(tok for _, _, tok in lz_tokens) == T
    # Check aligned whole tokens between occ 1 and occ 2:
    # A whole token [a, b) lies inside [i1, i1+L) and matches [a+delta, b+delta) as a whole token in LZ78
    delta = i2 - i1
    lz_intervals = {(a, b) for a, b, _ in lz_tokens}
    lz_aligned_whole = [
        (a, b, tok)
        for a, b, tok in lz_tokens
        if i1 <= a and b <= i1 + L and (a + delta, b + delta) in lz_intervals
    ]
    # Also check shared token strings strictly inside occ 1 vs occ 2 in LZ78
    occ1_lz_in = [tok for a, b, tok in lz_tokens if i1 <= a and b <= i1 + L]
    occ2_lz_in = [tok for a, b, tok in lz_tokens if i2 <= a and b <= i2 + L]
    lz_shared_strings = set(occ1_lz_in) & set(occ2_lz_in)

    # 3. Verify all three constructions locate the exact copy [2, 19) <-> [23, 40)
    n, h, q, n_minus_q, M, s = 5, 2, 3, 2, 3, 2
    # Maximal period-5 runs inside occ 1 and occ 2: v1 = T[3:18], v2 = T[24:39]
    a1, b1 = 3, 18
    a2, b2 = 24, 39

    # Construction 1 (Height-extremum on 5 letters of each run)
    S1 = height_values(T[a1 : a1 + n], n, h)
    S2 = height_values(T[a2 : a2 + n], n, h)
    c0_1 = a1 + max(range(n), key=lambda k: S1[k])
    c0_2 = a2 + max(range(n), key=lambda k: S2[k])
    c1_1 = a1 + min(range(n), key=lambda k: S1[k])
    c1_2 = a2 + min(range(n), key=lambda k: S2[k])
    ext_l1 = lce_left(T, c0_1, c0_2)
    ext_r1 = lce_right(T, c0_1, c0_2)
    rec1 = (c0_1 - ext_l1, c0_1 + ext_r1, c0_2 - ext_l1, c0_2 + ext_r1)

    # Construction 2 (Single-shift LCE mismatch with s = n - q = 2)
    d1 = lce_right(T, a1, a1 + s)
    cut2_1 = a1 + (d1 + 1 if (T[a1 + d1], T[a1 + d1 + s]) == ("1", "0") else d1)
    d2 = lce_right(T, a2, a2 + s)
    cut2_2 = a2 + (d2 + 1 if (T[a2 + d2], T[a2 + d2 + s]) == ("1", "0") else d2)
    ext_l2 = lce_left(T, cut2_1, cut2_2)
    ext_r2 = lce_right(T, cut2_1, cut2_2)
    rec2 = (cut2_1 - ext_l2, cut2_1 + ext_r2, cut2_2 - ext_l2, cut2_2 + ext_r2)

    # Construction 3a (Ambient local-period rho(T, x) >= 5, zero rotation/run-boundary data)
    anchors_3a = [(x, T[x]) for x in range(1, len(T)) if local_period_finite(T, x) >= n]
    occ1_3a = [(x, ch) for x, ch in anchors_3a if a1 + n - 1 <= x <= b1 - (n - 1)]
    occ2_3a = [(x, ch) for x, ch in anchors_3a if a2 + n - 1 <= x <= b2 - (n - 1)]

    # Construction 3b (Ambient two-square P_{3,2}(T, x), zero run-boundary data)
    anchors_3b = [(x, T[x]) for x in range(1, len(T)) if P_two_square(T, x, q, n_minus_q)]
    occ1_3b = [(x, ch) for x, ch in anchors_3b if a1 + M <= x <= b1 - M]
    occ2_3b = [(x, ch) for x, ch in anchors_3b if a2 + M <= x <= b2 - M]

    # Verify exact copy recovery from first matching pair in 3a and 3b
    pair_3a = next(((x1, x2) for x1, c1 in occ1_3a for x2, c2 in occ2_3a if c1 == c2 and x2 - x1 == delta), None)
    pair_3b = next(((x1, x2) for x1, c1 in occ1_3b for x2, c2 in occ2_3b if c1 == c2 and x2 - x1 == delta), None)
    assert pair_3a is not None and pair_3b is not None
    rec3a = (pair_3a[0] - lce_left(T, *pair_3a), pair_3a[0] + lce_right(T, *pair_3a),
             pair_3a[1] - lce_left(T, *pair_3a), pair_3a[1] + lce_right(T, *pair_3a))
    rec3b = (pair_3b[0] - lce_left(T, *pair_3b), pair_3b[0] + lce_right(T, *pair_3b),
             pair_3b[1] - lce_left(T, *pair_3b), pair_3b[1] + lce_right(T, *pair_3b))

    expected_rec = (i1, i1 + L, i2, i2 + L)
    fails = 0
    if len(slp_shared_strings) != 0 or len(slp_aligned_bounds) != 0:
        fails += 1
    if len(lz_aligned_whole) != 0 or len(lz_shared_strings) != 0:
        fails += 1
    if not (rec1 == expected_rec and rec2 == expected_rec and rec3a == expected_rec and rec3b == expected_rec):
        fails += 1

    return {
        "T": T,
        "u": u,
        "i1": i1,
        "i2": i2,
        "slp_occ1": occ1_slp,
        "slp_occ2": occ2_slp,
        "slp_shared_strings": slp_shared_strings,
        "slp_aligned_bounds": slp_aligned_bounds,
        "lz_tokens": lz_tokens,
        "lz_aligned_whole": lz_aligned_whole,
        "lz_shared_strings": lz_shared_strings,
        "c0_pair": (c0_1, c0_2),
        "c1_pair": (c1_1, c1_2),
        "lce_cut_pair": (cut2_1, cut2_2),
        "occ1_3a": occ1_3a,
        "occ2_3a": occ2_3a,
        "occ1_3b": occ1_3b,
        "occ2_3b": occ2_3b,
        "recovered": rec1,
        "fails": fails,
    }


# ---------------------------------------------------------------------------
# K6: Failure modes off the Christoffel family (H6a-d)
# ---------------------------------------------------------------------------

def run_K6() -> dict:
    fails = 0

    # H6a, H6b, H6c exhaustive over all primitive binary necklaces 2 <= n <= 16
    coprime_checked = 0
    coprime_non_ch_min = None
    tied_any_min = None
    tied_both_min = None
    no_two_mismatch_min = None
    no_two_mismatch_coprime_min = None
    ge3_crit_min = None
    ge3_crit_coprime_min = None
    two_crit_non_ch_coprime_checked = 0
    two_crit_non_ch_coprime_p_fails = 0  # count that break P_{q, n-q}

    for n in range(2, 17):
        ch_necs = set()
        for h in range(1, n):
            if math.gcd(h, n) == 1:
                ch_necs.add(canonical_necklace(christoffel_word(h, n)))

        for nec in primitive_binary_necklaces(n):
            h = nec.count("1")
            g = math.gcd(h, n)
            is_ch = nec in ch_necs
            S = height_values(nec, n, h)
            max_idxs = [k for k, v in enumerate(S) if v == max(S)]
            min_idxs = [k for k, v in enumerate(S) if v == min(S)]
            crits = critical_residues_periodic(nec)

            if g == 1:
                coprime_checked += 1
                # H6a: argmax and argmin must be unique and ALWAYS critical cuts of nec^Z
                if len(max_idxs) != 1 or len(min_idxs) != 1:
                    fails += 1
                else:
                    k0, k1 = max_idxs[0], min_idxs[0]
                    if k0 not in crits or k1 not in crits:
                        fails += 1
                    if nec[k0] != "0" or nec[(k0 - 1) % n] != "1":
                        fails += 1
                    if nec[k1] != "1" or nec[(k1 - 1) % n] != "0":
                        fails += 1
                if not is_ch:
                    if max(S) - min(S) <= n - 1:
                        fails += 1
                    if coprime_non_ch_min is None:
                        coprime_non_ch_min = (n, nec, max(S) - min(S))
            else:
                if (len(max_idxs) > 1 or len(min_idxs) > 1) and tied_any_min is None:
                    tied_any_min = (n, nec, max_idxs, min_idxs)
                if len(max_idxs) > 1 and len(min_idxs) > 1 and tied_both_min is None:
                    tied_both_min = (n, nec, max_idxs, min_idxs)

            # H6b: shifts with |D_s| == 2
            has_two_mismatch = False
            for s in range(1, n):
                D = [j for j in range(n) if nec[j] != nec[(j + s) % n]]
                if len(D) == 2:
                    has_two_mismatch = True
                    break
            if not has_two_mismatch:
                if no_two_mismatch_min is None:
                    no_two_mismatch_min = (n, nec)
                if g == 1 and no_two_mismatch_coprime_min is None:
                    no_two_mismatch_coprime_min = (n, nec)

            # H6c: >= 3 critical cuts and 2-critical-cut non-Christoffel coprime P_{q,n-q} breakdown
            if len(crits) >= 3:
                if ge3_crit_min is None:
                    ge3_crit_min = (n, nec, crits)
                if g == 1 and ge3_crit_coprime_min is None:
                    ge3_crit_coprime_min = (n, nec, crits)
            elif len(crits) == 2 and not is_ch and g == 1:
                two_crit_non_ch_coprime_checked += 1
                q = pow(h, -1, n)
                n_minus_q = n - q
                # Test P_{q, n-q} on a periodic extension of length 4n
                W_big = nec * 5
                false_pos = 0
                for i in range(n):
                    x = 2 * n + i
                    pred = P_two_square(W_big, x, q, n_minus_q)
                    if pred != (i in crits):
                        false_pos += 1
                if false_pos > 0:
                    two_crit_non_ch_coprime_p_fails += 1

    # Verify all 2-critical-cut non-Christoffel coprime classes break P_{q, n-q}
    if two_crit_non_ch_coprime_checked == 0 or two_crit_non_ch_coprime_p_fails != two_crit_non_ch_coprime_checked:
        fails += 1

    # H6d: ternary standard episturmian root 0102
    ep = "0102"
    ep_crits = critical_residues_periodic(ep)
    if ep_crits != [0, 1, 2, 3]:
        fails += 1

    # H6d: Thue-Morse prefix of length 4096 has zero factors of period n >= 2 with length >= 2n + 1
    # (hence zero factors attaining 2n + M - 3 for n >= 3, and zero attaining 3M - 1 for M >= 2?
    # Wait: for M >= 2, check whether 3M - 1 <= 2n! When n = 3, M = 2, 3M - 1 = 5 <= 6 = 2n!
    # CHECK THAT CAREFULLY! Does Thue-Morse have a factor of length 5 with Christoffel period 3?!
    # Thue-Morse: 0110100110010110...
    # Length 5, period 3: "01101" HAS PERIOD 3 (root 011, Christoffel w_{2,3})!
    # We MUST test the EXACT frozen rule in K6 honestly!)
    tm = "".join(str(bin(i).count("1") % 2) for i in range(4096))
    # Count factors of Thue-Morse of period n >= 2 attaining length >= 2n + M - 3 (n >= 3) or >= 3M - 1 (M >= 2)
    # Using exact period-n runs in tm:
    tm_hits_rho = 0
    tm_hits_two_sq = 0
    tm_sample_two_sq = []
    # Check all periods p = 2..100 (and verify max exponent <= 2 by checking no overlap uau for |u| <= 2048?
    # Actually Thue-Morse is overlap-free: no factor of length 2p + 1 with period p!
    # So for any p >= 2, max length of a period-p factor in tm is <= 2p!)
    max_exp_violation = 0
    for p in range(1, 2048):
        # Check if any index i has tm[i : i + p + 1] == tm[i + p : i + 2*p + 1] (exponent > 2)
        # Fast scan via run-length of matches tm[j] == tm[j + p]
        run = 0
        for j in range(4096 - p):
            if tm[j] == tm[j + p]:
                run += 1
                if run >= p + 1:
                    max_exp_violation += 1
            else:
                run = 0
    # Now check specifically for small p where 2p + M - 3 <= 2p or 3M - 1 <= 2p:
    # Note 2p + M - 3 <= 2p iff M <= 3! Since M >= ceil(p/2), M <= 3 implies p <= 6!
    # And 3M - 1 <= 2p iff 3*ceil(p/2) - 1 <= 2p, which holds for ALL p >= 3 (Wait: for p=5, M=3, 3M-1=8 <= 10=2p!!)!
    # OH!! Check EVERY p = 2..50 against tm!
    for p in range(2, 51):
        # Find maximal period-p runs in tm
        j = 0
        while j < 4096 - p:
            if tm[j] == tm[j + p]:
                start = j
                while j < 4096 - p and tm[j] == tm[j + p]:
                    j += 1
                end = j + p
                length = end - start
                root = tm[start : start + p]
                # Check if root is primitive and Christoffel
                if is_primitive(root):
                    h_r = root.count("1")
                    if 1 <= h_r < p and math.gcd(h_r, p) == 1:
                        S_r = height_values(root, p, h_r)
                        if max(S_r) - min(S_r) == p - 1:
                            q_r = pow(h_r, -1, p)
                            M_r = max(q_r, p - q_r)
                            if p >= 3 and length >= 2 * p + M_r - 3:
                                tm_hits_rho += 1
                            if M_r >= 2 and length >= 3 * M_r - 1:
                                tm_hits_two_sq += 1
                                if len(tm_sample_two_sq) < 5:
                                    tm_sample_two_sq.append((p, h_r, M_r, length, tm[start:end]))
            else:
                j += 1

    return {
        "fails": fails,
        "coprime_checked": coprime_checked,
        "coprime_non_ch_min": coprime_non_ch_min,
        "tied_any_min": tied_any_min,
        "tied_both_min": tied_both_min,
        "no_two_mismatch_min": no_two_mismatch_min,
        "no_two_mismatch_coprime_min": no_two_mismatch_coprime_min,
        "ge3_crit_min": ge3_crit_min,
        "ge3_crit_coprime_min": ge3_crit_coprime_min,
        "two_crit_non_ch_coprime_checked": two_crit_non_ch_coprime_checked,
        "two_crit_non_ch_coprime_p_fails": two_crit_non_ch_coprime_p_fails,
        "ep_crits": ep_crits,
        "tm_max_exp_gt_2": max_exp_violation,
        "tm_hits_rho": tm_hits_rho,
        "tm_hits_two_sq": tm_hits_two_sq,
        "tm_sample_two_sq": tm_sample_two_sq,
    }


def main() -> None:
    print("=== K1 (H1a, H1b) ===")
    r1 = run_K1(False)
    print(r1)
    assert r1["fails_h1a"] == 0 and r1["fails_h1b"] == 0

    print("\n=== K2 (H2a, H2b) ===")
    r2 = run_K2(False)
    print(r2)
    assert r2["fails_h2a"] == 0 and r2["fails_h2b"] == 0

    print("\n=== K3 (H3a, H3b, H3c) ===")
    r3 = run_K3(False)
    print(r3)
    assert r3["fails_h3a"] == 0 and r3["fails_h3b"] == 0 and r3["fails_h3c"] == 0

    print("\n=== K4 (H4a, H4b) ===")
    r4 = run_K4()
    print(r4)
    assert r4["fails_h4a"] == 0 and r4["fails_h4b"] == 0

    print("\n=== K5 (H5: small explicit example) ===")
    r5 = run_K5()
    for k, v in r5.items():
        print(f"  {k}: {v}")
    assert r5["fails"] == 0

    print("\n=== K6 (H6a-d: off-Christoffel failure modes) ===")
    r6 = run_K6()
    for k, v in r6.items():
        print(f"  {k}: {v}")
    assert r6["fails"] == 0

    print("\n=== MUTANTS (must fail cleanly) ===")
    m1 = run_K1(True)
    m2 = run_K2(True)
    m3 = run_K3(True)
    print(f"  m1 (k1 shifted +1): fails_h1a = {m1['fails_h1a']}")
    print(f"  m2 (L = n - 2 + s): fails_h2a = {m2['fails_h2a']}")
    print(f"  m3 (margin = M - 1): fails_h3b = {m3['fails_h3b']}")
    assert m1["fails_h1a"] > 0 and m2["fails_h2a"] > 0 and m3["fails_h3b"] > 0

    print("\nALL FROZEN CHECKS AND MUTANTS COMPLETED.")


if __name__ == "__main__":
    main()
