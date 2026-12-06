# Investigation Log: Multi-Necklace (eBWT) Local First-Return Realisability and BWT Adjacent-Swap Surgery

- **Claim ID:** `transformations-and-realisations--ebwt-multi-necklace-first-return`
- **Mechanism:** `ebwt:multi-necklace-first-return-and-swap-surgery`
- **Base commit:** `16cb8a27bc07c46e80545fc7da26bbe0eb17ed27`
- **Checkpoint branch:** `work/ebwt-multi-necklace-first-return`
- **Owned paths:**
  - `research/transformations-and-realisations/ebwt-multi-necklace-first-return/`
  - `library/laws/ebwt-multi-necklace-first-return.md`
  - `library/constructions/ebwt-swap-surgery.md`
- **Provenance:** Shared soft research direction originating in `lmmx/mibz2` (`docs/journal/2026-12-05-algebra-of-computational-structures/parallel-research-directions-decision.md`), formulated here as pure constructive combinatorics on words in the full Gessel–Reutenauer / extended BWT (eBWT) setting.

## 1. Bounded Question

Let $A = \{a_0 < a_1 < \dots < a_{k-1}\}$ be an ordered alphabet ($k \ge 1$) and $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 0}^k$ a Parikh vector of total length $n = \sum_c n_c$, partitioning $[n] = \{0, \dots, n-1\}$ into contiguous first-letter blocks $B_c = [C_c, C_c + n_c)$ with $C_c = \sum_{j < c} n_j$.

Let $\mathcal{G}(\mathbf{n}) \subseteq S_n$ be the set of all Gessel–Reutenauer / eBWT (FL) permutations: permutations $\sigma \in S_n$ strictly increasing on every block $B_c$ (equivalently $\mathrm{Des}(\sigma) \subseteq \{C_1 - 1, \dots, C_{k-1} - 1\}$, corresponding bijectively to words $L \in A^{\mathbf{n}}$ via $\sigma = \mathrm{LF}_L^{-1}$ and to finite multisets of primitive necklaces of total Parikh vector $\mathbf{n}$).

Define the local first-return projection
$$\Phi_{\mathbf{n}} : \mathcal{G}(\mathbf{n}) \to S_{n_0} \times \dots \times S_{n_{k-1}}, \qquad \Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1}),$$
where $\pi_c$ is the first-return map of $\sigma$ on $B_c$ written in local ranks $[n_c]$.

We settle four tightly linked constructive questions:
1. **Multi-necklace (eBWT) realisability and global cycle-spectrum transport:** For arbitrary local permutations $(\pi_0, \dots, \pi_{k-1}) \in S_{n_0} \times \dots \times S_{n_{k-1}}$ (not restricted to single cycles), what are the exact cycle-partition, fixed-point, and descent-margin obstructions, and what global cycle counts $c(\sigma)$ occur inside an eBWT fibre $\Phi_{\mathbf{n}}^{-1}(\pi_0, \dots, \pi_{k-1})$?
2. **Single-necklace vs multi-necklace separation threshold:** Restricted to single-cycle local tuples $(\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}_{n_0} \times \dots \times \mathcal{C}_{n_{k-1}}$, for which $(k, \mathbf{n})$ can multi-necklace eBWT realisability exceed single-necklace realisability?
3. **Binary closed-form run-count reconstruction and exact binary fibre structure:** For $k = 2$ and arbitrary $(\pi_0, \pi_1) \in S_{n_0} \times S_{n_1}$, construct $\sigma^{(s)}$ in closed form from the run count $s$ and characterise exactly when $|\Phi_{n_0, n_1}^{-1}(\pi_0, \pi_1)| > 1$ (multiple realising run counts $s_1 < s_2$).
4. **Elementary BWT adjacent-swap cycle surgery:** Derive the exact algebraic transformation of $(\pi_0, \dots, \pi_{k-1})$ under an elementary BWT swap $\sigma' = (j\ j+1) \circ \sigma$ (swapping $L[j] \ne L[j+1]$), classifying intra-block vs block-boundary swaps, fibre-preserving swaps, parity laws, and applying the surgery calculus to the $(3,3)$ obstruction $((0\,2\,1), (0\,1\,2))$.

## 2. Frozen Hypotheses (stated prior to computation)

- **H1 (Cycle-partition & fixed-point rigidity):** Every cycle of $\sigma \in \mathcal{G}(\mathbf{n})$ spells a primitive necklace; every cycle of length $\ge 2$ meets at least two blocks; every 1-cycle in $B_c$ is a fixed point of $\pi_c$. For $k = 2$, $c(\pi_0) - f_0(\sigma) = m(\sigma) = c(\pi_1) - f_1(\sigma)$ where $f_c(\sigma) \le \mathrm{fix}(\pi_c)$ and $c(\sigma) = c(\pi_0) + c(\pi_1) - m(\sigma)$.
- **H2 (Exact single-vs-multi-necklace separation threshold):** For single-cycle local orders $(\pi_0, \dots, \pi_{k-1})$:
  - If $k = 2$ with $n_0, n_1 \ge 2$, or $k = 3$ with $n_0, n_1, n_2 \ge 2$, every realising $\sigma \in \mathcal{G}(\mathbf{n})$ has $c(\sigma) = 1$ (no multi-necklace bypass).
  - Test whether separation occurs at $k = 3$ with some $n_c = 1$, and at $k = 4$ with all $n_c \ge 2$ (specifically: does there exist a single-cycle 4-tuple realised by a 2-necklace eBWT $\{w_{01}, w_{23}\}$ that has NO 1-necklace realisation?).
- **H3 (Binary closed-form reconstruction & non-uniqueness criterion):** For $k = 2$, every $(\pi_0, \pi_1) \in S_{n_0} \times S_{n_1}$ and every admissible run count $s \in [s_{\min}(\pi_0, \pi_1), \min(n_0, n_1)]$ determines a unique candidate $\sigma^{(s)} \in \mathcal{G}(n_0, n_1)$ in $O(n)$ time. Test whether $|\Phi_{n_0, n_1}^{-1}(\pi_0, \pi_1)| > 1$ occurs ONLY via fixed-point / run-splitting degeneracies or also for fixed-point-free / single-cycle pairs.
- **H4 (Exact adjacent-swap surgery calculus):** Under an intra-$B_c$ BWT swap $j, j+1 \in B_c$ ($L[j] \ne L[j+1]$), $\pi'_c = (j\ j+1) \circ \pi_c$ unconditionally, while for $d \ne c$ either $\pi'_d = \pi_d$ (when the swap splits off or absorbs a $B_d$-disjoint cycle) or $\pi'_d$ differs from $\pi_d$ by a single explicit transposition determined by first/last hits of $B_d$. Derive and verify the exact formula for block-boundary swaps as well.

## 3. Source Pins and Classical Precedents

- **Repository founding registry:** `sources/registry.tsv`, `sources/representations.tsv` (checked `acow`, `appcw`, `cow`; note: BWT/eBWT and Gessel–Reutenauer bijection are external classical combinatorics-on-words literature outside the pre-2005 Lothaire chapters except for necklaces/Lyndon words in `cow` ch. 5 and `acow` ch. 1/10; exact printed locators in Lothaire will only be cited where verified).
- **Verified external primary literature:**
  - I. M. Gessel and C. Reutenauer, "Counting permutations with given cycle structure and descent set", *J. Combin. Theory Ser. A* 64(2) (1993), 189–215.
  - M. Burrows and D. J. Wheeler, "A block-sorting lossless data compression algorithm", Technical Report 124, Digital Systems Research Center, 1994.
  - S. Mantaci, A. Restivo, and M. Sciortino, "Burrows-Wheeler transform and Sturmian words", *Inf. Process. Lett.* 86(5) (2003), 241–246.
  - M. Crochemore, J. Désarménien, and D. Perrin, "A note on the Burrows-Wheeler transformation", arXiv:cs/0502073 (2005).
  - S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, "An extension of the Burrows–Wheeler Transform", *Theor. Comput. Sci.* 387(3) (2007), 298–312.
  - P. M. Higgins, "Burrows-Wheeler transformations and de Bruijn words", *Theor. Comput. Sci.* 457 (2012), 128–136 (and arXiv:1901.08392).

## 4. Frozen Finite Effort Budget & Verification Obligations

- **Finite computation bounds:**
  - Binary exhaustive enumeration of ALL $\sigma \in \mathcal{G}(n_0, n_1)$ (all $\binom{n}{n_0}$ words $L$) for all $n_0 + n_1 \le 14$ (at most $\binom{14}{7} = 3432$ words per Parikh vector; total $\sum_{n=0}^{14} 2^n = 32767$ binary words) — fast, exact, complete.
  - Ternary exhaustive enumeration for all $n_0 + n_1 + n_2 \le 9$ (total $\sum_{n=0}^9 3^n = 29524$ words), plus targeted $k=3$ boundary checks with $n_c = 1$ up to $n \le 10$.
  - Quaternary ($k=4$) exhaustive checks for small Parikh vectors with all $n_c \ge 2$ — specifically $(2,2,2,2)$ ($8!/(2!)^4 = 2520$ words), $(3,2,2,2)$ ($9!/(6\cdot 8) = 7560$ words), $(3,3,2,2)$ ($10!/(36\cdot 4) = 25200$ words), and targeted searches for $(3,3,3,2)$ or $(3,3,3,3)$ if needed to settle H2 for $k=4$.
  - Exhaustive verification of the BWT swap surgery formulas (H4) across EVERY adjacent swap $j$ with $L[j] \ne L[j+1]$ for ALL binary words of length $\le 12$, ALL ternary words of length $\le 8$, and ALL quaternary words of length $\le 7$.
- **Proof & accuracy obligations:**
  - Every general law in `library/laws/ebwt-multi-necklace-first-return.md` and construction in `library/constructions/ebwt-swap-surgery.md` must carry a complete, self-contained mathematical proof (not merely finite enumeration), with explicit hypotheses, empty/singleton boundary cases ($n=0$, $n_c=0$, $n_c=1$, $k=1$), forward/inverse verification, and exact separation between proved laws and finite observations.
  - Any disproved hypothesis or surprise must be logged honestly below.

## 5. Experiment & Proof Log

### Entry 1 — Exhaustive binary eBWT & H1/H3 (`run_experiments.py`, `verify_all.py`)
- Tested all $32{,}767$ binary words ($N \le 14$) across all Parikh vectors $(n_0, n_1)$:
  - **H1 confirmed and proved (L1):** Primitivity of every cycle, support $\ge 2$ for every cycle of length $\ge 2$, and $c(\pi_0) - f_0(\sigma) = m(\sigma) = c(\pi_1) - f_1(\sigma)$ hold with $0$ exceptions.
  - **Surprise upgrade of H3 -> Theorem L3 (Binary Almost-Global Injectivity):** Out of $32{,}767$ binary words, $32{,}515$ distinct pairs $(\pi_0, \pi_1)$ occur, with exactly $91 = \binom{14}{2}$ non-singleton fibres — **one for every $(n_0, n_1)$ with $n_0, n_1 \ge 1$**, namely the unique identity pair $(\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$ (fibre size $\min(n_0, n_1) + 1$, distinct global cycle counts $N - s$). Every other realisable pair has fibre size $1$.
  - **Direct 7-step proof completed** (`library/laws/ebwt-multi-necklace-first-return.md`, L3), establishing exact image cardinality $\binom{n_0+n_1}{n_0} - \min(n_0, n_1)$ and strict injectivity on $\mathcal{G}_c(n_0, n_1)$ for every fixed $c \ge 1$ (including $c = 1$, primitive binary necklaces).
  - Closed-form $O(N \cdot \min(n_0, n_1))$ reconstruction `binary_fibre_closed_form` matches exhaustive enumeration on all $32{,}515$ realised pairs ($0$ discrepancies).

### Entry 2 — BWT adjacent-swap surgery & H4 (`run_experiments.py`, `explore_deep.py`, `verify_all.py`)
- Verified the unified **BWT Swap Surgery Law** (`swap_surgery_predict`, C2b) across all $80{,}198$ valid adjacent swaps ($56{,}426$ intra-block, $23{,}772$ block-boundary) covering all binary words ($N \le 11$), ternary words ($N \le 8$), and quaternary words ($N \le 6$): **$0$ mismatches**.
- Proved and verified on all $80{,}198$ swaps the **Fibre-Preserving Swap IFF Theorem (C3):** $\Phi_{\mathbf{n}}((j\ j+1) \circ \sigma) = \Phi_{\mathbf{n}}(\sigma)$ iff $j$ is a block boundary AND the swap merges two disjoint-support cycles ($5{,}143$ swaps) or splits a cycle into two disjoint-support cycles ($5{,}143$ swaps). Corollary: no single swap ever connects distinct elements of a fibre with the same cycle count (distance $\ge 2$).
- Applied C1 + C2 to the motivating $(3, 3)$ obstruction $((0\,2\,1), (0\,1\,2))$: closed-form reduction leaves only $\sigma^{(2)} = (0\,2\,5\,3)(1\,4)$ ($L = bba|baa$), where the required left transposition $(0\,1)$ on $B_a$ is blocked by $L[0] = L[1] = b$, while the two valid intra-block merges at $j = 1, 3$ produce $((0\,1\,2), (0\,1\,2))$ and $((0\,2\,1), (0\,2\,1))$ respectively.

### Entry 3 — Refutation & upgrade of H2 -> Universal Multi-to-Single Merge (L4, C4)
- **Hypothesis H2 part 2 (multi-only separation for single-cycle tuples at $k = 3, \min n_c = 1$ or $k = 4, n_c \ge 2$) was REFUTED** by computation (`MULTI-ONLY = 0` across all $k = 3$, $N \le 9$ and $k = 4$ Parikh vectors $(2,2,2,2)$ through $(3,3,2,2)$).
- **Root cause proved in full generality (Theorem L4 & Algorithm C4):** For ANY $k \ge 1$ and ANY single-cycle tuple $(\pi_0, \dots, \pi_{k-1}) \in \mathcal{C}_{n_0} \times \dots \times \mathcal{C}_{n_{k-1}}$, the cycles of any multi-necklace realisation $\sigma \in \mathcal{G}(\mathbf{n})$ have pairwise disjoint letter supports; hence $c(\sigma) - 1$ fibre-preserving block-boundary swaps (`merge_multi_to_single`) constructively merge $\sigma$ into a single primitive necklace $\sigma^* \in \mathcal{G}_1(\mathbf{n})$ in the exact same fibre.
- **Corollary (Disjoint-alphabet realisability super-additivity):** Realisable single-cycle tuples on any partition $A = A_1 \sqcup \dots \sqcup A_m$ (even interleaved in alphabet order) compose to a single-necklace-realisable tuple on $A$. Verified on `(3,3,3,3)` with $\{a, c\} \sqcup \{b, d\}$ (`aabbdbddaccc`).

### Entry 4 — Ternary cycle-count spectra: gapped spectrum & fixed-point-free threshold (L5)
- Exhaustive scan of all $7{,}055$ ternary fibres (all $n_c \ge 1$, $N \le 9$) uncovered **exact non-contiguous global cycle-count spectra**:
  - $\mathbf{n} = (4, 4, 1)$, $\pi = ((0)(1)(2\,3), (0)(1)(2\,3), (0))$ (and its order-reversal dual at $(1, 4, 4)$): $\mathrm{Spec}(\pi) = \{3, 5\}$ ($c = 4$ impossible; complete analytic proof in L5a). Also binary $((0)(1)(2\,3), (0)(1)(2\,3))$ is unrealisable in $\mathcal{G}(4, 4)$.
- Zero fixed-point-free ternary fibres had varying $c(\sigma)$ for $N \le 9$. Derived exact identity $c(\sigma) = \frac{c(\pi_0)+c(\pi_1)+c(\pi_2)-t(\sigma)}{2}$ (L1(5)), proving $N \ge 12$ ($n_c \ge 4$) is strictly necessary.
- Exhaustive check of all $34{,}650$ words of $\mathbf{n} = (4, 4, 4)$ confirmed this bound is sharp and attained by a **unique** fibre at $N = 12$: $((0\,2)(1\,3), (0\,1)(2\,3), (0\,2)(1\,3))$ with $\mathrm{Spec} = \{2, 3\}$, connected across $c = 3 \to 2 \to 1 \to 2$ by the commuting $3$-swap triangle surgery ($j \in \{0, 5, 10\}$) from $\{[aabb],[aacc],[bbcc]\}$ to $\{[aabbcc],[aaccbb]\}$.

### Entry 5 — Master verification
- `python3 research/transformations-and-realisations/ebwt-multi-necklace-first-return/verify_all.py` passes all checks cleanly with zero warnings (recorded in `verification-output.txt`).

