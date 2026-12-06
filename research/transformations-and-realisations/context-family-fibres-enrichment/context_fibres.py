"""Constructive algorithms and exact invariants for the four-level canonical context-family
hierarchy on primitive necklaces, periodic blocks, and general extended-BWT (eBWT) multisets.

Standard library only. All indices are 0-based. Alphabet A = {0, 1, ..., k-1} or a string of
distinct characters in strictly increasing order.

Provides:
- Direct computation of the four successive invariants (I1, I2, I3, I4), return-word prefix tries PT,
  bigram count matrix M, last-letter return projections lambda_c, and ascent-cut sets D_c.
- Mutual-inverse bijections:
    * Level 1 <-> Level 2: ascent_cut_set(LC) <-> column_from_pi_and_cuts(pi, D).
    * Level 2+PT <-> Level 3: reconstruct_tree_from_I2_PT(I2, PT, parikh) <-> extract_PT_from_I2_tree(I2, tree, parikh).
    * Depth-One Sufficiency on general eBWT multisets: reconstruct_section_from_depth_one(LC, C_rows, W_rows).
- Exact O(N) information-preserving reconstruction algorithms:
    * Unconditional (k-1)-Block Determinacy on all of G(n): reconstruct_from_k_minus_1_blocks.
    * Last-letter return-projection enrichment: reconstruct_from_lambda_enrichment.
    * Sparse-indegree (I1, M) reconstruction (covering k=2, sentinel binary / ternary min(n_c)=1, doublets):
      reconstruct_sparse_indegree.
- Exact return-rank-parametrised Level-2 and Level-3 fibre enumerator: enumerate_level2_or_3_fibre.
"""
from __future__ import annotations

import itertools
from collections import defaultdict
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Basic word / necklace helpers
# ---------------------------------------------------------------------------

def is_primitive(s: str) -> bool:
    """Return True iff nonempty string s is primitive (not a proper power u^m, m >= 2)."""
    n = len(s)
    if n == 0:
        return False
    return not any(n % p == 0 and s == s[:p] * (n // p) for p in range(1, n))


def lyndon_rep(s: str) -> str:
    """Return the lexicographically minimal rotation of nonempty string s."""
    n = len(s)
    ss = s + s
    return min(ss[i:i + n] for i in range(n))


def primitive_necklaces(alph: str, n: int, full_alph: bool = True) -> List[str]:
    """Enumerate all primitive necklaces (Lyndon representatives) of length n over alph."""
    k = len(alph)
    if n == 0:
        return []
    seen = set()
    out = []
    for tup in itertools.product(alph, repeat=n):
        s = "".join(tup)
        if full_alph and len(set(s)) < k:
            continue
        if not is_primitive(s):
            continue
        rep = lyndon_rep(s)
        if rep not in seen:
            seen.add(rep)
            out.append(rep)
    out.sort()
    return out


def primitive_necklaces_parikh(counts: Sequence[int], alph: str) -> List[str]:
    """Enumerate all primitive necklaces (Lyndon representatives) with exact Parikh vector counts."""
    n = sum(counts)
    if n == 0:
        return []
    # Find first positive letter to fix position 0 (Lyndon representative starts with min occurring letter)
    first_idx = next(i for i, c in enumerate(counts) if c > 0)
    rem = list(counts)
    rem[first_idx] -= 1
    seen = set()
    out = []
    buf = [alph[first_idx]]

    def rec() -> None:
        if len(buf) == n:
            s = "".join(buf)
            if is_primitive(s):
                rep = lyndon_rep(s)
                if rep not in seen:
                    seen.add(rep)
                    out.append(rep)
            return
        for i, ch in enumerate(alph):
            if rem[i] > 0:
                rem[i] -= 1
                buf.append(ch)
                rec()
                buf.pop()
                rem[i] += 1

    rec()
    out.sort()
    return out


# ---------------------------------------------------------------------------
# FL / LF conversions and Level 1 <-> Level 2 ascent-cut bijection
# ---------------------------------------------------------------------------

def lf_and_fl_from_column(col: Sequence[int]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Return (LF, FL) permutations of an integer BWT/eBWT column (0-based, stable ranking)."""
    n = len(col)
    order = sorted(range(n), key=lambda i: (col[i], i))
    lf = [0] * n
    for dest, src in enumerate(order):
        lf[src] = dest
    fl = [0] * n
    for i in range(n):
        fl[lf[i]] = i
    return tuple(lf), tuple(fl)


def descent_set(pi: Sequence[int]) -> Tuple[int, ...]:
    """Return sorted descent indices {i : pi[i] > pi[i+1]} of a permutation pi."""
    return tuple(i for i in range(len(pi) - 1) if pi[i] > pi[i + 1])


def ascent_cut_set(LC: Sequence[int]) -> Tuple[int, ...]:
    """Extract the exact return-word boundary cut set D_c = {i : F_c[i] < F_c[i+1]} from LC."""
    F_c = sorted(LC)
    return tuple(i for i in range(len(F_c) - 1) if F_c[i] != F_c[i + 1])


def column_from_pi_and_cuts(pi: Sequence[int], cuts: Sequence[int]) -> Tuple[int, ...]:
    """Construct the unique canonical column LC with FL(LC) = pi and sorted first-column cuts D.

    Requires descent_set(pi) <= set(cuts) <= {0, ..., n-2}. Raises ValueError otherwise.
    """
    n = len(pi)
    if n == 0:
        return ()
    cut_set = set(cuts)
    des = set(descent_set(pi))
    if not des.issubset(cut_set):
        raise ValueError(f"Cut set {sorted(cut_set)} misses mandatory descents {sorted(des)}")
    if any(i < 0 or i >= n - 1 for i in cut_set):
        raise ValueError(f"Cut index out of range [0, {n - 2}]")
    # Build sorted F_c from cuts
    F_c = [0] * n
    cur = 0
    for i in range(n):
        F_c[i] = cur
        if i in cut_set:
            cur += 1
    # LC[pi[i]] = F_c[i] because LF(pi[i]) = i and L[j] = F[LF(j)]
    LC = [0] * n
    for i in range(n):
        LC[pi[i]] = F_c[i]
    return tuple(LC)


# ---------------------------------------------------------------------------
# General eBWT / periodic-block / primitive-necklace invariant computation
# ---------------------------------------------------------------------------

def bwt_from_primitive_word(T: str) -> str:
    """Compute the standard BWT last column L of a nonempty primitive cyclic word T."""
    n = len(T)
    TT = T + T
    SA = sorted(range(n), key=lambda i: TT[i:i + n])
    return "".join(T[(p - 1) % n] for p in SA)


def bwt_from_periodic_word(U: str, m: int) -> str:
    """Compute the canonical BWT / m-copy eBWT last column of the periodic block U^m (U primitive)."""
    LU = bwt_from_primitive_word(U)
    return "".join(ch * m for ch in LU)


def ebwt_invariants(L_word: str, alph: str, compute_full_family: bool = True) -> dict:
    """Compute all four levels, PT, M, lambda_c, cut sets, and (optionally) full context family
    for an arbitrary eBWT last-column word L_word over ordered alphabet alph.

    Handles N = 0, unary words, periodic blocks U^m (via m-copy eBWT), and arbitrary multisets.
    """
    k = len(alph)
    c2i = {c: i for i, c in enumerate(alph)}
    N = len(L_word)
    L_int = tuple(c2i[ch] for ch in L_word)
    F_int = tuple(sorted(L_int))
    lf, sigma = lf_and_fl_from_column(L_int)

    blocks = tuple(tuple(r for r in range(N) if F_int[r] == c) for c in range(k))
    parikh = tuple(len(b) for b in blocks)

    # Bigram count matrix M[c][d] = |{x in B_c : sigma(x) in B_d}| = |{r in B_d : L[r] == c}|
    M = tuple(
        tuple(sum(1 for r in blocks[d] if L_int[r] == c) for d in range(k))
        for c in range(k)
    )

    # Extract cycles (multiset of primitive necklaces)
    visited = [False] * N
    cycles: List[Tuple[str, Tuple[int, ...]]] = []
    row_to_cyc: Dict[int, Tuple[int, int]] = {}
    for i in range(N):
        if not visited[i]:
            cyc = []
            x = i
            while not visited[x]:
                visited[x] = True
                cyc.append(x)
                x = sigma[x]
            word = "".join(alph[F_int[x]] for x in cyc)
            cid = len(cycles)
            cycles.append((word, tuple(cyc)))
            for idx, r in enumerate(cyc):
                row_to_cyc[r] = (cid, idx)

    def rot_prefix(r: int, length: int) -> str:
        cid, idx = row_to_cyc[r]
        w = cycles[cid][0]
        m = len(w)
        return "".join(w[(idx + t) % m] for t in range(length))

    # Level 1: local first-return permutations
    I1: List[Tuple[int, ...]] = []
    for c in range(k):
        rows = blocks[c]
        loc = {r: i for i, r in enumerate(rows)}
        pi = []
        for r in rows:
            x = sigma[r]
            while x not in loc:
                x = sigma[x]
            pi.append(loc[x])
        I1.append(tuple(pi))

    # Level 2: depth-one canonical child columns, complete return words, PT, and lambda_c
    I2: List[Tuple[int, ...]] = []
    PT: List[Tuple[Tuple[int, ...], ...]] = []
    lambdas: List[Tuple[int, ...]] = []
    ret_words: List[Tuple[str, ...]] = []
    for c in range(k):
        rows = blocks[c]
        if not rows:
            I2.append(())
            PT.append(())
            lambdas.append(())
            ret_words.append(())
            continue
        Wset = set(rows)
        ret_fwd = {}
        for r in rows:
            s = [alph[F_int[r]]]
            x = sigma[r]
            while x not in Wset:
                s.append(alph[F_int[x]])
                x = sigma[x]
            ret_fwd[r] = "".join(s)
        ch = alph[c]
        uniq = sorted(set(ret_fwd.values()), key=lambda u: u + ch)
        code = {u: i for i, u in enumerate(uniq)}
        col = []
        for r in rows:
            x = lf[r]
            while x not in Wset:
                x = lf[x]
            col.append(code[ret_fwd[x]])
        I2.append(tuple(col))
        cw = tuple(u + ch for u in uniq)
        ret_words.append(cw)
        lambdas.append(tuple(c2i[u[-1]] for u in uniq))
        # Unlabelled return-word prefix trie PT_c
        ivs = set()
        for w in cw:
            for l in range(1, len(w) + 1):
                pref = w[:l]
                ivs.add(tuple(i for i, u in enumerate(cw) if u.startswith(pref)))
        PT.append(tuple(sorted(ivs)))

    res = {
        "L": L_word,
        "L_int": L_int,
        "sigma": sigma,
        "lf": lf,
        "parikh": parikh,
        "blocks": blocks,
        "cycles": tuple(sorted(w for w, _ in cycles)),
        "M": M,
        "I1": tuple(I1),
        "I2": tuple(I2),
        "cuts": tuple(ascent_cut_set(LC) for LC in I2),
        "PT": tuple(PT),
        "lambdas": tuple(lambdas),
        "ret_words": tuple(ret_words),
    }

    if compute_full_family:
        # Fine-Wilf bound for omega-equality of two rotations of cycles of lengths <= N is 2*N
        max_len = 2 * N + 2 if N > 0 else 0
        rpref = [rot_prefix(r, max_len) for r in range(N)]
        # Compute LCP between consecutive sorted rows (bounded by max_len; max_len means identical omega-rotations)
        lcp = []
        for r in range(N - 1):
            l = 0
            s1, s2 = rpref[r], rpref[r + 1]
            while l < max_len and s1[l] == s2[l]:
                l += 1
            lcp.append(l)
        secs: Dict[Tuple[int, ...], str] = {}
        for c in range(k):
            rows = blocks[c]
            if not rows:
                continue
            lo0, hi0 = rows[0], rows[-1]
            # Whole first-letter block
            secs[rows] = alph[c]
            # Identical-rotation leaf blocks (where internal lcp == max_len)
            st = lo0
            for r in range(lo0, hi0):
                if lcp[r] < max_len:
                    iv = tuple(range(st, r + 1))
                    if iv not in secs:
                        # Any prefix longer than max(neighbour finite lcp) distinguishes this leaf block
                        need = 1
                        if st > lo0:
                            need = max(need, lcp[st - 1] + 1)
                        if r < hi0:
                            need = max(need, lcp[r] + 1)
                        secs[iv] = rpref[st][:need]
                    st = r + 1
            iv = tuple(range(st, hi0 + 1))
            if iv not in secs:
                need = 1
                if st > lo0:
                    need = max(need, lcp[st - 1] + 1)
                secs[iv] = rpref[st][:need]
            # All internal finite LCP intervals inside block B_c
            fin_lcps = sorted(set(lcp[r] for r in range(lo0, hi0) if 1 <= lcp[r] < max_len))
            for Lval in fin_lcps:
                st = lo0
                for r in range(lo0, hi0):
                    if lcp[r] < Lval:
                        iv = tuple(range(st, r + 1))
                        if iv not in secs:
                            secs[iv] = rpref[st][:Lval]
                        st = r + 1
                iv = tuple(range(st, hi0 + 1))
                if iv not in secs:
                    secs[iv] = rpref[st][:Lval]

        fam: Dict[Tuple[int, ...], Tuple[str, Tuple[int, ...]]] = {}
        for rows, w in secs.items():
            Wset = set(rows)
            ret_fwd = {}
            for r in rows:
                s = [alph[F_int[r]]]
                x = sigma[r]
                while x not in Wset:
                    s.append(alph[F_int[x]])
                    x = sigma[x]
                ret_fwd[r] = "".join(s)
            uniq = sorted(set(ret_fwd.values()), key=lambda u: u + w)
            code = {u: i for i, u in enumerate(uniq)}
            col = []
            for r in rows:
                x = lf[r]
                while x not in Wset:
                    x = lf[x]
                col.append(code[ret_fwd[x]])
            fam[rows] = (w, tuple(col))
        res["tree"] = tuple(sorted(secs.keys()))
        res["family"] = fam

    return res


# ---------------------------------------------------------------------------
# Depth-One Sufficiency on general eBWT multisets
# ---------------------------------------------------------------------------

def reconstruct_section_from_depth_one(
    LC: Sequence[int], C_rows: Sequence[int], W_rows: Sequence[int]
) -> Tuple[int, ...]:
    """Reconstruct the canonical child column L_W from the depth-one column LC on C_rows
    and the sub-interval W_rows <= C_rows. Valid on all primitive necklaces, periodic blocks,
    and general eBWT multisets.
    """
    lf_c, psi_c = lf_and_fl_from_column(LC)
    F_c = sorted(LC)
    pos = {r: i for i, r in enumerate(C_rows)}
    Wl = [pos[r] for r in W_rows]
    Ws = set(Wl)
    seq = {}
    for i in Wl:
        s = [F_c[i]]
        j = psi_c[i]
        while j not in Ws:
            s.append(F_c[j])
            j = psi_c[j]
        seq[i] = tuple(s)
    codes: Dict[int, int] = {}
    last = None
    cur = -1
    for i in Wl:
        if seq[i] != last:
            cur += 1
            last = seq[i]
        codes[i] = cur
    out = []
    for i in Wl:
        j = lf_c[i]
        while j not in Ws:
            j = lf_c[j]
        out.append(codes[j])
    return tuple(out)


# ---------------------------------------------------------------------------
# Theorem 1: Exact mutual bijection (I2, PT) <-> (I2, tree) on all G(n)
# ---------------------------------------------------------------------------

def reconstruct_tree_from_I2_PT(
    I2: Sequence[Sequence[int]],
    PT: Sequence[Sequence[Tuple[int, ...]]],
    parikh: Sequence[int],
) -> Tuple[Tuple[int, ...], ...]:
    """Reconstruct the entire ordered context interval tree T(M) from depth-one columns I2
    and return-word prefix tries PT (valid for primitive necklaces, periodic blocks, and all eBWT multisets).
    """
    tree_ivs = set()
    offset = 0
    for LC, pt_c, nc in zip(I2, PT, parikh):
        if nc == 0:
            continue
        C_rows = tuple(range(offset, offset + nc))
        tree_ivs.add(C_rows)
        F_c = sorted(LC)
        _, psi_c = lf_and_fl_from_column(LC)
        # Fine-Wilf length 2*nc + 2 decides omega-equality on D_c(M)
        dlen = 2 * nc + 2
        drots = []
        for i in range(nc):
            s = []
            x = i
            for _ in range(dlen):
                s.append(F_c[x])
                x = psi_c[x]
            drots.append(tuple(s))
        dlcp = []
        for i in range(nc - 1):
            l = 0
            r1, r2 = drots[i], drots[i + 1]
            while l < dlen and r1[l] == r2[l]:
                l += 1
            dlcp.append(l)
        # Leaf classes (identical omega-rotations in D_c(M))
        st = 0
        for i in range(nc - 1):
            if dlcp[i] < dlen:
                tree_ivs.add(C_rows[st:i + 1])
                st = i + 1
        tree_ivs.add(C_rows[st:nc])
        # All finite-depth right-special intervals of D_c(M)
        fin_vals = sorted(set(v for v in dlcp if v < dlen))
        d_nodes = set()
        if any(v < dlen for v in dlcp):
            d_nodes.add((0, nc - 1, min(dlcp)))
        for Lval in fin_vals:
            st = 0
            for i in range(nc - 1):
                if dlcp[i] < Lval:
                    if i > st:
                        mn = min(dlcp[st:i])
                        if mn < dlen:
                            d_nodes.add((st, i, mn))
                    st = i + 1
            if nc - 1 > st:
                mn = min(dlcp[st:nc - 1])
                if mn < dlen:
                    d_nodes.add((st, nc - 1, mn))
        for lo, hi, depth in d_nodes:
            tree_ivs.add(C_rows[lo:hi + 1])
            by_letter: Dict[int, List[int]] = {}
            for i in range(lo, hi + 1):
                e = drots[i][depth]
                if e not in by_letter:
                    by_letter[e] = [i, i]
                else:
                    by_letter[e][1] = i
            ext = set(by_letter.keys())
            for iv in pt_c:
                sub = [e for e in iv if e in ext]
                if sub:
                    tree_ivs.add(C_rows[by_letter[sub[0]][0]:by_letter[sub[-1]][1] + 1])
        offset += nc
    return tuple(sorted(tree_ivs))


def extract_PT_from_I2_tree(
    I2: Sequence[Sequence[int]],
    tree: Sequence[Tuple[int, ...]],
    parikh: Sequence[int],
) -> Tuple[Tuple[Tuple[int, ...], ...], ...]:
    """Exact inverse of reconstruct_tree_from_I2_PT: extract the k return-word prefix tries PT
    from (I2, tree) by projecting coarse intervals in tree onto the F_c-blocks of each B_c.
    """
    tree_set = set(tree)
    PT_out = []
    offset = 0
    for LC, nc in zip(I2, parikh):
        if nc == 0:
            PT_out.append(())
            continue
        F_c = sorted(LC)
        mc = F_c[-1] + 1
        # Compute exact global row interval I_{c, e} for each return-word code e in 0..mc-1
        e_lo = [0] * mc
        e_hi = [0] * mc
        seen_e = set()
        for idx, e in enumerate(F_c):
            g = offset + idx
            if e not in seen_e:
                e_lo[e] = g
                seen_e.add(e)
            e_hi[e] = g
        # A subset of leaves (a, a+1, ..., b) is a node of PT_c iff either a == b (leaf)
        # or the contiguous union [e_lo[a], e_hi[b]] belongs to tree!
        ivs = set()
        for e in range(mc):
            ivs.add((e,))
        for a in range(mc):
            for b in range(a + 1, mc):
                union_iv = tuple(range(e_lo[a], e_hi[b] + 1))
                if union_iv in tree_set:
                    ivs.add(tuple(range(a, b + 1)))
        PT_out.append(tuple(sorted(ivs)))
        offset += nc
    return tuple(PT_out)


# ---------------------------------------------------------------------------
# Theorem 3 & Theorem 5: Exact O(N) Reconstruction Algorithms
# ---------------------------------------------------------------------------

def reconstruct_from_k_minus_1_blocks(
    k: int,
    omitted_c: int,
    pi_omitted: Sequence[int],
    L_other_blocks: Dict[int, Sequence[int]],
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Unconditional O(N) reconstruction of full eBWT (L_int, sigma) on ALL of G(n) from:
      - pi_omitted: local first-return permutation on B_{omitted_c} (length n_{omitted_c}),
      - L_other_blocks: dict {d: L|_{B_d}} for every d != omitted_c.

    Requires NO connectivity or primitivity assumption: valid for every sigma in G(n).
    Raises ValueError if the supplied data are inconsistent with any block-increasing permutation.
    """
    n = [0] * k
    n[omitted_c] = len(pi_omitted)
    for d in range(k):
        if d != omitted_c:
            n[d] = len(L_other_blocks[d])
    N = sum(n)
    if N == 0:
        return (), ()
    C = [0] * k
    for c in range(1, k):
        C[c] = C[c - 1] + n[c - 1]

    M = [[0] * k for _ in range(k)]
    T_sets: Dict[Tuple[int, int], List[int]] = {}
    for d in range(k):
        if d == omitted_c:
            continue
        for c in range(k):
            T_sets[(c, d)] = []
        for idx, ch in enumerate(L_other_blocks[d]):
            if ch < 0 or ch >= k:
                raise ValueError("Letter out of range")
            M[ch][d] += 1
            T_sets[(ch, d)].append(C[d] + idx)

    for c in range(k):
        M[c][omitted_c] = n[c] - sum(M[c][d] for d in range(k) if d != omitted_c)
        if M[c][omitted_c] < 0:
            raise ValueError("Negative implied bigram count")

    # Verify column sum for omitted_c equals n[omitted_c]
    if sum(M[c][omitted_c] for c in range(k)) != n[omitted_c]:
        raise ValueError("Implied column sum mismatch")

    S_start = [[0] * k for _ in range(k)]
    for c in range(k):
        cur = C[c]
        for d in range(k):
            S_start[c][d] = cur
            cur += M[c][d]

    sigma = [-1] * N
    # 1. All transitions into blocks d != omitted_c
    for d in range(k):
        if d == omitted_c:
            continue
        for c in range(k):
            st = S_start[c][d]
            for i, tgt in enumerate(T_sets[(c, d)]):
                sigma[st + i] = tgt

    # 2. Diagonal transitions inside B_{omitted_c}
    st_diag = S_start[omitted_c][omitted_c]
    end_diag = st_diag + M[omitted_c][omitted_c]
    for x in range(st_diag, end_diag):
        sigma[x] = C[omitted_c] + pi_omitted[x - C[omitted_c]]

    # 3. Forward-walk from each x in B_{omitted_c} \ S_{c*, c*} to its unique exit y into B_{omitted_c}
    for r in range(n[omitted_c]):
        x = C[omitted_c] + r
        if st_diag <= x < end_diag:
            continue
        y = sigma[x]
        steps = 0
        while y != -1 and sigma[y] != -1:
            y = sigma[y]
            steps += 1
            if steps > N:
                raise ValueError("Cycle inside complement never returns to omitted block")
        if y == -1:
            raise ValueError("Unassigned entry encountered during walk")
        sigma[y] = C[omitted_c] + pi_omitted[r]

    # Verify sigma is a bijection and block-monotone
    if any(v == -1 for v in sigma) or len(set(sigma)) != N:
        raise ValueError("Reconstructed map is not a bijection")
    for c in range(k):
        lo, hi = C[c], C[c] + n[c]
        for i in range(lo, hi - 1):
            if sigma[i] >= sigma[i + 1]:
                raise ValueError("Reconstructed permutation violates block-monotonicity")

    F_int = []
    for c in range(k):
        F_int.extend([c] * n[c])
    L_int = [0] * N
    for x in range(N):
        L_int[sigma[x]] = F_int[x]
    return tuple(L_int), tuple(sigma)


def reconstruct_from_lambda_enrichment(
    I2: Sequence[Sequence[int]],
    omitted_c: int,
    lambdas_other: Dict[int, Sequence[int]],
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """O(N) reconstruction of (L_int, sigma) from depth-one columns I2 (only pi_{omitted_c}
    needed at omitted_c) and the (k-1) last-letter return maps lambdas_other[d] : B_{a_d} -> A.
    """
    k = len(I2)
    _, pi_omitted = lf_and_fl_from_column(I2[omitted_c])
    L_other = {
        d: tuple(lambdas_other[d][e] for e in I2[d])
        for d in range(k)
        if d != omitted_c
    }
    return reconstruct_from_k_minus_1_blocks(k, omitted_c, pi_omitted, L_other)


def reconstruct_sparse_indegree(
    I1: Sequence[Sequence[int]], M: Sequence[Sequence[int]]
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """O(N) reconstruction of (L_int, sigma) purely from (I1, M) whenever at most one column c*
    of M has off-diagonal indegree >= 2 (Theorem 5: covers all k <= 2, all ternary min(n_c) = 1
    including sentinel binary BWTs, and all doublet / chain-splice graphs).
    """
    k = len(I1)
    high = [d for d in range(k) if sum(1 for c in range(k) if c != d and M[c][d] > 0) >= 2]
    if len(high) > 1:
        raise ValueError(f"Sparse-indegree hypothesis violated: columns {high} have off-diag indegree >= 2")
    omitted_c = high[0] if high else 0
    L_other: Dict[int, Tuple[int, ...]] = {}
    for d in range(k):
        if d == omitted_c:
            continue
        nd = len(I1[d])
        pi_d = I1[d]
        # Diagonal source interval S_{d, d}
        s_lo = sum(M[d][j] for j in range(d))
        s_hi = s_lo + M[d][d]
        diag_targets = {pi_d[i] for i in range(s_lo, s_hi)}
        off_letters = [c for c in range(k) if c != d and M[c][d] > 0]
        off_ch = off_letters[0] if off_letters else d
        L_other[d] = tuple(d if r in diag_targets else off_ch for r in range(nd))
    return reconstruct_from_k_minus_1_blocks(k, omitted_c, I1[omitted_c], L_other)


# ---------------------------------------------------------------------------
# Exact return-rank-parametrised Level-2 and Level-3 fibre enumerator
# ---------------------------------------------------------------------------

def admissible_lambdas_for_block(
    d: int,
    k: int,
    LC: Sequence[int],
    pt_d: Optional[Sequence[Tuple[int, ...]]] = None,
) -> List[Tuple[int, ...]]:
    """Enumerate structurally admissible last-letter maps lambda_d : {0..m_d-1} -> {0..k-1}
    incorporating |lambda_d^{-1}(d)| <= 1, extreme-letter self-return pinning, Lemma 0 exceedance
    bounds, and (if pt_d is supplied) the Self-Return Leaf Rigidity Lemma.
    """
    if len(LC) == 0:
        return [()]
    m_d = max(LC) + 1
    _, pi_d = lf_and_fl_from_column(LC)
    F_d = sorted(LC)
    iv_e: Dict[int, List[int]] = {}
    for i, e in enumerate(F_d):
        if e not in iv_e:
            iv_e[e] = [i, i]
        else:
            iv_e[e][1] = i
    if pt_d is not None:
        root_leaves = {
            e for e in range(m_d)
            if not any((e in iv) and (1 < len(iv) < m_d) for iv in pt_d)
        }
    else:
        root_leaves = set(range(m_d))

    cand_self: List[Optional[int]] = [None]
    for e in range(m_d):
        if e not in root_leaves:
            continue
        lo, hi = iv_e[e]
        if d == 0:
            if e != 0 or not all(pi_d[i] > i for i in range(lo, hi + 1)):
                continue
        elif d == k - 1:
            if e != m_d - 1 or not all(pi_d[i] < i for i in range(lo, hi + 1)):
                continue
        cand_self.append(e)

    other_letters = [c for c in range(k) if c != d]
    out = []
    for e_self in cand_self:
        rem_syms = [e for e in range(m_d) if e != e_self]
        for vals in itertools.product(other_letters, repeat=len(rem_syms)):
            lam = [0] * m_d
            if e_self is not None:
                lam[e_self] = d
            for e, v in zip(rem_syms, vals):
                lam[e] = v
            out.append(tuple(lam))
    return out


def enumerate_level2_or_3_fibre(
    I2: Sequence[Sequence[int]],
    alph: str,
    PT: Optional[Sequence[Sequence[Tuple[int, ...]]]] = None,
    single_cycle_only: bool = True,
) -> List[str]:
    """Exact enumerator of the Level-2 fibre (PT=None) or Level-3 fibre (PT given)
    via (k-1)-block last-letter projection lambda_d.

    Returns sorted Lyndon words (if single_cycle_only=True) or sorted eBWT strings L (if False).
    """
    k = len(alph)
    m_sizes = [max(LC) + 1 if LC else 0 for LC in I2]
    # Omit the block with largest return alphabet size (tie-break interior block to save factors)
    omitted_c = max(range(k), key=lambda c: (m_sizes[c], 0 if c in (0, k - 1) else 1))
    _, pi_omitted = lf_and_fl_from_column(I2[omitted_c])
    other_ds = [d for d in range(k) if d != omitted_c]
    lam_lists = [
        admissible_lambdas_for_block(d, k, I2[d], PT[d] if PT is not None else None)
        for d in other_ds
    ]
    I2_norm = tuple(tuple(LC) for LC in I2)
    PT_norm = tuple(tuple(p) for p in PT) if PT is not None else None

    results = []
    seen = set()
    for combo in itertools.product(*lam_lists):
        L_other = {d: tuple(lam[e] for e in I2[d]) for d, lam in zip(other_ds, combo)}
        try:
            L_int, sigma = reconstruct_from_k_minus_1_blocks(k, omitted_c, pi_omitted, L_other)
        except ValueError:
            continue
        N = len(sigma)
        if single_cycle_only:
            if N == 0:
                continue
            x, cnt = 0, 0
            while True:
                x = sigma[x]
                cnt += 1
                if x == 0 or cnt > N:
                    break
            if cnt != N:
                continue
        L_word = "".join(alph[x] for x in L_int)
        if L_word in seen:
            continue
        inv = ebwt_invariants(L_word, alph, compute_full_family=False)
        if inv["I2"] != I2_norm:
            continue
        if PT_norm is not None and inv["PT"] != PT_norm:
            continue
        seen.add(L_word)
        if single_cycle_only:
            results.append(inv["cycles"][0])
        else:
            results.append(L_word)
    results.sort()
    return results
