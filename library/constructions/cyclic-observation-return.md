```toml
id = "cyclic-observation-return"
kind = "construction"
notation = "Phi_L(x) = (1_B(T^t x))_{0 <= t < L}, CyclicObservationOracle(L, mu), ConditionedLinearReturn(A, B, lambda, oracle), DirectLinearReturn, BlockRotationMaskReturn(m, S), classify_hyperplane_induction(A, l, c)"
standing = "independently-proved"   # constructions C1-C3 independently proved and verified (unchecked by a second reader)
statement = "Three exact algebraic constructions for first-return induction of linear dynamical word systems (F_2^d, A, B, lambda): (C1) the minimal cyclic-observation oracle on O_lin(T, B) of dimension L = deg mu_{T^*, 1_B}, deciding orbit hitting in <= L-1 steps and return time <= L from Phi_L(x); (C2) return-time-conditioned linear jump and word-emission realisations storing at most R <= L linear operators (A^tau, W_tau) — dissolving exponential affine-branch partitions while exposing the exact state/work separation against direct d-bit stepping and bit-parallel erosion mask kernels; and (C3) an O(d^3) algebraic classifier and exact affine-formula constructor deciding whether hyperplane induction T_{B_c} on F_2^d is affine without 2^d enumeration."
hypotheses = ["A in GL_d(F_2), B = {x in F_2^d : <l_i, x> = c_i} codimension-k affine section", "Linear emission lambda : F_2^d -> F_2^r (for C2)", "Single hyperplane B_c = {<l, x> = c} with l != 0 (for C3)"]
sources = ["lmmx/mibz2@e200bdcdd89e8db1b36cd63b4fc9e057143acb9b (compatible-cuts-and-equivariant-clocks-synthesis-reviews.md)", "lmmx/mibz2@8ada2f4dc89223be98aacb0b05ab420f84d4d685 (compatible-cuts-and-equivariant-clocks-synthesis.md: Theorem 6 and erosion mask kernel)", "E. L. Key (1976), IEEE Trans. Inform. Theory 22(6), 732-736; J. L. Massey (1969), IEEE Trans. Inform. Theory 15(1), 122-127"]
dependencies = ["library/laws/polynomial-lifts-and-stable-envelopes.md"]
evidence = ["research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/README.md", "research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/obs_envelopes.py", "research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/verify_all.py", "research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/results.txt"]
```

# Exact observation-space return constructions and affine-induction classification

Reference implementation: [`obs_envelopes.py`](../../research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/obs_envelopes.py); verification suite: [`verify_all.py`](../../research/transformations-and-realisations/polynomial-lifts-and-stable-envelopes/verify_all.py) (`V1`, `V7`, `V9`).

## C1 — Minimal cyclic-observation oracle (`CyclicObservationOracle`)

- **Input:** Any finite invertible system $(X, T)$ and section $B \subseteq X$ (or its minimal annihilating polynomial $\mu_{T^*, 1_B}(X) = X^L + \sum_{j=0}^{L-1} c_j X^j$ of degree $L = \dim \mathcal{O}_{\mathrm{lin}}(T, B)$).
- **Encoding:** $\Phi_L : X \to \mathbb{F}_2^L$, $\Phi_L(x) = \big(1_B(x), 1_B(Tx), \dots, 1_B(T^{L-1}x)\big)$.
- **Linear evolution:** $\Phi_L(Tx) = C_\mu \Phi_L(x)$, where $C_\mu$ shifts left by one bit and feeds back $\sum_{j=0}^{L-1} c_j (\Phi_L(x))_j$ into bit $L - 1$.
- **Exact operations (by Law L1):**
  1. *Orbit hitting test:* $\mathrm{orb}_T(x) \cap B \neq \emptyset \iff \Phi_L(x) \neq 0$. When nonzero, the first hitting time is $\operatorname{ctz}(\Phi_L(x)) \in \{0, \dots, L - 1\}$.
  2. *Return time and next observation state ($x \in B$, bit $0$ of $\Phi_L(x)$ is $1$):* compute $\phi_1 = C_\mu \Phi_L(x)$ (guaranteed nonzero because $T$ is invertible and $\mu(0) = 1$). Then $\tau_B(x) = 1 + \operatorname{ctz}(\phi_1) \in \{1, \dots, L\}$, and $\Phi_L(T_B x) = C_\mu^{\tau_B(x)} \Phi_L(x)$.
- **What is preserved / forgotten:** $\Phi_L$ preserves the complete $B$-itinerary $\iota_B(x)$ (it is injective on $\iota_B(X)$) and forgets all state distinctions inside each itinerary fibre (e.g. an unobservable kernel $K$ or the fibre of a clock tower).
- **Build vs. query cost:** Building $(L, \mu)$ from a single trajectory on an irreducible/primitive system uses Berlekamp–Massey on $2D_{\mathrm{RM}}(d, k)$ bits in $O(D_{\mathrm{RM}}^2)$ bit ops (or directly in closed form via L3 for block rotations, unipotent blocks, and subfield hyperplanes). Encoding $\Phi_L(x)$ from $x \in \mathbb{F}_2^d$ takes $L$ evaluations of $1_B(A^t x)$.

## C2 — Return-time-conditioned linear jump and word emission (`ConditionedLinearReturn`)

- **Domain:** Linear dynamical word system $(\mathbb{F}_2^d, A, B, \lambda)$ with $A \in \mathrm{GL}_d(\mathbb{F}_2)$, codimension-$k$ affine section $B = \{\langle \ell_i, x \rangle = c_i\}_{i=1}^k$, and linear emission $\lambda : \mathbb{F}_2^d \to \mathbb{F}_2^r$.
- **Construction:** Let $R = \max_{x \in B} \tau_B(x) \le L = \dim \mathcal{O}_{\mathrm{lin}}(A, B)$. Precompute only the $R$ matrix powers $\{A^\tau : 1 \le \tau \le R\}$ and the $R$ linear emission maps $E_t = \lambda \circ A^t$ ($0 \le t < R$). Given $(x, \Phi_L(x))$ with $x \in B$:
  1. Query C1 for $(\tau, \Phi_L(T_B x))$ where $\tau = \tau_B(x) \in \{1, \dots, R\}$.
  2. Apply the single precomputed linear map $T_B(x) = A^\tau x$.
  3. Materialise the exact emitted word $w_B(x) = (E_0 x, E_1 x, \dots, E_{\tau-1} x) \in (\mathbb{F}_2^r)^\tau$.
- **Structural consequence:** Every point in a return-time cell $C_\tau = \{x \in B : \tau_B(x) = \tau\}$ shares the **same** linear transition $A^\tau$ and linear emitter $W_\tau = (E_0, \dots, E_{\tau-1})$. Conditioning on $\tau$ therefore uses at most $R \le L \le D_{\mathrm{RM}}(d, k)$ linear operators and avoids partitioning non-affine cells $C_\tau$ into disjoint affine flats (dissolving Theorem 6's $\lceil (3/2)^{m-1} \rceil$ affine-branch obstruction for every linear map).
- **Exact cost comparison across three verified executors (`verify_all.py` V9):**

| Realisation | Applicability | Dynamic state (bits) | Table / precomputed data | Per-return work for $(\tau_B, T_B, w_B)$ |
|---|---|---|---|---|
| **Affine branch partition** (Theorem 6 baseline) | Any linear $(A, B)$ | $d$ | $\ge \lceil (3/2)^{m-1} \rceil$ affine flats (e.g. $287{,}627$ at $m=32, k=2$) | Branch dispatch + 1 affine jump |
| **Ambient $\mathrm{RM}(k, d)$ lifted register** | Any linear $(A, B)$ | $D_{\mathrm{RM}}(d, k) + d$ | Companion/transition on $\mathrm{RM}(k, d)$ ($2{,}081$ bits at $m=32, k=2$; $83{,}278{,}001$ bits at $m=32, k=6$) | $O(\tau_B)$ lifted steps (timing only without $x$) |
| **C2 `ConditionedLinearReturn`** (with C1 oracle) | Any linear $(A, B)$ | $L + d$ (e.g. $32 + 64 = 96$ at $m=32$) | $R \le L$ matrices $A^\tau$ ($R d^2$ bits) + emitters $E_t$ ($R r d$ bits) | $\tau_B$ companion steps on $L$-bit $\Phi_L$ + **1** $d\times d$ jump + $\tau_B$ linear emissions |
| **`DirectLinearReturn`** | Any linear $(A, B)$ | $d$ | $A$ ($d^2$ bits) + $k$ equations ($k(d+1)$ bits) | $\tau_B \le L$ matrix-vector steps $x \mapsto Ax$ (expected $\approx 2^k$ on primitive $A$) |
| **`BlockRotationMaskReturn`** (erosion kernel) | Block / coordinate permutations ($A(v_0,\dots,v_{m-1}) = (v_1,\dots,v_0)$) | $d = bm$ (e.g. $64$ at $m=32$) | Subset $S$ ($|S| \lceil \log_2 m \rceil$ bits) | $O(|S|)$ bitwise shifts/ANDs + 1 `ctz` + 1 word rotation (independent of $D_{\mathrm{RM}}$ and $\tau_B$) |

This ledger separates **build cost**, **state cost**, **query/step cost**, and **algebraic dimension**: $D_{\mathrm{RM}}(d, k)$ and $L$ bound return time and jump-table count, never the minimum state size or runtime cost.

## C3 — Polynomial-time exact affine-induction classifier and constructor (`classify_hyperplane_induction`)

- **Domain:** Any $A \in \mathrm{GL}_d(\mathbb{F}_2)$ and affine hyperplane $B_c = \{x \in \mathbb{F}_2^d : \langle \ell, x \rangle = c\}$ ($\ell \neq 0$, $c \in \{0, 1\}$).
- **Algorithm (exact $O(d^3)$ bit operations, zero $2^d$ enumeration; proves and operationalises Law L7):**
  1. Compute the cyclic covector basis $W = \mathrm{span}\{\ell, A^* \ell, \dots, (A^*)^{m-1} \ell\}$ ($m = d_{\mathrm{obs}}(A, \ell)$) and minimal polynomial $\mu = \mu_{A^*, \ell}$ via Krylov elimination on $A^\top$.
  2. If $m \ge 4$: return **non-affine** with universal quotient degree lower bound $\deg(T_{B_c}) \ge m - 2 \ge 2$ (Law L5).
  3. Compute a basis of the unobservable kernel $K = W^\perp$ ($\dim K = d - m$) via RREF.
  4. Apply the exact criterion of Law L7:
     - $m = 1$: always affine ($\tau \equiv 1$).
     - $m = 2$: let $\Delta t = 2$ if $(\mu, c) = (X^2 + X + 1, 0)$ else $1$; affine iff $A^{\Delta t} k = k$ for every basis vector $k \in K$.
     - $m = 3$: require $A k = k$ for every basis vector $k \in K$. If $c = 0$ and $\mu(1) = 0$, solve the $3 \times d$ linear system $\langle (A^*)^j \ell, \tilde{p} \rangle = 1$ ($j = 0, 1, 2$) for any lift $\tilde{p}$ of $(1, 1, 1) \in V/K$ and test $A\tilde{p} = \tilde{p}$ (splitting-independent unvisited-orbit cocycle test).
  5. **Exact affine reconstruction:** Whenever the test passes, find one basepoint $p_0 \in B_c$ and a basis $\{b_1, \dots, b_{d-1}\}$ of $B_0 = \ker \ell$, and evaluate $T_{B_c}$ directly at the $d$ points $p_0, p_0 + b_1, \dots, p_0 + b_{d-1}$ (each excursion has length $\tau \le 4$ since $m \le 3$). This yields the exact affine representation $T_{B_c}(p_0 + \sum a_j b_j) = T_{B_c}(p_0) + \sum a_j \big(T_{B_c}(p_0 + b_j) + T_{B_c}(p_0)\big)$ valid on all $2^{d-1}$ points of $B_c$.
- **Verification:** Checked with $0$ errors against brute-force truth-table ANF degree and full $2^{d-1}$-point evaluation across all $40{,}320$ pairs in $\mathrm{GL}_4(\mathbb{F}_2)$, $2{,}760$ structured/random pairs in $\mathrm{GL}_5, \mathrm{GL}_6$, and high-dimensional $d \in \{16, 32, 64\}$ (`verify_all.py` V7).
