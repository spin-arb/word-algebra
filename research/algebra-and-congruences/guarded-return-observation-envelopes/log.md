# Investigation Log: `algebra-and-congruences--guarded-return-observation-envelopes`

- **Programme:** `algebra-and-congruences`
- **Investigation ID:** `algebra-and-congruences--guarded-return-observation-envelopes`
- **Mechanism:** `dynamics:field-lift-and-guarded-return-algebra`
- **Declared library paths:**
  - `library/laws/field-dependent-polynomial-lifts.md`
  - `library/operators/guarded-first-return-pullback.md`
  - `library/constructions/three-envelope-return-decomposition.md`
- **Checkpoint branch:** `work/guarded-return-observation-envelopes`
- **Base commit:** `dbcf6955b2e91a0ccab9aa6e0342671c110484e4`

## 1. Bounded question, source pins, and frozen rules

### Question
How does the choice of coefficient field $\mathbb{K}$ control finite-rank Koopman observation spaces $O_{\mathbb{K}}(T, 1_B)$ for codimension-$k$ sections of linear dynamical word systems over $\mathbb{F}_q^d$ (projective $\mathbb{F}_q^\times$-invariant GRM and Frobenius-twist lifts, cross-characteristic exponential separations, Key / Massey–Serconek bounds), what exact algebraic laws govern guarded first-return pullback $U_{T_B}$ (Abel-telescoping normal form, exact linear-preservation criteria with non-constant return time, exact algebraic degree laws), and how do timing, destination, and return-word emission envelopes separate from ambient dimension and computational cost?

### Source pins
- External commissioning reference: `lmmx/mibz2`, `docs/journal/2026-12-05-algebra-of-computational-structures/compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` (read via GitHub API; polynomial-lift proposal, Key's bound, guarded-selection obstruction to stable envelopes, clock separation, Theorem 6 block rotation and mask kernel, dendric/derived-BWT discussion) and `compatible-cuts-and-equivariant-clocks-synthesis.md` (Section 6 Theorem 6 and Section 11 4-bit empirical table).
- Repository premises: `docs/REMIT.md`, `library/README.md`, `sources/registry.tsv` (`acow`, chapter 2 for Sturmian/Fibonacci background; exact page locators for cyclic return words not locally checked), `frontier/CAPABILITIES.md`.
- Classical external references cited by bibliographical provenance only (not locally vendored): E. L. Key (IEEE Trans. Inform. Theory IT-22(6), 1976, pp. 732–736); J. L. Massey and S. Serconek (CRYPTO '96, LNCS 1109, 1996, exact page numbers locally unknown).

### Frozen accuracy, proof, and budget rules
1. **Proof standard:** Every universal claim must carry a complete, self-contained algebraic proof; finite checks confirm and delimit general laws and never replace proof.
2. **Exactness checks:** Every closed-form dimension formula, classification theorem, and separation witness must be verified against exact finite-field / rational linear algebra and exhaustive enumeration (all $168$ matrices of $\operatorname{GL}_3(\mathbb{F}_2)$ and all $20,160$ matrices of $\operatorname{GL}_4(\mathbb{F}_2)$) plus targeted higher-dimension stress tests ($\operatorname{GL}_5(\mathbb{F}_2)$, $\operatorname{GL}_6(\mathbb{F}_2)$, 13 prime-power families $\mathbb{F}_{p^e}^d$, 8 shifted affine families, all 39 codimension-2 shifts in $\mathbb{F}_3^4$, block rotations $m = 2..5$, and cyclic Fibonacci words $F_n \le 34$).
3. **Finite effort budget:** Pure Python 3 standard-library reproducible suite (`verify_all.py`) completing in under 15 seconds on CPU; no decoder benchmarks and no claim of a universal cost theory.
4. **Honest standing:** Mark all newly proved results `independently-proved` (not yet second-reader checked); keep external and classical citations clearly distinguished.

## 2. Method and mathematical discoveries

### Pillar 1: Field-dependent Koopman spaces and Frobenius-twist lifts
- Established the exact recurrence LCM identity $m_{T, 1_B} = \operatorname{lcm}_{x \in X} m_{s_x}$, universal field-independent return-time bound $\tau_B(x) \le \inf_{\mathbb{K}} r_{\mathbb{K}}(T, 1_B)$ (with constant-term constraint $c_0 = -1$ when equality holds), and hitting-time bound $h_B^0(x) \le r_{\mathbb{K}}(T, 1_B) - 1$.
- Refined the naive Generalized Reed–Muller lift $\mathrm{GRM}_q(k(q-1), d)$ over $\mathbb{F}_q^d$ ($q = p^e$) in two stages:
  1. Projective $\mathbb{F}_q^\times$-invariance + base-$p$ digit weight space $\mathcal{W}_{p,e}(k, d)$ for arbitrary codimension $k$.
  2. For hyperplanes ($k = 1$), zero carries occur across base-$p$ digit slices of $\ell^{q-1} = \prod_{s=0}^{e-1} (\ell^{p^s})^{p-1}$, yielding the exact minimal $\operatorname{GL}_d(\mathbb{F}_q)$-invariant Frobenius-twist tensor product $\mathcal{H}_{p,e}(d) = \mathbb{F}_q \cdot 1 \oplus \bigotimes_{s=0}^{e-1} \operatorname{Sym}^{p-1}((V^*)^{[s]})$ of exact dimension $1 + \binom{d+p-2}{p-1}^e$, proved sharp for every primitive $A \in \operatorname{GL}_d(\mathbb{F}_q)$ via non-vanishing multinomial coefficients mod $p$ and unique base-$p$ exponent expansions.
- Discovered and proved the **shifted affine hyperplane law**: shifting a hyperplane off the origin ($1_{\{\ell = \gamma\}} = 1 - (\gamma^{-1}\ell - 1)^{q-1}$) cancels the constant term $1 - (-1)^{q-1} = 0$ while breaking $\mathbb{F}_q^\times$-invariance, giving exact primitive rank $\binom{d+p-1}{p-1}^e - 1$. This reveals a sharp binary anomaly: shifting *decreases* rank by $1$ at $q = 2$ ($d + 1 \to d$), but *strictly increases* rank for every $q \ge 3$.
- Discovered and proved the **unconditional Singer cross-characteristic separation**: for primitive $A \in \operatorname{GL}_d(\mathbb{F}_q)$ and hyperplane $B$, in *every* field $\mathbb{K}$ with $\operatorname{char}(\mathbb{K}) \neq p$ (including $\mathbb{Q}$, $\mathbb{C}$, and every $\mathbb{F}_\ell$ with $\ell \neq p$, even $\ell \mid N$ or $\ell \mid \kappa$), the Singer difference-set Gram matrix $C^T C = q^{d-2} I_N + \lambda J_N$ together with the Bézout identity $N - q\kappa = 1$ forces $r_{\mathbb{K}}(A, 1_B) = N = (q^d - 1)/(q - 1)$ with **exact equality** (exponential in $d$ vs. polynomial in characteristic $p$).
- Confirmed intermediate-field collapse at $k = 2$ in $\mathbb{F}_3^4$: across all 39 shifts $B_j = \{\operatorname{Tr}(x) = \operatorname{Tr}(\alpha^j x) = 0\}$, 24 achieve $D_3^{\mathrm{proj}}(4, 2) = 30$, 12 drop to $27$, and the 3 $\mathbb{F}_9$-hyperplane shifts ($j \in \{10, 20, 30\}$) collapse to $1 + \binom{3}{2}^2 = 10$.

### Pillar 2: Guarded first-return pullback and complete binary hyperplane classification
- Proved the exact **Abel-telescoping normal form** $U_{T_B}(g|_B) = U_T g + \sum_{r=1}^{M-1} S_r (U_T^{r+1} - U_T^r) g$ using cumulative survival indicators $S_r = \prod_{s=1}^r (1 - U_T^s 1_B)$.
- Formalised the **linear-vs-algebra envelope dichotomy**: closing under pointwise multiplication ($\mathcal{A}_{\mathbb{K}}(T, 1_B)$) guarantees $U_{T_B}$-invariance unconditionally, with exact dimension $|X/{\sim_B}|$ independent of $\mathbb{K}$, causing exponential blowup ($d + 1 \to 2^d$ for binary primitive LFSR; $m \to 2^m$ for block rotation). Exhibited the minimal 3-cycle witness $(1, 1, 0)$ where $O_{\mathbb{Q}} = \mathcal{A}_{\mathbb{Q}}$ (dim 3) while $O_{\mathbb{F}_2} \subsetneq \mathcal{A}_{\mathbb{F}_2}$ (dim 2 < 3), proving that linear-algebra coincidence itself depends on $\mathbb{K}$.
- Proved **mutual exclusion of $R_r$ and $R_{r+1}$** for binary hyperplanes: $|\operatorname{Im}(\tau_B)| \le r \le d$ always, and $R_{r+1}$ (when nonempty) equals the single $K$-coset $(1,\dots,1) + K$, resolving the empirical 4-bit observation ($\max \tau_B = 5$, $\max |\operatorname{Im}(\tau_B)| = 4$) for all $d \ge 1$.
- Proved the **exact algebraic degree law** for binary hyperplanes: for every $A \in \operatorname{GL}_d(\mathbb{F}_2)$ with $r = r_{\mathrm{lin}}(A, B) \ge 4$, restricting coordinate 1 of $\bar{A}_{\bar{B}}$ to $\{y_{r-2} = 0\}$ isolates the monomial $y_1 \cdots y_{r-3} y_{r-1}$ of degree $r - 2$, forcing $\deg_{\bar{B}}(\bar{A}_{\bar{B}}) = r - 2$ exactly (matching the bijection degree cap) and $\deg_B(A_B) \ge r - 2$ unconditionally.
- Proved the **complete 6-case iff classification** of when a binary hyperplane $B \subset \mathbb{F}_2^d$ induces a linear map $A_B$ (for all $d \ge 1$): impossible for $r \ge 4$; completely governed for $r \le 3$ by kernel periodicity ($A|_K = \mathrm{id}_K$ or $A^2|_K = \mathrm{id}_K$) plus, in Case 5 ($r = 3$, $\operatorname{Im}(\tau_B) = \{1, 2, 3\}$), pointwise fixation of the unique missed fixed-point coset $v^* + K$. In Case 4 ($\operatorname{Im}(\tau_B) = \{1, 2, 4\}$), the three excursions partition all $7$ nonzero vectors of $\mathbb{F}_2^3$, whose sum is $0$, so the $K$-cocycle vanishes identically. Verified with **0 discrepancies** across all $168$ matrices of $\operatorname{GL}_3(\mathbb{F}_2)$, all $20,160$ matrices of $\operatorname{GL}_4(\mathbb{F}_2)$, and $4,000$ sampled+block-engineered matrices each in $\operatorname{GL}_5(\mathbb{F}_2)$ and $\operatorname{GL}_6(\mathbb{F}_2)$.
- Exhibited the codimension-2 non-constant-return-time linear witness on $\mathbb{F}_2^4$ ($A = C_2 \oplus C_2'$ of block orders $2, 3$) with $\operatorname{Im}(\tau_B) = \{1, 2, 3, 6\}$ yet $A_B = \mathrm{id}_B$.

### Pillar 3: Three-envelope separation, Krylov return operator, and dimension vs. cost
- Constructed the exact Krylov companion return operator on $\Phi_B(x) = (1_B(x), \dots, 1_B(T^{r-1}x)) \in \mathbb{K}^r$: $\tau_B(x)$ is read directly from $\Phi_B(x)$ with zero matrix steps, and $\Phi_B(T_B x) = C_m^{\tau_B(x)} \Phi_B(x)$ advances in $\tau_B \cdot O(\operatorname{wt}(m))$ operations; verified exactness on all section states of a codimension-2 section in $\mathbb{F}_2^5$ ($r = 16$).
- Identified Theorem 6's mask kernel zero-mask $(z_0, \dots, z_{m-1})$ as **literally** the cyclic observation basis of $O_{\mathbb{K}}(A, 1_B)$ (dimension $m$, beating ambient $\mathrm{RM}(2, 2m) = 2m^2 + m + 1$ and affine lower bound $\lceil (3/2)^{m-1} \rceil$; at $m = 32$, $r = 32$ vs $2{,}081$ vs $287{,}627$), proved $r_{\mathbb{K}}(A, 1_{B_S}) = \operatorname{per}(S) \le m$ for every nested section $B_S$, and proved the exact exponential return-word vocabulary $|V_B| = (3^m - 1)/2$.
- Established the **converse separation** on cyclic Fibonacci words ($F_n \in \{3, 5, 8, 13, 21, 34\}$): $|V_B| = 2$ ($\{\mathtt{a}, \mathtt{ab}\}$), $\tau_B \in \{1, 2\}$, 2-run derived BWT, yet $r_{\mathbb{Q}}(T, 1_B) = F_n$ (full state space) and $r_{\mathbb{F}_2}(T, 1_B) \in \{F_n - 1, F_n\}$.

## 3. Verification log

- `python3 -I research/algebra-and-congruences/guarded-return-observation-envelopes/verify_all.py`: passed completely with **0 failures** (exact captured output in `results.txt`).
  - Minor bug caught during development: in Part 3A for $m = 2$, $S = \{0, 1\}$ covers all blocks so its cyclic orbit period is $\operatorname{per}(S) = 1$ (not $m = 2$); assertion updated to check exact $\operatorname{per}(S)$.

## 4. Open questions left for future work

1. **Exact characterization of codimension-$k$ linear induced maps ($k \ge 2$) and non-binary hyperplanes ($q \ge 3$):** Does a sharp upper bound on $r_{\mathrm{lin}}(A, B)$ analogous to $r_{\mathrm{lin}} \le 3$ hold for hyperplanes over $\mathbb{F}_q^d$ ($q \ge 3$), or for degree-$\le 2$ preservation?
2. **Exact $\operatorname{GL}_d(\mathbb{F}_q)$-span for codimension $k \ge 2$ over $\mathbb{F}_{p^e}^d$ ($e \ge 2$):** Determine when $\mathcal{W}_{p,e}(k, d)$ is strictly larger than the $\operatorname{GL}_d(\mathbb{F}_q)$-span of codimension-$k$ indicators, and classify the modular cancellation drop ($30 \to 27$ in $\mathbb{F}_3^4$).
3. **Independent second-reader check:** Independent verification of the proofs in all three library records.
