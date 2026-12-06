"""Verify k-bonacci nested BWT identity, perfect-vs-general clustering under derivation,
first-letter-boundary deficit bound, and H3 branching-width dichotomy across dendric families.
"""
from __future__ import annotations

import itertools
import random
from return_derivation import (
    branching_interval,
    bwt_string,
    cyclic_occurrences,
    cyclic_prefix,
    decompose_right_extension,
    derive_multiset,
    derive_single,
    ebwt_rows,
    ebwt_string,
    extension_graph,
    is_tree_bipartite,
    primitive_root,
    run_count,
    standard_kbonacci,
)


def rle(L):
    out = []
    for ch in L:
        if out and out[-1][0] == ch:
            out[-1] = (ch, out[-1][1] + 1)
        else:
            out.append((ch, 1))
    return out


def rle_str(L):
    return " ".join(f"{c}^{m}" for c, m in rle(L))


def kbonacci_w_k(k: int) -> tuple[int, ...]:
    """The k-th palindromic marker w_k = sigma^(k-1)(0) ... sigma(0) 0."""
    parts = []
    for step in range(k - 1, -1, -1):
        parts.extend(standard_kbonacci(k, step))
    return tuple(parts)


def check_kbonacci_nesting():
    print("=== k-bonacci Exact Nested BWT Identity ===")
    for k, max_n in [(2, 10), (3, 12), (4, 11), (5, 11), (6, 12)]:
        wk = kbonacci_w_k(k)
        print(f"\nk={k}, |w_k|={len(wk)}, w_k={wk if len(wk) <= 20 else str(wk[:12]) + '...'}:")
        for n in range(k, max_n + 1):
            wn = standard_kbonacci(k, n)
            wn_prev = standard_kbonacci(k, n - k)
            Ln = bwt_string(wn)
            Lprev = bwt_string(wn_prev)
            # Find the w_k block in BWT(wn)
            rows = ebwt_rows([wn])
            occs = set(cyclic_occurrences(wn, wk))
            w_idx = [r for r, (_, pos) in enumerate(rows) if pos in occs]
            assert w_idx == list(range(w_idx[0], w_idx[-1] + 1)), "not contiguous!"
            lo, hi = w_idx[0], w_idx[-1] + 1
            mid = Ln[lo:hi]
            pref = Ln[:lo]
            suff = Ln[hi:]
            match = (mid == Lprev)
            if not match:
                print(f"  MISMATCH at k={k}, n={n}!")
            if n <= k + 5:
                print(f"  n={n:2d} (|w|={len(wn):4d}, r={run_count(Ln):2d}, r_prev={run_count(Lprev):2d}, "
                      f"diff={run_count(Ln)-run_count(Lprev)}): "
                      f"pref=[{rle_str(pref)}] | mid==L_{{n-k}}:{match} | suff=[{rle_str(suff)}]")


def check_perfect_clustering_derivation():
    print("\n=== Perfect Clustering vs General Clustering Under Derivation (d=3, n<=14) ===")
    d = 3
    pi_perf = (2, 1, 0)
    total_perf = 0
    nonperf_hits = []
    for n in range(3, 15):
        for c0 in range(1, n - 1):
            for c1 in range(1, n - c0):
                c2 = n - c0 - c1
                L = (2,) * c2 + (1,) * c1 + (0,) * c0
                # Invert single cycle
                F_order = sorted(range(n), key=lambda i: (L[i], i))
                seen = [False] * n
                cur = 0
                word = []
                ok = True
                for _ in range(n):
                    if seen[cur]:
                        ok = False
                        break
                    seen[cur] = True
                    word.append(L[F_order[cur]])
                    cur = F_order[cur]
                if not ok or cur != 0:
                    continue
                T = tuple(word)
                _, mult = primitive_root(T)
                if mult != 1:
                    continue
                total_perf += 1
                factors = set()
                for m in range(1, n):
                    for i in range(n):
                        factors.add(cyclic_prefix(T, i, m))
                for w in factors:
                    D, eta, _ = derive_single(T, w)
                    LD = bwt_string(D)
                    is_D_perf = all(LD[i] >= LD[i + 1] for i in range(len(LD) - 1))
                    is_D_clust = (run_count(LD) == len(eta))
                    assert is_D_clust, f"Clustering failed for T={T}, w={w}!"
                    if not is_D_perf and len(nonperf_hits) < 6:
                        is_pal = (w == w[::-1])
                        nonperf_hits.append((n, T, w, is_pal, D, LD, eta))
    print(f"Perfectly clustering ternary words n<=14: {total_perf}, non-perfect derived hits (capped 6): {len(nonperf_hits)}")
    for h in nonperf_hits:
        n, T, w, is_pal, D, LD, eta = h
        print(f"  n={n}, T={T}, w={w} (pal={is_pal}) -> D={D}, L_D={LD}, eta={eta}")


def check_h3_branching_dichotomy():
    print("\n=== H3: Branching-Width Dichotomy (Arnoux-Rauzy vs 3-IET/Clustering vs Christoffel) ===")
    # 1. Sum-of-widths identity check (with exact boundary adjustment for w = b^m)
    rng = random.Random(77)
    sum_fails = 0
    sum_checked = 0
    for _ in range(2000):
        d = rng.choice([2, 3, 4])
        n = rng.randint(6, 25)
        T = tuple(rng.randrange(d) for _ in range(n))
        T, _ = primitive_root(T)
        n = len(T)
        if n < 3:
            continue
        w = cyclic_prefix(T, rng.randrange(n), rng.randint(1, min(4, n - 1)))
        D, eta, occs = derive_single(T, w)
        _, ep, _ = extension_graph(T, w)
        # For each b in E^+(w), count return words r whose r+w starts with w+(b,)
        widths = [len(branching_interval(w, w + (b,), eta)) for b in sorted(ep)]
        if sum(widths) != len(eta):
            sum_fails += 1
        sum_checked += 1
    print(f"Sum-of-widths identity: checked={sum_checked}, fails={sum_fails}")

    # 2. Tribonacci t_8 (|t_8|=149): check all bispecial factors up to length 25
    t8 = standard_kbonacci(3, 8)
    ar_bispecials = []
    for m in range(1, 25):
        seen_w = set()
        for i in range(len(t8)):
            w = cyclic_prefix(t8, i, m)
            if w in seen_w:
                continue
            seen_w.add(w)
            em, ep, eb = extension_graph(t8, w)
            if len(em) >= 2 and len(ep) >= 2:
                D, eta, _ = derive_single(t8, w)
                widths = [len(branching_interval(w, w + (b,), eta)) for b in sorted(ep)]
                ar_bispecials.append((m, w, len(em), len(ep), len(eta), widths, is_tree_bipartite(em, ep, eb)))
    print(f"Tribonacci t_8 bispecials (1<=|w|<25): {len(ar_bispecials)}")
    for rec in ar_bispecials[:8]:
        m, w, ldeg, rdeg, nret, widths, tree = rec
        print(f"  |w|={m:2d}, l={ldeg}, r={rdeg}, |R|={nret}, widths={widths}, tree={tree}")

    # 3. A long perfectly clustering ternary word (3-IET), e.g. L = 2^13 1^21 0^34 (wait: check single cycle!)
    found_iet = None
    for n in range(40, 60):
        for c2 in range(10, 20):
            for c1 in range(12, 22):
                c0 = n - c1 - c2
                if c0 < 10:
                    continue
                L = (2,) * c2 + (1,) * c1 + (0,) * c0
                F_order = sorted(range(n), key=lambda i: (L[i], i))
                seen = [False] * n
                cur = 0
                word = []
                ok = True
                for _ in range(n):
                    if seen[cur]:
                        ok = False
                        break
                    seen[cur] = True
                    word.append(L[F_order[cur]])
                    cur = F_order[cur]
                if ok and cur == 0:
                    T = tuple(word)
                    if primitive_root(T)[1] == 1:
                        found_iet = (n, (c0, c1, c2), T)
                        break
            if found_iet:
                break
        if found_iet:
            break
    n, cnts, T = found_iet
    print(f"\nSymmetric 3-IET (perfectly clustering) word n={n}, counts={cnts}, r(BWT)={run_count(bwt_string(T))}:")
    iet_rs = []
    for m in range(1, 15):
        seen_w = set()
        for i in range(n):
            w = cyclic_prefix(T, i, m)
            if w in seen_w:
                continue
            seen_w.add(w)
            em, ep, eb = extension_graph(T, w)
            if len(ep) >= 2:
                D, eta, _ = derive_single(T, w)
                widths = [len(branching_interval(w, w + (b,), eta)) for b in sorted(ep)]
                iet_rs.append((m, len(em), len(ep), len(eta), widths, is_tree_bipartite(em, ep, eb)))
    print(f"  Right-special factors (1<=|w|<15): {len(iet_rs)}")
    for rec in iet_rs[:10]:
        m, ldeg, rdeg, nret, widths, tree = rec
        print(f"  |w|={m:2d}, l={ldeg}, r={rdeg}, |R|={nret}, widths={widths}, tree={tree}")


def check_ebwt_monotonicity_and_fb_deficit():
    print("\n=== Multi-necklace eBWT Monotonicity & First-Letter-Boundary Deficit Bound ===")
    rng = random.Random(2026)
    checked = 0
    mono_fails = 0
    fb_fails = 0
    ret_bound_fails = 0
    for _ in range(2000):
        c = rng.randint(1, 4)
        d = rng.choice([2, 3, 4])
        M = []
        for _ in range(c):
            T = tuple(rng.randrange(d) for _ in range(rng.randint(3, 12)))
            M.append(primitive_root(T)[0])
        L_M = ebwt_string(M)
        rows_M = ebwt_rows(M)
        F_M = tuple(M[idx][pos] for idx, pos in rows_M)
        r_M = run_count(L_M)
        b_fb = sum(1 for i in range(len(L_M) - 1) if F_M[i] != F_M[i + 1] and L_M[i] != L_M[i + 1])
        T0 = M[0]
        w = cyclic_prefix(T0, rng.randrange(len(T0)), rng.randint(1, len(T0)))
        D_M, eta, active, active_occs = derive_multiset(M, w)
        L_D = ebwt_string(D_M)
        r_D = run_count(L_D)
        checked += 1
        if r_D > r_M:
            mono_fails += 1
        if r_D > r_M - b_fb:
            fb_fails += 1
        if len(eta) > r_M - b_fb:
            ret_bound_fails += 1
    print(f"Checked={checked}, mono_fails={mono_fails}, fb_deficit_fails={fb_fails}, ret_bound_fails={ret_bound_fails}")


if __name__ == "__main__":
    check_kbonacci_nesting()
    check_perfect_clustering_derivation()
    check_h3_branching_dichotomy()
    check_ebwt_monotonicity_and_fb_deficit()
