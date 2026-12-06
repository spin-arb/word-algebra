```toml
id = "local-cyclic-block-refinement"
kind = "construction"
notation = "GR(n), canonical_cut_insert, R_{pi, n}, pi_*, solve_profile_direct"
standing = "independently-proved"
statement = "Three exact constructions transport and assemble Gessel-Reutenauer local cyclic profiles across alphabet sizes: (1) canonical cut insertion embeds GR(n) into GR(n') with a singleton letter at any alphabet cut while preserving the exact induced cycle sigma and all local cycles; (2) rank-splitting block refinement R_{pi, n} is the exact inverse on GR(N) subset GR(n) of contiguous letter-merging pi_* and transports local profiles by subinterval first-return restriction rho_r = rho'_j|_{B_r}; (3) BWT-L prefix backtracking with online cycle and partial-first-return pruning decides and enumerates Phi_n^{-1}(rho) directly without scanning all necklaces."
hypotheses = ["A finite totally ordered", "pi: A ->> A' an order-preserving surjection with contiguous fibres I_1, ..., I_m", "positive Parikh vectors n refining N = (sum_{r in I_j} n_r)"]
sources = ["Gessel & Reutenauer (1993), J. Combin. Theory Ser. A 64(2): 189-215 (bibliographic metadata)", "Mantaci, Restivo, Rosone & Sciortino (2007), Theor. Comput. Sci. 387(3): 298-312 (bibliographic metadata)"]
dependencies = ["library/laws/multi-letter-local-cyclic-compatibility.md"]
evidence = ["research/transformations-and-realisations/multi-letter-cyclic-order-gluing/README.md", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/gluing.py", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/verify_all.py", "research/transformations-and-realisations/multi-letter-cyclic-order-gluing/results.txt"]
```

# Block refinement, canonical cut insertion, and exact assembly for local cyclic orders

## Construction 1: Canonical order-preserving cut insertion

**Input.** $\sigma \in \operatorname{GR}(\mathbf{n})$ ($n = \sum_{r=1}^k n_r$), an alphabet cut $j \in \{0, \dots, k\}$ with offset $s = \sum_{r=1}^j n_r \in [0, n]$, and side choice $t = s$ (if $j < k$) or $t = s - 1$ (if $j > 0$).

**Map.** Let $\iota_s: [n] \hookrightarrow [n+1] \setminus \{s\}$ send $y \mapsto y$ for $y < s$ and $y \mapsto y + 1$ for $y \ge s$. Let $x = \sigma^{-1}(t)$, and define $\hat{\sigma}$ on $[n+1]$ by subdividing $x \to t$ through $s$:
$$\hat{\sigma}(\iota_s(y)) = \iota_s(\sigma(y)) \;\;(y \neq x), \qquad \hat{\sigma}(\iota_s(x)) = s, \qquad \hat{\sigma}(s) = \iota_s(t).$$

**Inverse on its image.** Taking the induced first-return map $\hat{\sigma}|_{A}$ (contracting the singleton block $B_c = \{s\}$) recovers $\sigma$ identically.

**Properties (Proof P5a in the [investigation log](../../research/transformations-and-realisations/multi-letter-cyclic-order-gluing/README.md)).**
- $\hat{\sigma} \in \operatorname{GR}(n_1, \dots, n_j, 1, n_{j+1}, \dots, n_k)$ for every $\sigma \in \operatorname{GR}(\mathbf{n})$, every cut $j$, and every valid side ($j = 0$ has $t = 0$; $j = k$ has $t = n - 1$; every internal cut $0 < j < k$ has two distinct canonical insertions $t = s - 1$ and $t = s$).
- On the Lyndon word $w$, this inserts the new letter immediately before the rotation of rank $t$.
- Every original local cycle $\rho_r$ is preserved, the new block has trivial cycle $(0)$, and ITBM holds on the entire original alphabet $A$.
- *Consequence:* Adjoining a singleton letter at any alphabet position never shrinks the projection of realisable profiles on the existing blocks.

## Construction 2: Rank-splitting block refinement $R_{\pi, \mathbf{n}}$ and coarsening $\pi_*$

**Input.** An order-preserving surjection $\pi: A \twoheadrightarrow A'$ merging contiguous letter intervals $A = I_1 \sqcup \dots \sqcup I_m$, a refined Parikh vector $\mathbf{n}$ with coarsened vector $\mathbf{N} = (N_1, \dots, N_m)$ ($N_j = \sum_{r \in I_j} n_r$), and a primitive necklace $w' \in \mathcal{N}_{\mathrm{prim}}(\mathbf{N})$.

**Forward map ($R_{\pi, \mathbf{n}}$).** Sort the $n$ rotations of $w'$ lexicographically ($R'_0 < \dots < R'_{n-1}$). For each coarse block $B'_j$ ($|B'_j| = N_j$) with $I_j = \{r_1 < \dots < r_t\}$, relabel the occurrences of coarse letter $j$ in $w'$ in rotation-rank order consecutively as $n_{r_1}$ copies of $r_1$, then $n_{r_2}$ copies of $r_2$, ..., then $n_{r_t}$ copies of $r_t$.

**Inverse map ($\pi_*$ restricted to $\operatorname{GR}(\mathbf{N}) \subseteq \operatorname{GR}(\mathbf{n})$).** Apply the letter-merging monoid morphism $\pi_*: A^* \to (A')^*$ letterwise.

**Properties and transport (Proof P6).**
- *Permutation inclusion:* $\operatorname{GR}(\mathbf{N}) \subseteq \operatorname{GR}(\mathbf{n})$ consists exactly of those $\sigma \in \operatorname{GR}(\mathbf{n})$ with no descent at any internal boundary inside a merged group $I_j$.
- *Exact bijection:* $R_{\pi, \mathbf{n}}(w')$ is always primitive of Parikh vector $\mathbf{n}$, has the **identical** Gessel–Reutenauer cycle $\sigma \in \operatorname{GR}(\mathbf{N})$, and satisfies $\pi_*(R_{\pi, \mathbf{n}}(w')) = w'$. On the image of $\operatorname{GR}(\mathbf{N})$, $\pi_*$ and $R_{\pi, \mathbf{n}}$ are mutually inverse bijections.
- *Local-profile transport:* For every $r \in I_j$, the refined local cycle is the exact first-return restriction of the coarsened local cycle to the subinterval $B_r \subseteq B'_j$:
  $$\rho_r(R_{\pi, \mathbf{n}}(w')) = \rho'_j(w')\big|_{B_r}.$$
- *What $\pi_*$ forgets / delimiting counterexamples outside $\operatorname{GR}(\mathbf{N})$:* If $\sigma(w) \notin \operatorname{GR}(\mathbf{N})$ (i.e., $\sigma(w)$ has a descent across an internal merged boundary), then $\pi_*(w)$ need neither remain primitive nor preserve $\sigma$ or local profiles:
  1. $w = a c b c \in \mathcal{N}_{\mathrm{prim}}(1, 1, 2)$ under $\{a, b\} \mapsto X$ maps to $\pi_*(w) = (Xc)^2$, losing primitivity.
  2. $w = a^2 c b a b^2 \in \mathcal{N}_{\mathrm{prim}}(3, 3, 1)$ under $\{a, b\} \mapsto X$ maps to the primitive word $X^2 c X^4$, whose $\sigma$ changes and whose coarsened cycle $\rho_X = (0\ 1\ 2\ 3\ 4\ 5)$ restricts on $B_a$ to $(0\ 1\ 2) \neq (0\ 2\ 1) = \rho_a(w)$.

## Construction 3: Direct BWT-$L$ assembly solver (`solve_profile_direct`)

**Input.** Parikh vector $\mathbf{n} = (n_1, \dots, n_k)$ and partial or full local profile $(\rho_1, \dots, \rho_k)$ where each $\rho_r \in C_{n_r} \cup \{\text{None}\}$.

**Algorithm.** Assign the BWT $L$-column $L[p] = \operatorname{blk}(\sigma^{-1}(p))$ for $p = 0, \dots, n-1$ by backtracking, always mapping the next unassigned element $u = s_r + c_r$ of block $B_r$ to $p$ (which enforces block monotonicity automatically). Upon adding edge $u \to p$:
1. Follow assigned forward edges from $p$: if $u$ is reached in $s < n$ steps, prune (premature cycle); if $s = n$, verify all prescribed local cycles in $O(n)$ time.
2. Otherwise, collect the first element of each constrained block $B_r$ encountered walking backward from $u$ (`back_first[r]`) and forward from $p$ (`fwd_first[r]`). For every $r$ present in both, verify $\rho_r(\text{back\_first}[r] - s_r) = \text{fwd\_first}[r] - s_r$; prune immediately on mismatch.

**Cost and exactness (Proof P7).**
- *Exactness:* Every pruning rule is sound and every block-increasing bijection is visited at most once, so the output equals the exact fibre $\Phi_{\mathbf{n}}^{-1}(\boldsymbol{\rho})$. Cross-validated with 0 discrepancies against exhaustive fixed-content Lyndon enumeration across all 142 profiles in 15 Parikh vectors.
- *Cost distinction:* Exhaustive enumeration requires scanning all $|\mathcal{N}_{\mathrm{prim}}(\mathbf{n})| = \frac{1}{n}\sum_{d \mid \gcd(\mathbf{n})} \mu(d)\binom{n/d}{\mathbf{n}/d}$ necklaces (e.g. $211$ nodes in `solve_profile_direct` certify non-existence for $(6, 6, 3)$ against $(\rho_6^{\mathrm{rev}}, \rho_6^{\mathrm{fwd}}, \cdot)$, where $|\mathcal{N}_{\mathrm{prim}}(6, 6, 3)| = 280{,}280$). Worst-case time remains exponential in $n$ when fibres are large or constraints are weak; per-step consistency checking is $O(n)$.

## Boundary and empty cases

- **Empty word ($n = 0$):** $\sigma = ()$, Lyndon word $= \varepsilon$.
- **Length $1$ ($k = 1, \mathbf{n} = (1)$):** $\sigma = (0)$; canonical cut insertion at $j = 0$ or $j = 1$ yields $(1, 1)$ with $\sigma = (1, 0)$ (word $ab$).
- **Trivial coarsening ($m = k$, $\pi = \mathrm{id}$):** $R_{\mathrm{id}, \mathbf{n}} = \mathrm{id}$.
- **Total coarsening ($m = 1$, $n \ge 2$):** $\operatorname{GR}(n) = \emptyset$, so $R_{\pi, \mathbf{n}}$ has empty domain (no refinement of a non-existent unary primitive word of length $\ge 2$).

## Standing by part

| Part | Standing | Evidence |
|---|---|---|
| Canonical cut insertion (forward/inverse, exact $\sigma$ & ITBM preservation) | `independently-proved` | Proof P5a; 328 cases verified in `results.txt` |
| Rank-splitting refinement $R_{\pi, \mathbf{n}}$ & $\pi_*$ bijection on $\operatorname{GR}(\mathbf{N})$ | `independently-proved` | Proof P6; 100 necklaces verified + 2 delimiting counterexamples in `results.txt` |
| Direct assembly solver `solve_profile_direct` soundness & completeness | `independently-proved` | Proof P7; 142/142 profiles matched exhaustive enumeration with 0 discrepancies |
