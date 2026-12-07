```toml
id = "context-family-enrichment-reconstruction"
kind = "construction"
notation = "ascent_cut_set(LC) <-> column_from_pi_and_cuts(pi, D); reconstruct_tree_from_I2_PT(I2, PT, n) <-> extract_PT_from_I2_tree(I2, tree, n); reconstruct_section_from_depth_one(LC, C_rows, W_rows); reconstruct_from_k_minus_1_blocks(k, c*, pi_{c*}, L_{-c*}); reconstruct_from_lambda_enrichment(I2, c*, lambda_{-c*}); reconstruct_sparse_indegree(I1, M); enumerate_level2_or_3_fibre(I2, alph, PT)"
standing = "independently-proved"
statement = "Constructive mutual-inverse bijections, O(N) exact reconstruction algorithms, and a return-rank-parametrised fibre enumerator across the four-level canonical context-family hierarchy on all eBWT multisets G(n): (C1) Level 1<->2 ascent-cut bijection; (C2) Level 2+PT <-> Level 3 mutual-inverse interval-tree conversion on all G(n) (including periodic blocks and duplicate-rotation leaf classes); (C3) unconditional O(N) (k-1)-Block Determinacy and last-letter projection lambda_d reconstruction; (C4) O(N) sparse-indegree (I1, M) reconstruction covering k<=2, sentinel binary BWTs / ternary min(n_c)=1, and doublets; (C5) return-rank-parametrised exact Level-2 and Level-3 fibre enumerator running in O(N * prod_{d != c*} beta_d(k, m_d)) time, independent of N in search-space size when return ranks m_d are bounded."
hypotheses = ["A = {a_0 < ... < a_{k-1}} finite totally ordered alphabet (k >= 1)", "Parikh vector n in Z_{>= 0}^k, N = sum_c n_c", "Arbitrary eBWT multisets G(n), periodic blocks U^m (via m-copy eBWT), and primitive necklaces N_prim(n) = G_1(n)"]
sources = [
  "I. M. Gessel and C. Reutenauer, Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2) (1993), 189-215",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312",
  "External journal provenance (lmmx/mibz2, commit 6bc0017d4): depth-one-columns-and-context-family-reconstruction.md and depth_one_reconstruction_check.py"
]
dependencies = [
  "library/laws/context-family-fibres-and-enrichment.md",
  "library/constructions/local-cycle-fibre-enumeration.md",
  "library/constructions/ebwt-swap-surgery.md"
]
evidence = [
  "research/transformations-and-realisations/context-family-fibres-enrichment/context_fibres.py",
  "research/transformations-and-realisations/context-family-fibres-enrichment/verify_all.py",
  "research/transformations-and-realisations/context-family-fibres-enrichment/verification-output.txt",
  "research/transformations-and-realisations/context-family-fibres-enrichment/log.md"
]
```

# Constructive Bijections, $O(N)$ Enrichment Reconstructions, and Return-Rank Fibre Enumeration for the Canonical Context Family

This construction record provides exact, self-contained algorithms realising Theorems 1–7 of [`context-family-fibres-and-enrichment.md`](../laws/context-family-fibres-and-enrichment.md). Reference implementations (standard library Python 3 only) reside in [`context_fibres.py`](../../research/transformations-and-realisations/context-family-fibres-enrichment/context_fibres.py) and are cross-checked exhaustively in [`verify_all.py`](../../research/transformations-and-realisations/context-family-fibres-enrichment/verify_all.py).

---

## C1. Level $1 \leftrightarrow 2$ ascent-cut bijection (`ascent_cut_set`, `column_from_pi_and_cuts`)

- **Forward (`ascent_cut_set`):** Given a canonical depth-one column $L_c \in [m_c]^{n_c}$, compute $F_c = \mathrm{sort}(L_c)$ and output $D_c = \{i \in \{0, \dots, n_c - 2\} : F_c[i] < F_c[i + 1]\}$ together with $\pi_c = \mathrm{FL}(L_c)$.
- **Inverse (`column_from_pi_and_cuts`):** Given $\pi_c \in S_{n_c}$ and $D_c \subseteq \{0, \dots, n_c - 2\}$ satisfying $\mathrm{Des}(\pi_c) \subseteq D_c$:
  1. Set $F_c[i] := |\{d \in D_c : d < i\}|$ for $0 \le i < n_c$.
  2. Set $L_c[\pi_c(i)] := F_c[i]$ for $0 \le i < n_c$.
- **Cost and verification:** Both directions run in $O(n_c)$ time (counting sort for $F_c$) and $O(n_c)$ space, and are exact mutual inverses on $\{(L_c)\}$ and $\{(\pi_c, D_c) : \mathrm{Des}(\pi_c) \subseteq D_c\}$. Verified with $0$ mismatches across all $9{,}738$ primitive necklaces (`abc` $n \le 9$, `abcd` $n \le 8$).

---

## C2. Level $(2 + \mathrm{PT}) \leftrightarrow 3$ interval-tree bijection (`reconstruct_tree_from_I2_PT`, `extract_PT_from_I2_tree`)

- **Forward (`reconstruct_tree_from_I2_PT`):** Input: depth-one columns $(L_0, \dots, L_{k-1})$, return-word prefix tries $(\mathrm{PT}_0, \dots, \mathrm{PT}_{k-1})$, and Parikh vector $\mathbf{n}$. For each block $B_c$ ($n_c \ge 1$):
  1. Invert $L_c$ via $\psi_c = \mathrm{FL}(L_c)$ and $F_c = \mathrm{sort}(L_c)$ to recover the derived multiset $D_{a_c}(\mathcal{M})$ and its $\omega$-rotations (decided to Fine–Wilf length $2 n_c + 2$).
  2. Add the whole block $B_c$ and every maximal contiguous run of rows with identical $\omega$-rotation in $D_{a_c}(\mathcal{M})$ (singletons for primitive necklaces; multiplicity-$m$ blocks for periodic $U^m$ or duplicate necklaces).
  3. Extract all finite-depth right-special intervals $[lo, hi]$ of $D_{a_c}(\mathcal{M})$ with branching depth $d = \min_{lo \le i < hi} \mathrm{dlcp}[i] < \infty$, grouping rows in $[lo, hi]$ by their next derived symbol $e \in \mathrm{Ext}^+(v) \subseteq B_{a_c}$.
  4. For every node $J \in \mathrm{PT}_c$, whenever $J \cap \mathrm{Ext}^+(v) \neq \emptyset$, emit the contiguous row union $\bigcup_{e \in J \cap \mathrm{Ext}^+(v)} W(v e)$.
- **Inverse (`extract_PT_from_I2_tree`):** Input: $(L_0, \dots, L_{k-1})$, the interval tree $\mathcal{T}(\mathcal{M})$, and $\mathbf{n}$. For each $B_c$ ($n_c \ge 1$):
  1. Partition $B_c$ into its $m_c$ equal-letter intervals $I_{c, 0}, \dots, I_{c, m_c - 1}$ from $F_c = \mathrm{sort}(L_c)$.
  2. Emit every singleton leaf $(e,)$ ($0 \le e < m_c$), and emit each contiguous interval $(a, \dots, b)$ ($a < b$) iff the global row interval $[\min I_{c, a},\, \max I_{c, b}]$ belongs to $\mathcal{T}(\mathcal{M})$.
- **Soundness, completeness, and cost:** Proved in Theorem 1(1) for all $\mathcal{G}(\mathbf{n})$ (including periodic blocks and arbitrary eBWT multisets). Verified as exact mutual inverses on $9{,}738$ primitive necklaces, $16$ periodic blocks $U^m$, and $1{,}602$ exhaustive eBWT multisets (`ab` $N \le 8$, `abc` $N \le 6$) with $0$ mismatches. Using linear-time suffix-tree construction on $D_{a_c}(\mathcal{M})$, total size of $\mathcal{T}$ is $\le 2 N$ intervals; naive reference spelling runs in $O(\sum_c n_c^2)$ time.
- **Depth-one section operator (`reconstruct_section_from_depth_one`):** Given an **already located** interval $W \subseteq B_c$ and $L_c$, computes $L_W$ by tracing depth-one code sequences along $\psi_c = \mathrm{FL}(L_c)$, assigning contiguous codes $F_W$, and evaluating $L_W(j) = F_W(\rho_W(j))$. Verified on $112{,}019$ primitive-necklace columns and $12{,}596$ general-eBWT columns ($0$ mismatches). *Distinction:* locating $W$ from a byte string $w$ requires spelling data (not supplied by $L_c$), whereas operating on located $W$ requires only $(L_c, B_c, W)$ and takes $O(|B_c|)$ time per section.

---

## C3. Unconditional $O(N)$ $(k - 1)$-Block Determinacy and $\lambda_d$ enrichment (`reconstruct_from_k_minus_1_blocks`, `reconstruct_from_lambda_enrichment`)

- **Input (block form):** Alphabet size $k$, any omitted index $c^* \in \{0, \dots, k - 1\}$, local first-return permutation $\pi_{c^*} \in S_{n_{c^*}}$, and exact BWT slices $(L|_{B_d})_{d \neq c^*}$.
- **Input ($\lambda_d$-enrichment form):** Depth-one columns $(L_0, \dots, L_{k-1})$ (only $\pi_{c^*} = \mathrm{FL}(L_{c^*})$ used at $c^*$) and the $(k - 1)$ last-letter return projections $\lambda_d : [m_d] \to [k]$ ($d \neq c^*$), forming $L|_{B_d} := \lambda_d \circ L_d$ in $O(n_d)$ time.
- **Algorithm ($O(N)$ time, $O(N)$ space):**
  1. Count occurrences of each $c \in [k]$ in $L|_{B_d}$ ($d \neq c^*$) to obtain $M_{c, d}$ and the sorted target lists $T_{c, d} \subseteq B_d$.
  2. Set $M_{c, c^*} := n_c - \sum_{d \neq c^*} M_{c, d}$ for all $c \in [k]$; partition each $B_c$ into contiguous source intervals $S_{c, 0} < \dots < S_{c, k - 1}$ of lengths $M_{c, d}$.
  3. Set $\sigma|_{S_{c, d}}$ to the unique strictly increasing bijection $S_{c, d} \to T_{c, d}$ for all $c \in [k]$ and all $d \neq c^*$, and set $\sigma(x) := C_{c^*} + \pi_{c^*}(x - C_{c^*})$ for all $x \in S_{c^*, c^*}$.
  4. For each $x \in B_{c^*} \setminus S_{c^*, c^*}$, walk forward $y \leftarrow \sigma(x), \sigma(\sigma(x)), \dots$ until reaching the unique unassigned exit $y \in \bigcup_{d \neq c^*} S_{d, c^*}$, and set $\sigma(y) := C_{c^*} + \pi_{c^*}(x - C_{c^*})$.
  5. Recover $L[\sigma(x)] := F(x)$ for all $x \in [N]$ (checking bijectivity and block-monotonicity when validating candidate enrichments).
- **Soundness, completeness, and cost:** Proved unconditionally on all of $\mathcal{G}(\mathbf{n})$ (no connectivity or primitivity assumption) in Theorem 3(2). Every vertex outside $B_{c^*}$ on a returning excursion is visited once, yielding $O(N)$ time and $O(N)$ space. Enrichment storage size is $\sum_{d \neq c^*} m_d$ symbols in $A$ (choosing $c^* \in \arg\max_c m_c$), which is $O(k R)$ independent of $N$ whenever return ranks satisfy $m_d \le R$. Verified on $35{,}828$ primitive-necklace instances, $48$ periodic-block instances, and $4{,}296$ general-eBWT instances ($0$ mismatches).

---

## C4. $O(N)$ sparse-indegree $(\mathcal{I}_1, M)$ reconstruction (`reconstruct_sparse_indegree`)

- **Domain:** Any $(\mathcal{I}_1, M)$ such that at most one column $c^*$ of $M$ has off-diagonal indegree $|\{c \neq d : M_{c, d} > 0\}| \ge 2$ (holds automatically for all $k \le 2$, all ternary primitive necklaces with $\min(n_a, n_b, n_c) = 1$ including every sentinel binary BWT $a W$, and all cyclic doublet arrangements).
- **Algorithm:** For each $d \neq c^*$, locate $S_{d, d} = [\sum_{j < d} M_{d, j}, \sum_{j \le d} M_{d, j}) \subseteq [n_d]$, mark diagonal targets $T_{d, d} = \pi_d(S_{d, d})$ with letter $d$, and fill every position in $[n_d] \setminus T_{d, d}$ with the unique letter $c \neq d$ having $M_{c, d} > 0$ (if any). Invoke C3 (`reconstruct_from_k_minus_1_blocks`) with $(c^*, \pi_{c^*}, (L|_{B_d})_{d \neq c^*})$.
- **Cost and verification:** $O(N)$ time and $O(N)$ space. Verified with $0$ mismatches on $6{,}127$ sparse-indegree primitive necklaces (`abc` $n \le 9$, `abcd` $n \le 8$) and all $2{,}026$ sentinel binary words $a W$ ($W \in \{b, c\}^m$, $2 \le m \le 10$).

---

## C5. Exact return-rank-parametrised Level-2 and Level-3 fibre enumerator (`enumerate_level2_or_3_fibre`)

- **Domain:** Any depth-one column tuple $I_2 = (L_0, \dots, L_{k-1})$ and optional prefix-trie tuple $\mathrm{PT} = (\mathrm{PT}_0, \dots, \mathrm{PT}_{k-1})$, with flag `single_cycle_only` (primitive necklaces vs general eBWT multisets).
- **Algorithm:**
  1. Choose $c^* \in \arg\max_c m_c$ (tie-breaking interior letters to maximise extreme-letter savings).
  2. For each $d \neq c^*$, enumerate all structurally admissible $\lambda_d : [m_d] \to [k]$ (`admissible_lambdas_for_block`):
     - $|\lambda_d^{-1}(d)| \le 1$;
     - extreme-letter pinning ($d = 0 \implies$ only $e = 0$ may map to $0$, and only if $\pi_0(i) > i$ on $I_{0,0}$; $d = k-1 \implies$ only $e = m_{k-1}-1$ may map to $k-1$, and only if $\pi_{k-1}(i) < i$ on $I_{k-1, m_{k-1}-1}$);
     - when $\mathrm{PT}_d$ is supplied, Self-Return Leaf Rigidity restricts any self-return symbol $e \mapsto d$ to direct root-children of $\mathrm{PT}_d$.
  3. For each candidate tuple $(\lambda_d)_{d \neq c^*}$, invoke C3 (`reconstruct_from_lambda_enrichment`), filter out inconsistent / non-monotone / multi-cycle (if `single_cycle_only`) candidates, and retain those reproducing $I_2$ (and $\mathrm{PT}$ when supplied).
- **Soundness, completeness, and cost distinction:** By Theorem 3(3) and Theorem 4(1), every element of the fibre appears as a unique $(\lambda_d)_{d \neq c^*}$. Candidate count is at most $\prod_{d \neq c^*} \beta_d(k, m_d)$, depending **only on return ranks $m_d$ and NOT on word length $N$** (each candidate verified in $O(N)$ for monotonicity/cyclicity and $O(N)$–$O(N^2)$ for exact invariant verification). On bounded-return-rank families (clustering, dendric, Arnoux–Rauzy, $k$-IET), the search space is $O(1)$ as $N \to \infty$. Verified against exhaustive enumeration with $0$ mismatches across all $637$ Level-2 fibres and $896$ Level-3 fibres (`abc` $n \le 8$, `abcd` $n \le 7$).

---

## Reference census tables (reproduced verbatim by `verify_all.py`)

### Primitive ternary necklaces (`abc`, full alphabet, $3 \le n \le 9$)

| $n$ | $|\mathcal{N}_{\mathrm{prim}}|$ | $|\mathcal{I}_1|$ | $|\mathcal{I}_2|$ | $|\mathcal{I}_3|$ | $|\mathcal{I}_3 + M|$ | $|\mathcal{I}_2 + M|$ | $|\mathcal{I}_1 + M|$ | $\max |F_{1\to 2}|$ | $\max |F_{2\to 3}|$ | $\max |F_{3\to 4}|$ | $\max |F_{3M\to 4}|$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 1 |
| 4 | 9 | 3 | 3 | 3 | 9 | 9 | 9 | 1 | 1 | 3 | 1 |
| 5 | 30 | 9 | 13 | 13 | 30 | 30 | 30 | 2 | 1 | 6 | 1 |
| 6 | 89 | 22 | 36 | 48 | 87 | 87 | 87 | 2 | 2 | 14 | 3 |
| 7 | 258 | 62 | 109 | 155 | 246 | 246 | 246 | 4 | 3 | 7 | 3 |
| 8 | 720 | 163 | 352 | 517 | 678 | 678 | 674 | 5 | 7 | 6 | 3 |
| 9 | 2,016 | 458 | 1,034 | 1,620 | 1,892 | 1,892 | 1,866 | 8 | 13 | 6 | 3 |

### Primitive quaternary necklaces (`abcd`, full alphabet, $4 \le n \le 8$)

| $n$ | $|\mathcal{N}_{\mathrm{prim}}|$ | $|\mathcal{I}_1|$ | $|\mathcal{I}_2|$ | $|\mathcal{I}_3|$ | $|\mathcal{I}_3 + M|$ | $|\mathcal{I}_2 + M|$ | $|\mathcal{I}_1 + M|$ | $\max |F_{1\to 2}|$ | $\max |F_{2\to 3}|$ | $\max |F_{3\to 4}|$ | $\max |F_{3M\to 4}|$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 1 | 1 | 1 | 6 | 6 | 6 | 1 | 1 | 6 | 1 |
| 5 | 48 | 4 | 4 | 4 | 48 | 48 | 48 | 1 | 1 | 12 | 1 |
| 6 | 260 | 14 | 20 | 20 | 248 | 248 | 248 | 2 | 1 | 30 | 2 |
| 7 | 1,200 | 52 | 98 | 134 | 1,080 | 1,080 | 1,080 | 4 | 3 | 90 | 3 |
| 8 | 5,100 | 169 | 394 | 689 | 4,311 | 4,311 | 4,305 | 4 | 8 | 312 | 5 |

*(Note: $|\mathcal{I}_3 + M| = |\mathcal{I}_2 + M|$ holds throughout $n \le 9$ ternary and $n \le 8$ quaternary only because splitting $\mathrm{PT}$ at fixed $(\mathcal{I}_2, M)$ requires $\ge 3$ return words sharing a common 2-letter prefix inside one block; Theorem 1(5) refutes $(\mathcal{I}_2, M) \implies \mathrm{PT}$ at quaternary $n = 11$ and ternary $n = 13$.)*
