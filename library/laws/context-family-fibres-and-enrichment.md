```toml
id = "context-family-fibres-and-enrichment"
kind = "law"
notation = "A = {a_0 < ... < a_{k-1}}; Parikh vector n = (n_0,...,n_{k-1}), N = sum n_c; B_c = [C_c, C_c+n_c); G(n) = block-increasing FL-permutations (eBWT multisets); N_prim(n) = G_1(n); I1 = (pi_c) local first-return permutations; I2 = (L_c) depth-one canonical child columns; D_c = {i : F_c[i] < F_c[i+1]} ascent-cut set; PT_c = unlabelled ordered return-word prefix trie on B_{a_c}; I3 = ((L_c), T) complete interval-indexed canonical context family; I4 = L (equivalently sigma); M = (M_{c,d}) bigram count matrix; lambda_d : B_{a_d} -> A last-letter return projection"
standing = "independently-proved"
statement = "Across the four-level quotient tower I4 -> I3 -> I2 -> I1 on eBWT multisets G(n) (including primitive necklaces and periodic blocks U^m): (T1) given depth-one columns (L_c), the entire ordered context interval tree T is canonically bijective to the k-tuple of unlabelled ordered return-word prefix tries (PT_c), collapsing Level 2->3 fibres to singletons whenever all return ranks m_c <= 2 and refuting (I2, M) => PT minimally at quaternary N=11 and ternary N=13; (T2) Level 1->2 fibres are parametrised by ascent-cut sets D_c superset Des(pi_c), bounded by prod_c 2^{n_c - 1 - |Des(pi_c)|} (tight at (3,4,2)) and growing linearly at fixed k=3; (T3) L|_{B_d} = lambda_d o L_d factors every BWT block through L_d with |lambda_d^{-1}(a_d)| <= 1, and unconditionally on all of G(n) any (k-1) blocks together with pi_{c*} uniquely determine L|_{B_{c*}} and sigma in O(N) time (codimension-1 tight at ternary N=6: {abacbc, abcacb, abcbac}); (T4) Level-2 and Level-3 fibres on N_prim(n) satisfy the return-rank upper bound prod_{d != c*} beta_d(k, m_d) (uniformly bounded in N for bounded return ranks, e.g. clustering/dendric words), while every Parikh vector in {1,2}^k collapses into one single Level-3 fibre (exact size (2k-1)!/2^k - (k-1)!/2 on 2^k, strictly subsuming the (k-1)! doublet family); (T5) if at most one column of M has off-diagonal indegree >= 2 then (I1, M) uniquely determines sigma in O(N) time (in particular all sentinel binary BWTs / ternary min(n_c)=1 and all doublets), whereas (I3, M), (I3, branching labels), (I3, M, return-word lengths) (refuted at abcd N=8), and (I3, M, single block L_d) all fail injectivity; (T6) the BWT decomposes as a dependent four-layer tower rather than an independent product; (T7) Depth-One Sufficiency and Prefix-Trie Reduction hold unconditionally on all periodic blocks U^m and general eBWT multisets G(n) (with infinity-gaps for duplicate rotations in H(P)), while on general binary eBWT multisets G(n_0, n_1) Level 2 and Level 3 are strictly injective for n_0 != n_1 and have the unique size-2 exceptional fibre {{[a]^m, [b]^m}, {[ab]^m}} for n_0 = n_1 = m >= 1 (eliminated on valid periodic blocks)."
hypotheses = ["A = {a_0 < ... < a_{k-1}} finite totally ordered alphabet (k >= 1)", "Parikh vector n in Z_{>= 0}^k with N = sum_c n_c (empty N=0 and unary/singleton boundaries stated explicitly)", "Primitive necklaces N_prim(n) = G_1(n), periodic blocks U^m (m >= 1, represented by m-copy eBWT {[U]^m}), and general eBWT multisets G(n)"]
sources = [
  "I. M. Gessel and C. Reutenauer, Counting permutations with given cycle structure and descent set, J. Combin. Theory Ser. A 64(2) (1993), 189-215",
  "M. Burrows and D. J. Wheeler, A block-sorting lossless data compression algorithm, DEC SRC Tech. Rep. 124 (1994)",
  "M. Crochemore, J. Desarmenien, and D. Perrin, A note on the Burrows-Wheeler transformation, Theor. Comput. Sci. 332(1-3) (2005), 567-572",
  "S. Mantaci, A. Restivo, G. Rosone, and M. Sciortino, An extension of the Burrows-Wheeler Transform, Theor. Comput. Sci. 387(3) (2007), 298-312",
  "L. Balkova, E. Pelantova, and W. Steiner, Sequences with constant number of return words, Monatsh. Math. 155 (2008), 251-263",
  "External journal provenance (lmmx/mibz2, docs/journal/2026-12-05-algebra-of-computational-structures/, commits e5c6bda397, 6bc0017d4, 43ed417ea): return-boundaries-and-the-implicit-context-family.md, return-boundary-independent-check.md, binary-reconstruction-and-higher-alphabet-forgetting.md, context-family-fibres-and-interval-tree-conjecture.md, depth-one-columns-and-context-family-reconstruction.md, depth-one-reconstruction-independent-verification-and-enrichment.md, depth_one_reconstruction_check.py"
]
dependencies = [
  "library/laws/ebwt-multi-necklace-first-return.md",
  "library/laws/multiletter-local-cycle-compatibility.md",
  "library/laws/return-derivation-branching-bwt.md",
  "library/constructions/ebwt-swap-surgery.md",
  "library/constructions/local-cycle-fibre-enumeration.md",
  "library/constructions/context-family-enrichment-reconstruction.md"
]
evidence = [
  "research/transformations-and-realisations/context-family-fibres-enrichment/log.md",
  "research/transformations-and-realisations/context-family-fibres-enrichment/context_fibres.py",
  "research/transformations-and-realisations/context-family-fibres-enrichment/verify_all.py",
  "research/transformations-and-realisations/context-family-fibres-enrichment/verification-output.txt",
  "research/transformations-and-realisations/context-family-fibres-enrichment/findings.tsv"
]
```

# Exact Fibre Classification, Structural Decomposition, and Information-Preserving Enrichment for the Canonical Context Family

## Setup and the four-level quotient tower

Let $A = \{a_0 < a_1 < \dots < a_{k-1}\}$ ($k \ge 1$) be a finite totally ordered alphabet and $\mathbf{n} = (n_0, \dots, n_{k-1}) \in \mathbb{Z}_{\ge 0}^k$ a Parikh vector of total length $N = \sum_{c=0}^{k-1} n_c$. Partition $[N] := \{0, \dots, N - 1\}$ into first-letter blocks $B_c = [C_c, C_c + n_c)$ ($C_c = \sum_{j < c} n_j$), with first-column map $F(x) = c \iff x \in B_c$.

Following [`ebwt-multi-necklace-first-return.md`](ebwt-multi-necklace-first-return.md) and [`return-derivation-branching-bwt.md`](return-derivation-branching-bwt.md), an extended BWT last-column word $L \in A^{\mathbf{n}}$ corresponds canonically to a block-increasing permutation $\sigma = \mathrm{LF}_L^{-1} \in \mathcal{G}(\mathbf{n})$ and to a finite multiset $\mathcal{M} = \{[T_1], \dots, [T_c]\}$ of primitive cyclic words of total Parikh vector $\mathbf{n}$. Primitive necklaces correspond to $\mathcal{G}_1(\mathbf{n}) = \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$; a periodic cyclic block $T = U^m$ ($U$ primitive, $m \ge 1$) has BWT word $L(U^m)$ equal to the $m$-fold character duplication of $L(U)$, whose standard stable $\mathrm{LF}$ permutation represents the $m$-copy multiset $\{[U]^m\} \in \mathcal{G}(\mathbf{n})$.

For each nonempty factor $w \in \mathcal{L}(\mathcal{M}) \setminus \{\varepsilon\}$, its **context section** $W \subseteq [N]$ is the contiguous row interval of all $\omega$-rotations of $\mathcal{M}$ beginning with $w$. Distinct factors selecting the same interval $W$ define one section; the set of all such intervals is the **unlabelled ordered context interval tree** $\mathcal{T}(\mathcal{M})$ (a laminar family of contiguous intervals inside $\bigsqcup_{c=0}^{k-1} B_c$). On each nonempty section $W$, the **canonical child BWT column** $L_W \in [m_W]^{|W|}$ is the extended BWT of the derived multiset $D_w(\mathcal{M})$ over the abstract return alphabet $B_w = \{0 < \dots < m_W - 1\}$ ($m_W = |\mathcal{R}_{\mathcal{M}}(w)|$), ordered by complete-return lexicographic order $r_1 w <_{\mathrm{lex}} r_2 w$ via the spelling bijection $\eta_w : B_w \xrightarrow{\sim} \mathcal{R}_{\mathcal{M}}(w)$.

The **bigram count matrix** $M = (M_{c,d})_{0 \le c,d < k}$ has entries $M_{c,d} := |\{x \in B_c : \sigma(x) \in B_d\}| = |\{r \in B_d : L[r] = a_c\}|$. Because $\sigma$ is strictly increasing on $B_c$, each block partitions into contiguous source intervals $S_{c,0} < \dots < S_{c,k-1}$ of lengths $M_{c,d}$, mapping strictly increasingly onto $T_{c,d} = \{r \in B_d : L[r] = a_c\}$.

We study the canonical quotient tower
$$\mathcal{I}_4 \;\xrightarrow{\;\Psi_{4\to 3}\;}\; \mathcal{I}_3 \;\xrightarrow{\;\Psi_{3\to 2}\;}\; \mathcal{I}_2 \;\xrightarrow{\;\Psi_{2\to 1}\;}\; \mathcal{I}_1,$$
where:
1. **Level 1 ($\mathcal{I}_1$):** Local first-return permutations $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1}) \in \prod_c S_{n_c}$ (where $\pi_c = \mathrm{FL}(L_c)$).
2. **Level 2 ($\mathcal{I}_2$):** Depth-one canonical child columns $(L_0, \dots, L_{k-1})$ (where $L_c := L_{B_c}$ for $n_c \ge 1$ and $L_c := \emptyset$ for $n_c = 0$).
3. **Level 3 ($\mathcal{I}_3$):** Depth-one canonical child columns together with the unlabelled ordered interval tree $((L_0, \dots, L_{k-1}), \mathcal{T}(\mathcal{M}))$, equivalent by the Depth-One Reconstruction Theorem (proved in `lmmx/mibz2` `depth-one-columns-and-context-family-reconstruction.md`, verified at `6bc0017d4`, and extended unconditionally to all $\mathcal{G}(\mathbf{n})$ in Theorem 7 below) to the complete interval-indexed canonical context family $(L_W)_{W \in \mathcal{T}(\mathcal{M})}$.
4. **Level 4 ($\mathcal{I}_4$):** The original BWT $L \in A^{\mathbf{n}}$ (equivalently $\sigma \in \mathcal{G}(\mathbf{n})$).

---

## Summary of laws and standing

| Theorem | Core result | Standing | Evidence |
|---|---|---|---|
| **T1** | Exact Prefix-Trie Reduction $(I_2, \mathrm{PT}) \leftrightarrow (I_2, \mathcal{T})$ on all $\mathcal{G}(\mathbf{n})$; return-rank-2 collapse; degree-bounded Schröder fibre bound; Self-Return Leaf Rigidity; refutation of $(I_2, M) \implies \mathrm{PT}$ ($N = 11$ quaternary, $N = 13$ ternary) | independently-proved | Proof below; 0 mismatches on 9,738 primitive necklaces, 16 periodic blocks, 1,602 eBWT multisets (`verify_all.py`) |
| **T2** | Exact ascent-cut parametrisation $L_c \leftrightarrow (\pi_c, D_c)$ with $\mathrm{Des}(\pi_c) \subseteq D_c$; sharp upper bound $\prod_c 2^{n_c - 1 - |\mathrm{Des}(\pi_c)|}$ (tight $8/8$ at $(3,4,2)$); unbounded fixed-$k=3$ family $w_r$; exact minimal thresholds ($N=5, 6, 8$) | independently-proved | Proof below; verified exhaustively on `abc` ($n \le 9$), `abcd` ($n \le 8$), and $w_r$ up to $m=10$ (`verify_all.py`) |
| **T3** | Canonical BWT factorisation $L|_{B_d} = \lambda_d \circ L_d$ ($|\lambda_d^{-1}(a_d)| \le 1$); unconditional $O(N)$ $(k-1)$-Block Determinacy on all of $\mathcal{G}(\mathbf{n})$; codimension-1 tightness at ternary $N=6$ (`abacbc`, `abcacb`, `abcbac`) | independently-proved | Proof below; 0 mismatches on 35,828 primitive-necklace and 4,296 general-eBWT instances (`verify_all.py`) |
| **T4** | Universal return-rank fibre upper bound $\prod_{d \neq c^*} \beta_d(k, m_d)$ (uniformly bounded in $N$ for clustering/dendric/bounded-rank words); Universal $\{1,2\}^k$ Collapse with exact size $\frac{(2k-1)!}{2^k} - \frac{(k-1)!}{2}$ on $2^k$ (strictly subsuming $(k-1)!$ doublets) | independently-proved | Proof below; verified for $k=3,4$ (`14`, `312`, `30`) and via exact enumerator on 637 L2 / 896 L3 fibres (`verify_all.py`) |
| **T5** | Sparse-Indegree Uniqueness Theorem for $(\mathcal{I}_1, M)$ (covering all $k \le 2$, all sentinel binary BWTs / ternary $\min n_c = 1$, and all doublets); exact refutation hierarchy of weaker enrichments including $(\mathcal{I}_3, M, \text{return lengths})$ at `abcd` $N=8$ | independently-proved | Proof below; 6,127 sparse-indegree + 2,026 sentinel binary checks (0 mismatches) + verified minimal counterexamples (`verify_all.py`) |
| **T6** | Canonical dependent four-layer structural decomposition of the BWT; exact inter-layer constraints; locating vs operating and informational sufficiency vs cost distinctions | independently-proved | Follows from T1–T5 with explicit dependency witnesses |
| **T7** | Exact delimitation on periodic blocks $U^m$ and general eBWT multisets $\mathcal{G}(\mathbf{n})$: unconditional Depth-One Sufficiency and Prefix-Trie Reduction, $\infty$-gap delimitation for $H(P)$, and exact binary eBWT Level-2/3 exception ($\{[a]^m, [b]^m\}$ vs $\{[ab]^m\}$ iff $n_0 = n_1 = m \ge 1$) | independently-proved | Proof below; 1,602 exhaustive eBWT multisets (`ab` $N\le 8$, `abc` $N\le 6$) + 16 periodic blocks (0 mismatches, `verify_all.py`) |

---

## Theorem 1 (Prefix-Trie Reduction of Context Geometry, Level $2 \to 3$)

For each letter $c$ with $n_c \ge 1$, the complete depth-one return words $\{\eta_{a_c}(e) a_c : e \in B_{a_c}\}$ form a prefix code (`return-derivation-branching-bwt.md`, Theorem L1(1)) ordered lexicographically by $e = 0 < 1 < \dots < m_c - 1$. Define the **unlabelled ordered return-word prefix trie** $\mathrm{PT}_c(\mathcal{M})$ to be the laminar family of nonempty contiguous subsets of $B_{a_c}$ realised as branching intervals
$$I_{a_c}(x') := \{e \in B_{a_c} : x' \text{ is a prefix of } \eta_{a_c}(e) a_c\}$$
as $x'$ ranges over all nonempty prefixes of $\{\eta_{a_c}(e) a_c : e \in B_{a_c}\}$ (equivalently, the unlabelled ordered rooted tree on leaves $0, \dots, m_c - 1$ obtained by suppressing unary internal nodes of the trie of $\{\eta_{a_c}(e) a_c\}$). For $n_c = 0$, set $\mathrm{PT}_c(\mathcal{M}) := \emptyset$.

**Theorem 1.** Let $\mathcal{M} \in \mathcal{G}(\mathbf{n})$ be any finite eBWT multiset (in particular, any primitive necklace or periodic block).
1. *(Canonical bijection $(I_2, \mathrm{PT}) \leftrightarrow (I_2, \mathcal{T})$.)* On every block $B_c$ ($n_c \ge 1$), the depth-one column $L_c$ uniquely determines the derived multiset $D_{a_c}(\mathcal{M})$ and hence:
   - the $\omega$-equivalence leaf blocks of $\mathcal{T}(\mathcal{M})$ inside $B_c$ (each maximal contiguous run of rows in $B_c$ sharing an identical infinite $\omega$-rotation in $D_{a_c}(\mathcal{M})$; singletons for primitive necklaces); and
   - every return-aligned right-special interval $W(v) \subseteq B_c$ corresponding to a right-special factor $v \in \mathcal{L}(D_{a_c}(\mathcal{M}))$, together with its ordered $D_{a_c}$-children $\{W(v e) : e \in \mathrm{Ext}^+_{D_{a_c}(\mathcal{M})}(v)\}$.
   Every remaining interval $W' \in \mathcal{T}(\mathcal{M})$ inside $B_c$ lies strictly between some right-special node $W(v)$ and its children $\{W(v e)\}$, and equals
   $$W' = \bigcup_{e \in J \cap \mathrm{Ext}^+_{D_{a_c}(\mathcal{M})}(v)} W(v e)$$
   for a node $J \in \mathrm{PT}_c(\mathcal{M})$ with $|J \cap \mathrm{Ext}^+_{D_{a_c}(\mathcal{M})}(v)| \ge 2$. Conversely, for every $v$ and every $J \in \mathrm{PT}_c(\mathcal{M})$ with $J \cap \mathrm{Ext}^+_{D_{a_c}(\mathcal{M})}(v) \neq \emptyset$, the union above belongs to $\mathcal{T}(\mathcal{M})$; in particular, at $v = \varepsilon$ ($\mathrm{Ext}^+(\varepsilon) = B_{a_c}$), projecting the coarse intervals of $\mathcal{T}(\mathcal{M})|_{B_c}$ onto the equal-letter intervals $I_{c, e}$ of $F_c = \mathrm{sort}(L_c)$ recovers $\mathrm{PT}_c(\mathcal{M})$ exactly.
2. *(Return-rank-2 collapse.)* Whenever $m_c = |\mathcal{R}_{\mathcal{M}}(a_c)| \le 2$ for every $c$, there is a unique ordered rooted tree without unary internal nodes on $m_c$ leaves, so $\mathcal{T}(\mathcal{M})$ adds **zero** information beyond $(L_0, \dots, L_{k-1})$: the Level $2 \to 3$ map $\Psi_{3\to 2}$ is injective on the fibre of $(L_0, \dots, L_{k-1})$.
3. *(Degree-bounded Schröder fibre bound.)* Every internal node of $\mathrm{PT}_c(\mathcal{M})$ has out-degree at most $k$. Hence
   $$\bigl|\Psi_{3\to 2}^{-1}(L_0, \dots, L_{k-1})\bigr| \;\le\; \prod_{c : n_c \ge 1} s_{m_c}^{(k)} \;\le\; \prod_{c : n_c \ge 1} s_{m_c},$$
   where $s_m^{(k)}$ counts unlabelled ordered rooted trees on $m$ leaves with no unary internal nodes and internal degree $\le k$, and $s_m$ is the $m$-th little Schröder number ($s_1 = s_2 = 1$, $s_3 = 3$, $s_4 = 11$, $s_5 = 45$).
4. *(Self-Return Leaf Rigidity Lemma.)* A symbol $e \in B_{a_c}$ can satisfy $\eta_{a_c}(e) = a_c$ (equivalently $\lambda_c(e) = a_c$) **only if** leaf $e$ is a direct child of the root of $\mathrm{PT}_c(\mathcal{M})$ (no proper non-singleton interval $J \in \mathrm{PT}_c(\mathcal{M})$ with $1 < |J| < m_c$ contains $e$). Moreover, for $c = 0$ only $e = 0$ can be the self-return word, and for $c = k - 1$ only $e = m_{k-1} - 1$ can be the self-return word.
5. *(Refutation of $(I_2, M) \implies \mathrm{PT}$.)* Even knowing BOTH all depth-one columns $I_2 = (L_0, \dots, L_{k-1})$ AND the full bigram count matrix $M$ does **not** determine $\mathrm{PT}$ or $\mathcal{T}$:
   - *Quaternary witness ($N = 11$, $\mathbf{n} = (3, 4, 2, 2)$):* `ababcabcdbd` and `abcabcdabdb` share identical $I_2$ and $M = ((0,3,0,0),(1,0,2,1),(1,0,0,1),(1,1,0,0))$, yet have $\mathrm{PT}_a = (0, (1, 2))$ (complete return words `aba, abca, abcdbda`) vs $\mathrm{PT}_a = ((0, 1), 2)$ (`abca, abcda, abdba`).
   - *Ternary witness ($N = 13$, $\mathbf{n} = (4, 4, 5)$):* `abcacbacbbacc` and `abacacbbacbcc` share identical $I_2$ and $M = ((0,1,3),(2,1,1),(2,2,1))$, yet have $\mathrm{PT}_a = (0, ((1, 2), 3))$ (`abca, acba, acbba, acca`) vs $\mathrm{PT}_a = (0, (1, (2, 3)))$ (`aba, aca, acbba, acbcca`).

**Proof.**
1. By `return-derivation-branching-bwt.md` Theorem L1(2), the $\omega$-order of $D_{a_c}(\mathcal{M})$ matches the $\omega$-order of $B_c$ in $\mathrm{eBWT}(\mathcal{M})$ identically, and two rows in $B_c$ have equal $\omega$-rotations in $\mathcal{M}$ iff they have equal $\omega$-rotations in $D_{a_c}(\mathcal{M})$. Since $L_c = \mathrm{eBWT}(D_{a_c}(\mathcal{M}))$, inverting $L_c$ recovers every cycle of $D_{a_c}(\mathcal{M})$ and hence all $\omega$-equivalence leaf classes and all finite-depth right-special intervals $W(v)$ ($v \in \mathcal{L}(D_{a_c}(\mathcal{M}))$) together with their child partition $\{W(v e) : e \in \mathrm{Ext}^+(v)\}$.
   Now take ANY nonempty factor $w \in \mathcal{L}(\mathcal{M})$ starting with $a_c$. By `return-derivation-branching-bwt.md` Theorem L2(1)–(2), $w$ factors uniquely as $w = \eta_{a_c}(v) x'$ with $v \in B_{a_c}^*$ and $x'$ starting with $a_c$ containing no second $a_c$. If $x' = a_c$, $W(w) = W(v)$ is already a return-aligned interval of $D_{a_c}(\mathcal{M})$ (and equals the smallest right-special interval containing it, or a leaf class). If $x' \neq a_c$, then $W(w) = \bigcup_{e \in I_{a_c}(x') \cap \mathrm{Ext}^+(v)} W(v e)$. Letting $v^*$ be the unique maximal non-branching right extension of $v$ in $D_{a_c}(\mathcal{M})$ (so $W(v^*) = W(v)$), if $v^*$ is a leaf class then $W(w) = W(v^*)$; otherwise $v^*$ is right-special with $\mathrm{Ext}^+(v^*) = \mathrm{Ext}^+(v)$ (if $v^* = v$) or $W(w) = W(v^*)$ (if $v^* \neq v$, since every row in $W(v)$ starts with $v^*$ so either $x'$ matches the unique next letter $e_0$ of $v^*$, giving $W(w) = W(v^*)$, or misses it, impossible since $w \in \mathcal{L}(\mathcal{M})$). Thus every interval $W(w) \in \mathcal{T}(\mathcal{M})|_{B_c}$ is generated from $L_c$ and $\mathrm{PT}_c(\mathcal{M})$.
   Conversely, for any right-special $v$ of $D_{a_c}(\mathcal{M})$ and any node $J \in \mathrm{PT}_c(\mathcal{M})$ with $J \cap \mathrm{Ext}^+(v) \neq \emptyset$, pick a prefix $x'$ realising $J = I_{a_c}(x')$ (necessarily starting with $a_c$ and containing no second $a_c$ when $|J| \ge 2$, because $\{\eta_{a_c}(e) a_c\}$ is a prefix code; when $|J| = 1$, $J = \{e\}$ gives $W(v e)$, already realised by $\eta_{a_c}(v e) a_c$). Then $\eta_{a_c}(v) x' \in \mathcal{L}(\mathcal{M})$ has exact section $\bigcup_{e \in J \cap \mathrm{Ext}^+(v)} W(v e) \in \mathcal{T}(\mathcal{M})$. Finally, taking $v = \varepsilon$ ($\mathrm{Ext}^+(\varepsilon) = B_{a_c}$), a non-singleton contiguous interval $J = \{a, \dots, b\} \subseteq B_{a_c}$ belongs to $\mathrm{PT}_c(\mathcal{M})$ iff $\bigcup_{e=a}^b I_{c, e} \in \mathcal{T}(\mathcal{M})$ (for any context $w$ selecting $\bigcup_{e=a}^b I_{c, e}$ with $a < b$, $w$ cannot contain a second $a_c$ since two distinct return words $a, b$ occur in it, so $w = x'$ and $I_{a_c}(x') = J$). This proves exact mutual bijectivity.
2. Immediate from (1): $s_1 = s_2 = 1$.
3. Every internal node $u$ of the trie of $\{\eta_{a_c}(e) a_c\}$ branches on the next letter in $A$ (size $k$), so its out-degree is $\le k$.
4. If $\eta_{a_c}(e) = a_c$, then $\eta_{a_c}(e) a_c = a_c a_c$ has length $2$. Every other complete return word $\eta_{a_c}(e') a_c$ ($e' \neq e$) starts with $a_c a_d$ for some $d \neq c$, so $\mathrm{lcp}(a_c a_c, \eta_{a_c}(e') a_c) = a_c$. Hence no prefix $x'$ of length $\ge 2$ can match both $e$ and any $e' \neq e$, meaning $e$ is a direct child of the root of $\mathrm{PT}_c(\mathcal{M})$. When $c = 0$, $a_0 a_0 <_{\mathrm{lex}} a_0 a_d \cdots$ for all $d > 0$ forces $e = 0$; symmetrically $c = k - 1$ forces $e = m_{k-1} - 1$.
5. Direct verification of the two explicit pairs above (checked in `verify_all.py`). $\square$

---

## Theorem 2 (Ascent-Cut Classification of Level $1 \to 2$ Fibres)

**Theorem 2.** Let $\sigma \in \mathcal{G}(\mathbf{n})$ have local first-return tuple $\Phi_{\mathbf{n}}(\sigma) = (\pi_0, \dots, \pi_{k-1})$ and depth-one canonical columns $(L_0, \dots, L_{k-1})$.
1. *(Ascent-cut bijection.)* For each block $B_c$ ($n_c \ge 1$), define the **return-word boundary cut set**
   $$D_c(\sigma) := \{i \in \{0, \dots, n_c - 2\} : F_c[i] < F_c[i + 1]\}, \qquad F_c := \mathrm{sort}(L_c).$$
   Then $i \notin D_c(\sigma)$ if and only if rows $C_c + i$ and $C_c + i + 1$ have identical first-return times $\tau_c(C_c + i) = \tau_c(C_c + i + 1) = \tau$ and satisfy $F(\sigma^t(C_c + i)) = F(\sigma^t(C_c + i + 1))$ for all $1 \le t < \tau$. In particular,
   $$\mathrm{Des}(\pi_c) \;\subseteq\; D_c(\sigma) \;\subseteq\; \{0, \dots, n_c - 2\},$$
   and $L_c$ is canonically reconstructed from $(\pi_c, D_c(\sigma))$ via $L_c[\pi_c(i)] = F_c[i]$ where $F_c[i] = |\{d \in D_c(\sigma) : d < i\}|$.
2. *(Universal upper bound and exact tightness.)* For every $\boldsymbol{\pi} = (\pi_0, \dots, \pi_{k-1}) \in \prod_c S_{n_c}$,
   $$\bigl|\Psi_{2\to 1}^{-1}(\boldsymbol{\pi})\bigr| \;\le\; \prod_{c : n_c \ge 1} 2^{\,n_c - 1 - |\mathrm{Des}(\pi_c)|}.$$
   This upper bound is **tight** on nontrivial multi-letter instances: on primitive ternary necklaces at $\mathbf{n} = (3, 4, 2)$ ($N = 9$), $\boldsymbol{\pi} = (\mathrm{fwd}_3, \mathrm{fwd}_4, \mathrm{fwd}_2)$ achieves all $2^1 \cdot 2^2 \cdot 2^0 = 8$ ascent-cut tuples.
3. *(Unbounded fixed-$k = 3$ fibre growth.)* For every $m \ge 2$, the $m - 1$ primitive ternary necklaces of Parikh vector $(m + 1, m, 1)$ ($N = 2m + 2$),
   $$w_r := a^{m + 1 - r} (ab)^r b^{m - r} c \qquad (1 \le r \le m - 1),$$
   all share the exact local-cycle tuple $(\mathrm{fwd}_{m+1}, \mathrm{fwd}_m, (0))$, while realising $m - 1$ pairwise distinct depth-one columns $L_a$ (cut sets $D_a(w_1) = \{m - 1\}$ and $D_a(w_r) = \{m - r, m - 1\}$ for $2 \le r \le m - 1$).
4. *(Exact minimal separation thresholds on primitive ternary necklaces.)*
   - Level 2 separates from Level 1 minimally at $N = 5$ (`aaabc` vs `aabac`, both $\mathbf{n} = (3, 1, 1)$).
   - Level 2 separates from $(\mathcal{I}_1, \mathcal{T})$ minimally at $N = 6$ (4 classes, including `aacbac` vs `abacac` with $L_a = 120$ vs $110$, and `aabbbc` vs `ababcb`/`abacbb`).
   - $(\mathcal{I}_2, M)$ separates from $(\mathcal{I}_1, M)$ minimally at $N = 8$ (`ababacbc` vs `ababcacb`).

**Proof.**
1. By definition of $F_c = \mathrm{sort}(L_c)$, $F_c[i] = F_c[i+1]$ iff rows $C_c + i$ and $C_c + i + 1$ emit the exact same forward $a_c$-return word, i.e., follow the exact same letter sequence $F(\sigma^t(\cdot))$ for $t = 0, 1, \dots, \tau - 1$ until both simultaneously return to $B_c$ at step $\tau$. When this holds, strict block-monotonicity of $\sigma$ propagates $C_c + i < C_c + i + 1 \implies \sigma^t(C_c + i) < \sigma^t(C_c + i + 1)$ for all $t \le \tau$, giving $\pi_c(i) < \pi_c(i+1)$; contrapositively, $i \in \mathrm{Des}(\pi_c) \implies i \in D_c(\sigma)$. Since $\pi_c = \mathrm{FL}(L_c) = \mathrm{LF}(L_c)^{-1}$ and $L_c[j] = F_c[\mathrm{LF}(L_c)(j)]$, we have $L_c[\pi_c(i)] = F_c[i]$ for all $i \in [n_c]$.
2. Follows from (1) since there are $n_c - 1 - |\mathrm{Des}(\pi_c)|$ free ascent positions per block $B_c$. Tightness at $(3, 4, 2)$ is verified exhaustively in `verify_all.py` (witnesses: `aaabbbbcc`, `aaabbbccb`, `aaabcbbbc`, `aababbbcc`, `aababbccb`, `aabbbbcac`, `ababacbbc`, `ababbcacb`).
3. For $1 \le r \le m - 1$, note $w_r = a^{m + 2 - r} b (ab)^{r - 1} b^{m - r} c$ has unique letter `c`, hence is primitive, with Parikh vector $(m + 1, m, 1)$.
   - *$a$-rotations:* The initial $m + 1 - r$ positions start $a^{m+2-r} b \cdots < \dots < a^2 b \cdots$, followed by the $r$ positions starting $(ab)^j b^{m-r} c \cdots$ for $j = r, r - 1, \dots, 1$, which are strictly increasing because $(ab)^j b \cdots < (ab)^{j-1} b \cdots$ (at index $2j - 1$, $a < b$). Thus all $m + 1$ $a$-rotations appear in strictly increasing lexicographic order from left to right, giving $\pi_a(w_r) = \mathrm{fwd}_{m+1}$.
   - *$b$-rotations:* The first $r - 1$ occurrences of `b` start $b (ab)^{r - 1 - j} b^{m - r} c$ ($j = 0, \dots, r - 2$), strictly increasing with $j$ (comparing $a < b$), followed by the final run $b^{m - r + 1} c < b^{m - r} c < \dots < b c$ (since $b < c$). Thus all $m$ $b$-rotations appear in strictly increasing order from left to right, giving $\pi_b(w_r) = \mathrm{fwd}_m$; trivially $\pi_c(w_r) = (0)$.
   - *Depth-one column $L_a(w_r)$:* The outgoing $a$-return words in row order are `a` ($m + 1 - r$ times), `ab` ($r - 1$ times), and `a b^{m+1-r} c` ($1$ time). For $r = 1$ there are $2$ distinct return words (cut set $\{m - 1\}$); for $2 \le r \le m - 1$ there are $3$ distinct return words with multiplicities $(m + 1 - r, r - 1, 1)$, giving distinct cut sets $\{m - r, m - 1\}$.
4. Verified exhaustively for all primitive ternary necklaces $N \le 9$ in `verify_all.py`. $\square$

---

## Theorem 3 (Last-Letter Return Factorisation & Unconditional $(k - 1)$-Block Determinacy)

For each letter $d \in \{0, \dots, k - 1\}$ with $n_d \ge 1$, define the **last-letter return projection**
$$\lambda_d : B_{a_d} \longrightarrow A, \qquad \lambda_d(e) := \eta_{a_d}(e)[-1],$$
mapping each abstract depth-one return symbol $e \in B_{a_d}$ to the final letter of its spelled return word $\eta_{a_d}(e) \in a_d (A \setminus \{a_d\})^*$.

**Theorem 3.** Let $\sigma \in \mathcal{G}(\mathbf{n})$ be **any** eBWT permutation (primitive necklace, periodic block, or arbitrary multi-necklace multiset, with no connectivity assumption), with BWT word $L \in A^{\mathbf{n}}$, local permutations $(\pi_0, \dots, \pi_{k-1})$, and depth-one canonical columns $(L_0, \dots, L_{k-1})$.
1. *(Canonical BWT-through-depth-one factorisation.)* For every $d \in \{0, \dots, k - 1\}$ with $n_d \ge 1$:
   $$L|_{B_d} \;=\; \lambda_d \circ L_d, \qquad \text{and} \qquad \bigl|\lambda_d^{-1}(a_d)\bigr| \;\le\; 1.$$
2. *(Unconditional $(k - 1)$-Block Determinacy Theorem.)* For **any** omitted block index $c^* \in \{0, \dots, k - 1\}$, the pair
   $$\bigl(\pi_{c^*},\; (L|_{B_d})_{d \neq c^*}\bigr)$$
   **uniquely and constructively determines** the omitted block $L|_{B_{c^*}}$ and the full permutation $\sigma$ in $O(N)$ time and $O(N)$ space.
3. *(Information-preserving enrichment of Level 2 / Level 3 by $(k - 1)$ last-letter maps.)* Consequently, enriching Level 2 $(L_0, \dots, L_{k-1})$ (in fact just $\pi_{c^*}$ and $(L_d)_{d \neq c^*}$) with the $(k - 1)$-tuple of last-letter projections $(\lambda_d : B_{a_d} \to A)_{d \neq c^*}$ (total table size $\sum_{d \neq c^*} m_d$ letters in $A$) is **100% strictly injective** on all of $\mathcal{G}(\mathbf{n})$, with $O(N)$ reconstruction.
4. *(Codimension-1 sharpness.)* Omitting **two** blocks fails injectivity even when ALL of Level 3 ($\mathcal{I}_3$) AND the bigram matrix $M$ are supplied. Minimally at ternary $\mathbf{n} = (2, 2, 2)$ ($N = 6$), the three primitive necklaces
   $$[abacbc]\; (L = cb|ac|ba), \qquad [abcacb]\; (L = bc|ca|ba), \qquad [abcbac]\; (L = cb|ca|ab)$$
   share identical $\mathcal{I}_3$ (`I2 = ((1,0),(1,0),(1,0))`, singleton deeper sections) and identical $M = ((0,1,1),(1,0,1),(1,1,0))$, while each pair agrees on a different one of the three BWT blocks ($L|_{B_a} = cb$, $L|_{B_b} = ca$, $L|_{B_c} = ba$ respectively).

**Proof.**
1. For any row $r \in B_d$, $L_d[r - C_d] = e$ means the excursion arriving at $r$ from its previous $B_d$-visit spells the return word $\eta_{a_d}(e)$. Its final letter $\eta_{a_d}(e)[-1] = \lambda_d(e)$ is therefore the letter immediately preceding row $r$ in its cycle, which by definition is $L[r]$. Since every return word $\eta_{a_d}(e)$ of length $\ge 2$ begins with $a_d$ and contains no subsequent occurrence of $a_d$, its final letter lies in $A \setminus \{a_d\}$; only the length-$1$ return word $\eta_{a_d}(e) = a_d$ can satisfy $\lambda_d(e) = a_d$, so $|\lambda_d^{-1}(a_d)| \le 1$.
2. Given $\pi_{c^*}$ (of length $n_{c^*}$) and $(L|_{B_d})_{d \neq c^*}$ (of lengths $n_d$):
   - Counting occurrences of each letter $a_c$ inside $L|_{B_d}$ gives $M_{c, d}$ and the exact sorted target sets $T_{c, d} = \{r \in B_d : L[r] = a_c\}$ for all $c \in [k]$ and all $d \neq c^*$.
   - Row sums $n_c = \sum_d M_{c, d}$ determine $M_{c, c^*} = n_c - \sum_{d \neq c^*} M_{c, d}$ for all $c \in [k]$, hence all source intervals $S_{c, d} \subseteq B_c$.
   - Because $\sigma|_{S_{c, d}}$ is the unique strictly increasing bijection $S_{c, d} \to T_{c, d}$, $\sigma(x)$ is completely determined for EVERY $x \in [N] \setminus \bigcup_{c=0}^{k-1} S_{c, c^*}$ (i.e., every transition not entering $B_{c^*}$).
   - On the diagonal interval $S_{c^*, c^*} \subseteq B_{c^*}$, $\sigma(x) = C_{c^*} + \pi_{c^*}(x - C_{c^*})$ is directly given by $\pi_{c^*}$.
   - Every remaining $x \in B_{c^*} \setminus S_{c^*, c^*}$ satisfies $\sigma(x) \notin B_{c^*}$. Because $\sigma$ is a bijection on finite $[N]$, the forward orbit $x, \sigma(x), \sigma^2(x), \dots$ uses exclusively known transitions outside $B_{c^*}$ until reaching a unique exit vertex $y(x) \in \bigcup_{d \neq c^*} S_{d, c^*}$ whose next step re-enters $B_{c^*}$. By definition of first return to $B_{c^*}$, $\sigma(y(x)) = C_{c^*} + \pi_{c^*}(x - C_{c^*})$.
   - Since $|B_{c^*} \setminus S_{c^*, c^*}| = n_{c^*} - M_{c^*, c^*} = \sum_{d \neq c^*} M_{d, c^*} = |\bigcup_{d \neq c^*} S_{d, c^*}|$ and distinct $x \in B_{c^*} \setminus S_{c^*, c^*}$ have disjoint forward excursions until returning to $B_{c^*}$, $x \mapsto y(x)$ is a bijection onto $\bigcup_{d \neq c^*} S_{d, c^*}$. Any cycle of $\sigma$ disjoint from $B_{c^*}$ lies wholly inside $[N] \setminus (B_{c^*} \cup \bigcup_{d \neq c^*} S_{d, c^*})$, where $\sigma$ was already determined in step 3. Thus $\sigma$ (and $L[r] = F(\sigma^{-1}(r))$) is uniquely determined on all of $[N]$. Each vertex outside $B_{c^*}$ on a returning excursion is visited at most once across all walks, giving total time and space $O(N)$.
3. Immediate from (1) and (2): $(\lambda_d, L_d)$ yields $L|_{B_d}$ for all $d \neq c^*$, and $L_{c^*}$ yields $\pi_{c^*} = \mathrm{FL}(L_{c^*})$.
4. Direct verification of `abacbc`, `abcacb`, `abcbac` (`verify_all.py`). $\square$

---

## Theorem 4 (Return-Rank Upper Bound and Super-Factorial $\{1, 2\}^k$ Collapse for Level $3 \to 4$ Fibres)

**Theorem 4.** Let $k \ge 2$ and $\mathbf{n} \in \mathbb{Z}_{\ge 1}^k$.
1. *(Universal return-rank upper bound.)* Fix any depth-one column tuple $(L_0, \dots, L_{k-1})$ with return-word alphabet sizes $m_c = |\mathrm{alph}(L_c)| \ge 1$, and choose $c^* \in \arg\max_c m_c$. Then every Level-3 (and Level-2) fibre on $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ (and in fact on all of $\mathcal{G}(\mathbf{n})$) satisfies
   $$\bigl|\Psi_{4\to 3}^{-1}((L_c), \mathcal{T})\bigr| \;\le\; \bigl|\Psi_{4\to 2}^{-1}(L_0, \dots, L_{k-1})\bigr| \;\le\; \prod_{d \neq c^*} \beta_d(k, m_d),$$
   where
   $$\beta_d(k, m) := \begin{cases} k(k - 1)^{m - 1} & \text{if } d \in \{0, k - 1\}, \\ (k - 1 + m)(k - 1)^{m - 1} & \text{if } 0 < d < k - 1. \end{cases}$$
   Moreover, if $\mathrm{PT}_d$ is also fixed and the extreme leaf ($0$ for $d = 0$, $m_d - 1$ for $d = k - 1$) is not a direct child of the root of $\mathrm{PT}_d$, $\beta_d(k, m_d)$ tightens to $(k - 1)^{m_d}$; for an interior $d$, $m_d$ in $(k - 1 + m_d)$ tightens to the number $r_d \le m_d$ of root-child leaves of $\mathrm{PT}_d$.
2. *(Uniformly bounded fibres for bounded return rank.)* Over any fixed alphabet size $k$, on every family of words whose depth-one return ranks satisfy $m_d \le R$ (in particular, all BWT-clustering words where $m_d \le k$ by `return-derivation-branching-bwt.md` L3, and all Arnoux–Rauzy / $k$-IET / dendric words with $m_d \le k$), every Level-2 and Level-3 fibre has cardinality bounded by a constant depending only on $(k, R)$, independent of word length $N \to \infty$.
3. *(Universal $\{1, 2\}^k$ Collapse Theorem — double-factorial lower bound.)* For every $k \ge 3$ and every Parikh vector $\mathbf{n} \in \{1, 2\}^k$ (having $r$ letters of multiplicity $2$ and $s = k - r$ letters of multiplicity $1$), **all** primitive necklaces in $\mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ collapse into a **single** Level-3 canonical context-family fibre, of exact cardinality
   $$\bigl|\mathcal{N}_{\mathrm{prim}}(\mathbf{n})\bigr| \;=\; \frac{(2r + s)! / 2^r \;-\; \mathbf{1}_{s = 0}\, r!}{2r + s}.$$
   In particular, for $\mathbf{n} = (2, 2, \dots, 2)$ ($N = 2k$, $k \ge 3$), this single Level-3 fibre has exact size
   $$\bigl|\mathcal{N}_{\mathrm{prim}}(2^k)\bigr| \;=\; \frac{(2k - 1)!}{2^k} - \frac{(k - 1)!}{2}$$
   ($14$ at $k=3$, $312$ at $k=4$, $11{,}328$ at $k=5$, $623{,}640$ at $k=6$, $48{,}648{,}240$ at $k=7$, and $5{,}108{,}100{,}480$ at $k=8$, compared with $(k - 1)! = 2, 6, 24, 120, 720, 5{,}040$ for the doublet subfamily contained inside it).

**Proof.**
1. By Theorem 3(3), each element of $\Psi_{4\to 2}^{-1}(L_0, \dots, L_{k-1})$ is uniquely determined by $(\lambda_d)_{d \neq c^*}$, where $\lambda_d : [m_d] \to [k]$ satisfies $|\lambda_d^{-1}(d)| \le 1$. For an interior $d$, either $\lambda_d$ avoids $d$ ($(k-1)^{m_d}$ maps) or sends one of the $m_d$ symbols (or $r_d$ root-child leaves, by Theorem 1(4)) to $d$ and the remaining $m_d - 1$ symbols to $[k] \setminus \{d\}$ ($m_d (k-1)^{m_d - 1}$ maps), totalling $(k - 1 + m_d)(k - 1)^{m_d - 1}$. For an extreme letter $d \in \{0, k-1\}$, Theorem 1(4) allows at most ONE designated symbol ($e = 0$ resp. $m_d - 1$) to map to $d$, giving $(k - 1)^{m_d} + (k - 1)^{m_d - 1} = k (k - 1)^{m_d - 1}$ maps (or $(k-1)^{m_d}$ when that leaf is not a root-child of $\mathrm{PT}_d$).
2. Immediate from (1), since $\prod_{d \neq c^*} \beta_d(k, R)$ depends only on $k$ and $R$.
3. Let $[T] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$ with $\mathbf{n} \in \{1, 2\}^k$.
   - Every letter $c$ with $n_c = 1$ has $L_c = (0)$, $m_c = 1$, and trivial singleton $\mathrm{PT}_c$.
   - Every letter $c$ with $n_c = 2$ has two cyclic return words $r_1, r_2$ to $a_c$; if $r_1 = r_2$ then $T = r_1^2$ would not be primitive, contradiction. Hence $m_c = 2$ and the unique $2$-cycle forces $L_c = (1, 0)$ for EVERY $[T] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$!
   - Because $m_c \le 2$ for every $c$, Theorem 1(2) forces $\mathrm{PT}_c$ and therefore the entire interval tree $\mathcal{T}(T)$ (all singletons below each $B_c$) to be identical across ALL $[T] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n})$.
   - For the cardinality: there are $(2r + s)! / 2^r$ linear words of Parikh vector $\mathbf{n}$. If $s \ge 1$, some letter occurs once, so every linear word is primitive and has $2r + s$ distinct rotations, giving $(2r + s)! / (2^r (2r + s))$. If $s = 0$, the only non-primitive words of Parikh vector $2^k$ are squares $u^2$ where $u$ is a permutation of $A$ ($k!$ words); subtracting them leaves $((2k)!/2^k - k!)/(2k) = (2k - 1)!/2^k - (k - 1)!/2$ primitive necklaces. Every doublet necklace has Parikh vector $2^k$, so the $(k - 1)!$ doublet family sits strictly inside this single fibre. $\square$

---

## Theorem 5 (Sparse-Indegree Uniqueness Theorem and Exact Enrichment Hierarchy)

**Theorem 5.** Let $\sigma \in \mathcal{G}(\mathbf{n})$ have local first-return permutations $\mathcal{I}_1 = (\pi_0, \dots, \pi_{k-1})$ and bigram count matrix $M = (M_{c, d})$.
1. *(Sparse-Indegree Uniqueness Theorem.)* If there exists a block $c^* \in \{0, \dots, k - 1\}$ such that every other column $d \neq c^*$ of $M$ has at most one nonzero off-diagonal entry,
   $$\bigl|\{c \neq d : M_{c, d} > 0\}\bigr| \;\le\; 1 \qquad \text{for all } d \neq c^*,$$
   then $(\mathcal{I}_1, M)$ **uniquely and constructively determines** $\sigma$ and $L$ in $O(N)$ time.
2. *(Corollary 5a: Sentinel Binary BWT / Ternary $\min n_c = 1$ Reconstruction.)* Every ternary primitive necklace with $\min(n_a, n_b, n_c) = 1$ — in particular, every sentinel-terminated binary word $T = a W$ ($W \in \{b, c\}^+$, $n_b, n_c \ge 1$) — is **uniquely determined in $O(N)$ time by $(\mathcal{I}_1, M)$** (even without $L_c$ or $\mathcal{T}$). In contrast, without $M$, sentinel binary words $a W$ have Level-3 fibres of size $6$ at $|W| = 4$ and $\ge 3$ for all $|W| \ge 3$ (e.g. $a b^2 c^{m-2}$, $a b c^{m-2} b$, $a c^{m-2} b^2$).
3. *(Corollary 5b: Complete separation of the doublet family.)* Every cyclic doublet necklace $c_{\tau(1)}^2 \cdots c_{\tau(k)}^2$ has off-diagonal indegree $1$ in every column of $M$, so $(\mathcal{I}_1, M)$ (indeed $M$ alone) separates all $(k - 1)!$ doublet necklaces into singletons.
4. *(Exact refutation hierarchy of weaker enrichments.)* On primitive necklaces, none of the following enrichments of Level 3 restores injectivity:
   - $(\mathcal{I}_3, M)$: fails minimally at ternary $N = 6$ (`abacbc`, `abcacb`, `abcbac`) and quaternary $N = 6$ (`abacbd`, `abdacb`).
   - $(\mathcal{I}_3, \text{1-letter branching edge labels on every }\mathrm{PT}_c)$: fails minimally at ternary $N = 6$ (`abacbc`, `abcacb`, `abcbac`, where every $\mathrm{PT}_c$ branches only at the root on the same two letters).
   - $(\mathcal{I}_3, M, L|_{B_d})$ for any single block $d$: fails minimally at ternary $N = 6$ (`abacbc`, `abcacb`, `abcbac`).
   - $(\mathcal{I}_3, M, (|\eta_{a_c}(e)|)_{c, e})$ (all return-word lengths at every letter): fails minimally at quaternary $N = 8$ (`aabbacbd` vs `aabdacbb`, 12 colliding pairs at `abcd` $N = 8$, both having `ret_a` lengths $(1, 3, 4)$).

**Proof.**
1. For every $d \neq c^*$, the diagonal source interval $S_{d, d} = [C_d + \sum_{j < d} M_{d, j},\; C_d + \sum_{j \le d} M_{d, j})$ is fixed by $M$, so its diagonal target set $T_{d, d} = C_d + \pi_d(S_{d, d} - C_d)$ is fixed by $(\pi_d, M)$. Because at most one letter $c \neq d$ satisfies $M_{c, d} > 0$, every remaining position $r \in B_d \setminus T_{d, d}$ must carry that unique off-diagonal letter $a_c$ in $L|_{B_d}$. Hence $L|_{B_d}$ is completely fixed for all $d \neq c^*$; applying Theorem 3(2) with $\pi_{c^*}$ reconstructs $\sigma$ and $L|_{B_{c^*}}$ uniquely in $O(N)$ time.
2. Let $e \in \{a, b, c\}$ satisfy $n_e = 1$. Since $T$ is a primitive ternary necklace, $M_{e, e} = 0$, so there are unique letters $d_1, d_2 \neq e$ with $M_{e, d_1} = 1$ and $M_{d_2, e} = 1$. Let $f$ be the third letter ($\{a, b, c\} \setminus \{e, d_1\}$). Column $e$ has off-diagonal indegree $1$ (only $d_2$ enters $B_e$), and column $f$ has $M_{e, f} = 0$, so column $f$ has off-diagonal indegree $\le 1$ (only $d_1$ can enter $B_f$). Setting $c^* := d_1$ satisfies (1). For $a b^2 c^{m-2}, a b c^{m-2} b, a c^{m-2} b^2$ ($m \ge 3$): $n_a = 1$ gives $L_a = (0)$, $n_b = 2$ gives $L_b = (1, 0)$ (primitivity), and $c$ occurs in a single run $c^{m-2}$ followed by $a$ or $b < c$, giving $L_c = (1^{m-3} 0)$ (two return words `c` and `c...`), so all three have $m_a \le 2, m_b = 2, m_c = 2$ and identical Level 3 by Theorem 1(2).
3. Direct check: in any doublet arrangement, each letter $d$ is preceded by $d$ once and by one unique predecessor letter $c \neq d$ once, so every column has off-diagonal indegree $1$.
4. All minimal witnesses verified exhaustively in `verify_all.py`. $\square$

---

## Theorem 6 (Canonical Four-Layer Structural Decomposition and Exact Dependencies)

Every $\sigma \in \mathcal{G}(\mathbf{n})$ (in particular, every primitive necklace) admits a canonical representation across four nested structural layers:
$$\sigma \;\longleftrightarrow\; \Bigl(\underbrace{\boldsymbol{\pi}}_{\text{local routing}},\; \underbrace{\mathbf{D}}_{\text{return-word cuts}},\; \underbrace{\mathbf{PT}}_{\text{return prefix geometry}},\; \underbrace{(\lambda_d)_{d \neq c^*}}_{\text{residual last-letter assembly}}\Bigr)$$
subject to **strict, non-trivial inter-layer dependencies** (this is a dependent tower of fibrations, **not** an independent Cartesian product):
1. **Layer 1 ($\boldsymbol{\pi}$):** Constrained globally by $\boldsymbol{\pi} \in \operatorname{im}(\Phi_{\mathbf{n}}) \subsetneq \prod_c S_{n_c}$ (`multiletter-local-cycle-compatibility.md`, `ebwt-multi-necklace-first-return.md`).
2. **Layer 2 ($\mathbf{D}$ given $\boldsymbol{\pi}$):** Constrained per block by $\mathrm{Des}(\pi_c) \subseteq D_c \subseteq \{0, \dots, n_c - 2\}$ (Theorem 2), and jointly across blocks by global realisability (e.g., at ternary $(4, 4, 4)$, at most 26 of 64 locally admissible ascent-cut tuples are realised at the largest fibre).
3. **Layer 3 ($\mathbf{PT}$ given $\mathbf{L}$):** Constrained by leaf counts $m_c = |D_c| + 1$, internal degree $\le k$, and Self-Return Leaf Rigidity (Theorem 1). Layer 3 is genuinely independent of $(\mathbf{L}, M)$ (Theorem 1(5)), yet together with $\mathbf{L}$ it generates the entire interval tree $\mathcal{T}$ and all return-boundary links $H(P)$.
4. **Layer 4 ($(\lambda_d)_{d \neq c^*}$ given $\mathbf{L}$):** Acts as an exact **section** of $\mathcal{I}_4 \to \mathcal{I}_2$ (Theorem 3(3)): together with $\mathbf{L}$ (in fact just $\pi_{c^*}$ and $(L_d)_{d \neq c^*}$), Layer 4 uniquely reconstructs $\sigma$, thereby regenerating BOTH $M$ and Layer 3 ($\mathbf{PT}$, $\mathcal{T}$, $H(P)$) as consequences! Conversely, Layer 3 ($\mathbf{PT}$) restricts which Layer 4 maps $\lambda_d$ are compatible with a fixed Level-3 fibre (via Theorem 1(4) and branching-order consistency).

### Conceptual distinctions preserved by this decomposition
- **Locating vs operating:** Given a byte string $w$, *locating* its interval $W \in \mathcal{T}$ requires spelling/navigation data (e.g. truncated $\eta_{a_c}$ to depth $|x'| - |w|$ as in `return-derivation-branching-bwt.md` L2). Once $W \subseteq B_c$ is *already located*, *operating* on $W$ to produce $L_W$ requires only $L_c$ and $W$ (Depth-One Sufficiency).
- **Informational sufficiency vs computational cost:** Showing $(L_c, \mathrm{PT}_c)$ determines $\mathcal{T}$ and all $L_W$ is an informational equivalence; materialising $L_W$ by excursion tracing takes up to $O(|B_c|)$ time per section. Showing $(\pi_{c^*}, (L_d, \lambda_d)_{d \neq c^*})$ determines $\sigma$ is both informationally sufficient AND $O(N)$ constructive, whereas *enumerating* an unenriched Level-2/3 fibre searches $\prod_{d \neq c^*} \beta_d(k, m_d)$ candidates (fast when $m_d$ is small, exponential in $m_d$ in general).
- **Two dual minimal enrichments of $\mathcal{I}_3$:**
  - *Dual A (One-section return spelling):* $(L_{c^*}, \eta_{a_{c^*}})$ at a single section $c^*$ (total dictionary length $\sum_{e} |\eta_{a_{c^*}}(e)| \le N$; ignores the other $k - 1$ columns and $\mathcal{T}$).
  - *Dual B ($(k - 1)$-block last-letter projection):* $(\pi_{c^*}, (L_d, \lambda_d)_{d \neq c^*})$ (total enrichment size $\sum_{d \neq c^*} m_d$ letters in $A$, independent of $N$ whenever return ranks $m_d$ are bounded; further reduced to zero blocks for every column of off-diagonal indegree $\le 1$ once $M$ is known).

---

## Theorem 7 (Exact Delimitation on Periodic Blocks and General eBWT Multisets)

**Theorem 7.** Let $A = \{a_0 < \dots < a_{k-1}\}$, $\mathbf{n} \in \mathbb{Z}_{\ge 0}^k$, and $\mathcal{M} \in \mathcal{G}(\mathbf{n})$.
1. *(Unconditional Depth-One Sufficiency and Prefix-Trie Reduction on all $\mathcal{G}(\mathbf{n})$.)* For **every** eBWT multiset $\mathcal{M} \in \mathcal{G}(\mathbf{n})$ — including every periodic block $U^m$ ($m \ge 1$, represented by $\{[U]^m\}$), duplicate necklaces, unary components, and disconnected supports — and every nonempty context section $W \subseteq B_c$ of $\mathcal{M}$, the canonical child column $L_W$ is uniquely reconstructed from $(L_c, B_c, W)$ by the depth-one code-sequence formula $L_W(j) = F_W(\rho_W(j))$. Likewise, Theorem 1(1) holds identically on all of $\mathcal{G}(\mathbf{n})$.
2. *(Return-boundary link delimitation: $\infty$-gaps.)* On periodic blocks $U^m$ ($m \ge 2$) and eBWT multisets with duplicate necklaces, adjacent rows sharing identical $\omega$-rotations have $\mathrm{lcp}(i, i + 1) = \infty$ (an **$\infty$-gap**, not a finite branching prefix $P_g$). Every $\infty$-gap lies inside every context containing its two rows and separates no return words (contributing $0$ to $F_W$ for all $W$). With duplicate $\omega$-rotations collapsed into multiplicity-$m$ leaves of the compact $\omega$-rotation trie, the Return-Boundary Theorem ($(L_W)_{W \in \mathcal{T}} \leftrightarrow ((\pi_c), H(P)\text{ on finite gaps})$) extends without exception to all of $\mathcal{G}(\mathbf{n})$.
3. *(Exact Binary Reconstruction Delimitation on $\mathcal{G}(n_0, n_1)$.)* Let $k = 2$ and $n_0, n_1 \ge 0$.
   - **Primitive binary necklaces ($\mathcal{G}_1(n_0, n_1)$):** Level 1, Level 2, and Level 3 are all **strictly injective** (`ebwt-multi-necklace-first-return.md`, Theorem L3(4)).
   - **Valid periodic binary blocks ($T = U^m$, $m \ge 1$):** If $n_0 = 0$ or $n_1 = 0$, $|\mathcal{G}(n_0, n_1)| = 1$ trivially. If $n_0, n_1 \ge 1$, the primitive root $U$ contains both letters, so every cycle of $\sigma$ meets both $B_0$ and $B_1$, yielding $c(\sigma) = c(\pi_0) = c(\pi_1) = m$; by cycle-stratified injectivity (L3(4)), **Level 1 (restricted to valid periodic binary blocks)**, **Level 2**, and **Level 3** are all **strictly injective** with zero exceptions.
   - **General binary eBWT multisets ($\mathcal{G}(n_0, n_1)$):**
     - *Level 1 ($\mathcal{I}_1$):* Injective everywhere except on $(\mathrm{id}_{n_0}, \mathrm{id}_{n_1})$, whose fibre is $\{\sigma^{(s)} : 0 \le s \le \min(n_0, n_1)\}$ of size $\min(n_0, n_1) + 1$ ($\sigma^{(s)} \leftrightarrow \{[a]^{n_0 - s}, [ab]^s, [b]^{n_1 - s}\}$).
     - *Level 2 ($\mathcal{I}_2$) AND Level 3 ($\mathcal{I}_3$):*
       - Whenever **$n_0 \neq n_1$**, BOTH Level 2 and Level 3 are **100% strictly injective (zero exceptions)**!
       - Whenever **$n_0 = n_1 = m \ge 1$**, BOTH Level 2 and Level 3 have **exact single non-singleton fibre of size $2$**, namely
         $$\bigl\{\{[a]^m, [b]^m\}\ (L = a^m b^m),\quad \{[ab]^m\} = [(ab)^m]\ (L = b^m a^m)\bigr\},$$
         which share $L_a = 0^m$, $L_b = 0^m$, and $\mathcal{T} = \{B_a, B_b\}$.

**Proof.**
1. For any $r \in W \subseteq B_c$, $r$ lies on a cycle $C$ of $\sigma$, and $C \cap B_c$ is a cycle of $\pi_c = \mathrm{FL}(L_c)$. Walking forward along $\psi_c = \mathrm{FL}(L_c)$ from $r$ stays within $C \cap B_c$ and returns to $W$ in finitely many steps, spelling a sequence of depth-one codes $e_0, \dots, e_{t-1} \in B_{a_c}$ whose concatenation $\eta_{a_c}(e_0 \cdots e_{t-1})$ is the exact $W$-return word of $r$. By `return-derivation-branching-bwt.md` Theorem L1(1), $\{\eta_{a_c}(e) a_c\}$ is a prefix code for ALL $\mathcal{M} \in \mathcal{G}(\mathbf{n})$, so $\eta_{a_c}$ is injective on $B_{a_c}^*$; hence two rows $r_1, r_2 \in W$ (even in different cycles or duplicate necklaces) have equal $W$-return words iff their code sequences match. By Theorem L1(2), the $W$-rows are order-isomorphic to $\mathrm{eBWT}(D_w(\mathcal{M}))$, and complete return words $\{r w\}$ form a prefix code, so equal-$W$-return classes are contiguous in row order along $W$ (identical copies sit consecutively under stable $\mathrm{LF}$). Stable ranking on $L_c$ maps copy $q$ of a duplicated rotation to copy $q$ of its predecessor, so $\rho_W$ induced from $\mathrm{LF}(L_c)$ matches $\mathrm{LF}_{D_w(\mathcal{M})}$ identically. Theorem 1(1) was already proved for all $\mathcal{M} \in \mathcal{G}(\mathbf{n})$.
2. Adjacent rows with identical $\omega$-rotations have identical prefixes of every length, hence identical return words at every context $W$; all finite gaps $P_g$ inherit the exact proof of the Return-Boundary Theorem because right-specialness of proper suffixes of $P_g$ holds identically on the compact trie of distinct $\omega$-rotations of $\mathcal{M}$.
3. By Theorem L3 of `ebwt-multi-necklace-first-return.md`, the only non-singleton Level-1 fibre in $\mathcal{G}(n_0, n_1)$ is $\Phi_{n_0, n_1}^{-1}(\mathrm{id}_{n_0}, \mathrm{id}_{n_1}) = \{\sigma^{(s)} : 0 \le s \le \min(n_0, n_1)\}$, where $\sigma^{(s)}$ represents $\{[a]^{n_0 - s}, [ab]^s, [b]^{n_1 - s}\}$. Compute $(L_a, L_b)$ of $\sigma^{(s)}$ directly:
   - In $B_a$, the $n_0 - s$ occurrences of $[a]$ have return word `a`, and the $s$ occurrences of $[ab]$ have return word `ab` (`aa < aba`). Hence:
     $$L_a(\sigma^{(s)}) = \begin{cases} 0^{n_0} & \text{if } s = 0 \text{ or } s = n_0, \\ 0^{n_0 - s} 1^s & \text{if } 0 < s < n_0. \end{cases}$$
   - Symmetrically, in $B_b$, the $s$ occurrences of $[ab]$ have return word `ba`, and the $n_1 - s$ occurrences of $[b]$ have return word `b` (`bab < bb`). Hence:
     $$L_b(\sigma^{(s)}) = \begin{cases} 0^{n_1} & \text{if } s = 0 \text{ or } s = n_1, \\ 0^s 1^{n_1 - s} & \text{if } 0 < s < n_1. \end{cases}$$
   - Every $s$ with $0 < s < \min(n_0, n_1)$ is uniquely identified by the count of $1$'s in $L_a(\sigma^{(s)})$.
   - At $s = \min(n_0, n_1)$: if $n_0 \neq n_1$ (say $n_0 > n_1$), then $0 < s = n_1 < n_0$, so $L_a(\sigma^{(n_1)}) = 0^{n_0 - n_1} 1^{n_1} \neq 0^{n_0} = L_a(\sigma^{(0)})$, separating $s = n_1$ from $s = 0$! Symmetrically if $n_1 > n_0$, $L_b$ separates $s = n_0$ from $s = 0$.
   - Only when $n_0 = n_1 = m \ge 1$ do $s = 0$ ($\{[a]^m, [b]^m\}$) and $s = m$ ($\{[ab]^m\}$) both yield $(L_a, L_b) = (0^m, 0^m)$; since all $m$ rows in $B_a$ (and all $m$ in $B_b$) have identical $\omega$-rotations in both multisets, both also have $\mathcal{T} = \{B_a, B_b\}$. Finally, $\{[a]^m, [b]^m\}$ has two distinct primitive components and is not a single periodic block $U^m$, so restricting to valid periodic blocks leaves zero collisions. $\square$

---

## Boundary cases and open questions

- **Boundary cases verified (`verify_all.py`):**
  - $N = 0$: empty permutation, empty columns, empty tree, empty $M$; all bijections and Theorem 3(2) hold vacuously.
  - $k = 1$: for $n_0 = 1$, unique primitive word $a_0$ with $I_1 = ((0,),)$, $I_2 = ((0,),)$, $\mathcal{T} = \{(0,)\}$; for $n_0 = m \ge 2$, unique periodic block $a_0^m$ with $I_1 = (\mathrm{id}_m,)$, $I_2 = (0^m,)$, $\mathcal{T} = \{B_0\}$.
  - Empty blocks ($n_c = 0$ inside a larger alphabet $A$): omitted cleanly with $L_c = \emptyset$, $\mathrm{PT}_c = \emptyset$; Theorem 3(2) works even when $n_{c^*} = 0$ (all blocks are given!).
- **Open questions left open:**
  1. *(Fixed-$k = 3$ asymptotic Level-3 fibre growth.)* For fixed ternary alphabet $k = 3$, is $\sup_{[T] \in \mathcal{N}_{\mathrm{prim}}(\mathbf{n}),\, \sum n_c = N} |\Psi_{4\to 3}^{-1}(\mathcal{I}_3(T))|$ bounded as $N \to \infty$ (our exhaustive checks up to $N = 10$, exact Parikh checks at $(4,4,4)$ and $(2,4,4)$, and 2,323 run-rich probes up to $N = 20$ never exceeded size $14$, attained at $(2,2,2)$, and never exceeded size $3$ for $(\mathcal{I}_3, M)$ on ternary!), or does there exist an unbounded ternary family with growing return ranks $m_a, m_b, m_c \to \infty$?
  2. *(Exact image characterisation of $\mathrm{PT}_c$ given $L_c$.)* Which tuples $(\mathrm{PT}_0, \dots, \mathrm{PT}_{k-1})$ of degree-$\le k$ ordered trees on $m_c$ leaves are jointly realisable with a given depth-one tuple $(L_0, \dots, L_{k-1})$?
  3. *(Independent second-reader check.)* All proofs above are independently written here and verified computationally over stated finite bounds; they have not yet been independently second-reader checked.
