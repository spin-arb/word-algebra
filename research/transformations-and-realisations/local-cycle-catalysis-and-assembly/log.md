# Investigation Log: Universal Catalysis, Position Asymmetry, and Constructive Assembly of Local First-Return Cyclic Orders

- **Claim ID:** `transformations-and-realisations--local-cycle-catalysis-and-assembly`
- **Session:** `9961a37dafe6`
- **Mechanism:** `local-cycles:universal-catalysis-position-asymmetry-and-assembly`
- **Branch:** `work/local-cycle-catalysis-and-assembly`
- **Base commit:** `603093ba65b94efc6afcc662e0167718c28ad369`
- **Draws on:**
  - `library/laws/local-cyclic-order-realisability.md@603093ba65b94efc6afcc662e0167718c28ad369`
  - `library/laws/multi-letter-local-cyclic-compatibility.md@603093ba65b94efc6afcc662e0167718c28ad369`
  - `library/laws/multiletter-local-cycle-compatibility.md@603093ba65b94efc6afcc662e0167718c28ad369`
  - `library/constructions/local-cyclic-block-refinement.md@603093ba65b94efc6afcc662e0167718c28ad369`
  - `library/constructions/local-cycle-fibre-enumeration.md@603093ba65b94efc6afcc662e0167718c28ad369`

## Frozen Scope, Hypotheses, Budget, and Proof Obligations

### 1. Bounded Question
In the Gessel–Reutenauer / BWT setting on an ordered alphabet $A = \{a_1 < \dots < a_k\}$ with Parikh vector $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$, let $\mathcal{L}_{\mathbf{n}} : \mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \to \prod_{r=1}^k \mathrm{Cyc}(n_r)$ be the local first-return cyclic-order projection. When an additional **catalyst letter** $z$ of multiplicity $n_z \ge 1$ is inserted at alphabet cut $j \in \{0, 1, \dots, k\}$ (so $a_1 < \dots < a_j < z < a_{j+1} < \dots < a_k$), define the **position-$j$ catalysis threshold** $\kappa_j(\boldsymbol{\pi})$ of a target profile $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k)$ to be the least integer $n_z \ge 0$ such that there exists a primitive necklace over $A \cup \{z\}$ of Parikh vector $(n_1, \dots, n_j, n_z, n_{j+1}, \dots, n_k)$ inducing $\pi_r$ on every original block $B_r$ ($1 \le r \le k$) — with $n_z = 0$ corresponding to direct realisability in $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$, and $\infty$ if no finite $n_z$ suffices.

We investigate four interlocking structural questions:
1. **Universal single-catalyst realisability & constructive assembly:** Is $\kappa_j(\boldsymbol{\pi}) < \infty$ for *every* $k \ge 1$, *every* $\boldsymbol{\pi} \in \prod_{r=1}^k \mathrm{Cyc}(n_r)$, and *every* cut $j \in \{0, \dots, k\}$? Can we construct an explicit, $O(N_{\mathrm{out}})$-time (or polynomial-time) exact assembly algorithm that produces a certified primitive necklace with an explicit descent-statistic upper bound on $\kappa_j(\boldsymbol{\pi})$ (in terms of $\operatorname{comaj}$ for $r \le j$ and $\operatorname{maj}$ for $r > j$), and can we prove monotonicity of realisability in $n_z$ (no gaps above $\kappa_j$)?
2. **Position-polarity asymmetry ($\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}$):** Prior work (PRs #18, #21) established $\kappa_{\mathrm{bot}} = \kappa_{\mathrm{top}} = m - 2 < 2m - 5 = \kappa_{\mathrm{mid}}$ for $(\mathrm{rev}_m, \mathrm{fwd}_m)$ on $(m, m)$.
   - Can $\kappa_{\mathrm{mid}}(\pi_a, \pi_b)$ be **strictly smaller** than BOTH $\kappa_{\mathrm{bot}}(\pi_a, \pi_b)$ and $\kappa_{\mathrm{top}}(\pi_a, \pi_b)$?
   - Can $\kappa_{\mathrm{bot}}(\pi_a, \pi_b) \neq \kappa_{\mathrm{top}}(\pi_a, \pi_b)$?
   - Can **all six** strict orderings among $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}})$ — or which exact subset of orderings — be realised, and can we construct infinite families with arbitrarily large gaps in *both* directions ($\kappa_{\mathrm{mid}} \ll \min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}})$ as well as $\kappa_{\mathrm{bot}} \ll \kappa_{\mathrm{top}}$)?
3. **General lower bounds, worst-case thresholds, and compression:** What structural lower bounds govern $\kappa_j(\boldsymbol{\pi})$ beyond $(\mathrm{rev}_m, \mathrm{fwd}_m)$? In particular, for single-block / two-block profiles with large $\operatorname{comaj}$ or $\operatorname{maj}$ (up to $\binom{m}{2}$), how does the ternary gap-word coding alphabet compress quadratic binary requirements ($\operatorname{comaj}(\pi_a) \le n_b$) into logarithmic/subquadratic catalyst multiplicity, and what is the sharp worst-case threshold on small Parikh vectors and infinite families?
4. **Multi-catalyst synergy vs alphabet refinement & transition-matrix obstructions:** Can two distinct catalyst letters of total multiplicity $n_{z_1} + n_{z_2}$ strictly beat every single catalyst of multiplicity $n_z = n_{z_1} + n_z'$ at the same total length (and if so, is this explained by rank-splitting block refinement $R_{\pi, \mathbf{n}}$ or strictly outside $\operatorname{GR}(\mathbf{N})$)? Furthermore, does realisability persist for all $n_z \ge \kappa_j(\boldsymbol{\pi})$ (threshold stability / upward closure via canonical cut insertion and run-padding)?

### 2. Frozen Decision Rules & Accuracy / Proof Obligations
- **Proof obligations:**
  - Every universal theorem (universal single-catalyst assembly, upward closure / no gaps above $\kappa_j$, polarity-reversal symmetry, infinite separation families, and general lower bounds) must carry a complete, self-contained mathematical proof checked for all boundary cases ($k = 1$, $n_r = 1$, $n_r = 2$, $j = 0$, $j = k$, $0 < j < k$, empty descents, primitivity).
  - Every constructive assembly algorithm must specify its input domain, output, exact verification of forward-map inversion ($\mathcal{L}(\text{output}) = \boldsymbol{\pi}$ on original blocks), primitivity proof, and build-vs-query/materialisation cost.
  - Every computational claim (exact threshold tables, minimal separation witnesses, multi-catalyst synergy witnesses) must be certified by an independent exact solver (cross-checked against exhaustive fixed-content necklace enumeration on small sizes) with zero discrepancies.
- **Finite effort budget:**
  - Keep all computational scripts fast (< 60 s total verification runtime for `verify_all.py`).
  - Prefer exact mathematical constructions, structural lower-bound proofs, and targeted exact decision checks over large brute-force enumerations.
  - Complete investigation, library records, `verify_all.py`, `findings.tsv`, delta, and PR integration well within the 2-hour lease (custody deadline 17:42Z).

### 3. Source Pins
- Gessel & Reutenauer (1993), *Counting permutations with given cycle structure and descent set*, J. Combin. Theory Ser. A 64(2), 189–215 (classical bijection foundation; printed theorem numbers not directly verified).
- Crochemore, Désarménien & Perrin (2005), *A note on the Burrows-Wheeler transformation*, Theor. Comput. Sci. 332(1-3), 567–572 (`arXiv:cs/0502073`).
- Mantaci, Restivo, Rosone & Sciortino (2007), *An extension of the Burrows-Wheeler transform*, Theor. Comput. Sci. 387(3), 298–312.
- Lothaire trilogy (`sources/registry.tsv`: `cow`, `acow`, `appcw`): background context on Lyndon words, conjugacy, and descent statistics; printed locators not used as proof premises.
- Prior repository records pinned at `603093ba65b94efc6afcc662e0167718c28ad369` as listed above.

---

## Investigation Progress

*(Append-only entries follow below.)*

### Step 1: Core module, Universal Block-Chain Assembly, and Catalyst Inflation
- Implemented `catalysis.py` with:
  - `universal_catalyst_assemble` ($d = 1$) and `universal_d_catalyst_assemble` ($d \ge 1$) realising every $k$-tuple $\boldsymbol{\pi}$ at every cut $j \in \{0, \dots, k\}$ in $O(N_{\mathrm{out}})$ time, with exact boundary-saved descent-polarity count $B_j(\boldsymbol{\pi})$ ($d = 1$) and $O(\sum_r n_r \log_d(|\operatorname{Des}(\pi_r)| + 1))$ total catalyst length ($d \ge 2$).
  - `inflate_catalyst` ($\mathcal{I}_z$): 3-case $O(N)$ injection $\operatorname{GR}(\dots, n_z, \dots) \hookrightarrow \operatorname{GR}(\dots, n_z + 1, \dots)$ preserving the entire induced cycle on all original blocks (giving universal no-gap upward closure and fibre-size monotonicity in $n_z$).
  - `solve_profile_exact` and `exact_catalysis_threshold`: exact BWT-$L$ prefix backtracking with Lemma-0, no-self-loop, premature-cycle, and partial-return pruning.
- Caught and fixed two implementation bugs during initial testing:
  1. Off-by-one in premature-cycle check (`steps + 1 < n` instead of `steps < n` when `nxt == u`).
  2. Guarded Lemma-0 extreme-block pruning by `n > 1` so the unary singleton boundary `parikh = (1,)` is preserved cleanly.

### Step 2: Structural discoveries & proofs
- **Complete $S_3$ ordering realisation & three-way infinite separations (Theorem 3):**
  - Derived the $3 \times 2$ $\varepsilon$-position geometry table explaining bottom/middle/top polarity asymmetry.
  - Exhaustively established exact minimal $N = n_a + n_b$ for all $6$ strict orderings of $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}})$: $N = 5$ (`B<M<T`, `T<M<B`), $N = 6$ (`B<T<M`, `T<B<M`), $N = 7$ (`M<B<T`, `M<T<B`), and exact minimal balanced size $(5, 5)$ (0 on $(3, 3)$ and $(4, 4)$, all $6$ on $(5, 5)$).
  - Constructed and proved exact $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) = (t, 1, t)$ on $(2t + 1, t)$ ($t \ge 2$) for $(\pi_a^{(t)}, \mathrm{rev}_t)$ via $W_{\mathrm{bot}}^{(t)}, W_{\mathrm{mid}}^{(t)}, W_{\mathrm{top}}^{(t)}$ and a pure-$b$ vs $z$-containing gap-word proof ruling out $z$-free $g_{t+1}$ against $\mathrm{rev}_t$.
  - Constructed and proved exact $(1, m - 2, m - 2)$ on $(m, 2)$ ($m \ge 5$, and $(1, 2, 1)$ at $m = 4$) for $(\pi_{\mathrm{bot}}^{(m)}, \mathrm{rev}_2)$.
- **Maximal-`maj` cycle $\mu_m$, Kraft lower bound & superlinear scaling (Theorem 4):**
  - Proved uniqueness of $\mu_m$ ($\mu_m(0) = \lfloor m / 2 \rfloor$, $\operatorname{Des}(\mu_m) = \{1, \dots, m - 2\}$) achieving $\max_{\mathrm{Cyc}(m)} \operatorname{maj} = \binom{m}{2} - 1$ for all $m \ge 3$.
  - Proved the Kraft gap-word lower bound $\sum_{s \neq r} n_s \ge L_b(|\operatorname{Des}(\pi_r)|)$, giving superlinear balanced scaling $\max \kappa_j(m, \dots, m) \ge L_k(m - 2) - (k - 1)m = m \log_k m - \Theta(m)$ (overtaking $(\mathrm{rev}_m, \mathrm{fwd}_m)$ on $(m, m)$ at $m = 16$ outer and $m = 32$ middle).
- **Multi-catalyst compression & unbounded two-catalyst synergy (Theorem 5):**
  - Proved exact quadratic-to-logarithmic compression $\binom{m - 1}{2} \to L_d(m - 2)$ for $k = 1$ on $\mu_m$.
  - Constructed and proved unbounded non-adjacent two-catalyst synergy on $(2t + 2, t)$ ($t \ge 2$) via $(\pi_{\mathrm{syn}}^{(t)}, \mathrm{rev}_t)$ and $S^{(t)} = a z_0 a^{t - 1} (ab)^{t - 1} a z_1 a b a$ (2 catalysts vs $\min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) \ge t + 1$).
  - Established exact minimal binary synergy at $N = 6$ on $(5, 1)$/$(1, 5)$ and nontrivial minimal synergy at $N = 7$ on $(5, 2)$/$(2, 5)$, plus adjacent two-catalyst synergy strictly outside $\operatorname{GR}(\mathbf{N})$ on $(5, 1)$ and $(5, 2)$.

### Step 3: Verification (`verify_all.py` -> `results.txt`)
- Executed `python3 verify_all.py`: **ALL CHECKS V1–V9 PASSED in 0.44s** with 0 discrepancies (saved to `results.txt`).
- Published library records `library/laws/local-cycle-catalysis-thresholds.md` and `library/constructions/universal-catalysed-cycle-assembly.md`, plus `findings.tsv` and delta.
