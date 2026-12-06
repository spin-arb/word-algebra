#!/usr/bin/env python3
"""
Exact reference algorithms for local first-return cyclic orders on first-letter blocks
of primitive necklaces in the Gessel-Reutenauer / Burrows-Wheeler setting.

Provides:
  - lyndon_words_with_parikh(parikh): exact FKM generator of primitive necklaces
  - bwt_forward_perm(w): forward shift permutation Phi, block ranges, local cycles L_n([w])
  - word_from_phi(phi, parikh): inverse Gessel-Reutenauer map Phi -> Lyndon representative
  - binary_solve_fibre(na, nb, pi_a, pi_b): O(n * min(na, nb)) exact binary inversion/realisability
  - solve_multiletter_fibre(parikh, pis, stop_after_one=False): exact block-flow fibre solver
  - chain_splice(parikh, adj_words): O(n) exact tridiagonal splice when m_{c-1} + m_c = n_c
"""

from itertools import combinations, permutations


def is_single_cycle(perm):
    n = len(perm)
    if n == 0:
        return True
    cur = 0
    for step in range(n):
        cur = perm[cur]
        if cur == 0:
            return step == n - 1
    return False


def is_primitive(w):
    n = len(w)
    if n == 0:
        return False
    return all(w[i:] + w[:i] != w for i in range(1, n))


def lyndon_words_with_parikh(parikh):
    """Generate all Lyndon words (canonical primitive necklaces) with exact Parikh vector."""
    n = sum(parikh)
    k = len(parikh)
    if n == 0:
        return []
    rem = list(parikh)
    if any(c < 0 for c in rem):
        return []
    if n == 1:
        c0 = next(c for c in range(k) if rem[c] == 1)
        return [(c0,)]
    if sum(1 for c in rem if c > 0) == 1:
        return []  # a^n for n >= 2 is not primitive

    word = [0] * n
    out = []

    def gen(t, p):
        if t > n:
            if p == n:
                out.append(tuple(word))
            return
        c_min = word[t - p - 1]
        if rem[c_min] > 0:
            word[t - 1] = c_min
            rem[c_min] -= 1
            gen(t + 1, p)
            rem[c_min] += 1
        for c in range(c_min + 1, k):
            if rem[c] > 0:
                word[t - 1] = c
                rem[c] -= 1
                gen(t + 1, t)
                rem[c] += 1

    first_c = next(c for c in range(k) if rem[c] > 0)
    word[0] = first_c
    rem[first_c] -= 1
    gen(2, 1)
    return out


def bwt_forward_perm(w):
    """
    Given a primitive word w (tuple of ints), return:
      - phi: forward cyclic shift permutation on lexicographically sorted rotations
      - blocks: dict letter -> (start, size)
      - local_cycles: tuple of induced first-return cycles (as image tuples on 0..n_c-1)
    """
    n = len(w)
    if n == 0:
        return (), {}, ()
    assert is_primitive(w), f"Word {w} is not primitive"
    rots = [w[i:] + w[:i] for i in range(n)]
    order = sorted(range(n), key=lambda i: rots[i])
    rank_of_rot = [0] * n
    for r, idx in enumerate(order):
        rank_of_rot[idx] = r
    phi = tuple(rank_of_rot[(order[r] + 1) % n] for r in range(n))
    letters = sorted(set(w))
    blocks = {}
    idx = 0
    for c in letters:
        cnt = w.count(c)
        blocks[c] = (idx, cnt)
        idx += cnt
    for c, (s, sz) in blocks.items():
        for j in range(s, s + sz - 1):
            assert phi[j] < phi[j + 1], f"Block monotonicity failed on {w}"
    local_cycles = []
    for c in letters:
        s, sz = blocks[c]
        pi = [0] * sz
        for r in range(sz):
            cur = phi[s + r]
            while not (s <= cur < s + sz):
                cur = phi[cur]
            pi[r] = cur - s
        local_cycles.append(tuple(pi))
    return phi, blocks, tuple(local_cycles)


def word_from_phi(phi, parikh):
    """Inverse Gessel-Reutenauer map: block-monotone n-cycle phi -> canonical Lyndon word."""
    n = len(phi)
    if n == 0:
        return ()
    letter_of = []
    for c, cnt in enumerate(parikh):
        letter_of.extend([c] * cnt)
    assert len(letter_of) == n
    w = []
    cur = 0
    for _ in range(n):
        w.append(letter_of[cur])
        cur = phi[cur]
    assert cur == 0, "phi is not a single n-cycle"
    return tuple(w)


def transition_matrix(phi, parikh):
    """Compute the k x k block-transition matrix M_{c,d} = |{x in B_c : phi(x) in B_d}|."""
    k = len(parikh)
    block_of = []
    for c, cnt in enumerate(parikh):
        block_of.extend([c] * cnt)
    M = [[0] * k for _ in range(k)]
    for x, y in enumerate(phi):
        M[block_of[x]][block_of[y]] += 1
    return M


def induced_pair_is_monotone(phi, blocks, c1, c2):
    """Return True iff the first-return map of phi on B_{c1} U B_{c2} is block-monotone."""
    s1, sz1 = blocks[c1]
    s2, sz2 = blocks[c2]

    def fr(x):
        cur = phi[x]
        while not (s1 <= cur < s1 + sz1 or s2 <= cur < s2 + sz2):
            cur = phi[cur]
        return cur

    imgs1 = [fr(s1 + r) for r in range(sz1)]
    imgs2 = [fr(s2 + r) for r in range(sz2)]
    return (
        all(imgs1[i] < imgs1[i + 1] for i in range(sz1 - 1))
        and all(imgs2[i] < imgs2[i + 1] for i in range(sz2 - 1))
    )


def binary_solve_fibre(na, nb, pi_a, pi_b):
    """
    Exact O(n * min(na, nb)) binary realisability and inversion algorithm.
    By Global Binary Injectivity (Theorem 1), returns [] or a singleton [(m, phi, w)].
    """
    if na <= 0 or nb <= 0:
        return []
    n = na + nb
    # Sharp lower bound on m from first descent / non-exceedance of pi_a
    # and last descent / non-anti-exceedance of pi_b
    max_saa = 0
    for x in range(na):
        if pi_a[x] <= x:
            break
        if x > 0 and pi_a[x - 1] >= pi_a[x]:
            break
        max_saa = x + 1
    max_sbb = 0
    for idx in range(nb - 1, -1, -1):
        if pi_b[idx] >= idx:
            break
        if idx < nb - 1 and pi_b[idx] >= pi_b[idx + 1]:
            break
        max_sbb = nb - idx

    m_min = max(1, na - max_saa, nb - max_sbb)
    m_max = min(na, nb)
    solutions = []

    for m in range(m_min, m_max + 1):
        s_aa_len = na - m
        t_aa = [pi_a[x] for x in range(s_aa_len)]
        t_bb = [pi_b[y] for y in range(m, nb)]
        t_aa_set = set(t_aa)
        t_bb_set = set(t_bb)
        t_ba = [x for x in range(na) if x not in t_aa_set]
        t_ab = [y for y in range(nb) if y not in t_bb_set]

        phi = [0] * n
        for x in range(s_aa_len):
            phi[x] = t_aa[x]
        for i in range(m):
            phi[s_aa_len + i] = na + t_ab[i]
            phi[na + i] = t_ba[i]
        for y in range(m, nb):
            phi[na + y] = na + t_bb[y - m]

        if not is_single_cycle(phi):
            continue
        ok = True
        for r in range(na):
            cur = phi[r]
            while cur >= na:
                cur = phi[cur]
            if cur != pi_a[r]:
                ok = False
                break
        if not ok:
            continue
        for r in range(nb):
            cur = phi[na + r]
            while cur < na:
                cur = phi[cur]
            if cur - na != pi_b[r]:
                ok = False
                break
        if not ok:
            continue
        solutions.append((m, tuple(phi), word_from_phi(phi, (na, nb))))
    return solutions


def is_strongly_connected(M):
    k = len(M)
    for transpose in (False, True):
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v in range(k):
                w = M[v][u] if transpose else M[u][v]
                if w > 0 and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) < k:
            return False
    return True


def enumerate_valid_matrices(parikh, pis):
    """
    Generate all balanced strongly-connected k x k nonnegative integer matrices M
    whose diagonal intervals S_{c,c} are valid for (pi_1, ..., pi_k).
    """
    k = len(parikh)
    valid_diag = []
    for c in range(k):
        nc = parikh[c]
        pi = pis[c]
        ok_intervals = set()
        for s in range(nc + 1):
            ok_intervals.add((s, 0))
            for length in range(1, nc - s + 1):
                x_new = s + length - 1
                if c == 0 and pi[x_new] <= x_new:
                    break
                if c == k - 1 and pi[x_new] >= x_new:
                    break
                if length >= 2 and pi[x_new - 1] >= pi[x_new]:
                    break
                ok_intervals.add((s, length))
        valid_diag.append(ok_intervals)

    if k == 2:
        na, nb = parikh
        for m in range(1, min(na, nb) + 1):
            if (0, na - m) in valid_diag[0] and (m, nb - m) in valid_diag[1]:
                yield [[na - m, m], [m, nb - m]]
        return

    if k == 3:
        na, nb, nc = parikh
        for m00 in range(na):
            if (0, m00) not in valid_diag[0]:
                continue
            rem0 = na - m00
            for m01 in range(rem0 + 1):
                m02 = rem0 - m01
                if m01 > nb or m02 > nc:
                    continue
                for m10 in range(min(rem0, nb) + 1):
                    m20 = rem0 - m10
                    if m20 > nc:
                        continue
                    for m11 in range(nb - max(m10, m01) + 1):
                        if (m10, m11) not in valid_diag[1]:
                            continue
                        m12 = nb - m10 - m11
                        m21 = nb - m01 - m11
                        m22 = nc - m20 - m21
                        if m22 < 0 or m22 != nc - m02 - m12:
                            continue
                        if (m20 + m21, m22) not in valid_diag[2]:
                            continue
                        M = [[m00, m01, m02], [m10, m11, m12], [m20, m21, m22]]
                        if is_strongly_connected(M):
                            yield M
        return

    M = [[0] * k for _ in range(k)]
    col_rem = list(parikh)

    def gen_row(r, c, row_rem):
        if r == k:
            if is_strongly_connected(M):
                yield [row[:] for row in M]
            return
        if c == k:
            if row_rem == 0:
                s_rr = sum(M[r][:r])
                if (s_rr, M[r][r]) in valid_diag[r]:
                    yield from gen_row(r + 1, 0, parikh[r + 1] if r + 1 < k else 0)
            return
        if r == k - 1:
            v = col_rem[c]
            if v <= row_rem:
                M[r][c] = v
                col_rem[c] -= v
                yield from gen_row(r, c + 1, row_rem - v)
                col_rem[c] += v
                M[r][c] = 0
            return
        max_v = min(row_rem, col_rem[c])
        min_v = row_rem if c == k - 1 else 0
        for v in range(min_v, max_v + 1):
            M[r][c] = v
            col_rem[c] -= v
            yield from gen_row(r, c + 1, row_rem - v)
            col_rem[c] += v
        M[r][c] = 0

    yield from gen_row(0, 0, parikh[0])


def solve_multiletter_fibre(parikh, pis, stop_after_one=False):
    """
    Exact multi-letter fibre enumeration via balanced transition matrices M
    and constrained off-diagonal BWT target-set partitioning.
    Returns list of (lyndon_word, M, phi).
    """
    k = len(parikh)
    n = sum(parikh)
    if k == 0 or n == 0:
        return []
    if k == 1:
        if parikh[0] == 1 and pis == ((0,),):
            return [((0,), [[1]], (0,))]
        return []
    if k == 2:
        return [
            (w, [[parikh[0] - m, m], [m, parikh[1] - m]], phi)
            for (m, phi, w) in binary_solve_fibre(parikh[0], parikh[1], pis[0], pis[1])
        ]

    starts = [0] * k
    for c in range(1, k):
        starts[c] = starts[c - 1] + parikh[c - 1]

    results = []
    for M in enumerate_valid_matrices(parikh, pis):
        phi = [-1] * n
        rem_targets = []
        off_sources = []
        for c in range(k):
            s_cc = sum(M[c][:c])
            t_cc = set()
            for r in range(s_cc, s_cc + M[c][c]):
                img = pis[c][r]
                phi[starts[c] + r] = starts[c] + img
                t_cc.add(img)
            rem_targets.append([y for y in range(parikh[c]) if y not in t_cc])
            srcs = []
            for src_c in range(k):
                if src_c == c or M[src_c][c] == 0:
                    continue
                src_off = sum(M[src_c][:c])
                srcs.append((src_c, starts[src_c] + src_off, M[src_c][c]))
            off_sources.append(srcs)

        def assign_block(d):
            if d == k:
                if not is_single_cycle(phi):
                    return False
                for c in range(k):
                    s = starts[c]
                    sz = parikh[c]
                    pi = pis[c]
                    for r in range(sz):
                        cur = phi[s + r]
                        while not (s <= cur < s + sz):
                            cur = phi[cur]
                        if cur - s != pi[r]:
                            return False
                results.append((word_from_phi(phi, parikh), [row[:] for row in M], tuple(phi)))
                return stop_after_one

            srcs = off_sources[d]
            avail = rem_targets[d]
            s_d = starts[d]

            def assign_src(idx, cur_avail):
                if idx == len(srcs):
                    return assign_block(d + 1)
                _, src_gstart, sz = srcs[idx]
                if idx == len(srcs) - 1:
                    for j, y in enumerate(cur_avail):
                        phi[src_gstart + j] = s_d + y
                    done = assign_block(d + 1)
                    for j in range(sz):
                        phi[src_gstart + j] = -1
                    return done
                for chosen in combinations(cur_avail, sz):
                    chosen_set = set(chosen)
                    rest = [y for y in cur_avail if y not in chosen_set]
                    for j, y in enumerate(chosen):
                        phi[src_gstart + j] = s_d + y
                    if assign_src(idx + 1, rest):
                        for j in range(sz):
                            phi[src_gstart + j] = -1
                        return True
                    for j in range(sz):
                        phi[src_gstart + j] = -1
                return False

            return assign_src(0, avail)

        if assign_block(0) and stop_after_one:
            return results
    return results


def chain_splice(parikh, adj_phis):
    """
    Constructive O(n) Chain Splice (Theorem 6):
    Given parikh = (n_0, ..., n_{k-1}) (k >= 2) and adjacent binary block-monotone cycles
    adj_phis[c] on (n_c, n_{c+1}) with run counts m_c satisfying:
      - matching interior local cycles pi_{c+1} between adj_phis[c] and adj_phis[c+1],
      - exact splice balance m_{c-1} + m_c = n_c for all 1 <= c <= k - 2,
    return the unique tridiagonal global block-monotone n-cycle phi and its Lyndon word.
    """
    k = len(parikh)
    assert k >= 2 and len(adj_phis) == k - 1
    n = sum(parikh)
    starts = [0] * k
    for c in range(1, k):
        starts[c] = starts[c - 1] + parikh[c - 1]

    ms = []
    for c in range(k - 1):
        na = parikh[c]
        phi_c = adj_phis[c]
        m_c = sum(1 for x in range(na) if phi_c[x] >= na)
        ms.append(m_c)

    for c in range(1, k - 1):
        assert ms[c - 1] + ms[c] == parikh[c], (
            f"Splice balance violated at interior block {c}: {ms[c-1]} + {ms[c]} != {parikh[c]}"
        )

    phi = [-1] * n
    # Block 0: copy directly from adj_phis[0]
    n0 = parikh[0]
    for x in range(n0):
        y = adj_phis[0][x]
        phi[starts[0] + x] = (starts[0] + y) if y < n0 else (starts[1] + (y - n0))

    # Interior blocks c = 1..k-2:
    # S_{c, c-1} = 0..m_{c-1}-1 copied from adj_phis[c-1] (which maps into B_{c-1})
    # S_{c, c+1} = m_{c-1}..n_c-1 copied from adj_phis[c] (which maps into B_{c+1})
    for c in range(1, k - 1):
        nc_prev = parikh[c - 1]
        nc = parikh[c]
        m_left = ms[c - 1]
        phi_left = adj_phis[c - 1]
        phi_right = adj_phis[c]
        for r in range(m_left):
            y = phi_left[nc_prev + r]
            assert y < nc_prev
            phi[starts[c] + r] = starts[c - 1] + y
        for r in range(m_left, nc):
            y = phi_right[r]
            assert y >= nc
            phi[starts[c] + r] = starts[c + 1] + (y - nc)

    # Last block k - 1: copy directly from adj_phis[k - 2]
    n_prev = parikh[k - 2]
    n_last = parikh[k - 1]
    phi_last = adj_phis[k - 2]
    for r in range(n_last):
        y = phi_last[n_prev + r]
        phi[starts[k - 1] + r] = (
            (starts[k - 2] + y) if y < n_prev else (starts[k - 1] + (y - n_prev))
        )

    assert is_single_cycle(phi), "Chain splice failed to produce single n-cycle"
    return tuple(phi), word_from_phi(phi, parikh)


def cycle_notation(pi):
    n = len(pi)
    cyc = []
    cur = 0
    for _ in range(n):
        cyc.append(cur)
        cur = pi[cur]
    return "(" + " ".join(str(x) for x in cyc) + ")"


def word_str(w):
    alpha = "abcdefghijklmnopqrstuvwxyz"
    return "".join(alpha[c] for c in w)


def all_cycles(m):
    if m == 0:
        return [()]
    if m == 1:
        return [(0,)]
    res = []
    for p in permutations(range(1, m)):
        order = (0,) + p
        img = [0] * m
        for i in range(m):
            img[order[i]] = order[(i + 1) % m]
        res.append(tuple(img))
    return res
