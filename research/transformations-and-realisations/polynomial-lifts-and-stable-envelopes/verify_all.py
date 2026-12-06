"""Frozen reproducible verification suite (V1-V10) for:
  transformations-and-realisations--polynomial-lifts-and-stable-envelopes

Run from the investigation directory or repository root:
  python3 verify_all.py
"""

from __future__ import annotations

import itertools
import random
import time
from math import ceil, comb
from typing import Dict, List, Sequence, Tuple

from obs_envelopes import (
    BlockRotationMaskReturn,
    ConditionedLinearReturn,
    CyclicObservationOracle,
    DirectLinearReturn,
    anf_degree,
    anf_mobius,
    berlekamp_massey_gf2,
    block_diag,
    block_rotation_matrix,
    classify_hyperplane_induction,
    companion_matrix,
    cyclic_observation_space,
    exact_return_map,
    gf_mul,
    gf_pow,
    gf_subfield_degree,
    gf_trace,
    guarded_algebra_dimensions,
    jordan_block_unipotent,
    mat_is_invertible,
    mat_pow,
    mat_vec,
    max_trajectory_lc,
    pullback_tt,
    rm_minimal_polynomial,
    section_indicator_tt,
    system_order,
)

PRIMS: Dict[int, int] = {
    3: 0b1011,            # X^3 + X + 1
    4: 0b10011,           # X^4 + X + 1
    5: 0b100101,          # X^5 + X^2 + 1
    6: 0b1000011,         # X^6 + X + 1
    7: 0b10000011,        # X^7 + X + 1
    8: 0b100011101,       # X^8 + X^4 + X^3 + X^2 + 1
    9: 0b1000010001,      # X^9 + X^4 + 1
    10: 0b10000001001,    # X^10 + X^3 + 1
    11: 0b100000000101,   # X^11 + X^2 + 1
    12: 0b1000001010011,  # X^12 + X^6 + X^4 + X + 1
}


def random_gl(d: int, rng: random.Random) -> Tuple[int, ...]:
    while True:
        M = tuple(rng.randrange(1, 1 << d) for _ in range(d))
        if mat_is_invertible(M):
            return M


def check_V1() -> None:
    """V1: Graded exterior action, sharp recurrence return/hitting bounds,
    affine-shift drop (0 not in B), and F_3 degree-(q-1)k check.
    """
    print("=== V1: Return/hitting bounds, affine-shift drop, and F_q degree check ===")
    rng = random.Random(2026120601)
    checked = 0
    for d in [4, 5, 6]:
        N = 1 << d
        for _ in range(25):
            A = random_gl(d, rng)
            T = [mat_vec(A, v) for v in range(N)]
            for k in [1, 2, 3]:
                # Pick k linearly independent covectors
                eqs = []
                basis = {}
                while len(eqs) < k:
                    l = rng.randrange(1, N)
                    r = l
                    while r:
                        msb = r.bit_length() - 1
                        if msb in basis:
                            r ^= basis[msb]
                        else:
                            basis[msb] = r
                            eqs.append((l, 0))
                            break
                for shift_mode in [0, 1]:
                    if shift_mode == 1:
                        eqs_use = [(eqs[0][0], 1)] + eqs[1:]
                    else:
                        eqs_use = eqs
                    tt_B = section_indicator_tt(d, eqs_use)
                    L, mu, orbit = cyclic_observation_space(T, tt_B)
                    D_rm = sum(comb(d, i) for i in range(k + 1))
                    if shift_mode == 0:
                        assert L <= D_rm
                    else:
                        assert L <= D_rm - 1, f"Affine-shift drop violated: L={L} > {D_rm-1}"
                    # Check hitting-time and return-time bounds on ALL states
                    oracle = CyclicObservationOracle(L=L, mu_poly=mu)
                    taus, _ = exact_return_map(T, tt_B)
                    if taus:
                        assert max(taus.values()) <= L
                    for v in range(N):
                        phi = 0
                        cur = v
                        for t in range(L):
                            if (tt_B >> cur) & 1:
                                phi |= 1 << t
                            cur = T[cur]
                        hit = oracle.first_hit_time(phi)
                        # Verify directly whether orbit of v ever meets B
                        cur = v
                        direct_hit = None
                        for t in range(N):
                            if (tt_B >> cur) & 1:
                                direct_hit = t
                                break
                            cur = T[cur]
                        assert hit == direct_hit, f"Hit mismatch: {hit} vs {direct_hit}"
                        if (tt_B >> v) & 1:
                            tau_o, _ = oracle.return_time_and_next_phi(phi)
                            assert tau_o == taus[v]
                    checked += 1

    # F_3 check: d=3, k=1 and k=2, indicator 1_B = prod (1 - l_i^2) has degree (q-1)k = 2k
    # Primitive polynomial over F_3 of degree 3: X^3 + 2X + 1 = 0 => X^3 = X + 2 (mod 3)
    def step_f3(st):
        x0, x1, x2 = st
        return (x1, x2, (2 * x0 + x1) % 3)

    states_f3 = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    idx_f3 = {s: i for i, s in enumerate(states_f3)}
    # Check period of nonzero states under X^3 = 2X + 2? Let's test X^3 + 2X + 1 -> X^3 = X + 2
    cur = (1, 0, 0)
    orb = []
    while cur not in orb:
        orb.append(cur)
        cur = step_f3(cur)
    assert len(orb) == 26, f"Expected primitive period 26 over F_3, got {len(orb)}"
    # dim F_{2k}(F_3^3) = number of monomials x_0^{a0} x_1^{a1} x_2^{a2} with 0<=a_i<=2 and sum a_i <= 2k
    dim_f3_deg2 = sum(1 for a in range(3) for b in range(3) for c in range(3) if a + b + c <= 2)
    dim_f3_deg4 = sum(1 for a in range(3) for b in range(3) for c in range(3) if a + b + c <= 4)
    # Compute rank of orbit of 1_B over F_3 for B1={x0=0} (codim 1, deg 2) and B2={x0=0, x1=0} (codim 2, deg 4)
    def rank_f3(vecs):
        pivs = {}
        for v in vecs:
            row = list(v)
            for col in range(len(row)):
                if row[col] % 3 == 0:
                    continue
                if col in pivs:
                    prow = pivs[col]
                    factor = row[col] % 3  # pivot is normalized to 1
                    row = [(row[j] - factor * prow[j]) % 3 for j in range(len(row))]
                else:
                    inv = 1 if row[col] % 3 == 1 else 2
                    pivs[col] = [(x * inv) % 3 for x in row]
                    break
        return len(pivs)

    for label, pred, bound in [
        ("F_3 codim 1 (deg 2)", lambda s: 1 if s[0] == 0 else 0, dim_f3_deg2),
        ("F_3 codim 2 (deg 4)", lambda s: 1 if (s[0] == 0 and s[1] == 0) else 0, dim_f3_deg4),
    ]:
        vec = [pred(s) for s in states_f3]
        orb_vecs = []
        cur_v = vec
        for _ in range(bound + 2):
            orb_vecs.append(cur_v)
            cur_v = [cur_v[idx_f3[step_f3(s)]] for s in states_f3]
        r = rank_f3(orb_vecs)
        assert r <= bound
        print(f"  {label}: dim O_lin = {r} <= dim F_{{2k}}(F_3^3) = {bound}")

    print(f"  PASS: {checked} random (d,k,shift) linear systems verified on all 2^d states.")


def check_V2() -> None:
    """V2: Five-level strict separation and infinite family A_d = P_d (+) J_2(1)."""
    print("\n=== V2: Five-level observation hierarchy & infinite family P_d (+) J_2(1) ===")
    for d in [3, 4, 5, 6]:
        A = block_diag([companion_matrix(PRIMS[d], d), jordan_block_unipotent(2)])
        dim = d + 2
        N = 1 << dim
        T = [mat_vec(A, v) for v in range(N)]
        # B = {y_0 = 0, x_0 + y_1 = 0} -> masks 1<<d and (1 | (1<<(d+1)))
        tt_B = section_indicator_tt(dim, [(1 << d, 0), (1 | (1 << (d + 1)), 0)])
        L_lin, _, _ = cyclic_observation_space(T, tt_B)
        lc_max = max_trajectory_lc(T, tt_B, upper_L=L_lin)
        mu_rm = rm_minimal_polynomial(T, dim, 2)
        deg_mu_rm = mu_rm.bit_length() - 1
        D_rm = 1 + dim + comb(dim, 2)
        dim_alg, dim_alg_B = guarded_algebra_dimensions(T, tt_B)

        pred_lc = 2 * d
        pred_lin = 2 * d + 1
        pred_rm_mu = 2 + 2 * d + comb(d, 2)
        pred_alg = 3 * (1 << d) - 1
        assert lc_max == pred_lc, f"d={d}: {lc_max} != {pred_lc}"
        assert L_lin == pred_lin, f"d={d}: {L_lin} != {pred_lin}"
        assert deg_mu_rm == pred_rm_mu, f"d={d}: {deg_mu_rm} != {pred_rm_mu}"
        assert dim_alg == pred_alg, f"d={d}: {dim_alg} != {pred_alg}"
        assert lc_max < L_lin < deg_mu_rm < D_rm < dim_alg
        print(
            f"  d={d} (ambient {dim} bits): max_x LC={lc_max} < dim O_lin={L_lin} "
            f"< deg mu_RM2={deg_mu_rm} < D_RM={D_rm} < dim O_alg={dim_alg} (on B: {dim_alg_B})"
        )
    print("  PASS: Exact closed-form 5-level strict separation verified for d=3..6.")


def check_V3() -> None:
    """V3: Three collapses strictly inside Key's bound:
    (a) Block rotation (Theorem 6);
    (b) Unipotent Jordan block J_d(1) on RM(k, d);
    (c) Subfield collapse & F_{2^k}-hyperplanes / Singer gaps on primitive LFSRs.
    """
    print("\n=== V3: Three collapses strictly inside Key's bound ===")

    # (a) Theorem 6 block rotation: exact law dim O_lin(A, B_S) = p(S) (cyclic period of S in Z/m)
    print("  (a) Theorem 6 block rotation on (F_2^2)^m (exact dim O_lin = cyclic period p(S)):")
    for m in [2, 3, 4, 5]:
        A = block_rotation_matrix(m, 2)
        d = 2 * m
        T = [mat_vec(A, v) for v in range(1 << d)]
        subsets = [(0,), (0, 1)] + ([(0, 2)] if m == 4 else [])
        for S in subsets:
            if max(S) >= m:
                continue
            S_set = set(S)
            p_S = next(r for r in range(1, m + 1) if {(j + r) % m for j in S_set} == S_set)
            eqs = []
            for j in S:
                eqs.append((1 << (2 * j), 0))
                eqs.append((1 << (2 * j + 1), 0))
            k = 2 * len(S)
            tt_B = section_indicator_tt(d, eqs)
            L, _, _ = cyclic_observation_space(T, tt_B)
            D_rm = sum(comb(d, i) for i in range(k + 1))
            assert L == p_S, f"Expected dim O_lin = p(S) = {p_S}, got {L}"
            aff_lb = ceil((3 / 2) ** (m - 1)) if S == (0,) else None
            print(f"      m={m}, S={S} (k={k}): dim O_lin={L} == p(S) <= ord(A)={m} << D_RM={D_rm}"
                  + (f", affine_lb={aff_lb}" if aff_lb is not None else ""))
    # Exact analytical parameters at m = 32
    assert sum(comb(64, i) for i in range(3)) == 2081
    assert ceil((3 / 2) ** 31) == 287627
    print("      m=32, S=(0,) (k=2): dim O_lin=32 << D_RM(64,2)=2081 << affine_lb=287627")

    # (b) Unipotent Jordan block J_d(1)
    print("  (b) Unipotent Jordan block J_d(1) on RM(k, d):")
    for d in range(2, 8):
        A = jordan_block_unipotent(d)
        T = [mat_vec(A, v) for v in range(1 << d)]
        pow2 = 1 << (d - 1).bit_length()
        for k in range(1, d + 1):
            mu = rm_minimal_polynomial(T, d, k)
            deg_mu = mu.bit_length() - 1
            expected = d if k == 1 else pow2
            assert deg_mu == expected, f"J_{d}(1), k={k}: got {deg_mu}, expected {expected}"
        print(f"      d={d}: k=1 -> deg(mu)={d}; k=2..{d} -> deg(mu)={pow2} (vs D_RM(d,d)={1<<d})")

    # (c) Subfield collapse & F_{2^k}-hyperplanes on primitive LFSRs
    print("  (c) Subfield collapse for codimension-2 and F_{2^k}-hyperplane sections:")
    codim2_checked = 0
    for d in [4, 6, 8, 9, 10, 12]:
        mod = PRIMS[d]
        P = (1 << d) - 1
        alpha = 2
        D_rm = 1 + d + comb(d, 2)
        M = 2 * D_rm + 4
        for e in range(2, d + 1):
            if d % e != 0:
                continue
            step = P // ((1 << e) - 1)
            g2 = None
            for r in range(1, (1 << e) - 1):
                cand = gf_pow(alpha, step * r, mod, d)
                if gf_subfield_degree(cand, mod, d) == e:
                    g2 = cand
                    break
            assert g2 is not None
            s00, s10, s01, s11 = [], [], [], []
            cur = 1
            for _ in range(M):
                t1 = gf_trace(cur, mod, d)
                t2 = gf_trace(gf_mul(g2, cur, mod, d), mod, d)
                s00.append(1 if (t1 == 0 and t2 == 0) else 0)
                s10.append(1 if (t1 == 1 and t2 == 0) else 0)
                s01.append(1 if (t1 == 0 and t2 == 1) else 0)
                s11.append(1 if (t1 == 1 and t2 == 1) else 0)
                cur = gf_mul(cur, alpha, mod, d)
            lc00, _ = berlekamp_massey_gf2(s00)
            lc10, _ = berlekamp_massey_gf2(s10)
            lc01, _ = berlekamp_massey_gf2(s01)
            lc11, _ = berlekamp_massey_gf2(s11)
            pred00 = (1 + (d // 2) ** 2) if e == 2 else (1 + d + (d * d * (e - 1)) // (2 * e))
            pred_aff = d + (d * d * (e - 1)) // (2 * e)
            assert lc00 == pred00, f"d={d}, e={e}: lc00={lc00} != {pred00}"
            assert lc10 == pred_aff and lc01 == pred_aff and lc11 == pred_aff
            codim2_checked += 1

    print(f"      Codimension-2 exact subfield formula verified on all {codim2_checked} (d, e|d) pairs (d in {{4,6,8,9,10,12}}).")

    for d, k in [(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (9, 3), (10, 2), (12, 2), (12, 3), (12, 4)]:
        mod = PRIMS[d]
        P = (1 << d) - 1
        alpha = 2
        step = P // ((1 << k) - 1)
        beta = gf_pow(alpha, step, mod, d)
        gammas = [gf_pow(beta, j, mod, d) for j in range(k)]
        D_rm = sum(comb(d, i) for i in range(k + 1))
        M = 2 * D_rm + 4
        s0 = []
        cur = 1
        for _ in range(M):
            ok = 1
            for g in gammas:
                if gf_trace(gf_mul(g, cur, mod, d), mod, d) != 0:
                    ok = 0
                    break
            s0.append(ok)
            cur = gf_mul(cur, alpha, mod, d)
        lc, _ = berlekamp_massey_gf2(s0)
        pred = 1 + (d // k) ** k
        assert lc == pred, f"d={d}, k={k}: lc={lc} != {pred}"
        # Singer difference-set period N = (2^d - 1)/(2^k - 1) and max gap
        singer_N = P // ((1 << k) - 1)
        full = []
        cur = 1
        for _ in range(singer_N):
            ok = 1
            for g in gammas:
                if gf_trace(gf_mul(g, cur, mod, d), mod, d) != 0:
                    ok = 0
                    break
            full.append(ok)
            cur = gf_mul(cur, alpha, mod, d)
        ones = [i for i, v in enumerate(full) if v == 1]
        max_gap = max(((ones[(i + 1) % len(ones)] - ones[i]) % singer_N) or singer_N for i in range(len(ones)))
        assert max_gap <= pred
        if d == 2 * k:
            assert max_gap == (1 << k) + 1 == pred
        print(
            f"      F_{{2^{k}}}-hyp in F_{{2^{d}}}: Key={D_rm:3d}, dim O_lin={lc:3d} (=1+({d//k})^{k}), "
            f"Singer N={singer_N:4d}, max_gap={max_gap:2d}"
        )
    print("  PASS: All three collapse laws verified.")


def check_V4() -> None:
    """V4: Algebraic duality (Stone/Nerode) — O_alg(T, B)|_B is T_B^*-invariant
    with exact dimension |iota_B(B)|, blowing up to 2^{d-1} on primitive hyperplanes.
    """
    print("\n=== V4: Guarded-algebra stability and 2^{d-1} blowup ===")
    for d in range(3, 9):
        A = companion_matrix(PRIMS[d], d)
        N = 1 << d
        T = [mat_vec(A, v) for v in range(N)]
        tt_B0 = section_indicator_tt(d, [(1, 0)])
        tt_B1 = section_indicator_tt(d, [(1, 1)])
        L0, _, _ = cyclic_observation_space(T, tt_B0)
        L1, _, _ = cyclic_observation_space(T, tt_B1)
        alg0, alg0_B = guarded_algebra_dimensions(T, tt_B0)
        alg1, alg1_B = guarded_algebra_dimensions(T, tt_B1)
        assert L0 == d + 1 and L1 == d
        assert alg0 == N and alg0_B == (1 << (d - 1))
        assert alg1 == N and alg1_B == (1 << (d - 1))
        print(f"  d={d}: dim O_lin(B0)={L0}, dim O_lin(B1)={L1} | dim O_alg={alg0}, on B={alg0_B}")

    # Also test a non-faithful (factor) system where dim O_alg < 2^d and verify T_B^* invariance directly
    A_fac = block_diag([companion_matrix(PRIMS[3], 3), companion_matrix(PRIMS[3], 3)])
    T_fac = [mat_vec(A_fac, v) for v in range(64)]
    tt_B = section_indicator_tt(6, [(1, 0)])  # depends only on first 3-bit block
    alg_all, alg_B = guarded_algebra_dimensions(T_fac, tt_B)
    assert alg_all == 8 and alg_B == 4
    # Verify explicitly that T_B^* preserves the 4-dim algebra of atoms on B
    _, imgs = exact_return_map(T_fac, tt_B)
    # Atoms on B are the 4 cosets of K = {0} x F_2^3 inside B = {x_0 = 0}
    atoms_B = [sum(1 << v for v in range(64) if (v & 7) == (a << 1)) for a in range(4)]
    for atom in atoms_B:
        pulled = sum(1 << v for v, img in imgs.items() if (atom >> img) & 1)
        assert pulled in atoms_B, "T_B^* failed to permute atoms of O_alg|_B!"
    print("  Factor check (P_3 (+) P_3, B={x_0=0}): dim O_alg=8, on B=4, T_B^* permutes atoms exactly.")
    print("  PASS: Guarded-algebra duality and blowup verified.")


def check_V5() -> None:
    """V5: Universal maximal algebraic-degree blowup deg(T_B) = d - 2 for ALL
    invertible companion matrices of degree d = 3..7 (exhaustive) and cyclic shifts d = 3..10.
    """
    print("\n=== V5: Universal maximal algebraic-degree blowup (exhaustive d=3..7) ===")
    total_cases = 0
    for d in range(3, 8):
        n_vars = d - 1
        target_mask = ((1 << (d - 3)) - 1) | (1 << (d - 2))  # x_1 ... x_{d-3} x_{d-1} in 0-indexed (x_1..x_{d-1})
        count_d = 0
        for mid in range(1 << (d - 1)):
            poly = (1 << d) | (mid << 1) | 1  # all monic deg-d polys with c_0 = 1
            A = companion_matrix(poly, d)
            T = [mat_vec(A, v) for v in range(1 << d)]
            for c in (0, 1):
                # Induced map on B_c = {x_0 = c}
                imgs = []
                for x in range(1 << n_vars):
                    v = (x << 1) | c
                    u = T[v]
                    while (u & 1) != c:
                        u = T[u]
                    imgs.append(u >> 1)
                # First output coordinate y_1 = bit 0 of imgs[x]
                tt_y1 = [im & 1 for im in imgs]
                anf_y1 = anf_mobius(tt_y1, n_vars)
                assert anf_y1[target_mask] == 1, f"Monomial coeff != 1 at d={d}, poly={bin(poly)}, c={c}"
                deg = max(anf_degree([(im >> j) & 1 for im in imgs], n_vars) for j in range(n_vars))
                assert deg == d - 2, f"deg != d-2 at d={d}, poly={bin(poly)}, c={c}: got {deg}"
                total_cases += 1
            count_d += 1
        print(f"  d={d}: all {count_d} invertible companion polys x 2 hyperplanes -> deg = {d-2}, coeff(x_1..x_{{d-3}}x_{{d-1}}) = 1")

    # Pure cyclic shift X^d + 1 separation for d = 4..10
    for d in range(4, 11):
        poly = (1 << d) | 1
        A = companion_matrix(poly, d)
        T = [mat_vec(A, v) for v in range(1 << d)]
        n_vars = d - 1
        imgs0 = []
        for x in range(1 << n_vars):
            u = T[x << 1]
            while (u & 1) != 0:
                u = T[u]
            imgs0.append(u >> 1)
        deg0 = max(anf_degree([(im >> j) & 1 for im in imgs0], n_vars) for j in range(n_vars))
        # Check max T_{B_0}-orbit length
        seen = [False] * (1 << n_vars)
        max_orb = 0
        for x in range(1 << n_vars):
            if not seen[x]:
                cur = x
                clen = 0
                while not seen[cur]:
                    seen[cur] = True
                    cur = imgs0[cur]
                    clen += 1
                max_orb = max(max_orb, clen)
        assert deg0 == d - 2 and max_orb == d - 1
    print(f"  Pure cyclic shift X^d+1 (d=4..10): deg(T_B0) = d-2 (maximal) while max orbit period = d-1 (linear).")
    print(f"  PASS: {total_cases} exhaustive companion cases + cyclic shift separation verified.")


def check_V6() -> None:
    """V6: Exponential linear-complexity blowup under single hyperplane induction
    (nested-return separation vs ambient polynomial bound).
    """
    print("\n=== V6: Exponential LC blowup under single hyperplane induction (d=3..12) ===")
    for d in range(3, 13):
        poly = PRIMS[d]
        P = (1 << d) - 1
        fb_mask = poly & P
        states = []
        s = 1
        for _ in range(P):
            states.append(s)
            fb = (s & fb_mask).bit_count() & 1
            s = (s >> 1) | (fb << (d - 1))
        assert s == 1 and len(states) == P

        b1 = [st for st in states if (st & 1) == 1]
        b0 = [st for st in states if (st & 1) == 0]
        u1 = [(st >> 1) & 1 for st in b1]
        u0 = [(st >> 1) & 1 for st in b0]
        lc1, _ = berlekamp_massey_gf2(u1 + u1)
        lc0, _ = berlekamp_massey_gf2(u0 + u0)

        # Verify unique run of (d-1) ones in cyclic u1
        n1 = len(u1)
        run_starts = [i for i in range(n1) if all(u1[(i + j) % n1] == 1 for j in range(d - 1))]
        assert len(run_starts) == 1, f"Expected unique (d-1)-run of 1s, got {len(run_starts)}"

        lb = (1 << (d - 2)) + 1
        ub = (1 << (d - 1)) - 1
        blackburn_ub = (1 << (d - 1)) - (d - 2)
        amb_ub = d * (d + 1) // 2
        assert lb <= lc1 <= blackburn_ub <= ub
        print(
            f"  d={d:2d}: ambient O_lin(A, B') <= {amb_ub:3d} | "
            f"induced LC(T_B1, B') = {lc1:4d} in [{lb:4d}, {blackburn_ub:4d}] | "
            f"LC(T_B0, x1) = {lc0:4d} (per={len(b0)})"
        )
    print("  PASS: Exponential nested-return blowup verified for d=3..12.")


def check_V7() -> None:
    """V7: Exact classification of affine hyperplane inductions (L7 & C3):
    exhaustive GL_4(F_2) (40,320 cases), GL_5/GL_6 structured+random, and large-d (16, 32, 64).
    """
    print("\n=== V7: Exact classification of affine hyperplane inductions (L7 & C3) ===")
    t0 = time.time()
    # Exhaustive GL_4(F_2)
    gl4 = []
    for r0 in range(1, 16):
        for r1 in range(1, 16):
            if r1 == r0:
                continue
            s01 = {0, r0, r1, r0 ^ r1}
            for r2 in range(1, 16):
                if r2 in s01:
                    continue
                s012 = s01 | {x ^ r2 for x in s01}
                for r3 in range(1, 16):
                    if r3 in s012:
                        continue
                    gl4.append((r0, r1, r2, r3))
    assert len(gl4) == 20160

    counts = {0: [0, 0], 1: [0, 0]}  # [affine, nonlinear]
    for M in gl4:
        T = [mat_vec(M, v) for v in range(16)]
        for c in (0, 1):
            cls = classify_hyperplane_induction(M, 1, c)
            imgs = []
            for x in range(8):
                v = (x << 1) | c
                u = T[v]
                while (u & 1) != c:
                    u = T[u]
                imgs.append(u >> 1)
            deg = max(anf_degree([(imgs[x] >> j) & 1 for x in range(8)], 3) for j in range(3))
            actual_aff = deg <= 1
            assert cls.is_affine == actual_aff, f"GL4 mismatch: M={M}, c={c}"
            assert deg >= cls.degree_lower_bound
            if cls.is_affine:
                # Verify constructed affine map matches every single point of B_c
                for x in range(8):
                    v = (x << 1) | c
                    assert cls.eval_affine(v) == ((imgs[x] << 1) | c)
                counts[c][0] += 1
            else:
                counts[c][1] += 1

    assert counts[0] == [6496, 13664] and counts[1] == [7168, 12992]
    print(
        f"  Exhaustive GL_4(F_2) (40,320 pairs): 0 errors in {time.time()-t0:.2f}s | "
        f"B0 affine={counts[0][0]}, nonaffine={counts[0][1]} | "
        f"B1 affine={counts[1][0]}, nonaffine={counts[1][1]}"
    )

    # Structured + random GL_5 and GL_6
    rng = random.Random(2026120607)

    def random_block_m(d: int, m: int) -> Tuple[int, ...]:
        M_top = [1 << (i + 1) for i in range(m - 1)]
        M_top.append((rng.randrange(0, 1 << (m - 1)) << 1) | 1)
        mode = rng.randrange(3)
        if mode == 0:
            M_bot = [1 << i for i in range(d - m)]
        elif mode == 1:
            M_bot = [1 << i for i in range(d - m)]
            if d - m >= 2:
                M_bot[0], M_bot[1] = M_bot[1], M_bot[0]
        else:
            M_bot = list(random_gl(d - m, rng))
        M = list(M_top)
        for i in range(d - m):
            phi = rng.randrange(0, 1 << m)
            M.append(phi | (M_bot[i] << m))
        return tuple(M)

    for d in (5, 6):
        cases = 0
        for _ in range(250):
            M = random_gl(d, rng)
            T = [mat_vec(M, v) for v in range(1 << d)]
            for c in (0, 1):
                cls = classify_hyperplane_induction(M, 1, c)
                imgs = []
                for x in range(1 << (d - 1)):
                    v = (x << 1) | c
                    u = T[v]
                    while (u & 1) != c:
                        u = T[u]
                    imgs.append(u >> 1)
                deg = max(anf_degree([(imgs[x] >> j) & 1 for x in range(1 << (d - 1))], d - 1) for j in range(d - 1))
                assert cls.is_affine == (deg <= 1)
                assert deg >= cls.degree_lower_bound
                if cls.is_affine:
                    for x in range(1 << (d - 1)):
                        v = (x << 1) | c
                        assert cls.eval_affine(v) == ((imgs[x] << 1) | c)
                cases += 1
        for m in range(1, d + 1):
            for _ in range(80):
                M = random_block_m(d, m)
                T = [mat_vec(M, v) for v in range(1 << d)]
                for c in (0, 1):
                    cls = classify_hyperplane_induction(M, 1, c)
                    imgs = []
                    for x in range(1 << (d - 1)):
                        v = (x << 1) | c
                        u = T[v]
                        while (u & 1) != c:
                            u = T[u]
                        imgs.append(u >> 1)
                    deg = max(anf_degree([(imgs[x] >> j) & 1 for x in range(1 << (d - 1))], d - 1) for j in range(d - 1))
                    assert cls.is_affine == (deg <= 1)
                    assert deg >= cls.degree_lower_bound
                    if cls.is_affine:
                        for x in range(1 << (d - 1)):
                            v = (x << 1) | c
                            assert cls.eval_affine(v) == ((imgs[x] << 1) | c)
                    cases += 1
        print(f"  GL_{d}(F_2) ({cases} structured+random pairs): 0 errors.")

    # High-dimensional polynomial-time test at d = 16, 32, 64 (no 2^d enumeration!)
    for d in (16, 32, 64):
        # Build m=3 affine case (primitive X^3+X+1 on top, identity on K, arbitrary cocycle)
        M_top = list(companion_matrix(0b1011, 3))
        M_aff = list(M_top)
        for i in range(d - 3):
            phi = rng.randrange(0, 8)
            M_aff.append(phi | (1 << (i + 3)))
        cls = classify_hyperplane_induction(M_aff, 1, 0)
        assert cls.is_affine and cls.d_obs == 3
        for _ in range(200):
            x = (rng.randrange(0, 1 << (d - 1))) << 1  # in B_0
            u = mat_vec(M_aff, x)
            while (u & 1) != 0:
                u = mat_vec(M_aff, u)
            assert cls.eval_affine(x) == u
        # Build m=3 cocycle-obstructed case (X^3+1 on top, identity on K, phi(1,1,1) != 0)
        M_top_cyc = list(companion_matrix(0b1001, 3))
        M_obs = list(M_top_cyc)
        M_obs.append(0b001 | (1 << 3))  # phi_0(1,1,1) = 1
        for i in range(1, d - 3):
            M_obs.append(1 << (i + 3))
        cls0 = classify_hyperplane_induction(M_obs, 1, 0)
        cls1 = classify_hyperplane_induction(M_obs, 1, 1)
        assert (not cls0.is_affine) and cls1.is_affine
        print(f"  High-d polynomial-time C3 test (d={d}): affine exact on 200 samples; m=3 cocycle split (B0 nonaffine, B1 affine) confirmed.")
    print("  PASS: L7 & C3 verified across all regimes.")


def check_V8() -> None:
    """V8: Constant-on-orbits clock sufficiency vs arbitrary-return clock tower."""
    print("\n=== V8: Constant-on-orbits clock stability & clock-tower separation ===")
    # Construct a system with two invariant components having different constant return times h1=2, h2=3
    # X = (Z/2 x F_2^3) U (Z/3 x F_2^3), T(j, v) = (j+1 mod h_c, A_c v), B = {j = 0}
    A1 = companion_matrix(PRIMS[3], 3)
    A2 = mat_pow(A1, 2)
    states = [(0, j, v) for j in range(2) for v in range(8)] + [(1, j, v) for j in range(3) for v in range(8)]
    idx = {s: i for i, s in enumerate(states)}
    T = []
    for comp, j, v in states:
        h = 2 if comp == 0 else 3
        A = A1 if comp == 0 else A2
        T.append(idx[(comp, (j + 1) % h, mat_vec(A, v))])
    tt_B = sum(1 << i for i, (_, j, _) in enumerate(states) if j == 0)
    # Return time is 2 on comp 0, 3 on comp 1 -> central idempotents g_2, g_3
    taus, imgs = exact_return_map(T, tt_B)
    for i, (comp, j, v) in enumerate(states):
        if j == 0:
            assert taus[i] == (2 if comp == 0 else 3)
    # Any T^*-invariant subspace V of dim <= 3 on F_2^3 gives T_B^*-invariant g_2 V (+) g_3 V of dim <= 6
    B_idx = [i for i, (_, j, _) in enumerate(states) if j == 0]
    # Check closure of coordinate observables restricted to each component on B
    basis_W = []
    for comp_sel in (0, 1):
        for bit in range(3):
            f_tt = sum(1 << i for i in B_idx if states[i][0] == comp_sel and ((states[i][2] >> bit) & 1))
            basis_W.append(f_tt)
    # Verify T_B^*(f) lies in span(basis_W) for every f in basis_W
    pivs = {}
    for w in basis_W:
        r = w
        while r:
            msb = r.bit_length() - 1
            if msb in pivs:
                r ^= pivs[msb]
            else:
                pivs[msb] = r
                break
    for w in basis_W:
        pulled = sum(1 << i for i in B_idx if (w >> imgs[i]) & 1)
        r = pulled
        while r:
            msb = r.bit_length() - 1
            if msb in pivs:
                r ^= pivs[msb]
            else:
                raise AssertionError("T_B^* left central-idempotent module!")
    print("  Constant-on-orbits clock (h1=2, h2=3): 6-dim module g_2 V (+) g_3 V verified T_B^*-invariant.")

    # Dot's arbitrary-return clock tower: X = Z/h x [m], T(j, s) = (j+1, s) for j<h-1, T(h-1, s) = (0, pi(s))
    # Here h=3, m=8, pi = arbitrary nonlinear permutation of [8] (one 8-cycle with LC=7 on bit 0)
    h, m = 3, 8
    pi = [1, 3, 5, 7, 2, 0, 4, 6]  # check permutation
    assert sorted(pi) == list(range(m))
    N_tw = h * m
    T_tw = [0] * N_tw
    for j in range(h):
        for s in range(m):
            u = j * m + s
            if j < h - 1:
                T_tw[u] = (j + 1) * m + s
            else:
                T_tw[u] = pi[s]
    tt_B_tw = sum(1 << s for s in range(m))  # phase 0
    L_tw, _, _ = cyclic_observation_space(T_tw, tt_B_tw)
    alg_tw, alg_tw_B = guarded_algebra_dimensions(T_tw, tt_B_tw)
    assert L_tw == h and alg_tw == h and alg_tw_B == 1
    # Yet destination T_B = pi is arbitrary nonlinear (deg = 2 on F_2^3), and word emission over (j, r, c) emits m^2 words
    deg_pi = max(anf_degree([(pi[s] >> b) & 1 for s in range(8)], 3) for b in range(3))
    assert deg_pi == 2
    print(f"  Clock tower (h={h}, m={m}): dim O_lin={L_tw}, dim O_alg|_B={alg_tw_B} (timing trivial), while deg(T_B)={deg_pi} (arbitrary permutation).")
    print("  PASS: Constant-on-orbits sufficiency and clock-tower separation verified.")


def check_V9() -> None:
    """V9: Exact agreement of C1/C2 return executors (Direct, Conditioned-Jump,
    Mask-Kernel) on timing, destination, and emitted word, plus cost ledger.
    """
    print("\n=== V9: Exact return executors C1/C2 agreement & cost ledger ===")

    # (1) Block rotation family (Theorem 6): compare all 3 executors
    for m in [2, 3, 4, 5]:
        A = block_rotation_matrix(m, 2)
        d = 2 * m
        S = (0,)
        eqs = [(1, 0), (2, 0)]
        emit_rows = (1, 2)  # lambda(v) = v_0 in {0, 1, 2, 3}
        T = [mat_vec(A, v) for v in range(1 << d)]
        tt_B = section_indicator_tt(d, eqs)
        L, mu, _ = cyclic_observation_space(T, tt_B)
        oracle = CyclicObservationOracle(L=L, mu_poly=mu)

        ex_dir = DirectLinearReturn(A, eqs, emit=lambda x: x & 3)
        ex_cond = ConditionedLinearReturn(A, eqs, emit_rows, oracle, max_tau=m)
        ex_mask = BlockRotationMaskReturn(m, S, block_bits=2)

        checked_pts = 0
        for x in range(1 << d):
            if not ex_dir.in_B(x):
                continue
            tau1, dest1, w1, _ = ex_dir.return_step(x)
            phi = ex_cond.encode_phi(x)
            tau2, dest2, w2, next_phi = ex_cond.return_step(x, phi)
            tau3, dest3, w3 = ex_mask.return_step(x)
            assert (tau1, dest1, w1) == (tau2, dest2, w2) == (tau3, dest3, w3)
            assert next_phi == ex_cond.encode_phi(dest2)
            checked_pts += 1

        print(
            f"  BlockRot m={m} (d={d:2d}, k=2, |B|={checked_pts:3d}): 3-way EXACT | "
            f"D_RM={1+d+comb(d,2):3d}, L={L:2d} | state_bits: dir={ex_dir.state_bits()}, "
            f"cond={ex_cond.state_bits()}, mask={ex_mask.state_bits()} | "
            f"affine_lb={ceil((3/2)**(m-1))}"
        )

    # Larger m=16, 32: compare Direct vs MaskKernel on 500 random points in B_S (|S|=1 and |S|=3)
    rng = random.Random(2026120609)
    for m, S in [(16, (0,)), (16, (0, 3, 7)), (32, (0,)), (32, (0, 5, 11))]:
        A = block_rotation_matrix(m, 2)
        d = 2 * m
        eqs = []
        for j in S:
            eqs.append((1 << (2 * j), 0))
            eqs.append((1 << (2 * j + 1), 0))
        ex_dir = DirectLinearReturn(A, eqs, emit=lambda x: x & 3)
        ex_mask = BlockRotationMaskReturn(m, S, block_bits=2)
        for _ in range(200):
            x = rng.randrange(0, 1 << d)
            for j in S:
                x &= ~(3 << (2 * j))
            tau1, dest1, w1, _ = ex_dir.return_step(x)
            tau3, dest3, w3 = ex_mask.return_step(x)
            assert (tau1, dest1, w1) == (tau3, dest3, w3)
        k = 2 * len(S)
        D_rm = sum(comb(d, i) for i in range(k + 1))
        print(f"  BlockRot m={m:2d}, S={S} (k={k}): 200 samples EXACT | D_RM={D_rm:,}, L<={m}, mask_state={d}b")

    # (2) Dense primitive LFSR with codim-2 section: Direct vs ConditionedLinearReturn
    for d in [4, 6, 8]:
        A = companion_matrix(PRIMS[d], d)
        T = [mat_vec(A, v) for v in range(1 << d)]
        eqs = [(1, 0), (2, 0)]  # B = {x_0=0, x_1=0}
        emit_rows = (1, 2)
        tt_B = section_indicator_tt(d, eqs)
        L, mu, _ = cyclic_observation_space(T, tt_B)
        taus, _ = exact_return_map(T, tt_B)
        R = max(taus.values())
        oracle = CyclicObservationOracle(L=L, mu_poly=mu)
        ex_dir = DirectLinearReturn(A, eqs, emit=lambda x: x & 3)
        ex_cond = ConditionedLinearReturn(A, eqs, emit_rows, oracle, max_tau=R)
        for x in range(1 << d):
            if not ex_dir.in_B(x):
                continue
            tau1, dest1, w1, _ = ex_dir.return_step(x)
            phi = ex_cond.encode_phi(x)
            tau2, dest2, w2, next_phi = ex_cond.return_step(x, phi)
            assert (tau1, dest1, w1) == (tau2, dest2, w2)
            assert next_phi == ex_cond.encode_phi(dest2)
        print(
            f"  PrimLFSR d={d} (k=2, |B|={1<<(d-2):2d}): 2-way EXACT | "
            f"D_RM={1+d+comb(d,2):2d}, L={L:2d}, R={R:2d} | "
            f"dir_state={ex_dir.state_bits()}b, cond_state={ex_cond.state_bits()}b, linear_ops={R}"
        )
    print("  PASS: All return executors agree identically on timing, destination, and emitted word.")


def check_V10() -> None:
    """V10: Polynomial gap-avoidance contrast — explicit nonlinear de Bruijn
    cycle avoiding 00 for F_{d+2} > D_RM(d, 2) steps vs universal linear bound <= D_RM(d, 2).
    """
    print("\n=== V10: Nonlinear de Bruijn exponential gap vs linear polynomial gap bound ===")
    # In the binary de Bruijn graph B(2, d), the subgraph G_d of states containing no '00'
    # has F_{d+2} vertices (Fibonacci number). For d = 8, F_10 = 55 > D_RM(8, 2) = 37;
    # for d = 10, F_12 = 144 > D_RM(10, 2) = 56.
    # Construct a concrete Eulerian / simple long cycle in G_d (for d=8) and attach to 00-states
    # to exhibit a concrete nonlinear shift register of span d=8 whose gap avoiding {x_0=x_1=0}
    # exceeds D_RM(8, 2) = 37!
    for d in [7, 8, 9, 10]:
        # Count vertices in G_d (d-bit strings with no adjacent 00, including wrap? No, linear window)
        # Specifically, a shift register state (x_0,...,x_{d-1}) avoids B={x_0=x_1=0} for L steps iff
        # the d-bit states along the walk have NO '00' in positions (0,1). Since every step shifts left,
        # avoiding '00' at positions (0,1) for L steps means the binary stream has no '00' for L+1 bits!
        # Wait: every state with no '00' anywhere in its d bits transitions to another such state
        # (appending 1 always works; appending 0 works if last bit is 1).
        # Find a long simple path in G_d by greedy Warnsdorff-like DFS (deterministic) -> exceeds D_RM(d, 2)!
        good = []
        for s in range(1 << d):
            # check no '00' in adjacent bits of s
            ok = True
            for i in range(d - 1):
                if ((s >> i) & 3) == 0:
                    ok = False
                    break
            if ok:
                good.append(s)
        good_set = set(good)
        mask = (1 << d) - 1
        # Greedy longest cycle/path inside good_set starting from (1<<d)-1
        # Actually, let's check if G_d has a Hamiltonian cycle or compute a concrete long simple cycle!
        # In fact, every vertex in G_d has in-deg/out-deg in {1, 2}; we can construct an explicit
        # simple path of length > D_RM(d, 2) in G_d!
        adj = {}
        for s in good:
            nxt = []
            for b in (0, 1):
                ns = ((s >> 1) | (b << (d - 1))) & mask
                if ns in good_set and ns != s:
                    nxt.append(ns)
            adj[s] = nxt
        # Start at s0 = (0, 1, ..., 1) -> s1 = (1, ..., 1) inside G_d, then prepend one 0:
        # cyc = [0] + stream_bits starts with [0, 0, 1^d, ...] and ends with 1.
        # Thus t=0 is 001^{d-2}, t=1..len(best_path) are the exact distinct vertices of best_path,
        # and the d-2 wraparound windows each have a unique '00' at distinct positions j=d-2..1.
        s0 = ((1 << d) - 1) ^ 1
        s1 = (1 << d) - 1
        best_path = [s0, s1]
        stack = [(s1, [s0, s1], {s0, s1})]
        steps_budget = 25000
        while stack and steps_budget > 0:
            steps_budget -= 1
            u, path, vis = stack.pop()
            if len(path) > len(best_path):
                best_path = path
            if len(best_path) >= len(good):
                break
            for w in adj[u]:
                if w not in vis:
                    stack.append((w, path + [w], vis | {w}))
        stream_bits = [(best_path[0] >> i) & 1 for i in range(d)]
        for st in best_path[1:]:
            stream_bits.append((st >> (d - 1)) & 1)
        while stream_bits and stream_bits[-1] == 0:
            stream_bits.pop()
        cyc = [0] + stream_bits
        L_cyc = len(cyc)
        windows = [
            sum(cyc[(t + i) % L_cyc] << i for i in range(d))
            for t in range(L_cyc)
        ]
        assert len(windows) == len(set(windows)), f"Duplicate cyclic d-bit window at d={d}"
        b_hits = [t for t, w in enumerate(windows) if (w & 3) == 0]
        assert b_hits == [0], f"Expected unique B-hit at t=0, got {b_hits}"
        nfsr_gap = L_cyc
        D_rm = 1 + d + comb(d, 2)
        assert nfsr_gap > D_rm, f"d={d}: nfsr_gap {nfsr_gap} <= D_rm={D_rm}"
        # Compare with actual max return time to B={x_0=x_1=0} on primitive LFSR of degree d
        P = (1 << d) - 1
        fb_mask = PRIMS[d] & P
        s = 1
        hits = []
        for t in range(P):
            if (s & 3) == 0:
                hits.append(t)
            fb = (s & fb_mask).bit_count() & 1
            s = (s >> 1) | (fb << (d - 1))
        lin_max_tau = max((hits[(i + 1) % len(hits)] - hits[i]) % P for i in range(len(hits)))
        assert lin_max_tau <= D_rm
        print(
            f"  d={d:2d}: |G_d|=F_{{d+2}}={len(good):3d}, explicit NFSR cycle 00-return gap={nfsr_gap:3d} "
            f"(all {L_cyc} cyclic windows distinct) > D_RM(d,2)={D_rm:2d} >= prim LFSR max_tau={lin_max_tau:2d}"
        )
    print("  PASS: Explicit NFSR closed cycle strictly exceeds universal linear Key/polynomial bound for d=7..10.")


def main() -> None:
    t_start = time.time()
    check_V1()
    check_V2()
    check_V3()
    check_V4()
    check_V5()
    check_V6()
    check_V7()
    check_V8()
    check_V9()
    check_V10()
    print(f"\nALL 10 FROZEN CHECKS (V1-V10) PASSED in {time.time() - t_start:.2f}s.")


if __name__ == "__main__":
    main()
