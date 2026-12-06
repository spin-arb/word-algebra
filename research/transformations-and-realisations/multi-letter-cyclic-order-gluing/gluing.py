"""Exact reference operations for Gessel-Reutenauer / BWT local first-return cyclic orders.

Conventions:
- Alphabet A = {0, 1, ..., k-1} with standard order 0 < 1 < ... < k-1.
- Parikh vector parikh = (n_0, ..., n_{k-1}) with n_r >= 1 and n = sum(parikh).
- First-letter blocks B_r = [s_r, s_r + n_r - 1], s_0 = 0, s_{r+1} = s_r + n_r.
- A Gessel-Reutenauer primitive cycle sigma in GR(parikh) is a single n-cycle
  on {0, ..., n-1} that is strictly increasing on each block B_r.
- Local first-return cycle rho_r(sigma) in C_{n_r} is the standardisation to
  {0, ..., n_r - 1} of the first-return map of sigma to B_r.
"""

from __future__ import annotations

from collections import defaultdict
from itertools import permutations
from typing import Dict, List, Optional, Sequence, Tuple


def block_starts(parikh: Sequence[int]) -> Tuple[int, ...]:
    starts = []
    acc = 0
    for count in parikh:
        if count <= 0:
            raise ValueError(f"Parikh counts must be positive, got {parikh}")
        starts.append(acc)
        acc += count
    return tuple(starts)


def block_of_positions(parikh: Sequence[int]) -> Tuple[int, ...]:
    out = []
    for r, count in enumerate(parikh):
        out.extend([r] * count)
    return tuple(out)


def is_single_cycle(perm: Sequence[int]) -> bool:
    n = len(perm)
    if n == 0:
        return True
    seen = 0
    cur = 0
    while True:
        cur = perm[cur]
        seen += 1
        if cur == 0:
            return seen == n
        if seen >= n:
            return False


def is_block_increasing(parikh: Sequence[int], perm: Sequence[int]) -> bool:
    n = sum(parikh)
    if len(perm) != n:
        return False
    pos = 0
    for count in parikh:
        for i in range(pos, pos + count - 1):
            if perm[i] >= perm[i + 1]:
                return False
        pos += count
    return True


def is_gr_cycle(parikh: Sequence[int], sigma: Sequence[int]) -> bool:
    return (
        len(sigma) == sum(parikh)
        and set(sigma) == set(range(len(sigma)))
        and is_block_increasing(parikh, sigma)
        and is_single_cycle(sigma)
    )


def descent_set(perm: Sequence[int]) -> Tuple[int, ...]:
    """0-indexed descent positions i in {0, ..., m-2} with perm[i] > perm[i+1]."""
    return tuple(i for i in range(len(perm) - 1) if perm[i] > perm[i + 1])


def maj(perm: Sequence[int]) -> int:
    """Major index: sum of 1-indexed descent positions (i + 1)."""
    return sum(i + 1 for i in descent_set(perm))


def comaj(perm: Sequence[int]) -> int:
    """Comajor index: sum of (m - 1 - i) over 0-indexed descents i."""
    m = len(perm)
    return sum(m - 1 - i for i in descent_set(perm))


def cdes(cycle_perm: Sequence[int]) -> int:
    """Cyclic descent count: |{i in [m] : i > cycle_perm[i]}|."""
    return sum(1 for i, v in enumerate(cycle_perm) if i > v)


def casc(cycle_perm: Sequence[int]) -> int:
    """Cyclic ascent count: |{i in [m] : i < cycle_perm[i]}|."""
    return sum(1 for i, v in enumerate(cycle_perm) if i < v)


def cycle_notation(perm: Sequence[int]) -> str:
    """Format a single cycle starting from 0."""
    if not perm:
        return "()"
    seq = [0]
    cur = perm[0]
    while cur != 0:
        seq.append(cur)
        cur = perm[cur]
    return "(" + " ".join(str(x) for x in seq) + ")"


def parse_cycle(cycle: Sequence[int]) -> Tuple[int, ...]:
    """Convert cycle tuple (c_0, c_1, ..., c_{m-1}) to one-line permutation."""
    m = len(cycle)
    perm = [0] * m
    for i in range(m):
        perm[cycle[i]] = cycle[(i + 1) % m]
    return tuple(perm)


def rev_cycle(m: int) -> Tuple[int, ...]:
    """Reverse m-cycle (0, m-1, m-2, ..., 1)."""
    if m <= 1:
        return (0,) if m == 1 else ()
    return parse_cycle((0,) + tuple(range(m - 1, 0, -1)))


def fwd_cycle(m: int) -> Tuple[int, ...]:
    """Forward m-cycle (0, 1, 2, ..., m-1)."""
    if m <= 1:
        return (0,) if m == 1 else ()
    return parse_cycle(tuple(range(m)))


def all_cycles(m: int) -> List[Tuple[int, ...]]:
    """All (m-1)! single m-cycles on {0, ..., m-1} in one-line notation."""
    if m <= 0:
        return [()]
    if m == 1:
        return [(0,)]
    res = []
    for tail in permutations(range(1, m)):
        res.append(parse_cycle((0,) + tail))
    res.sort()
    return res


def word_to_gr_sigma(word: Sequence[int]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Forward Gessel-Reutenauer / BWT-FL map from a primitive word over {0..k-1}."""
    n = len(word)
    if n == 0:
        return (), ()
    k = max(word) + 1
    counts = [0] * k
    for ch in word:
        counts[ch] += 1
    if any(c == 0 for c in counts):
        raise ValueError(f"Word {word} must use all letters 0..{k-1}")
    rotations = [tuple(word[i:] + word[:i]) for i in range(n)]
    if len(set(rotations)) != n:
        raise ValueError(f"Word {word} is not primitive")
    order = sorted(range(n), key=lambda i: rotations[i])
    rank_of_start = [0] * n
    for r, idx in enumerate(order):
        rank_of_start[idx] = r
    sigma = tuple(rank_of_start[(order[r] + 1) % n] for r in range(n))
    return tuple(counts), sigma


def gr_sigma_to_lyndon(parikh: Sequence[int], sigma: Sequence[int]) -> Tuple[int, ...]:
    """Inverse Gessel-Reutenauer map: returns the canonical Lyndon word of the necklace."""
    if not is_gr_cycle(parikh, sigma):
        raise ValueError("Not a valid GR primitive cycle")
    blk = block_of_positions(parikh)
    n = len(sigma)
    word = []
    cur = 0
    for _ in range(n):
        word.append(blk[cur])
        cur = sigma[cur]
    return tuple(word)


def sigma_to_bwt(parikh: Sequence[int], sigma: Sequence[int]) -> Tuple[int, ...]:
    """Return the BWT L-column word L[p] = block(sigma^{-1}(p))."""
    blk = block_of_positions(parikh)
    n = len(sigma)
    L = [0] * n
    for i, target in enumerate(sigma):
        L[target] = blk[i]
    return tuple(L)


def bwt_to_sigma(L: Sequence[int]) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Standard inverse-BWT (FL-mapping) from L-column word L over {0..k-1}."""
    if not L:
        return (), ()
    k = max(L) + 1
    counts = [0] * k
    for ch in L:
        counts[ch] += 1
    starts = block_starts(counts)
    offsets = list(starts)
    sigma = [0] * len(L)
    for pos, ch in enumerate(L):
        sigma[offsets[ch]] = pos
        offsets[ch] += 1
    return tuple(counts), tuple(sigma)


def first_return_on_subset(sigma: Sequence[int], subset: Sequence[int]) -> Tuple[int, ...]:
    """Standardised first-return permutation of sigma on an increasing subset of indices."""
    in_sub = {v: idx for idx, v in enumerate(subset)}
    out = [0] * len(subset)
    for idx, start in enumerate(subset):
        cur = sigma[start]
        while cur not in in_sub:
            cur = sigma[cur]
        out[idx] = in_sub[cur]
    return tuple(out)


def local_profile(parikh: Sequence[int], sigma: Sequence[int]) -> Tuple[Tuple[int, ...], ...]:
    """Return (rho_0, ..., rho_{k-1}) where rho_r is the local first-return cycle on B_r."""
    starts = block_starts(parikh)
    return tuple(
        first_return_on_subset(sigma, range(starts[r], starts[r] + parikh[r]))
        for r in range(len(parikh))
    )


def induced_letters_return(
    parikh: Sequence[int], sigma: Sequence[int], letters: Sequence[int]
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Standardised first-return permutation on the union of blocks for `letters` (increasing)."""
    starts = block_starts(parikh)
    subset: List[int] = []
    sub_parikh: List[int] = []
    for r in letters:
        subset.extend(range(starts[r], starts[r] + parikh[r]))
        sub_parikh.append(parikh[r])
    return tuple(sub_parikh), first_return_on_subset(sigma, subset)


def canonical_cut_insert(
    parikh: Sequence[int],
    sigma: Sequence[int],
    cut_block: int,
    side: str = "auto",
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Insert a singleton new letter at alphabet cut `cut_block` in {0, ..., k}
    preserving the exact induced cycle `sigma` on all existing blocks.

    `side` may be 'right' (valid if cut_block < k; subdivides sigma^{-1}(s) -> s),
    'left' (valid if cut_block > 0; subdivides sigma^{-1}(s-1) -> s-1), or 'auto'.
    """
    k = len(parikh)
    if not (0 <= cut_block <= k):
        raise ValueError(f"cut_block must be in 0..{k}, got {cut_block}")
    n = sum(parikh)
    s = sum(parikh[:cut_block])
    if side == "auto":
        side = "right" if cut_block < k else "left"
    if side == "right":
        if cut_block >= k:
            raise ValueError("side='right' requires cut_block < k")
        target = s
    elif side == "left":
        if cut_block <= 0:
            raise ValueError("side='left' requires cut_block > 0")
        target = s - 1
    else:
        raise ValueError(f"Unknown side {side!r}")

    def shift(y: int) -> int:
        return y if y < s else y + 1

    inv = [0] * n
    for u, v in enumerate(sigma):
        inv[v] = u
    x = inv[target]

    new_parikh = tuple(parikh[:cut_block]) + (1,) + tuple(parikh[cut_block:])
    hat = [0] * (n + 1)
    for y in range(n):
        hat[shift(y)] = s if y == x else shift(sigma[y])
    hat[s] = shift(target)
    return new_parikh, tuple(hat)


def rank_split_word(
    w_coarse: Sequence[int],
    groups: Sequence[Sequence[int]],
) -> Tuple[Tuple[int, ...], Tuple[int, ...]]:
    """Rank-splitting block refinement R_{pi, n} on a primitive word w_coarse.

    `groups` lists the positive refined block sizes inside each coarse letter block,
    e.g. `((2, 1), (3,))` refines `(3, 3)` into `(2, 1, 3)`.
    Returns `(refined_word, refined_parikh)`.
    """
    n = len(w_coarse)
    coarse_parikh = tuple(sum(g) for g in groups)
    refined_parikh = tuple(c for g in groups for c in g)
    if sum(refined_parikh) != n:
        raise ValueError("Refined block sizes do not sum to word length")
    rots = [tuple(w_coarse[i:] + w_coarse[:i]) for i in range(n)]
    if len(set(rots)) != n:
        raise ValueError("Input word must be primitive")
    order = sorted(range(n), key=lambda i: rots[i])
    # Verify coarse Parikh matches w_coarse
    actual_counts = [0] * len(groups)
    for ch in w_coarse:
        actual_counts[ch] += 1
    if tuple(actual_counts) != coarse_parikh:
        raise ValueError(f"Coarse Parikh mismatch: expected {coarse_parikh}, got {tuple(actual_counts)}")
    blk = block_of_positions(refined_parikh)
    w_ref = [0] * n
    for rank, pos in enumerate(order):
        w_ref[pos] = blk[rank]
    return tuple(w_ref), refined_parikh


def build_W_m(m: int) -> Tuple[int, ...]:
    """Closed-form top-catalyst primitive word W_m on alphabet 0<1<2 of Parikh (m, m, m-2)
    realising (rev_m, fwd_m) for all m >= 3."""
    if m < 3:
        raise ValueError("m must be >= 3")
    if m == 3:
        s = "aacbabb"
    else:
        s = "aacb" + "ac" * (m - 4) + "a" + "b" * (m - 2) + "cab"
    return tuple("abc".index(ch) for ch in s)


def build_U_m(m: int) -> Tuple[int, ...]:
    """Closed-form middle-catalyst primitive word U_m on alphabet 0<1<2 (a<x<b) of Parikh
    (m, 2m-5, m) realising (rev_m, fwd_m) on blocks (0, 2) for all m >= 3."""
    if m < 3:
        raise ValueError("m must be >= 3")
    s = "aa" + "bx" * (m - 3) + "bbabx" + "ax" * (m - 3)
    return tuple("axb".index(ch) for ch in s)


def generate_fixed_content_lyndon(parikh: Sequence[int]) -> List[Tuple[int, ...]]:
    """Generate all Lyndon words with exact Parikh vector `parikh`."""
    n = sum(parikh)
    k = len(parikh)
    if n == 0:
        return [()]
    if k == 1:
        return [(0,)] if parikh[0] == 1 else []

    rem = list(parikh)
    a = [0] * (n + 1)  # 1-indexed
    results: List[Tuple[int, ...]] = []

    def gen(t: int, p: int) -> None:
        if t > n:
            if p == n:
                results.append(tuple(a[1:]))
            return
        start_ch = a[t - p] if t > 1 else 0
        end_ch = 0 if t == 1 else k - 1
        for j in range(start_ch, end_ch + 1):
            if rem[j] == 0:
                continue
            rem[j] -= 1
            a[t] = j
            if j == a[t - p]:
                gen(t + 1, p)
            else:
                gen(t + 1, t)
            rem[j] += 1

    gen(1, 1)
    return results


def enumerate_gr_and_profiles(
    parikh: Sequence[int],
) -> Tuple[List[Tuple[int, ...]], Dict[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]]]:
    """Return all sigma in GR(parikh) and dict mapping profile -> list of sigma."""
    lyndons = generate_fixed_content_lyndon(parikh)
    sigmas: List[Tuple[int, ...]] = []
    fibres: Dict[Tuple[Tuple[int, ...], ...], List[Tuple[int, ...]]] = defaultdict(list)
    for w in lyndons:
        p, sig = word_to_gr_sigma(w)
        assert p == tuple(parikh)
        sigmas.append(sig)
        fibres[local_profile(parikh, sig)].append(sig)
    return sigmas, dict(fibres)


def solve_profile_direct(
    parikh: Sequence[int],
    profile: Sequence[Optional[Sequence[int]]],
    stop_at_first: bool = False,
) -> List[Tuple[int, ...]]:
    """Direct exact backtracking solver for Phi_parikh^{-1}(profile) without scanning all necklaces.

    Entries of `profile` may be None to leave that block's local cycle unconstrained.
    Assigns L[p] = block(sigma^{-1}(p)) for p = 0, ..., n-1 while tracking directed
    partial paths of sigma and immediately pruning:
      1. premature cycles of length < n,
      2. any block-to-same-block first return that disagrees with a prescribed profile[r].
    """
    n = sum(parikh)
    k = len(parikh)
    starts = block_starts(parikh)
    blk_of = block_of_positions(parikh)
    prof = [None if c is None else tuple(c) for c in profile]

    for r in range(k):
        if prof[r] is not None:
            if len(prof[r]) != parikh[r] or not is_single_cycle(prof[r]):
                return []

    sigma = [-1] * n
    inv_sigma = [-1] * n
    next_local = [0] * k
    solutions: List[Tuple[int, ...]] = []

    def check_edge_consistent(u: int, v: int) -> bool:
        cur = v
        steps = 1
        while cur != -1 and cur != u:
            cur = sigma[cur]
            steps += 1
        if cur == u:
            if steps != n:
                return False
            for r in range(k):
                if prof[r] is None:
                    continue
                s_r = starts[r]
                for local_i in range(parikh[r]):
                    x = s_r + local_i
                    y = v if x == u else sigma[x]
                    while blk_of[y] != r:
                        y = v if y == u else sigma[y]
                    if y - s_r != prof[r][local_i]:
                        return False
            return True

        back_first: Dict[int, int] = {}
        cur = u
        while cur != -1:
            r = blk_of[cur]
            if prof[r] is not None and r not in back_first:
                back_first[r] = cur
            cur = inv_sigma[cur]

        fwd_first: Dict[int, int] = {}
        cur = v
        while cur != -1:
            r = blk_of[cur]
            if prof[r] is not None and r not in fwd_first:
                fwd_first[r] = cur
            cur = sigma[cur]

        for r, src in back_first.items():
            if r in fwd_first:
                if prof[r][src - starts[r]] != fwd_first[r] - starts[r]:
                    return False
        return True

    def backtrack(p: int) -> None:
        if stop_at_first and solutions:
            return
        if p == n:
            solutions.append(tuple(sigma))
            return
        for r in range(k):
            idx = next_local[r]
            if idx >= parikh[r]:
                continue
            u = starts[r] + idx
            if not check_edge_consistent(u, p):
                continue
            sigma[u] = p
            inv_sigma[p] = u
            next_local[r] = idx + 1
            backtrack(p + 1)
            next_local[r] = idx
            inv_sigma[p] = -1
            sigma[u] = -1

    backtrack(0)
    return solutions


def word_str(word: Sequence[int], alphabet: str = "abcdefghijklmnopqrstuvwxyz") -> str:
    return "".join(alphabet[c] for c in word)
