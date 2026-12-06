"""Reference algorithms for polynomial lifting, finite-rank observation spaces,
guarded first-return induction, and exact return realisations on F_2^d.

All operations use exact integer bitmasks over F_2 (bit i = coordinate x_i).
Standard library only.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import comb, lcm
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Basic F_2 linear algebra and polynomial arithmetic
# ---------------------------------------------------------------------------

def mat_vec(M: Sequence[int], v: int) -> int:
    """Multiply d x d binary matrix M (list of row bitmasks) by vector v."""
    out = 0
    for i, row in enumerate(M):
        if (row & v).bit_count() & 1:
            out |= 1 << i
    return out


def mat_mul(A: Sequence[int], B: Sequence[int]) -> Tuple[int, ...]:
    """Multiply two d x d binary matrices (row-bitmask form)."""
    d = len(A)
    BT = mat_transpose(B)
    res = []
    for i in range(d):
        row = 0
        ai = A[i]
        for j in range(d):
            if (ai & BT[j]).bit_count() & 1:
                row |= 1 << j
        res.append(row)
    return tuple(res)


def mat_pow(A: Sequence[int], e: int) -> Tuple[int, ...]:
    """Compute A^e over F_2 for e >= 0."""
    d = len(A)
    res = tuple(1 << i for i in range(d))
    base = tuple(A)
    while e > 0:
        if e & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        e >>= 1
    return res


def mat_transpose(M: Sequence[int]) -> Tuple[int, ...]:
    """Transpose a d x d binary matrix in row-bitmask form."""
    d = len(M)
    T = [0] * d
    for i, row in enumerate(M):
        for j in range(d):
            if (row >> j) & 1:
                T[j] |= 1 << i
    return tuple(T)


def mat_is_invertible(M: Sequence[int]) -> bool:
    """Return True iff d x d binary matrix M has full rank over F_2."""
    d = len(M)
    basis: Dict[int, int] = {}
    for r in M:
        while r:
            msb = r.bit_length() - 1
            if msb in basis:
                r ^= basis[msb]
            else:
                basis[msb] = r
                break
        else:
            return False
    return len(basis) == d


def companion_matrix(poly: int, d: int) -> Tuple[int, ...]:
    """Return the d x d LFSR shift-left companion matrix for
    f(X) = X^d + sum_{i=0}^{d-1} c_i X^i (poly bit i = c_i, bit d = 1).
    State (x_0, ..., x_{d-1}) maps to (x_1, ..., x_{d-1}, sum c_i x_i).
    """
    rows = [1 << (i + 1) for i in range(d - 1)]
    rows.append(poly & ((1 << d) - 1))
    return tuple(rows)


def jordan_block_unipotent(d: int) -> Tuple[int, ...]:
    """Return the d x d unipotent Jordan block J_d(1) over F_2:
    (x_0, ..., x_{d-1}) -> (x_0 + x_1, ..., x_{d-2} + x_{d-1}, x_{d-1}).
    """
    rows = [(1 << i) | (1 << (i + 1)) for i in range(d - 1)]
    rows.append(1 << (d - 1))
    return tuple(rows)


def block_diag(blocks: Sequence[Sequence[int]]) -> Tuple[int, ...]:
    """Direct sum of binary matrices in row-bitmask form."""
    rows: List[int] = []
    offset = 0
    for B in blocks:
        for r in B:
            rows.append(r << offset)
        offset += len(B)
    return tuple(rows)


def block_rotation_matrix(m: int, block_bits: int = 2) -> Tuple[int, ...]:
    """Return the (m * block_bits) x (m * block_bits) block-rotation matrix
    A(v_0, ..., v_{m-1}) = (v_1, ..., v_{m-1}, v_0) from Theorem 6.
    """
    d = m * block_bits
    rows = []
    for i in range(d):
        src = (i + block_bits) % d
        rows.append(1 << src)
    return tuple(rows)


def poly_mul(a: int, b: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_divmod(a: int, b: int) -> Tuple[int, int]:
    assert b != 0
    q = 0
    r = a
    db = b.bit_length()
    while r.bit_length() >= db:
        sh = r.bit_length() - db
        q ^= 1 << sh
        r ^= b << sh
    return q, r


def poly_gcd(a: int, b: int) -> int:
    while b:
        _, a = poly_divmod(a, b)
        a, b = b, a
    return a


def poly_lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    g = poly_gcd(a, b)
    q, r = poly_divmod(a, g)
    assert r == 0
    return poly_mul(q, b)


def berlekamp_massey_gf2(seq: Sequence[int]) -> Tuple[int, int]:
    """Compute linear complexity L and connection polynomial C(X) over F_2
    of a finite binary sequence seq. Bit j of C is the coefficient of X^j
    (with C_0 = 1), satisfying sum_{j=0}^L C_j seq[i-j] = 0 for i >= L.
    """
    C = 1
    B = 1
    L = 0
    m = 1
    for i, s_i in enumerate(seq):
        d = s_i & 1
        tmp = C >> 1
        j = 1
        while tmp:
            if tmp & 1:
                d ^= seq[i - j] & 1
            tmp >>= 1
            j += 1
        if d:
            T = C
            C ^= B << m
            if 2 * L <= i:
                L = i + 1 - L
                B = T
                m = 1
            else:
                m += 1
        else:
            m += 1
    return L, C


def anf_mobius(truth_table: Sequence[int], n_vars: int) -> List[int]:
    """Compute Algebraic Normal Form (ANF) coefficients of a Boolean function
    on F_2^{n_vars} given by its truth table of length 2^{n_vars}.
    """
    a = [v & 1 for v in truth_table]
    for i in range(n_vars):
        step = 1 << i
        for j in range(0, 1 << n_vars, step << 1):
            for k in range(step):
                a[j + k + step] ^= a[j + k]
    return a


def anf_degree(truth_table: Sequence[int], n_vars: int) -> int:
    """Return algebraic degree of a Boolean function (-1 for the zero function)."""
    a = anf_mobius(truth_table, n_vars)
    mx = -1
    for mask, val in enumerate(a):
        if val:
            deg = mask.bit_count()
            if deg > mx:
                mx = deg
    return mx


# ---------------------------------------------------------------------------
# GF(2^d) arithmetic for subfield-collapse constructions
# ---------------------------------------------------------------------------

def gf_mul(a: int, b: int, mod: int, d: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << d):
            a ^= mod
    return res


def gf_pow(a: int, e: int, mod: int, d: int) -> int:
    res = 1
    while e:
        if e & 1:
            res = gf_mul(res, a, mod, d)
        a = gf_mul(a, a, mod, d)
        e >>= 1
    return res


def gf_trace(x: int, mod: int, d: int) -> int:
    acc = 0
    cur = x
    for _ in range(d):
        acc ^= cur
        cur = gf_mul(cur, cur, mod, d)
    return acc


def gf_subfield_degree(x: int, mod: int, d: int) -> int:
    """Return [F_2(x) : F_2] for x in F_{2^d}."""
    cur = x
    for e in range(1, d + 1):
        cur = gf_mul(cur, cur, mod, d)
        if cur == x:
            return e
    return d


# ---------------------------------------------------------------------------
# Exact observation-space invariants (for moderate d <= 12)
# ---------------------------------------------------------------------------

def section_indicator_tt(d: int, equations: Sequence[Tuple[int, int]]) -> int:
    """Return 2^d-bit truth table integer for B = {x : <l_i, x> = c_i for (l_i, c_i)}."""
    tt = 0
    for v in range(1 << d):
        ok = True
        for l_mask, c in equations:
            if ((l_mask & v).bit_count() & 1) != (c & 1):
                ok = False
                break
        if ok:
            tt |= 1 << v
    return tt


def pullback_tt(tt: int, T: Sequence[int]) -> int:
    """Compute (T^* f)(v) = f(T[v]) as an N-bit truth table integer."""
    out = 0
    for v, tv in enumerate(T):
        if (tt >> tv) & 1:
            out |= 1 << v
    return out


def cyclic_observation_space(T: Sequence[int], tt_f: int) -> Tuple[int, int, List[int]]:
    """Compute exact cyclic observation space O_lin(T, f) = span{(T^*)^t f : t >= 0}.

    Returns (L, mu_poly, basis_orbit) where:
      - L = dim O_lin(T, f) = deg(mu_poly),
      - mu_poly is the minimal annihilating polynomial sum_{j=0}^L c_j X^j (bit j = c_j),
      - basis_orbit = [f, T^* f, ..., (T^*)^{L-1} f] as truth-table bitmasks.
    """
    pivs: Dict[int, Tuple[int, int]] = {}
    orbit: List[int] = []
    cur = tt_f
    step = 0
    while True:
        r = cur
        cm = 1 << step
        while r:
            msb = r.bit_length() - 1
            if msb in pivs:
                pr, pc = pivs[msb]
                r ^= pr
                cm ^= pc
            else:
                pivs[msb] = (r, cm)
                orbit.append(cur)
                break
        else:
            return step, cm, orbit
        cur = pullback_tt(cur, T)
        step += 1


def rm_minimal_polynomial(T: Sequence[int], d: int, k: int) -> int:
    """Compute exact minimal polynomial mu_{T^*|_{RM(k, d)}} on Reed-Muller space RM(k, d)."""
    N = 1 << d
    mu_rm = 1
    for mask in range(N):
        if mask.bit_count() <= k:
            tt = 0
            for v in range(N):
                if (v & mask) == mask:
                    tt |= 1 << v
            _, mu_m, _ = cyclic_observation_space(T, tt)
            mu_rm = poly_lcm(mu_rm, mu_m)
    return mu_rm


def system_order(T: Sequence[int]) -> int:
    """Compute the exact order of a bijection T on {0, ..., N-1}."""
    N = len(T)
    seen = [False] * N
    ord_T = 1
    for v in range(N):
        if not seen[v]:
            c = 0
            cur = v
            while not seen[cur]:
                seen[cur] = True
                cur = T[cur]
                c += 1
            ord_T = lcm(ord_T, c)
    return ord_T


def guarded_algebra_dimensions(T: Sequence[int], tt_B: int) -> Tuple[int, int]:
    """Compute exact dimensions (dim O_alg(T, B), dim O_alg(T, B)|_B)
    = (|iota_B(X)|, |iota_B(B)|), the number of distinct B-itineraries on X and on B.
    """
    N = len(T)
    ord_T = system_order(T)
    itins_all = set()
    itins_B = set()
    for v in range(N):
        cur = v
        # Pack itinerary as an ord_T-bit integer for speed
        it = 0
        for step in range(ord_T):
            if (tt_B >> cur) & 1:
                it |= 1 << step
            cur = T[cur]
        itins_all.add(it)
        if (tt_B >> v) & 1:
            itins_B.add(it)
    return len(itins_all), len(itins_B)


def max_trajectory_lc(T: Sequence[int], tt_B: int, upper_L: Optional[int] = None) -> int:
    """Compute max_{x in X} LC(t -> 1_B(T^t x)) exactly across all orbits of T."""
    N = len(T)
    seen = [False] * N
    max_lc = 0
    for v in range(N):
        if seen[v]:
            continue
        cyc = []
        cur = v
        while not seen[cur]:
            seen[cur] = True
            cyc.append(cur)
            cur = T[cur]
        seq = [(tt_B >> u) & 1 for u in cyc]
        need = 2 * len(cyc) + 2
        if upper_L is not None:
            need = max(need, 2 * upper_L + 2)
        rep = (seq * (need // len(seq) + 2))[:need]
        lc, _ = berlekamp_massey_gf2(rep)
        if lc > max_lc:
            max_lc = lc
    return max_lc


def exact_return_map(T: Sequence[int], tt_B: int) -> Tuple[Dict[int, int], Dict[int, int]]:
    """Compute exact (tau_B, T_B) dictionaries for every x in B."""
    taus: Dict[int, int] = {}
    imgs: Dict[int, int] = {}
    N = len(T)
    for v in range(N):
        if not ((tt_B >> v) & 1):
            continue
        u = T[v]
        t = 1
        while not ((tt_B >> u) & 1):
            u = T[u]
            t += 1
        taus[v] = t
        imgs[v] = u
    return taus, imgs


# ---------------------------------------------------------------------------
# C1: Cyclic-Observation Return Oracle
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class CyclicObservationOracle:
    """Minimal cyclic-observation space O_lin(T, B) of dimension L with
    minimal polynomial mu(X) = X^L + sum_{j=0}^{L-1} c_j X^j.

    An observation state phi(x) = (1_B(x), 1_B(Tx), ..., 1_B(T^{L-1}x)) in F_2^L
    evolves linearly by companion stepping and decides hitting/return times <= L.
    """
    L: int
    mu_poly: int  # bit j = c_j, bit L = 1

    def step_phi(self, phi: int) -> int:
        """Advance L-bit observation register phi by one ambient step T."""
        fb = (phi & (self.mu_poly & ((1 << self.L) - 1))).bit_count() & 1
        return (phi >> 1) | (fb << (self.L - 1))

    def hits_B(self, phi: int) -> bool:
        """Exact zero-test: orb_T(x) meets B iff phi(x) != 0."""
        return phi != 0

    def first_hit_time(self, phi: int) -> Optional[int]:
        """Return min {t >= 0 : T^t x in B} <= L - 1, or None if orb(x) misses B."""
        if phi == 0:
            return None
        return (phi & -phi).bit_length() - 1

    def return_time_and_next_phi(self, phi: int) -> Tuple[int, int]:
        """Given phi = phi(x) for x in B (so bit 0 is 1), return (tau_B(x), phi(T_B x))."""
        assert phi & 1, "state must lie in B"
        phi1 = self.step_phi(phi)
        # By L1, since T is invertible and bit 0 of phi is 1, phi1 != 0 and tau <= L
        t_shift = (phi1 & -phi1).bit_length() - 1  # in 0 .. L-1
        tau = t_shift + 1
        cur = phi1
        for _ in range(t_shift):
            cur = self.step_phi(cur)
        return tau, cur


# ---------------------------------------------------------------------------
# C2: Exact First-Return Executors (Direct, Conditioned-Jump, Mask-Kernel)
# ---------------------------------------------------------------------------

class DirectLinearReturn:
    """Direct d-bit linear stepping executor for (F_2^d, A, B, lambda)."""

    def __init__(
        self,
        A: Sequence[int],
        equations: Sequence[Tuple[int, int]],
        emit: Callable[[int], int],
    ):
        self.d = len(A)
        self.A = tuple(A)
        self.equations = tuple(equations)
        self.emit = emit

    def in_B(self, x: int) -> bool:
        for l_mask, c in self.equations:
            if ((l_mask & x).bit_count() & 1) != (c & 1):
                return False
        return True

    def state_bits(self) -> int:
        return self.d

    def table_bits(self) -> int:
        return self.d * self.d + len(self.equations) * (self.d + 1)

    def return_step(self, x: int) -> Tuple[int, int, Tuple[int, ...], int]:
        """Return (tau, T_B(x), emitted_word, matvec_steps)."""
        assert self.in_B(x)
        word = [self.emit(x)]
        cur = mat_vec(self.A, x)
        tau = 1
        while not self.in_B(cur):
            word.append(self.emit(cur))
            cur = mat_vec(self.A, cur)
            tau += 1
        return tau, cur, tuple(word), tau


class ConditionedLinearReturn:
    """Return-time-conditioned linear jump & emission executor (C2).

    Separates timing (via CyclicObservationOracle of rank L) from applying
    a single precomputed linear operator A^tau and linear word emitter W_tau
    per return time tau in {1, ..., R} (R <= L), avoiding affine disjointisation
    of non-affine return-time cells C_tau.
    """

    def __init__(
        self,
        A: Sequence[int],
        equations: Sequence[Tuple[int, int]],
        emit_rows: Sequence[int],
        oracle: CyclicObservationOracle,
        max_tau: Optional[int] = None,
    ):
        self.d = len(A)
        self.A = tuple(A)
        self.equations = tuple(equations)
        self.emit_rows = tuple(emit_rows)
        self.oracle = oracle
        self.R = oracle.L if max_tau is None else max_tau
        # Precompute A^t for t = 0 .. R
        self.powers: List[Tuple[int, ...]] = [tuple(1 << i for i in range(self.d))]
        for _ in range(self.R):
            self.powers.append(mat_mul(self.powers[-1], self.A))
        # Precompute linear emission matrices E_t(x) = emit(A^t x) for t = 0 .. R-1
        self.emit_mats: List[Tuple[int, ...]] = []
        for t in range(self.R):
            At = self.powers[t]
            AT = mat_transpose(At)
            rows_t = tuple(mat_vec(AT, r) for r in self.emit_rows)
            self.emit_mats.append(rows_t)

    def in_B(self, x: int) -> bool:
        for l_mask, c in self.equations:
            if ((l_mask & x).bit_count() & 1) != (c & 1):
                return False
        return True

    def encode_phi(self, x: int) -> int:
        """Compute initial L-bit observation vector phi_L(x) = (1_B(A^t x))_{0 <= t < L}."""
        phi = 0
        cur = x
        for t in range(self.oracle.L):
            if self.in_B(cur):
                phi |= 1 << t
            cur = mat_vec(self.A, cur)
        return phi

    def state_bits(self) -> int:
        return self.d + self.oracle.L

    def table_bits(self) -> int:
        return self.R * self.d * self.d + self.R * len(self.emit_rows) * self.d + self.oracle.L

    def return_step(self, x: int, phi: int) -> Tuple[int, int, Tuple[int, ...], int]:
        """Return (tau, T_B(x), emitted_word, next_phi)."""
        tau, next_phi = self.oracle.return_time_and_next_phi(phi)
        dest = mat_vec(self.powers[tau], x)
        word = tuple(mat_vec(self.emit_mats[t], x) for t in range(tau))
        return tau, dest, word, next_phi


class BlockRotationMaskReturn:
    """Bit-parallel erosion mask kernel for Theorem 6's block rotation
    A(v_0, ..., v_{m-1}) = (v_1, ..., v_{m-1}, v_0) on (F_2^b)^m
    with block section B_S = {v_j = 0 : j in S} and emission lambda(v) = v_0.
    """

    def __init__(self, m: int, S: Sequence[int], block_bits: int = 2):
        self.m = m
        self.S = tuple(sorted(set(j % m for j in S)))
        self.block_bits = block_bits
        self.d = m * block_bits
        self.bmask = (1 << block_bits) - 1
        self.mmask = (1 << m) - 1

    def state_bits(self) -> int:
        return self.d

    def table_bits(self) -> int:
        return len(self.S) * self.m.bit_length()

    def _rotr(self, z: int, k: int) -> int:
        k %= self.m
        if k == 0:
            return z
        return ((z >> k) | (z << (self.m - k))) & self.mmask

    def zero_mask(self, x: int) -> int:
        z = 0
        for j in range(self.m):
            if ((x >> (j * self.block_bits)) & self.bmask) == 0:
                z |= 1 << j
        return z

    def section_hit_mask(self, x: int) -> int:
        """Bit t is 1 iff A^t x in B_S (binary morphological erosion Z (-) S)."""
        z = self.zero_mask(x)
        M = self.mmask
        for j in self.S:
            M &= self._rotr(z, j)
        return M

    def return_step(self, x: int) -> Tuple[int, int, Tuple[int, ...]]:
        """Return (tau, T_B(x), emitted_word) using O(|S|) mask ops + ctz + rotation."""
        M = self.section_hit_mask(x)
        assert M & 1, "state must lie in B_S"
        M_after = M >> 1
        if M_after == 0:
            tau = self.m
        else:
            tau = (M_after & -M_after).bit_length()
        # Rotate packed state right by tau * block_bits bits
        sh = (tau % self.m) * self.block_bits
        if sh == 0:
            dest = x
        else:
            dest = ((x >> sh) | (x << (self.d - sh))) & ((1 << self.d) - 1)
        word = tuple((x >> (t * self.block_bits)) & self.bmask for t in range(tau))
        return tau, dest, word


# ---------------------------------------------------------------------------
# C3: Polynomial-Time Exact Affine-Induction Classifier & Constructor (L7)
# ---------------------------------------------------------------------------

def linear_cyclic_covector_space(A: Sequence[int], l_mask: int) -> Tuple[int, List[int], int]:
    """Compute W = span{(A^*)^t l : t >= 0} <= V^*, its dimension m = d_obs(A, l),
    basis [l, A^* l, ..., (A^*)^{m-1} l], and minimal polynomial mu_{A^*, l}.
    Runs in O(d^3) bit operations (no 2^d enumeration).
    """
    AT = mat_transpose(A)
    pivs: Dict[int, Tuple[int, int]] = {}
    covecs: List[int] = []
    cur = l_mask
    step = 0
    while True:
        r = cur
        cm = 1 << step
        while r:
            msb = r.bit_length() - 1
            if msb in pivs:
                pr, pc = pivs[msb]
                r ^= pr
                cm ^= pc
            else:
                pivs[msb] = (r, cm)
                covecs.append(cur)
                break
        else:
            return step, covecs, cm
        cur = mat_vec(AT, cur)
        step += 1


def nullspace_basis(rows: Sequence[int], d: int) -> List[int]:
    """Compute a basis of {v in F_2^d : <r, v> = 0 for all r in rows} in O(d^3)."""
    # RREF on rows
    piv_col_to_row: Dict[int, int] = {}
    for r in rows:
        x = r
        for col in sorted(piv_col_to_row.keys(), reverse=True):
            if (x >> col) & 1:
                x ^= piv_col_to_row[col]
        if x:
            pcol = x.bit_length() - 1
            # eliminate pcol from existing rows
            for c2 in list(piv_col_to_row.keys()):
                if (piv_col_to_row[c2] >> pcol) & 1:
                    piv_col_to_row[c2] ^= x
            piv_col_to_row[pcol] = x
    piv_cols = set(piv_col_to_row.keys())
    free_cols = [c for c in range(d) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        v = 1 << fc
        for pcol, prow in piv_col_to_row.items():
            if (prow >> fc) & 1:
                v |= 1 << pcol
        basis.append(v)
    return basis


def solve_linear_system(rows: Sequence[int], rhs: Sequence[int], d: int) -> Optional[int]:
    """Solve <rows[i], v> = rhs[i] over F_2 for v in F_2^d. Return one solution or None."""
    pivs: Dict[int, Tuple[int, int]] = {}
    for r, b in zip(rows, rhs):
        x = r
        y = b & 1
        for col in sorted(pivs.keys(), reverse=True):
            if (x >> col) & 1:
                px, py = pivs[col]
                x ^= px
                y ^= py
        if x == 0:
            if y != 0:
                return None
        else:
            pcol = x.bit_length() - 1
            for c2 in list(pivs.keys()):
                px, py = pivs[c2]
                if (px >> pcol) & 1:
                    pivs[c2] = (px ^ x, py ^ y)
            pivs[pcol] = (x, y)
    v = 0
    for pcol, (_, py) in pivs.items():
        if py:
            v |= 1 << pcol
    return v


@dataclass
class HyperplaneClassification:
    is_affine: bool
    d_obs: int
    mu_poly: int
    reason: str
    degree_lower_bound: int
    # When is_affine is True, exact affine representation on B_c:
    # T_{B_c}(p0 + sum a_i b_i) = T_{B_c}(p0) + sum a_i (T_{B_c}(p0 + b_i) ^ T_{B_c}(p0))
    basepoint: Optional[int] = None
    basis_vectors: Optional[Tuple[int, ...]] = None
    image_basepoint: Optional[int] = None
    image_linear_cols: Optional[Tuple[int, ...]] = None

    def eval_affine(self, x: int) -> int:
        """Evaluate the exact constructed affine map T_{B_c}(x) for any x in B_c."""
        assert self.is_affine and self.basepoint is not None
        assert self.basis_vectors is not None and self.image_basepoint is not None
        assert self.image_linear_cols is not None
        # Express x ^ basepoint in basis_vectors
        diff = x ^ self.basepoint
        # Solve sum a_i b_i = diff
        d = max(self.basepoint.bit_length(), *(b.bit_length() for b in self.basis_vectors), 1)
        m_cols = len(self.basis_vectors)
        # Transpose basis_vectors into row equations
        rows = []
        rhs = []
        for bit in range(d):
            row = 0
            for j, bj in enumerate(self.basis_vectors):
                if (bj >> bit) & 1:
                    row |= 1 << j
            rows.append(row)
            rhs.append((diff >> bit) & 1)
        coeffs = solve_linear_system(rows, rhs, m_cols)
        assert coeffs is not None, "point x does not lie in B_c"
        out = self.image_basepoint
        for j, img_col in enumerate(self.image_linear_cols):
            if (coeffs >> j) & 1:
                out ^= img_col
        return out


def _single_hyperplane_return(A: Sequence[int], l_mask: int, c: int, x: int) -> int:
    u = mat_vec(A, x)
    while ((l_mask & u).bit_count() & 1) != (c & 1):
        u = mat_vec(A, u)
    return u


def classify_hyperplane_induction(
    A: Sequence[int],
    l_mask: int,
    c: int,
) -> HyperplaneClassification:
    """C3: Exact O(d^3) classifier and affine-formula constructor for T_{B_c}
    where B_c = {x in F_2^d : <l_mask, x> = c}, A in GL_d(F_2), l_mask != 0.
    Implements Law L7 without enumerating F_2^d.
    """
    d = len(A)
    assert l_mask != 0
    m, covecs, mu = linear_cyclic_covector_space(A, l_mask)
    K_basis = nullspace_basis(covecs, d)
    assert len(K_basis) == d - m

    def build_affine_form() -> Tuple[int, Tuple[int, ...], int, Tuple[int, ...]]:
        p0 = solve_linear_system([l_mask], [c], d)
        assert p0 is not None
        B0_basis = nullspace_basis([l_mask], d)
        assert len(B0_basis) == d - 1
        img0 = _single_hyperplane_return(A, l_mask, c, p0)
        cols = tuple(
            _single_hyperplane_return(A, l_mask, c, p0 ^ b) ^ img0
            for b in B0_basis
        )
        return p0, tuple(B0_basis), img0, cols

    if m == 1:
        p0, bvecs, img0, cols = build_affine_form()
        return HyperplaneClassification(
            is_affine=True, d_obs=1, mu_poly=mu,
            reason="m=1: A^* l = l, constant return time tau=1",
            degree_lower_bound=1,
            basepoint=p0, basis_vectors=bvecs, image_basepoint=img0, image_linear_cols=cols,
        )

    if m == 2:
        # Delta t = 2 iff (mu == X^2 + X + 1 and c == 0), else Delta t = 1
        dt = 2 if (mu == 0b111 and (c & 1) == 0) else 1
        A_dt = mat_pow(A, dt)
        k_triv = all(mat_vec(A_dt, k) == k for k in K_basis)
        if k_triv:
            p0, bvecs, img0, cols = build_affine_form()
            return HyperplaneClassification(
                is_affine=True, d_obs=2, mu_poly=mu,
                reason=f"m=2: A^{dt}|_K = id_K",
                degree_lower_bound=1,
                basepoint=p0, basis_vectors=bvecs, image_basepoint=img0, image_linear_cols=cols,
            )
        return HyperplaneClassification(
            is_affine=False, d_obs=2, mu_poly=mu,
            reason=f"m=2 obstruction: A^{dt}|_K != id_K (distinct powers disagree on K)",
            degree_lower_bound=2,
        )

    if m == 3:
        k_fixed = all(mat_vec(A, k) == k for k in K_basis)
        if not k_fixed:
            return HyperplaneClassification(
                is_affine=False, d_obs=3, mu_poly=mu,
                reason="m=3 obstruction: A|_K != id_K (gcd of return-time differences is 1)",
                degree_lower_bound=2,
            )
        mu_at_1 = mu.bit_count() & 1
        if (c & 1) == 0 and mu_at_1 == 0:
            # Check fixed-point lift condition: (1,1,1) in pi(ker(A - I))
            # Equivalently, for ANY lift p_tilde with <covecs[j], p_tilde> = 1 (j=0,1,2),
            # A p_tilde == p_tilde (independent of lift since A|_K = id_K).
            p_tilde = solve_linear_system(covecs, [1, 1, 1], d)
            assert p_tilde is not None
            cocycle_sum = mat_vec(A, p_tilde) ^ p_tilde
            if cocycle_sum != 0:
                return HyperplaneClassification(
                    is_affine=False, d_obs=3, mu_poly=mu,
                    reason="m=3, c=0, mu(1)=0 cocycle obstruction: (A-I) lift(1,1,1) != 0",
                    degree_lower_bound=2,
                )
        p0, bvecs, img0, cols = build_affine_form()
        return HyperplaneClassification(
            is_affine=True, d_obs=3, mu_poly=mu,
            reason="m=3: A|_K = id_K and unvisited-orbit cocycle sum vanishes",
            degree_lower_bound=1,
            basepoint=p0, basis_vectors=bvecs, image_basepoint=img0, image_linear_cols=cols,
        )

    return HyperplaneClassification(
        is_affine=False, d_obs=m, mu_poly=mu,
        reason=f"m={m} >= 4 universal quotient obstruction: deg(T_B) >= m - 2 = {m - 2}",
        degree_lower_bound=m - 2,
    )
