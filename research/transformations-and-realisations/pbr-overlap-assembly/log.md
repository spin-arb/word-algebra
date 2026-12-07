# Investigation Log: Pairwise & Adjacent Binary Realisability in the Overlap Regime and Constructive Assembly

- **Claim ID:** `transformations-and-realisations--pbr-overlap-assembly`
- **Mechanism:** `local-cycles:pbr-adj-overlap-assembly-and-obstructions`
- **Base pin:** `1b89ba36319e2ee522431526b3626b495719ada2` (`origin/master`)
- **Draws on:**
  - `library/laws/local-cyclic-order-realisability.md@1b89ba36319e2ee522431526b3626b495719ada2` (PR #16)
  - `library/laws/ebwt-multi-necklace-first-return.md@1b89ba36319e2ee522431526b3626b495719ada2` (PR #17)
  - `library/laws/multi-letter-local-cyclic-compatibility.md@1b89ba36319e2ee522431526b3626b495719ada2` (PR #18)
  - `library/laws/multiletter-local-cycle-compatibility.md@1b89ba36319e2ee522431526b3626b495719ada2` (PR #21)

## Bounded Question

For an ordered alphabet $A = \{a_1 < \dots < a_k\}$ ($k \ge 3$) and Parikh vector $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$, let $\mathcal{L}_{\mathbf{n}} : \mathcal{N}_{\mathrm{prim}}(\mathbf{n}) \to \prod_{c=1}^k \mathrm{Cyc}(n_c)$ be the Gessel–Reutenauer / BWT local first-return cyclic-order map, with compatibility classes:
- $\text{Glob}(\mathbf{n}) = \operatorname{im}(\mathcal{L}_{\mathbf{n}})$;
- $\text{PW-bin}(\mathbf{n})$ (PBR): every pair $c < d$ satisfies $(\pi_c, \pi_d) \in \operatorname{im}(\mathcal{L}_{(n_c, n_d)})$;
- $\text{Adj-bin}(\mathbf{n})$: every adjacent pair $c, c+1$ satisfies $(\pi_c, \pi_{c+1}) \in \operatorname{im}(\mathcal{L}_{(n_c, n_{c+1})})$ (with unique binary run counts $m_c$);
- $\text{PMC}(\mathbf{n})$: every pair $c < d$ appears as a 2-block marginal of some global realisation in $\operatorname{GR}(\mathbf{n})$.

By PR #21 Theorem 6 (Chain Splice), $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ whenever the exact splice balance $m_{c-1} + m_c = n_c$ holds for all interior blocks $c \in \{2, \dots, k-1\}$, while Theorem 3 shows $m_{c-1} + m_c \ge n_c$ always holds on $\text{Adj-bin}$. Conjecture 8 of PR #21 (and the open conjecture of PR #18) asks whether $\text{PW-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ and whether $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ hold in the **overlap regime** $\delta_c := m_{c-1} + m_c - n_c > 0$.

Our bounded questions are:
1. **$\text{Adj-bin} \subseteq \text{Glob}$ vs $\text{PW-bin} \subseteq \text{Glob}$:** Does $\text{Adj-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ hold universally in the overlap regime, or does it fail (and if so, what is a sharp counterexample and structural obstruction)? Does $\text{PW-bin}(\mathbf{n}) \subseteq \text{Glob}(\mathbf{n})$ hold universally — via a structural constructive assembly theorem — or fail via an explicit counterexample?
2. **Constructive overlap assembly & transition-matrix geometry:** When $\delta_c = m_{c-1} + m_c - n_c > 0$, how can binary realisations $(\Phi_{c,d})$ be assembled into a global block-monotone cycle $\Phi \in \operatorname{GR}(\mathbf{n})$ (e.g., via overlap splicing, direct $a \leftrightarrow c$ routing of size $\delta_b$, transition-matrix surgery, or eBWT cycle-merging)? For which overlap regimes / subclasses does an explicit polynomial-time ($O(n)$ or $O(n^2)$) constructive assembly succeed unconditionally?
3. **Higher-order compatibility hierarchy & obstructions:** How do $\text{PW-bin}$, $\text{Adj-bin}$, $(k-1)$-wise realisability (for $k \ge 4$), $\text{Glob-sub}$, $\text{Glob-mono}$, and $\text{PMC}$ separate, and what structural laws govern realisability and fibre structure (including transition-matrix constraints and multi-letter catalysis)?

## Frozen Rules, Effort Budget, and Proof Obligations

- **Finite effort budget:** All computational explorations are bounded to targeted, hypothesis-driven exact checks (at most a few seconds per experiment, < 5 minutes total compute), prioritising structural analysis, direct transition-matrix / constraint-propagation search, and analytic proof or sharp counterexample construction over blind enumeration.
- **Accuracy and proof obligations:**
  - Every claimed theorem or constructive assembly must have a complete, self-contained mathematical proof checking: (a) bijectivity, (b) block-monotonicity, (c) single-cyclicity (or explicit eBWT merge to single-cyclicity via PR #17 Theorem L4), (d) exact recovery of all prescribed local first-return cycles $\pi_1, \dots, \pi_k$, and (e) boundary cases ($n_c = 1$, $\delta = 0$, extremal vs interior blocks).
  - Every claimed counterexample must be certified both by exact executable verification (independent solver + exhaustive transition-matrix / BWT-$L$ check proving fibre $= \emptyset$) AND by a human-readable structural impossibility proof where feasible.
  - Existing PR #16, #17, #18, #21 proofs are read critically where used; their current standing is retained unless a genuine error is discovered and independently certified.
  - All executable checks live in this directory and must run deterministically and pass cleanly via `verify_all.py`.

## Attempts and Notes

*(Append-only log below.)*

### Attempt 1: Testing `Adj-bin` against the middle-catalysis threshold `(rev_m, pi_b, fwd_m)`
- **Hypothesis:** Since $(\mathrm{rev}_m, \mathrm{fwd}_m)$ requires $n_b \ge 2m - 5$ to be globally realisable (PR #18 Law 3 / PR #21 Theorem 5), whereas $m_{ab} = m - 1$ only needs $n_b \ge m - 1$, perhaps $(\mathrm{rev}_m, \pi_b, \mathrm{fwd}_m)$ gives an immediate `Adj-bin` counterexample for $m - 1 \le n_b < 2m - 5$.
- **Outcome (negative / informative):** For $m = 4..14$, no $\pi_b$ exists at all making $(\mathrm{rev}_m, \pi_b, \mathrm{fwd}_m) \in \text{Adj-bin}(m, n_b, m)$ for any $n_b < 3m$. Reason: $\operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b) = n_b |\operatorname{Des}(\pi_b)|$ plus the exit-pattern constraints (C1)/(C2) severely constrain $\pi_b$.

### Attempt 2: Exact scan of `Adj-bin` and `PW-bin` across ternary and quaternary Parikh vectors
- **Method:** Enumerate binary primitive necklaces for $(n_a, n_b)$ and $(n_b, n_c)$, join on $\pi_b$, filter by `binary_solve(na, nc, pa, pc)`, and check global realisability in the overlap regime $\delta > 0$.
- **Discovery 1 (Refutation of $\text{Adj-bin} \subseteq \text{Glob}$):** Found immediate counterexamples to $\text{Adj-bin} \subseteq \text{Glob}$ at $(7, 6, 7)$ ($\delta = 1$) and $(8, 5, 8)$ ($\delta = 4$). Systematic exhaustive scan for $N \le 19$ pinpointed exact minimal length **$N = 18$** on $(5, 6, 7)$ (and dual $(7, 6, 5)$) with two counterexamples, both at $\delta = 1$ with double descent $\operatorname{Des}(\pi_b) = \{1, 2\}$:
  - Ex. 1: $\pi_a = (2, 4, 1, 0, 3)$, $\pi_b = (1, 5, 3, 0, 2, 4)$, $\pi_c = (6, 2, 4, 5, 0, 1, 3)$.
  - Ex. 2: $\pi_a = (2, 4, 3, 1, 0)$, $\pi_b = (2, 5, 4, 0, 1, 3)$, $\pi_c = (3, 6, 4, 5, 0, 1, 2)$.
  Both also lie in $\text{PMC}(5, 6, 7)$, separating $\text{Adj-bin} \cap \text{PMC}$ from $\text{Glob}$.
- **Discovery 2 (Single-descent `Adj-bin` counterexample at $N = 19$):** On $(6, 5, 8)$, $\pi_a = (3, 5, 0, 1, 2, 4)$, $\pi_b = (1, 4, 0, 2, 3)$ ($|\operatorname{Des}(\pi_b)| = 1$), $\pi_c = (1, 4, 5, 6, 7, 0, 2, 3)$ also lies in $\text{Adj-bin} \cap \text{PMC} \setminus \text{Glob}$.
- **Observation on `PW-bin`:** Zero counterexamples across all ternary vectors checked up to $N = 30$ and quaternary vectors up to $N = 24$.

### Attempt 3: Transition-matrix geometry of overlap realisations and the Two-Way Split Overlap Splice
- **Observation:** Analysing realising transition matrices $M$ for overlap $\text{PW-bin}$ triples showed $M_{bb} = 0$, $M_{aa} = n_a - m_{ab}$, $M_{cc} = n_c - m_{bc}$, and the flow identity $M_{ac} + M_{ca} = \delta + M_{bb} = \delta$ (not $M_{ac} = M_{ca} = \delta$).
- **Theorem 1 (proved):** Splitting the overlap $M = [n_b - m_{bc}, m_{ab})$ at a cut $s \in [n_b - m_{bc}, m_{ab}]$ into $M_1$ (routed $a \to c$, size $\delta_1$) and $M_2$ (routed $c \to a$, size $\delta_2$) gives an explicit $O(N)$ block-monotone $N$-cycle $\Phi(s)$ whenever the Split-Separation Conditions hold ($\pi_b$ increasing on $M_1, M_2$; $\max\pi_b(P \sqcup M_2) < \min\pi_b(M_1)$; $\max\pi_b(M_2) < \min\pi_b(M_1 \sqcup Q)$), recovering literally $\Phi_{ab}$ and $\Phi_{bc}$ under block contraction. Special cases: $\delta = 0$ recovers Chain Splice; endpoints $s = m_{ab}, n_b - m_{bc}$ give Forward/Backward One-Way Overlap Splices; small-block Corollary 1b proves $\text{Adj-bin} \subseteq \text{Glob}$ unconditionally whenever $\min(n_a, n_c) \le 2$ or $n_b \le 3$.

### Attempt 4: Structural proofs of $\text{PW-bin} \subseteq \text{Glob}$ for $\delta = 1$ and for all single-descent / middle-dominant regimes
- **Theorem 2 ($\delta = 1$):** At $\delta = 1$ ($y^* = m_{ab} - 1 = n_b - m_{bc}$), $\Phi_{\mathrm{fwd}}$ and $\Phi_{\mathrm{bwd}}$ fail simultaneously iff $\{y^* - 1, y^*\} \subseteq \operatorname{Des}(\pi_b)$ (double descent). Lemma 2a proves via (C1)/(C2) and Lemma 0 that $\text{PW-bin}$ forbids this double descent (for $m_{ab} < m_{bc}$ via the last entry of $\tau_a(\pi_a, m_{ac})$ vs $\tau_b^{\mathrm{up}}(\pi_b, m_{bc})$; for $m_{ab} = m_{bc}$ via a forced 2-cycle $(0, m)$ or $(m-2, 2m-2)$ in $\pi_b$; for $m_{ab} > m_{bc}$ by duality). Hence $\text{PW-bin}_{\delta \le 1} \subseteq \text{Glob}$ unconditionally.
- **Theorem 3 (Single-Descent & Middle-Dominant):** When $\operatorname{Des}(\pi_b) = \{d\}$ with $n_b - m_{bc} \le d \le m_{ab} - 2$, Two-Way Split at $s = d + 1$ succeeds iff $\pi_b(m_{ab} - 1) < \pi_b(n_b - m_{bc})$. Lemma 3a proves $\pi_b(m_{ab} - 1) > \pi_b(n_b - m_{bc})$ is impossible in $\text{PW-bin}$ (for $m_{ab} = m_{bc}$ via the index of $0$ in $\tau_b^{\mathrm{down}}$ vs $\pi_b|_{[n_b - m, n_b)}$; for $m_{ab} < m_{bc}$ via the $(u + 1)$-th largest subset bound $\pi_a(a_0) \ge \tau_a(e_{n_b - m_{bc}}) = (n_a - m_{ab}) + R$ contradicting the preimage count on $[n_b - m_{bc}, n_b)$; for $m_{ab} > m_{bc}$ by duality). Combined with $n_b |\operatorname{Des}(\pi_b)| = \operatorname{maj}(\pi_b) + \operatorname{comaj}(\pi_b) \le n_a + n_c$, this proves $\text{PW-bin} \subseteq \text{Glob}$ unconditionally for all $|\operatorname{Des}(\pi_b)| \le 1$ and all $n_b > (n_a + n_c)/2$.

### Attempt 5: Prefix/Suffix Subdivision of $\Phi_{ac}$ and extended audit
- **Theorem 4 (proved):** Inspecting multi-descent $\text{PW-bin}$ triples where Two-Way Split did not apply revealed an exact $O(N)$ Prefix Subdivision $\Phi_{\mathrm{pre}}$ ($m_{ac} \le n_b \le n_c$) and Suffix Subdivision $\Phi_{\mathrm{suf}}$ ($m_{ac} \le n_b \le n_a$) of $\Phi_{ac}$, realising $(\pi_a, \pi_c|_{[0, n_b)}, \pi_c)$ and $(\pi_a, \pi_a|_{[n_a - n_b, n_a)}, \pi_c)$ while recovering $\Phi_{ac}$ identically on $B_a \cup B_c$.
- **Verification (`verify_all.py` V1–V9, `results.txt`):** All 9 checks passed deterministically in 5.89s: 1,557 Two-Way Split cuts, 313 $\delta = 1$ $\text{PW-bin}$ triples, 1,950 middle-dominant + 2,141 extra single-descent $\text{PW-bin}$ triples, 1,836 Prefix/Suffix Subdivision instances, exhaustive $N \le 18$ $\text{Adj-bin}$ minimality (2,049 triples $N \le 17$ with 0 failures; exactly 2 failures on $(5,6,7)$ at $N = 18$), dual independent empty-fibre certification + PMC witnesses for Ex. 1–3, and extended audit across 7,928 large ternary $\text{PW-bin}$ triples up to $N = 30$ (7,866/7,928 = 99.22% solved in $O(N)$ without backtracking; 62/62 remaining triples globally realisable) and 271 quaternary $\text{PW-bin}$ quadruples up to $N = 24$ (0 failures).
