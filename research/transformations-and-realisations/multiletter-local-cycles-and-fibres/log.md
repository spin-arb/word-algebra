# Investigation Log: Multi-letter Local Cyclic Orders, Compatibility, and Fibre Structure

- **Investigation ID:** `transformations-and-realisations--multiletter-local-cycles-and-fibres`
- **Mechanism:** `bwt:multiletter-local-cycle-compatibility-and-fibres`
- **Owned paths:**
  - `research/transformations-and-realisations/multiletter-local-cycles-and-fibres/`
  - `library/laws/multiletter-local-cycle-compatibility.md`
  - `library/constructions/local-cycle-fibre-enumeration.md`
- **Checkpoint branch:** `origin/work/multiletter-local-cycles-and-fibres`
- **Base commit:** `16cb8a27bc07c46e80545fc7da26bbe0eb17ed27`
- **Provenance note:** Soft preference originating from `lmmx/mibz2` (`docs/journal/2026-12-05-algebra-of-computational-structures/parallel-research-directions-decision.md`), pursued purely as constructive combinatorics on words (no decoder obligation).

## Frozen Question, Hypotheses, and Stop Test

### Bounded question
Let $A = \{a_1 < \dots < a_k\}$ be a totally ordered alphabet and $\mathbf{n} = (n_1, \dots, n_k) \in \mathbb{Z}_{\ge 1}^k$ with $n = \sum_c n_c$. A primitive necklace $[w]$ of Parikh vector $\mathbf{n}$ corresponds via the Burrows–Wheeler / Gessel–Reutenauer forward shift permutation $\Phi \in S_n$ to a single $n$-cycle strictly increasing on each first-letter block $B_c = [s_c, s_c + n_c)$. Its restriction to cyclic first-return order on each block gives a tuple of local $n_c$-cycles $\mathcal{L}_{\mathbf{n}}([w]) = (\pi_1, \dots, \pi_k) \in \mathcal{C}(\mathbf{n}) = \prod_{c=1}^k \mathrm{Cyc}(n_c)$.

We investigate four tightly coupled questions:
1. **Fibre structure and exact counting of $\mathcal{L}_{\mathbf{n}}$:** When is $\mathcal{L}_{\mathbf{n}}$ injective vs non-injective? What exact invariants (e.g., run count $m$ in the binary case, block-transition matrix $M$ in the $k$-ary case) parametrise a fibre $\mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})$? What exact counts of $|\mathcal{N}_{\mathrm{prim}}(\mathbf{n})|$, $|\operatorname{im}(\mathcal{L}_{\mathbf{n}})|$, and fibre-size distributions hold for small binary and multi-letter Parikh vectors?
2. **Pairwise binary compatibility vs global $k$-letter realisability ($k \ge 3$):**
   - *Sufficiency:* Does pairwise binary realisability — $(\pi_c, \pi_d) \in \operatorname{im}(\mathcal{L}_{(n_c, n_d)})$ for all $1 \le c < d \le k$ — imply global realisability $\boldsymbol{\pi} \in \operatorname{im}(\mathcal{L}_{\mathbf{n}})$?
   - *Necessity / auxiliary-letter catalysis:* Does global realisability $\boldsymbol{\pi} \in \operatorname{im}(\mathcal{L}_{\mathbf{n}})$ imply pairwise binary realisability of every pair $(\pi_c, \pi_d)$? In particular, can adjoining a third letter $c$ (at position $c < a < b$, $a < c < b$, or $a < b < c$) realise the motivating binary-impossible pair $(\pi_a, \pi_b) = ((0\,2\,1), (0\,1\,2))$ at $n_a = n_b = 3$?
   - *Induced two-block first-return vs subword erasure:* When does the induced first-return map $\Phi_{c,d}$ on $B_c \cup B_d$ remain block-monotone?
3. **Exact constructive algorithms:** Reference algorithms for (a) computing $\mathcal{L}_{\mathbf{n}}([w])$ and reconstructing $[w]$ from $\Phi$, (b) binary exact realisability & full fibre reconstruction via the run-count parameter $m$ (without enumerating all necklaces), and (c) multi-letter fibre enumeration / realisability decision via block-transition matrices and constrained backtracking.
4. **Classical precedents:** Check classical literature (Gessel–Reutenauer 1993, Burrows–Wheeler 1994, Mantaci–Restivo–Rosone–Sciortino 2003/2007, Lothaire trilogy, Sturmian/Christoffel BWT, Eulerian/grassmannian cycle gluing) before claiming novelty.

### Initial hypotheses (to be tested, refined, or refuted)
- **H1 (Binary fibre rigidity):** For $k = 2$, fixing the run count $m \in \{1, \dots, \min(n_a, n_b)\}$ and the pair $(\pi_a, \pi_b)$ uniquely determines the global permutation $\Phi$, because $S_{aa} = \{0, \dots, n_a - m - 1\}$ determines $T_{aa} = \pi_a(S_{aa})$ and $S_{bb} = \{m, \dots, n_b - 1\}$ determines $T_{bb} = \pi_b(S_{bb})$, fixing the four order-preserving block maps. Hence $|\mathcal{L}_{(n_a, n_b)}^{-1}(\pi_a, \pi_b)| \le \min(n_a, n_b)$ (and possibly strictly smaller or even $>1$ for some pairs).
- **H2 (Failure of necessity / catalysis by a third letter):** In a $k \ge 3$ alphabet, the induced first-return map $\Phi_{a,b}$ on $B_a \cup B_b$ need not be block-monotone because routes through a third block $B_c$ can reorder transitions; hence a binary-impossible pair such as $((0\,2\,1), (0\,1\,2))$ may become globally realisable once a third letter is added.
- **H3 (Failure of sufficiency):** Pairwise binary realisability does not in general guarantee global $k$-letter realisability, or if it fails at some minimal ternary Parikh vector, there is a structural obstruction mediated by incompatible block-monotone run/prefix constraints.
- **H4 (Non-trivial fibres):** For sufficiently large binary or ternary Parikh vectors, $|\mathcal{L}_{\mathbf{n}}^{-1}(\boldsymbol{\pi})| > 1$ occurs, showing $\mathcal{L}_{\mathbf{n}}$ forgets information (such as run count $m$ in binary or inter-block transition counts/interleavings for $k \ge 3$).

### Source pins and precedents to check
- `sources/registry.tsv`: `cow` (Lothaire 1983/1997), `acow` (Lothaire 2002; `acow-ms`), `appcw` (Lothaire 2005; `appcw-ms`).
- External classical literature to verify via web search (recording exact bibliographic locators, never inventing page/theorem numbers):
  - I. M. Gessel and C. Reutenauer (1993), *Counting permutations with given cycle structure and descent set*, J. Combin. Theory Ser. A 64(2), 189–215.
  - M. Burrows and D. J. Wheeler (1994), *A block-sorting lossless data compression algorithm*, DEC SRC Research Report 124.
  - S. Mantaci, A. Restivo, M. Sciortino (2003), *Burrows–Wheeler transform and Sturmian words*, Inform. Process. Lett. 86(5), 241–246.
  - S. Mantaci, A. Restivo, G. Rosone, M. Sciortino (2007), *An extension of the Burrows–Wheeler transform*, Theor. Comput. Sci. 387(3), 298–312.
  - M. Crochemore, J. Désarménien, D. Perrin (2005), *A note on the Burrows–Wheeler transformation*, Theor. Comput. Sci. 332(1–3), 567–572.

### Frozen completeness, accuracy, and finite effort budget
- **Proof obligations:**
  - Every universal claim (e.g., Gessel–Reutenauer bijection on primitive necklaces, binary run-count rigidity / exact reconstruction, failure or success of catalysis and pairwise-to-global compatibility, boundary cases $n_c = 1$ and $k = 1$) must be accompanied by an explicit mathematical proof, not finite enumeration alone.
  - Every counterexample or minimal witness must be independently verified both by direct rotation-matrix construction from the primitive word and by forward/inverse verification of $\Phi$ and $\mathcal{L}_{\mathbf{n}}$.
  - Every assertion in `library/` records must carry explicit `standing` (`independently-proved`, `computational-evidence`, `source-stated`, `conjecture`, or `unknown`).
- **Frozen verification rules:**
  - Any exact reference algorithm (binary run-count solver, multi-letter block-flow solver) must match exhaustive primitive-necklace enumeration 100% (both image and exact fibre multisets) on all test Parikh vectors in the finite budget.
  - Boundary cases ($k=1$, any $n_c=1$, empty word / length 1, non-primitive necklaces excluded) must be explicitly checked and documented.
- **Finite effort budget:**
  - Exhaustive binary enumeration up to $n \le 14$ (all $(n_a, n_b)$ with $n_a + n_b \le 14$, plus targeted checks up to $n = 15$ where fast).
  - Exhaustive ternary enumeration for $n \le 10$ (and targeted Parikh vectors such as $(3,3,1), (3,3,2), (3,3,3), (2,2,2), (3,2,2), (4,2,2), (4,3,1)$ and all alphabet-order permutations of $(3,3,1)$ and $(3,3,2)$), plus 4-letter check at $(2,2,2,2)$ and $(3,2,2,1)$ if runtime stays under 30 seconds total.
  - Stop expanding finite tables once all minimal phenomena (multi-fibres, catalysis, pairwise-vs-global separation, exact counting patterns) are found and proved, or when compute budget (60s wall-clock across scripts) is reached.

## Chronological Work Log

- **2026-12-06T14:26Z:** Acquired investigation hold atomically (`session = ba4e5b7e7d90`), verified lease, froze research question, hypotheses, and stop test above. Ready to begin computational exploration and proofs.

- **2026-12-06T14:28Z – 14:35Z (Binary exploration & proof of Global Binary Injectivity):**
  - Exhaustive check up to $n = 20$ ($62{,}047$ binary primitive necklaces with $n_a \ge n_b$) found **zero** collisions, refuting the binary branch of H4 and dramatically strengthening H1 (run-count rigidity) into **Global Binary Injectivity (Theorem 1)**: $\mathcal{L}_{(n_a, n_b)}$ is universally injective for all $(n_a, n_b) \in \mathbb{Z}_{\ge 1}^2$, with exact realisable count $|\operatorname{im}(\mathcal{L}_{(n_a, n_b)})| = |\mathcal{N}_{\mathrm{prim}}(n_a, n_b)|$.
  - Proved Theorem 1 unconditionally via a direct finite-set cardinality contradiction $|V_a| = |\Phi_2(V_a)| < |V_b| = |\Phi_2(V_b)| < |V_a|$ using Lemma 0 (exceedance on $S_{aa}$, anti-exceedance on $S_{bb}$). The proof extends to all binary eBWT / Gessel–Reutenauer permutations without monochromatic cycles.
  - Proved the **Sharp Binary-vs-Multiletter Injectivity Dichotomy (Theorem 2)**: $\mathcal{L}_{\mathbf{n}}$ is injective for $k \le 2$ and never injective for any $k \ge 3, \mathbf{n} \in \mathbb{Z}_{\ge 1}^k$. Initial Case 2 construction for $k = 4$ had a bug at $(1, 2, 3, 1)$ caught by `verify_all.py` (using block $2$ instead of the maximal block $k - 1$); fixed by taking the exact alphabet-order reflection on $n_{k-1} \ge 2$ and placing the unique interior block $j$ adjacent to $k - 1$ and $0$ when $n_0 = n_{k-1} = 1$, verified on all $207$ Parikh vectors with $k \in \{3, 4\}, n \le 9$.

- **2026-12-06T14:35Z – 14:48Z (Pairwise compatibility, catalysis thresholds, and Chain Splice):**
  - Confirmed H2 dramatically:
    - **Empty Pairwise-Compatible Set Theorem (Theorem 3):** Every ternary $\text{PW-bin}$ triple satisfies $m_{ab} + m_{bc} \ge n_b$; whenever $n_b \ge n_a + n_c + 1$ (minimal $(1, 3, 1)$), $\text{PW-bin} = \emptyset$ while $\text{Glob} \neq \emptyset$.
    - **Sharp Outer- and Middle-Catalysis Thresholds (Theorems 4–5):** Generalising the motivating $(3, 3)$ obstruction $((0\,2\,1), (0\,1\,2))$ to $(\mathrm{rev}_m, \mathrm{fwd}_m)$ ($m \ge 3$, binary-impossible by Corollary 1c), proved exact position-dependent catalysis thresholds: outer catalysis at $(m, m, n_c)$ or $(n_c, m, m)$ succeeds iff $n_c \ge m - 2$ (witness $u_{m, n_c} = a^2 (ca)^{m-3} b^{m-1} c^{n_c - m + 3} a b$), while middle catalysis at $(m, n_b, m)$ succeeds iff $n_b \ge 2m - 5$ (witness $v_{m, n_b} = a^2 c a b^{n_b - 2m + 6} (cb)^{m-3} c^2 (ab)^{m-3}$).
  - Partially settled H3 by distinguishing four compatibility classes:
    - Proved the **Chain Splice Theorem (Theorem 6)**: balanced adjacent binary realisability ($m_{c-1} + m_c = n_c$ for interior blocks) unconditionally guarantees global realisability via an explicit $O(n)$ tridiagonal block-monotone $n$-cycle (independent of non-adjacent pairs).
    - Proved the **Strict Compatibility Hierarchy (Theorem 7)**: $\text{Glob-mono} \subsetneq \text{Glob-sub} \subsetneq \text{PW-bin}$ with exhaustively verified minimal witnesses at $(3, 3, 3)$ (`aabcacbbc`), $(4, 4, 3)$, and $(4, 4, 4)$.
    - In the overlapping regime ($m_{c-1} + m_c > n_c$), systematic testing across $134$ ternary/quaternary Parikh vectors ($n \le 11$ exhaustive ternary plus asymmetric up to $n = 16$) plus $10$ larger vectors up to $(6, 5, 6)$, $(7, 3, 7)$, $(8, 2, 8)$, and $(4, 3, 3, 3)$ yielded $0$ counterexamples to $\text{PW-bin} \subseteq \text{Glob}$ (and $0$ to $\text{Adj-bin} \subseteq \text{Glob}$). Recorded honestly as **Conjecture 8** (`conjecture` + `computational-evidence`).

- **2026-12-06T14:48Z – 14:55Z (Precedents, reference implementation, and verification):**
  - Literature check verified classical bibliographic locators for Gessel–Reutenauer (1993), Burrows–Wheeler (1994), Mantaci–Restivo–Sciortino (2003), Crochemore–Désarménien–Perrin (2005), Mantaci–Restivo–Rosone–Sciortino (2007), Kufleitner (2009), and Fici–Gabory et al. (2025/2026); no prior literature was located on the induced local first-return projection $\mathcal{L}_{\mathbf{n}}$, binary injectivity, Chain Splice, or catalysis thresholds.
  - Consolidated reference implementation in `local_cycles.py` and full verification suite in `verify_all.py`; all 9 verification sections passed in 8.47s (`results.txt`).
  - Wrote library records `library/laws/multiletter-local-cycle-compatibility.md` and `library/constructions/local-cycle-fibre-enumeration.md`, plus `findings.tsv`.
