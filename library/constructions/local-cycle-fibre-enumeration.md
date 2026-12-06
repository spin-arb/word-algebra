```toml
id = "local-cycle-fibre-enumeration"
kind = "construction"
notation = "L_n([w]) = (pi_1, ..., pi_k); binary_solve_fibre(n_a, n_b, pi_a, pi_b); solve_multiletter_fibre(n, pi); chain_splice(n, [Phi_{c,c+1}]); M_{c,d}; T_{c,d}"
standing = "independently-proved"   # soundness, completeness, uniqueness, and complexity bounds proved here; verified 100% against exhaustive enumeration in verify_all.py
statement = "Exact constructive algorithms for inverting and enumerating fibres L_n^{-1}(pi_1, ..., pi_k) of the local first-return cyclic-order projection on primitive necklaces: an O(n * min(n_a, n_b)) binary inversion algorithm that decides realisability and reconstructs the unique primitive necklace without enumerating necklaces, an exact multi-letter block-flow fibre enumerator parametrised by balanced strongly-connected transition matrices M and off-diagonal BWT target partitions, and an O(n) tridiagonal Chain Splice constructor."
hypotheses = ["A = {a_1 < ... < a_k} totally ordered", "Parikh vector n = (n_1, ..., n_k) with n_c >= 1", "Prescribed local single-cycle permutations pi_c in Cyc(n_c)"]
sources = [
  "I. M. Gessel and C. Reutenauer (1993), Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2), 189-215 (DOI 10.1016/0097-3165(93)90095-P)",
  "M. Crochemore, J. Desarmenien, and D. Perrin (2005), A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3), 567-572 (DOI 10.1016/j.tcs.2004.11.014, arXiv:cs/0502073)",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino (2007), An extension of the Burrows-Wheeler transform, Theor. Comput. Sci. 387(3), 298-312"
]
dependencies = ["library/laws/multiletter-local-cycle-compatibility.md"]
evidence = [
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/local_cycles.py",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/verify_all.py",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/results.txt",
  "research/transformations-and-realisations/multiletter-local-cycles-and-fibres/log.md"
]
```

# Exact inversion and fibre enumeration for local first-return cyclic orders

This construction record provides exact reference algorithms for the local first-return projection
$$\mathcal{L}_{\mathbf{n}} : \mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \longrightarrow \mathcal{C}(\mathbf{n}) = \prod_{c=1}^k \mathrm{Cyc}(n_c)$$
whose governing structural laws are proved in [multiletter-local-cycle-compatibility.md](../laws/multiletter-local-cycle-compatibility.md). Reference Python implementations live in [local_cycles.py](../../research/transformations-and-realisations/multiletter-local-cycles-and-fibres/local_cycles.py) and are cross-checked against exhaustive primitive-necklace generation in [verify_all.py](../../research/transformations-and-realisations/multiletter-local-cycles-and-fibres/verify_all.py).

## 1. Forward and inverse Gessel–Reutenauer / BWT maps

- **Forward map (`bwt_forward_perm`).** Given a primitive word $w$ of length $n$ and Parikh vector $\mathbf{n} = (n_1, \dots, n_k)$:
  1. Sort the $n$ cyclic rotations of $w$ lexicographically as $R_0 < R_1 < \dots < R_{n-1}$.
  2. Set $\Phi(r) = r'$ where $R_{r'}$ is the 1-step left cyclic shift of $R_r$.
  3. For each first-letter block $B_c = [s_c, s_c + n_c)$ and each local rank $r \in [n_c]$, iterate $\Phi$ starting at $s_c + r$ until first returning to $B_c$, recording $\pi_c(r) = \Phi^{t(r)}(s_c + r) - s_c$.
  - *Cost:* Sorting rotations naively takes $O(n^2 \log n)$ time (or $O(n)$ via circular suffix-array construction); once $\Phi$ is built, computing all $k$ local first-return cycles takes $O(n)$ total time by walking the single $n$-cycle $\Phi$ once and recording consecutive visits to each block $B_c$ (the simple loop per block in `bwt_forward_perm` runs in $O(k n)$).
- **Inverse map (`word_from_phi`).** Given a block-monotone $n$-cycle $\Phi$ and $\mathbf{n}$:
  1. Let $\ell(x) = a_c$ for $x \in B_c$.
  2. Output $w(\Phi) = \ell(0)\ell(\Phi(0))\cdots\ell(\Phi^{n-1}(0))$ in $O(n)$ time and space.
  - Because $0$ is the smallest rotation rank, $w(\Phi)$ is canonically the unique **Lyndon representative** of the primitive necklace $[w]$.

## 2. Binary exact inversion and realisability (`binary_solve_fibre`)

**Domain:** $(n_a, n_b) \in \mathbb{Z}_{\ge 1}^2$ and $(\pi_a, \pi_b) \in \mathrm{Cyc}(n_a) \times \mathrm{Cyc}(n_b)$.
**Output:** Either $\emptyset$ (unrealisable) or the **unique** triple $(m, \Phi, w)$ such that $\mathcal{L}_{(n_a, n_b)}([w]) = (\pi_a, \pi_b)$ (uniqueness proved in Theorem 1 of [multiletter-local-cycle-compatibility.md](../laws/multiletter-local-cycle-compatibility.md)).

### Construction
1. Compute the maximum admissible diagonal prefix length $L_a$ of $\pi_a$ (largest $L$ such that $\pi_a(x) > x$ for all $x < L$ and $\pi_a(0) < \dots < \pi_a(L - 1)$) and the maximum admissible diagonal suffix length $L_b$ of $\pi_b$ (largest $L$ such that $\pi_b(y) < y$ for all $y \ge n_b - L$ and $\pi_b(n_b - L) < \dots < \pi_b(n_b - 1)$). Set
   $$m_{\min} := \max\bigl(1,\, n_a - L_a,\, n_b - L_b\bigr), \qquad m_{\max} := \min(n_a, n_b).$$
2. For each candidate run count $m \in \{m_{\min}, \dots, m_{\max}\}$:
   - Fix the diagonal images $T_{aa} := \{\pi_a(x) : 0 \le x < n_a - m\}$ and $T_{bb} := \{\pi_b(y) : m \le y < n_b\}$.
   - Form the sorted complements $T_{ba} := [n_a] \setminus T_{aa}$ (size $m$) and $T_{ab} := [n_b] \setminus T_{bb}$ (size $m$).
   - Assemble the **unique** candidate block-monotone bijection $\Phi_m$ on $[n_a + n_b]$:
     - $\Phi_m(x) = \pi_a(x)$ for $0 \le x < n_a - m$;
     - $\Phi_m(n_a - m + i) = n_a + T_{ab}[i]$ for $0 \le i < m$;
     - $\Phi_m(n_a + i) = T_{ba}[i]$ for $0 \le i < m$;
     - $\Phi_m(n_a + y) = n_a + \pi_b(y)$ for $m \le y < n_b$.
   - Test whether $\Phi_m$ is a single $(n_a + n_b)$-cycle and whether its induced first-return cycles on $B_a$ and $B_b$ equal $(\pi_a, \pi_b)$. If so, return $(m, \Phi_m, w(\Phi_m))$ and stop.

### Correctness and cost
- **Soundness and completeness (`independently-proved`):** Every binary realisation of $(\pi_a, \pi_b)$ has some run count $m \in [m_{\min}, m_{\max}]$ by Lemma 0 and block-monotonicity, and Step 2's $\Phi_m$ is the unique block-monotone bijection with run count $m$ compatible with $\pi_a|_{S_{aa}}$ and $\pi_b|_{S_{bb}}$. By Theorem 1, at most one $m$ succeeds.
- **Cost:** Precomputing $L_a, L_b$ takes $O(n)$ time. Each candidate $m$ constructs $\Phi_m$, checks single-cyclicity, and checks induced cycles in $O(n)$ time (using a single walk of the cycle to extract both induced cycles). Worst-case time is $O(n \min(n_a, n_b))$ and working space is $O(n)$ — polynomial in $n$ without enumerating any necklaces.

## 3. Exact multi-letter block-flow fibre enumerator (`solve_multiletter_fibre`)

For $k \ge 3$, fibres $\mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})$ are generically non-singleton (Theorem 2). Every element $\Phi \in \mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})$ is uniquely determined by two finite data:
1. Its **block-transition matrix** $M = (M_{c,d})_{1 \le c,d \le k} \in \mathbb{Z}_{\ge 0}^{k \times k}$, satisfying:
   - *Flow balance:* $\sum_{d=1}^k M_{c,d} = \sum_{d=1}^k M_{d,c} = n_c$ for all $c$;
   - *Strong connectivity:* the directed graph $\{(c, d) : M_{c,d} > 0\}$ is strongly connected (necessary for a single $n$-cycle);
   - *Diagonal admissibility:* for each $c$, on the contiguous diagonal interval $S_{c,c} = [\sum_{d < c} M_{c,d},\, \sum_{d \le c} M_{c,d})$, $\pi_c$ is strictly increasing, and additionally $\pi_1(x) > x$ on $S_{1,1}$ and $\pi_k(y) < y$ on $S_{k,k}$ (Lemma 0).
2. For each target block $B_d$, an **ordered partition of the off-diagonal target remainder** $R_d := [n_d] \setminus T_{d,d}$ (where $T_{d,d} = \pi_d(S_{d,d})$ is already fixed by $M$ and $\pi_d$) into subsets $(T_{c,d})_{c \neq d}$ of sizes $(M_{c,d})_{c \neq d}$. Equivalently, choosing $(T_{c,d})_{c \neq d}$ assigns the off-diagonal letters of the BWT last column $L$ inside block $B_d$, and $\Phi|_{S_{c,d}}$ is the unique strictly increasing bijection from $S_{c,d}$ onto $T_{c,d}$.

### Soundness, completeness, and cost distinction
- **Soundness and completeness (`independently-proved`):** Every block-monotone $n$-cycle $\Phi$ realising $\boldsymbol{\pi}$ has a unique $(M, (T_{c,d})_{c \neq d})$ satisfying (1)–(2), and conversely every $(M, (T_{c,d})_{c \neq d})$ defines a unique block-monotone bijection $\Phi$, which lies in $\mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})$ iff $\Phi$ is a single $n$-cycle and its induced local cycles equal $\boldsymbol{\pi}$.
- **Cost distinction:**
  - *Parameter space per matrix $M$:* $\prod_{d=1}^k \frac{(n_d - M_{d,d})!}{\prod_{c \neq d} M_{c,d}!}$ candidate target partitions, each verified in $O(n)$ time (or $O(kn)$ with per-block loops). For $k = 2$, every multinomial factor equals $1$ (reducing to `binary_solve_fibre`). For $k = 3$, each block factor is a single binomial coefficient $\binom{n_d - M_{d,d}}{M_{c_1, d}}$.
  - *Decision vs full fibre materialisation:* Passing `stop_after_one=True` terminates at the first valid witness (fast when a witness exists, as in our extended overlap checks up to $(6, 5, 6)$ and $(4, 3, 3, 3)$), whereas enumerating the full fibre visits all admissible $(M, T)$ configurations.

## 4. Exact $O(n)$ Chain Splice constructor (`chain_splice`)

Under the hypotheses of Theorem 6 — adjacent binary realisations $\Phi_{c, c+1}$ with run counts $m_c$ satisfying $m_{c-1} + m_c = n_c$ for every interior block $2 \le c \le k - 1$ — `chain_splice` directly copies $\Phi_{1,2}|_{B_1}$, $\Phi_{c-1, c}|_{S_{c, c-1}}$ and $\Phi_{c, c+1}|_{S_{c, c+1}}$ for $2 \le c \le k - 1$, and $\Phi_{k-1, k}|_{B_k}$, returning the unique tridiagonal global $\Phi$ and its Lyndon word $w(\Phi)$ in $O(n)$ time and space without any backtracking.

## 5. Boundary cases and what $\mathcal{L}_{\mathbf{n}}$ forgets

- **Boundary cases:**
  - $n = 0$: empty permutation and empty tuple.
  - $k = 1$: $n_1 = 1$ yields the unique primitive word $a_1$ ($\Phi = (0)$, $\pi_1 = (0)$); $n_1 \ge 2$ yields $\emptyset$ (no primitive unary word).
  - Any $n_c = 1$: $\mathrm{Cyc}(1) = \{(0)\}$ imposes no order constraint on $B_c$, yet $B_c$ can still catalyse binary-impossible pairs on the remaining blocks (e.g., $(3, 3, 1)$, $(3, 1, 3)$, $(1, 3, 3)$).
- **What $\mathcal{L}_{\mathbf{n}}$ preserves and forgets:**
  - For $k \le 2$, $\mathcal{L}_{\mathbf{n}}$ forgets **nothing** on $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ (Theorem 1): the run count $m$, transition matrix $M$, and entire necklace $[w]$ are uniquely recoverable from $(\pi_a, \pi_b)$.
  - For $k \ge 3$, $\mathcal{L}_{\mathbf{n}}$ **always forgets** information (Theorem 2), specifically the choice of transition matrix $M$ and off-diagonal target interleavings $(T_{c,d})_{c \neq d}$. For instance, at $(2, 2, 2, 2)$, $|\mathcal{C}| = 1$ while all $312$ primitive necklaces collapse into a single fibre.

## 6. Exact reference tables (reproduced by `verify_all.py`)

### Binary counts ($n \le 12$, $n_a \ge n_b$; all fibres have size $1$)

| $(n_a, n_b)$ | $|\mathcal{N}_{\mathrm{prim}}|$ | $|\mathcal{C}|$ | $|\operatorname{im}(\mathcal{L})|$ |
|---|---:|---:|---:|
| $(2, 2)$ | 1 | 1 | 1 |
| $(3, 2)$ | 2 | 2 | 2 |
| $(3, 3)$ | 3 | 4 | 3 |
| $(4, 2)$ | 2 | 6 | 2 |
| $(4, 3)$ | 5 | 12 | 5 |
| $(4, 4)$ | 8 | 36 | 8 |
| $(5, 3)$ | 7 | 48 | 7 |
| $(5, 4)$ | 14 | 144 | 14 |
| $(5, 5)$ | 25 | 576 | 25 |
| $(6, 4)$ | 20 | 720 | 20 |
| $(6, 5)$ | 42 | 2,880 | 42 |
| $(6, 6)$ | 75 | 14,400 | 75 |

(Exhaustive binary injectivity is verified for all $n \le 20$ with $n_a \ge n_b$: $62{,}047$ primitive necklaces, $0$ collisions.)

### Selected multi-letter image, pairwise-compatible, catalysis, and fibre counts

| $\mathbf{n}$ | $|\mathcal{N}_{\mathrm{prim}}|$ | $|\mathcal{C}|$ | $|\operatorname{im}(\mathcal{L})|$ | $|\text{PW-bin}|$ | Catalysed ($|\text{Glob}\setminus\text{PW-bin}|$) | Min fibre | Max fibre |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(1, 1, 1)$ | 2 | 1 | 1 | 1 | 0 | 2 | 2 |
| $(3, 1, 1)$ | 4 | 2 | 2 | 1 | 1 | 1 | 3 |
| $(1, 3, 1)$ | 4 | 2 | 2 | 0 | 2 | 2 | 2 |
| $(3, 3, 1)$ | 20 | 4 | 4 | 1 | 3 | 3 | 7 |
| $(3, 1, 3)$ | 20 | 4 | 4 | 1 | 3 | 2 | 6 |
| $(4, 3, 1)$ | 35 | 12 | 10 | 1 | 9 | 1 | 8 |
| $(1, 4, 3)$ | 35 | 12 | 12 | 1 | 11 | 1 | 7 |
| $(4, 4, 1)$ | 70 | 36 | 29 | 1 | 28 | 1 | 9 |
| $(4, 1, 4)$ | 70 | 36 | 24 | 1 | 23 | 1 | 6 |
| $(4, 4, 2)$ | 312 | 36 | 36 | 2 | 34 | 2 | 28 |
| $(4, 2, 4)$ | 312 | 36 | 34 | 3 | 31 | 2 | 24 |
| $(3, 3, 3)$ | 186 | 8 | 8 | 4 | 4 | 15 | 30 |
| $(4, 3, 3)$ | 420 | 24 | 24 | 6 | 18 | 5 | 36 |
| $(4, 4, 3)$ | 1,050 | 72 | 72 | 6 | 66 | 4 | 44 |
| $(4, 4, 4)$ | 2,880 | 216 | 216 | 8 | 208 | 1 | 55 |
| $(2, 2, 2, 2)$ | 312 | 1 | 1 | 1 | 0 | 312 | 312 |
