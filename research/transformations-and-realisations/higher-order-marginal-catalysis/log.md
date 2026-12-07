# Investigation: Higher-Order Marginal Compatibility, Universal Catalysis, and Alphabet-Refinement Lifting for Local Cyclic Orders

- **Investigation ID:** `transformations-and-realisations--higher-order-marginal-catalysis`
- **Mechanism:** `local-cycles:higher-order-marginal-hierarchy-and-universal-catalysis`
- **Base commit (origin/master):** `1b89ba3` (pinned draws-on: `603093ba65b94efc6afcc662e0167718c28ad369` for the four library records below)
- **Draws on:**
  - `library/laws/local-cyclic-order-realisability.md` (PR #16)
  - `library/laws/multi-letter-local-cyclic-compatibility.md` (PR #18)
  - `library/laws/multiletter-local-cycle-compatibility.md` (PR #21)
  - `library/constructions/local-cyclic-block-refinement.md` (PR #18)

## Frozen Scope, Hypotheses, and Proof Obligations

### Setting
Let $A = \{a_1 < \dots < a_k\}$ be a finite totally ordered alphabet ($k \ge 1$) and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ with $N = \sum_{c=1}^k n_c$. Let $\operatorname{GR}(\mathbf{n})$ be the set of block-monotone single $N$-cycles on $[N] = \bigsqcup_{c=1}^k B_c$ (bijective via Gessel–Reutenauer / BWT with primitive necklaces $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$), and let $\mathcal{L}_{\mathbf{n}} : \mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \to \mathcal{C}(\mathbf{n}) = \prod_{c=1}^k \mathrm{Cyc}(n_c)$ send $[w]$ to its tuple of local first-return cyclic orders $(\pi_1, \dots, \pi_k)$.

For $1 \le r \le k$, define the **$r$-wise marginal compatibility class** $\mathrm{MC}_r(\mathbf{n}) \subseteq \mathcal{C}(\mathbf{n})$:
$$\boldsymbol{\pi} \in \mathrm{MC}_r(\mathbf{n}) \iff \forall S \subseteq \{1, \dots, k\} \text{ with } |S| = r,\ \exists \sigma^{(S)} \in \operatorname{GR}(\mathbf{n}) \text{ such that } \forall c \in S,\ \pi_c(\sigma^{(S)}) = \pi_c.$$
Thus $\mathrm{Glob}(\mathbf{n}) = \mathrm{MC}_k(\mathbf{n}) \subseteq \mathrm{MC}_{k-1}(\mathbf{n}) \subseteq \dots \subseteq \mathrm{MC}_2(\mathbf{n}) \subseteq \mathrm{MC}_1(\mathbf{n})$.
A tuple $\boldsymbol{\pi} \in \mathrm{MC}_{k-1}(\mathbf{n}) \setminus \mathrm{MC}_k(\mathbf{n})$ is a **$k$-ary Brunnian obstruction** (for $k = 3$, a Borromean obstruction).

### Bounded Questions
1. **Q1 (Higher-order marginal compatibility hierarchy & $k$-ary Brunnian obstructions):**
   - Does $\mathrm{MC}_k(\mathbf{n}) \subsetneq \mathrm{MC}_{k-1}(\mathbf{n})$ hold for $k = 4$ and in fact for **all** $k \ge 3$? Can we construct an explicit infinite family of $k$-ary Brunnian obstructions with a structural proof (not merely finite enumeration), and determine how ternary Borromean obstructions behave under single-letter catalysis?
2. **Q2 (Universal catalysis & sharp catalysis spectrum beyond $(\mathrm{rev}_m, \mathrm{fwd}_m)$):**
   - Can **every** tuple $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k) \in \mathcal{C}(\mathbf{n})$ (even failing binary marginal realisability) be realised in $\operatorname{GR}(\mathbf{n}, n_*)$ by adjoining one auxiliary catalyst letter $x_*$ at *any* alphabet position (bottom, top, or any interior cut)?
   - What is the exact constructive upper bound on the minimum catalyst multiplicity $\kappa_j(\boldsymbol{\pi})$ at cut $j \in \{0, \dots, k\}$, and what is the **sharp spectrum** of catalysis thresholds across all binary-impossible pairs on $(n_a, n_b)$ — in particular, can binary-impossible pairs require **superlinear / quadratic** catalyst multiplicity $\Theta(m^2)$ (in sharp contrast to $(\mathrm{rev}_m, \mathrm{fwd}_m)$'s linear $m-2$ and $2m-5$)?
3. **Q3 (Block-transition matrix constraints, alphabet refinement, and multi-letter fibre geometry):**
   - What exact structural laws govern how block-refinement $R_{\pi, \mathbf{n}}$ interacts with higher-order compatibility ($\mathrm{MC}_r$), catalysis, and transition-matrix support?
   - How do exact transition-matrix constraints (`M_{c,d}`) and gap-word rigidity certify obstructions and fibre structure without brute-force enumeration?

### Effort Budget and Decision Rules (Frozen)
- **Finite computation budget:** All Python exploratory and verification scripts run locally in seconds-to-minutes; never substitute large brute-force sweeps for structural proofs. Every general law must carry an explicit proof; finite checks serve only to discover patterns, verify witnesses, test boundary cases, and cross-check algorithms.
- **Proof and accuracy obligations:**
  - Verify every constructive word family and certificate independently via exact BWT / Gessel–Reutenauer computation in Python (`verify_all.py`).
  - Check all boundary cases ($k = 1, 2, 3, 4$, empty/singleton blocks, extreme vs interior cuts, alphabet-reversal duality).
  - Mark every claim's standing accurately (`independently-proved`, `computational-evidence`, `conjecture`, `source-stated`); never elevate an unproved conjecture or finite check to a theorem.
  - Keep work completely disjoint from live peer investigations (`pbr-overlap-assembly`, `pbr-global-compatibility-and-assembly`, `second-reader-local-cyclic-orders`).

---

## Investigation Log

### Entry 1: Initialization and Structural Analysis Plan
- Claim acquired atomically; session verified.
- Next: Build a clean, fast, self-contained Python toolkit (`toolkit.py`) for exact BWT/GR local cycles, exact solver (`solve_profile_direct` / block-flow solver), gap-word analysis, and catalysis/Brunnian testing, then attack Q2 (Universal Catalysis + Quadratic/Superlinear Catalysis Spectrum) and Q1 ($k$-ary Brunnian obstructions + Borromean catalysis) mathematically and computationally.

### Entry 2: Discovery & Proof of Theorems 1–4 (Block Inflation, Universal Catalysis, Superlinear $\Theta(m^{3/2})$ Bound, Catalysis Phase Diagram)
- **Universal Block-Inflation (`block_inflate`):** Proved that for every $N \ge 2$, $\sigma \in \operatorname{GR}(\mathbf{n})$, and block $B_c = [L, R)$, subdividing the edge $\sigma^{-1}(z) \to z$ through $p$ (where $z = \min\{w \in B_c : \sigma(w) > w\}, p = z$, or else $z = R - 1, p = R$) produces $\hat{\sigma} \in \operatorname{GR}(\mathbf{n} + \mathbf{e}_c)$ preserving all $\pi_d$ ($d \neq c$), with exact left-inverse contraction. Verified exhaustively on 1,612 inflations across 9 Parikh vectors (V1). Consequence: catalysis at every cut $j$ is an upward ray $\{n_* \ge \kappa_j(\boldsymbol{\pi})\}$.
- **Universal Catalysis (`universal_catalyse`):** Proved every arbitrary $\boldsymbol{\pi} \in \mathcal{C}(\mathbf{n})$ ($k \ge 2$) is catalysable at every cut $j \in \{0, \dots, k\}$ with $\kappa_j(\boldsymbol{\pi}) \le \sum_{c<j} \operatorname{comaj}(\pi_c) + \sum_{c\ge j} \operatorname{maj}(\pi_c)$, and at the binary middle cut $\kappa_{\mathrm{mid}}(\pi_a, \pi_b) \le (\operatorname{comaj}(\pi_a) - |\operatorname{Des}(\pi_a)|) + (\operatorname{maj}(\pi_b) - |\operatorname{Des}(\pi_b)|)$ (achieving $2m-4$ on $(\mathrm{rev}_m, \mathrm{fwd}_m)$, within $1$ of optimal $2m-5$, and $\le 2m-2$ for all marginally realisable pairs on $(m, m)$). Verified on 979 instances (V2).
- **Superlinear Catalysis & $\Theta(m^{3/2})$ Scaling:** Proved the Shannon-Entropy Word-Budget Lemma $\log_2 M \le f(\beta,\alpha) + f(\beta,1) + f(\alpha,1)$ via binomial bound + perspective concavity of $f(x,y)$ + Jensen + geometric max-entropy. Applied to our explicit max-descent $m$-cycle family $\pi_m^{\max}$ ($|\operatorname{Des}| = m - 2$), this proves $\kappa_j(\pi_m^{\max}, \pi_b) = \Omega_\beta(m^{1 + 1/(\beta+1)})$ for all cuts $j \in \{0,1,2\}$ and all $\pi_b$, in particular $\Omega(m^{3/2})$ on balanced $(m, m)$. Constructed the matching one-$b$ gap-word upper bound `one_b_marginal_catalyse` achieving $n_c = \frac{2\sqrt{2}}{3} m^{3/2} + O(m)$ for any $\pi_a \in \mathrm{Cyc}(m)$ on $(m,m,n_c)$ across all 3 cuts. Verified in V3.
- **Multi-Letter & Two-Sided Catalysis Phase Diagram + Position Reversal:** Proved via Rank-Splitting Refinement $R_{\pi,\mathbf{n}}$ and zone-summed necessity that splitting a single catalyst zone into $d \ge 1$ letters leaves total thresholds for $(\mathrm{rev}_m, \mathrm{fwd}_m)$ invariant ($m-2$ one-sided outer, $2m-5$ middle), whereas placing one catalyst on *each* outer side ($x < a < b < z$) collapses the threshold to constant $2$ via $x^{n_x} b^{m_b} z^{n_z} a^{m_a}$ (explained by counting intact Lemma-0 extreme-block walls: $2 \to 2m-5$, $1 \to m-2$, $0 \to 2$). Refuted the heuristic that middle catalysis is always hardest: on $(5,5)$, self-dual pairs achieve $(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{mid}}, \kappa_{\mathrm{top}}) = (2,1,2)$ and $(4,2,4)$, and 14 marginally realisable pairs satisfy $\kappa_{\mathrm{mid}} = 1 < \min(\kappa_{\mathrm{bot}}, \kappa_{\mathrm{top}})$. Verified in V4.

### Entry 3: Discovery & Proof of Theorem 5 (Complete Simultaneous Strict $\mathrm{MC}_k \subsetneq \dots \subsetneq \mathrm{MC}_1$ Hierarchy & Compact Brunnian Witnesses)
- **Tight-hub exploratory probe:** Discovered compact tight-hub $k$-ary Brunnian obstructions on $(3^{k-1}, 2k)$ with $\pi_{k-1} = \pi_{2k}^{\max}$ at $k = 3$ ($(3,3,6)$, $N = 12$, 2 obstructions), $k = 4$ ($(3,3,3,8)$, $N = 17$, unique $(\mathrm{rev}_3, \mathrm{fwd}_3, \mathrm{fwd}_3, \pi_8^{\max})$), and $k = 5$ ($(3,3,3,3,10)$, $N = 22$, unique $(\mathrm{fwd}_3, \mathrm{fwd}_3, \mathrm{rev}_3, \mathrm{rev}_3, \pi_{10}^{\max})$); noted saturation at $k = 6$ ($(3^5, 12)$ realises all $32/32$ profiles), prompting a general algebraic mechanism.
- **Complete Simultaneous Strict Hierarchy for all $k \ge 3$:** Introduced the suffix-descent cycle family $\alpha_{n_0, s}$ ($T = \{n_0-s+1, \dots, n_0-1\}$) and proved the Key Suffix-Descent Lemma $\operatorname{cdes}(\alpha_{n_0, s}|_I) \ge |I \cap T| - 1$. Combined with Lemma 0 and Law 2 of PR #18, this certifies $\boldsymbol{\pi}^{(r)} = (\alpha_{n_0, s_r}, \mathrm{fwd}^{r-1}, \mathrm{rev}^{k-r}) \notin \mathrm{MC}_r(\mathbf{n}_k)$ on the single explicit vector $\mathbf{n}_k = (n_0, 4k-3, \dots, 4k-3, 2k)$ ($n_0 = (k-3)(4k-3)+2k+4$), while closed-form words $W^{(-0)}, W^{(-1)}, \dots, W^{(-(r-1))}$ witness $\boldsymbol{\pi}^{(r)} \in \mathrm{MC}_{r-1}(\mathbf{n}_k)$ simultaneously for every $r \in \{2, \dots, k\}$.
- **Borromean catalysis & compact Law-2 witness:** Verified exact $\kappa_j = 1$ at all 4 cuts $j \in \{0,1,2,3\}$ for the minimal $(3,5,3)$ Borromean obstruction (PR #16), and compact Law-2 4-ary Brunnian witness $(\mathrm{rev}_8, \mathrm{fwd}_4, \mathrm{fwd}_4, \mathrm{fwd}_4)$ on $(8,4,4,4)$ ($N = 20$). All 208 hierarchy words ($k = 3 \dots 10$) and compact witnesses passed V5 in `verify_all.py`.

### Entry 4: Finalization & Library Integration
- Wrote `library/laws/higher-order-marginal-compatibility-and-catalysis.md`, `library/constructions/universal-catalysis-and-brunnian-assembly.md`, `findings.tsv`, and the delta.
- All verification suites V1–V5 pass 100% in `results.txt`. Ready for `frontier.py check`, PR, and exact-head integration.

### Entry 5: Integration of orphaned PR #42 (7 December 2026, claude-code, hold session fa557eb7ddf8)
- **Lineage.** The producer hold was released on 6 December with PR #42 open at exact head `2cbb5663181df96dc53c539e14a040a6ce811f0f`, 28 commits behind master. The brief blocked it as "claim not on master": investigation ids are never cards in `frontier/claims/`, so an orphaned investigation PR has no `take-review` path. Remedy: re-acquired the released investigation hold through the ordinary `claim transformations-and-realisations --investigation higher-order-marginal-catalysis`, then merged `origin/master` (`c2c3809`) into the branch. The producer's commits are unchanged.
- **Re-run.** `verify_all.py` V1-V5 passes on the merged tree. `frontier.py check`: 0 errors, 0 warnings.
- **Correction.** The TOML `statement` of `library/laws/higher-order-marginal-compatibility-and-catalysis.md` gave Theorem 2's bound as `sum_{c<=j} comaj + sum_{c>j} maj`. Its own definition of the cut (line 43), Theorem 2 (line 102), the construction record, `findings.tsv`, `verify_all.py` and the delta all use `sum_{c<j} comaj + sum_{c>=j} maj`. The field now matches; nothing else in the records changed.
- **Integration-time checks** (`second_reading_checks.py`, output in `second_reading_checks.out`). These are finite checks of consequences, not a second reading of the proofs:
  - C1: exact κ_j never exceeds the corrected bound in 235 exhaustive (tuple, cut) cases on ten Parikh vectors up to (4,4) and (3,2,3). It never exceeds the earlier TOML variant either. No search exhausted its budget.
  - C2: exact (κ_bot, κ_mid, κ_top)(rev_m, fwd_m) = (m−2, 2m−5, m−2) for m = 3..7, as Theorem 4 states.
- **Standing unchanged:** `independently-proved`, unchecked by a second reader. Theorem 3's entropy lemma and Theorem 5's general-k argument were not re-derived here.
