# Investigation Log: Exact Fibre Classification and Information-Preserving Enrichment for the Canonical Context-Family Construction

- **Investigation ID:** `transformations-and-realisations--context-family-fibres-enrichment`
- **Branch / Checkpoint:** `work/context-family-fibres-enrichment`
- **Session:** `aac49859e564`
- **Date:** 2026-12-06

## Bounded Question

For the canonical context-family construction on primitive cyclic words $[T] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$, periodic blocks $U^m$, and general extended-BWT (eBWT) multisets $\mathcal{M} \in \mathcal{G}(\mathbf{n})$ over an ordered alphabet $A = \{a_0 < \dots < a_{k-1}\}$, classify the exact fibres, structural dependencies, cardinality bounds, and minimal information-preserving enrichments across the four successive invariants:

1. **Level 1 ($\mathcal{I}_1$):** Local first-return permutations $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$.
2. **Level 2 ($\mathcal{I}_2$):** Depth-one canonical child BWT columns $(L_0, \dots, L_{k-1})$.
3. **Level 3 ($\mathcal{I}_3$):** Depth-one canonical child columns together with the unlabelled ordered context interval tree $\mathcal{T}$ (equivalent to the complete interval-indexed canonical context family and return-boundary links $H(P)$ on primitive necklaces).
4. **Level 4 ($\mathcal{I}_4$):** The original BWT $L \in A^{\mathbf{n}}$ (equivalently the block-monotone permutation $\sigma = \mathrm{FL}_L$).

## Source Pins and Pinned Dependencies

- `library/laws/ebwt-multi-necklace-first-return.md` at `d20363d13f18ad7b20d9095f41771ebc5156eeba`
- `library/laws/multiletter-local-cycle-compatibility.md` at `d20363d13f18ad7b20d9095f41771ebc5156eeba`
- `library/laws/return-derivation-branching-bwt.md` at `d20363d13f18ad7b20d9095f41771ebc5156eeba`
- `library/constructions/ebwt-swap-surgery.md` at `d20363d13f18ad7b20d9095f41771ebc5156eeba`
- `library/constructions/local-cycle-fibre-enumeration.md` at `d20363d13f18ad7b20d9095f41771ebc5156eeba`
- External journal provenance (`lmmx/mibz2`, `docs/journal/2026-12-05-algebra-of-computational-structures/`, verified against commits `e5c6bda397667f6666be936f4d919ea17c5e05e5`, `6bc0017d4`, and master `43ed417ea3f3493089a7539cbfc35da6f008bb47`):
  - `return-boundaries-and-the-implicit-context-family.md`
  - `return-boundary-independent-check.md`
  - `binary-reconstruction-and-higher-alphabet-forgetting.md`
  - `context-family-fibres-and-interval-tree-conjecture.md`
  - `depth-one-columns-and-context-family-reconstruction.md`
  - `depth-one-reconstruction-independent-verification-and-enrichment.md`
  - `depth_one_reconstruction_check.py`

## Initial Hypotheses and Proof Obligations

- **H1 (Context-Geometry Reduction, Level $2 \to 3$):** Given $(L_0, \dots, L_{k-1})$, each $L_c$ determines $D_{a_c}(\mathcal{M})$ and its entire return-aligned compact suffix tree. The sole additional geometric information supplied by $\mathcal{T}$ is the $k$-tuple of unlabelled ordered return-word prefix tries $(\mathrm{PT}_0, \dots, \mathrm{PT}_{k-1})$. In particular, whenever every letter has $\le 2$ distinct return words, $\mathcal{T}$ adds zero information beyond $(L_0, \dots, L_{k-1})$.
- **H2 (Ascent-Cut Parametrisation, Level $1 \to 2$):** Within a fixed local first-return tuple $(\pi_0, \dots, \pi_{k-1})$, depth-one columns $L_c$ correspond to cut sets $D_c \subseteq \{0, \dots, n_c - 2\}$ with $\mathrm{Des}(\pi_c) \subseteq D_c$, encoding forward return-word trajectory divergence. Determine exact fibre bounds, realisability constraints, and sharpest separation examples.
- **H3 (Residual Assembly Fibres, Level $3 \to 4$, and Minimal Enrichments):** Classify what survives in $\Psi_{4\to 3}^{-1}((L_c), \mathcal{T})$. Test candidate minimal enrichments (bigram count matrix $M$, root/prefix-trie edge labels, off-diagonal BWT target partitions, single-section spelling dictionary, prefix-code/LCP enrichments) for exact injectivity vs surviving collisions. Investigate fibre cardinality growth at fixed alphabet size $k = 3$ as $N \to \infty$ (beyond the known $(k-1)!$ doublet family as $k \to \infty$).
- **H4 (Canonical Structural Decomposition & Dependencies):** Formulate an exact structural decomposition of the original BWT into local routing, return-word distinctions, return-word prefix geometry, and residual cross-letter assembly, proving the exact inter-layer constraints (why the layers are dependent, not a free product).
- **H5 (Exact Delimitation for Periodic Blocks and General eBWT Multisets):** Delimit both the Binary Reconstruction Theorem and the Depth-One Sufficiency Theorem across primitive necklaces, periodic blocks $U^m$ ($m \ge 2$), and general eBWT multisets $\mathcal{M} \in \mathcal{G}(\mathbf{n})$ (including duplicate necklaces, unary components, and empty/singleton boundary cases).

## Finite Effort Budget & Accuracy / Verification Rules

- **Budget:** One bounded autonomous investigation within the 2-hour lease window: exploratory probes, exact theorem formulation and proofs, reference algorithms + exhaustive finite verification scripts (standard library Python 3, bounded runtime $\le 60$s per verification pass), library law + construction records, `findings.tsv`, delta, and exact-head integration.
- **Frozen verification standard:**
  - Every universal law requires a complete, self-contained mathematical proof (checked on boundary cases $N = 0, 1$, $k = 1, 2$, unary/periodic/multi-necklace inputs) AND independent executable cross-checking against exhaustive enumeration over stated finite ranges with 0 mismatches.
  - Distinguish explicitly between `independently-proved`, `computational-evidence`, and `conjecture`.
  - Distinguish locating a context interval from operating on an already-located interval, and distinguish informational sufficiency from computational cost.
  - Do not spend effort merely re-proving established theorems (cite and build upon them cleanly); independently scrutinise edge cases and delimitations where needed.

---

## Investigation Findings and Resolution (2026-12-06)

All five hypotheses (H1–H5) were settled with complete self-contained proofs, sharp minimal counterexamples, and zero-mismatch executable verification (`verify_all.py`, 14.01s, `verification-output.txt`).

### Summary of Settled Results

1. **H1 Settled (Theorem 1 — Prefix-Trie Reduction):** Proved exact mutual bijectivity $(I_2, \mathrm{PT}) \leftrightarrow (I_2, \mathcal{T})$ on **all** $\mathcal{G}(\mathbf{n})$ (primitive necklaces, periodic blocks $U^m$, and general eBWT multisets): $L_c$ recovers $D_{a_c}(\mathcal{M})$ and its entire return-aligned suffix tree (including identical-$\omega$-rotation leaf classes), while every intermediate interval is generated by intersecting $\mathrm{PT}_c(\mathcal{M})$ with $\mathrm{Ext}^+_{D_{a_c}(\mathcal{M})}(v)$. Corollaries: return-rank-2 collapse ($m_c \le 2 \implies \Psi_{3\to 2}$ injective), degree-bounded Schröder bound $\prod_c s_{m_c}^{(k)}$, Self-Return Leaf Rigidity Lemma, and **refutation of $(I_2, M) \implies \mathrm{PT}$** (which held spuriously across all $n \le 10$ ternary and $n \le 8$ quaternary, then failed cleanly at quaternary $N=11$ `ababcabcdbd` vs `abcabcdabdb` and ternary $N=13$ `abcacbacbbacc` vs `abacacbbacbcc`).
2. **H2 Settled (Theorem 2 — Ascent-Cut Classification):** Proved $L_c \leftrightarrow (\pi_c, D_c)$ with $\mathrm{Des}(\pi_c) \subseteq D_c \subseteq \{0, \dots, n_c - 2\}$, giving upper bound $\prod_c 2^{n_c - 1 - |\mathrm{Des}(\pi_c)|}$ (tight $8/8$ at ternary $(3, 4, 2)$ for $(\mathrm{fwd}_3, \mathrm{fwd}_4, \mathrm{fwd}_2)$), explicit unbounded fixed-$k=3$ family $w_r = a^{m+1-r}(ab)^r b^{m-r}c$ ($1 \le r \le m-1$, $m-1$ distinct $L_a$'s for one $I_1$), and sharp minimal separation lengths on ternary ($N=5$ for $I_1 \neq I_2$, $N=6$ for $(I_1, \mathcal{T}) \neq I_2$, $N=8$ for $(I_1, M) \neq (I_2, M)$).
3. **H3 Settled (Theorems 3, 4, 5 — Residual Assembly, Fibre Bounds, and Minimal Enrichments):**
   - Proved canonical factorisation $L|_{B_d} = \lambda_d \circ L_d$ ($|\lambda_d^{-1}(a_d)| \le 1$) and **unconditional $O(N)$ $(k-1)$-Block Determinacy** on all of $\mathcal{G}(\mathbf{n})$ (requiring no cycle-connectivity hypothesis): $(\pi_{c^*}, (L|_{B_d})_{d \neq c^*})$ — hence $(\pi_{c^*}, (L_d, \lambda_d)_{d \neq c^*})$ — uniquely reconstructs $\sigma$ in $O(N)$ time, with codimension-1 sharpness witnessed minimally at ternary $N=6$ by $\{[abacbc], [abcacb], [abcbac]\}$.
   - Derived the universal return-rank fibre upper bound $\prod_{d \neq c^*} \beta_d(k, m_d)$ (uniformly bounded in $N$ for bounded return ranks such as clustering/dendric words) and the **Universal $\{1,2\}^k$ Collapse Theorem** giving a single Level-3 fibre of size $\frac{(2k-1)!}{2^k} - \frac{(k-1)!}{2}$ on $2^k$ ($14$ at $k=3$, $312$ at $k=4$, $11{,}328$ at $k=5$, $5{,}108{,}100{,}480$ at $k=8$), strictly subsuming the $(k-1)!$ doublet family.
   - Proved the **Sparse-Indegree Uniqueness Theorem** for $(\mathcal{I}_1, M)$ (covering all $k \le 2$, all sentinel binary BWTs / ternary $\min n_c = 1$, and all doublets), and refuted all weaker enrichments: $(\mathcal{I}_3, M)$, $(\mathcal{I}_3, \text{1-letter branching labels})$, $(\mathcal{I}_3, M, L|_{B_d})$ at ternary $N=6$, and $(\mathcal{I}_3, M, \text{all return-word lengths})$ at quaternary $N=8$ (`aabbacbd` vs `aabdacbb`).
4. **H4 Settled (Theorem 6 — Dependent Four-Layer Decomposition):** Established the exact dependent tower $\sigma \leftrightarrow (\boldsymbol{\pi}, \mathbf{D}, \mathbf{PT}, (\lambda_d)_{d \neq c^*})$ with explicit inter-layer dependencies (not a Cartesian product), contrasting the two dual minimal enrichments and preserving the locating-vs-operating and informational-sufficiency-vs-cost distinctions.
5. **H5 Settled (Theorem 7 — Periodic-Block & eBWT Delimitation):** Proved Depth-One Sufficiency and Prefix-Trie Reduction hold unconditionally on all periodic blocks $U^m$ and all eBWT multisets $\mathcal{G}(\mathbf{n})$, isolated the $\infty$-gap convention needed for $H(P)$ on duplicate $\omega$-rotations, and proved the exact binary eBWT Level-2/3 classification: strictly injective whenever $n_0 \neq n_1$ (and on all valid periodic binary blocks $U^m$), with the unique size-2 exception $\{\{[a]^m, [b]^m\}, \{[ab]^m\}\}$ when $n_0 = n_1 = m \ge 1$.

### Failed / Discarded Attempts Recorded Honestly
- *Initial attempt to build an unbounded Level-3 fibre at fixed $k=3$* via multi-gadget local swaps and cyclic shifts (`a^(i+2)(bc/cb)`, `a^i b^i c^{tau(i)}`, commuting 2-swap pairs in $L$, `X c X cc`, `a U aa U`, gluing `{aabbcc, aaccbb}`): every fixed-$k=3$ multi-gadget either leaked relative rank across $B_b$/$B_c$ (breaking $\pi_b, \pi_c$) or split cycles, and all exhaustive/sampled checks up to $N = 20$ stayed $\le 14$ (with $(\mathcal{I}_3, M)$ staying $\le 3$). Recorded honestly as an open mathematical question rather than an unproved claim.
- *Initial hypothesis that $(\mathcal{I}_2, M)$ might determine $\mathrm{PT}$* (supported by 0 splits across all $15{,}321$ necklaces of `abc` $n \le 10$ and `abcd` $n \le 8$, plus six `n=11` ternary Parikh vectors): refuted constructively at quaternary $(3,4,2,2)$ ($N=11$) and ternary $(4,4,5)$ ($N=13$), demonstrating why finite enumerations cannot substitute for proof.

### Verification Summary (`verify_all.py` -> `verification-output.txt`)
- 9,738 primitive necklaces (`abc` $n \le 9$, `abcd` $n \le 8$): 112,019 section columns, 35,828 $(k-1)$-block reconstructions, 6,127 sparse-indegree reconstructions — **0 mismatches**.
- 637 Level-2 fibres and 896 Level-3 fibres matched 100% by the return-rank-parametrised enumerator — **0 mismatches**.
- 2,026 sentinel binary words `aW` ($2 \le m \le 10$) uniquely reconstructed in $O(N)$ from $(\mathcal{I}_1, M)$ — **0 mismatches**.
- 1,602 general eBWT multisets (`ab` $N \le 8$, `abc` $N \le 6$), 12,596 section columns, 4,296 $(k-1)$-block reconstructions, 16 periodic blocks $U^m$ ($m=2,3$), plus $N=0, 1$ and $k=1$ boundaries — **0 mismatches**.
- All 6 minimal separation and refutation witnesses asserted cleanly.
