# Investigation Log: Complete Bifix Codes, Cut-Advance Permutations, and Finite-Index Bases on Finite Cyclic Dendric Words

- **Claim ID:** `factorisation-and-periodicity--cyclic-dendric-bifix-codes`
- **Mechanism:** `dendric:cyclic-bifix-codes-cut-advance-and-finite-index-bases`
- **Draws on:** `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`
- **Started:** 2026-12-06 UTC

## 1. Bounded Question and Research Objectives

For finite cyclic words $[w]$ of length $N$ over a finite alphabet $A$ ($|A| = d \ge 2$, $\mathrm{Alph}(w) = A$), study finite bifix codes $Z \subset L([w]) \setminus \{\varepsilon\}$ and the transfer of the Berthé–De Felice–Dolce–Leroy–Perrin–Reutenauer–Rindone (BDDLPRR, 2015) bifix-code theory from minimal dendric shifts to pre-saturation $M$-dendric finite cyclic words.

Specifically, settle four interlocking questions with proofs, exact algorithms, and sharp minimal counterexamples:

1. **Universal Cut-Advance & Completeness Theory (arbitrary cyclic words $[w]$):**
   - Equivalence of $L([w])$-maximality, prefix-completeness, suffix-completeness, and bijectivity of the cut-advance map $\tilde{\phi}_Z: \mathbb{Z} \to \mathbb{Z}$, $\tilde{\phi}_Z(i) = i + |z^+(i)|$, projecting to $\phi_Z \in \mathrm{Sym}(\mathbb{Z}/N\mathbb{Z})$.
   - Constant-Straddle / Cyclic Parse-Degree Law: $c_Z(j) = \#\{i \in \mathbb{Z} : i \le j < \tilde{\phi}_Z(i)\} \equiv k = \frac{1}{N} \sum_{i=0}^{N-1} |z^+(i)| = \sum_{O \in \mathrm{Orb}(\phi_Z)} w(O) \in \mathbb{Z}_{\ge 1}$.
   - Relation between cyclic parse degree $d_{[w]}(Z)$, internal-factor parse degree $d_{L([w])}(Z)$, and $L_{\le L}([w])$-maximality vs $L([w])$-maximality.

2. **Cardinality Law and Finite-Index Basis Theorem on $M$-Dendric Cyclic Words:**
   - Exact horizon hypotheses on $Z$ (in terms of $\max_{z \in Z} |z|$, internal factors $I(Z)$, and the dendricity horizon $M = M_{\max}([w])$) under which:
     - **Cardinality Law:** $|Z| = k(d - 1) + 1$;
     - **Finite-Index Basis Theorem:** $Z$ is a free basis of a subgroup $\langle Z \rangle \le F_A$ of finite index $[F_A : \langle Z \rangle] = k$ (equivalently, the Stallings folded graph $\mathrm{St}(Z)$ is a $d$-regular $k$-vertex connected covering of the bouquet $R_d$).
   - Sharp minimal counterexamples across every boundary:
     - saturation failure ($\max |z|$ or internal-factor length exceeding $M$);
     - non-dendric failure (disconnected extension graphs, cyclic extension graphs / neutral non-dendric cyclic words on $d = 2, 3$);
     - separation between $|Z| = k(d-1)+1$ holding and the Stallings index-$k$ basis property failing (wrong index, infinite index, or non-free / dependent set in $F_A$).

3. **Multi-Orbit Bifix Decoding Closure vs Single-Orbit Obstruction:**
   - Each orbit $O \in \mathrm{Orb}(\phi_Z)$ of winding number $w(O)$ decodes $[w]^{w(O)}$ into a cyclic word $[w]_O$ over $B_Z$ (bijective with $Z$).
   - Determine the exact decoded dendricity horizon $M'$ for the **full multi-orbit union language** $L_{\mathrm{dec}}([w], Z) = \bigcup_{O \in \mathrm{Orb}(\phi_Z)} L([w]_O)$ when $[w]$ is $M$-dendric.
   - Characterise **single-orbit dendricity failure** when $|\mathrm{Orb}(\phi_Z)| \ge 2$ and find exact criteria for $\phi_Z$ to be a single cycle (Hamiltonian decoding of $[w]^k$ into a single dendric cyclic word).

4. **Internal-Transformation (Bifix Surgery) Graph and Action on $\phi_Z$:**
   - Adapt Berstel–Perrin–Reutenauer internal transformations (kernel expansion/contraction) to $[w]$-complete bifix codes of fixed degree $k$ (and degree-changing $x$-kernel moves).
   - Determine the exact induced surgery on the cut-advance permutation $\phi_Z \in \mathrm{Sym}(\mathbb{Z}/N\mathbb{Z})$ (transpositions / cycle merges and splits), connectivity of the bifix-surgery graph at fixed degree $k$, and relation to Stallings-graph / Schreier-transversal changes.

## 2. Classical Precedents and Source Pins

- **Lothaire trilogy (in `sources/registry.tsv`):**
  - `acow` (2002), Ch. 2 (Sturmian words, central words; pinned via `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`).
  - `cow` (1983/1997), Ch. 1–2 (free monoids, codes, conjugacy).
- **External classical literature (bibliographic precedents; printed page/theorem locators not assumed unless directly verified):**
  - J. Berstel, D. Perrin, C. Reutenauer, *Codes and Automata* (Cambridge Univ. Press, 2009), Ch. 6 (Bifix codes, parse degree, internal transformations).
  - V. Berthé, C. De Felice, F. Dolce, J. Leroy, D. Perrin, C. Reutenauer, G. Rindone, *Acyclic, connected and tree sets* (Monatsh. Math. 2015), *Bifix codes and Sturmian words* / *Maximal bifix codes and tree sets* / *The finite index basis property* (2015).
  - J. R. Stallings, *Topology of finite graphs* (Invent. Math. 1983) — Stallings folding algorithm for subgroups of free groups.
- All theorems proved in this investigation will carry self-contained, independently proved arguments, clearly distinguishing proved universal laws from finite computational observations.

## 3. Frozen Completeness, Accuracy Rules, and Finite Effort Budget

- **Finite verification budget:**
  - Exhaustive binary cyclic words (primitive necklaces) up to $N \le 12$ (and all binary Christoffel words up to $N \le 25$);
  - Exhaustive ternary cyclic words up to $N \le 9$, plus targeted ternary dendric / Arnoux–Rauzy / IET / neutral non-dendric cyclic families up to $N \le 24$;
  - Exhaustive enumeration of all $[w]$-complete bifix codes up to degree $k \le 5$ and max word length $L \le 8$ on representative families, checking cardinality, Stallings folding (rank, index, regularity, dependence), multi-orbit and single-orbit decoded extension graphs, and internal-transformation graph connectivity.
- **Accuracy and proof obligations:**
  - Every general law must have a complete mathematical proof (no unproved extrapolation from finite sweeps).
  - Every counterexample must be verified by exact code and checked for minimality (in length $N$, degree $k$, or $\max |z|$) over the stated domain.
  - Every algorithm (bifix completeness checker, cut-advance permutation and orbit decoder, Stallings folding / subgroup index & freeness tester, internal-transformation enumerator) must be exact (no randomized heuristics) and cross-checked on boundary cases ($d = 2, 3, 4$, non-primitive powers, degree $k = 1$, uniform codes $Z = L_n([w])$, words with $\max |z| \ge N$).
- **Stop test:**
  - Stop once all 4 questions are resolved with proved theorems, sharp minimal counterexamples, verified reference code, and integrated library records + delta (or a precisely documented scoped obstruction if any subquestion resists proof within budget).

## 4. Exploration Log (Append-Only)

### 4.1 Initial exploration & discarded hypotheses

1. **Discarded horizon candidate `maxH <= M`:**
   - First tested whether bounding the factor-free length $\max_{u \in H_{[w]}(Z)} |u| \le M$ suffices for $|Z| = k(d-1)+1$ and the Finite-Index Basis Theorem.
   - **Refuted** on ternary $1$-dendric words (54 violations across $N \le 7$; minimal example $w = 0001002$, $M = 1$, $Z = \{0, 1002, 20001\}$, $k = 2$, $|Z| = 3 \neq 5$, $\mathrm{St}(Z)$ infinite index). Reason: having `'0' in Z` collapses $H_{[w]}(Z)$ to length $\le 1$ even though `20001` contains non-dendric strict internal factors `00` and `000` of length $> M$.
   - **Correct sharp condition discovered:** the strict internal factor set $I(Z) = \{u : \exists x, y \in A^+, x u y \in Z\}$ (guaranteed inside $L_{\le M}([w])$ whenever $\max_{z \in Z}|z| \le M + 2$). Verified with 0 violations across 6,496 complete + 5,201 non-complete acyclic-$I(Z)$ codes and 946 tree-$I(Z)$ codes (and also stress-tested on delayed-cycle $M$-dendric words such as `0000010001`, $M = 2$, 4-cycle at length 3).

2. **Discarded naive factor-maximal / naive kernel-contraction surgery:**
   - Restricting internal expansion to $L(x)x \cup xR(x) \subseteq Z$ without the unary self-overlapping run-bridging case disconnected $Z_2 = \{0, 1001, 101\}$ from $Z_0 = \{00, 01, 10\}$ on Christoffel words. Adding the unary Case 2 (`factor_maximal_internal_expand`) restored the exact adjacency at $k = 2$ and revealed the unified telescoping cardinality change $\sum_{m=r}^{m_{\max}(c)} m_{[w]}(c^m)$ and exact universal-cover transposition product $\tilde{\phi}_{T_x(Z)} = \tilde{\phi}_Z \circ \prod_{i \in \mathrm{Occ}(x)}^{\nearrow} (i-1, i)$.
   - At $k \ge 3$, factor-maximal expansions alone still left multiple components (e.g. 5 components on `Christoffel(3,5)` at $k = 3$), because expansions at non-factor-maximal $x \in H_{[w]}(Z)$ (such as $x = 00$ inside `{'0010', '01', '100', '1010'}`) bridge multi-letter prefixes/suffixes. Implementing the full BPR cut-bridging expansion (`full_bpr_internal_expand`) made all 20 tested degree-$k$ graphs connected (`Check 4`).
   - Naive maximal-length kernel contraction (splitting *every* $z \in Z$ strictly containing $x \in K(Z)$) failed bifixness when $\mathrm{int}_Z(x) \ge 2$ (11,309/20,020 failures; minimal example `0001`, $Z = \{000, 0010, 0100, 1\}$, $x = 1$ with $\mathrm{int}_Z(1) = 2$), because only the innermost newly bridged layer should be unbridged. This motivated deriving the exact cyclic **derived-code operator** $\partial(Z)$ (degree $k \to k - 1$) instead, which worked with 0/12,137 failures.

3. **Caught boundary case $p = 1$ on binary Christoffel degree-2 codes:**
   - Initial assertion `d2 == 0` for $Z_2 = T_0(L_2([w]))$ on all binary Christoffel words $1 \le p < q$ was refuted at $p = 1$ ($w = 0^q 1$), where the unique $0$-run has length $q = N - 1$ so $0^{q-1}$ is the central word ($m = -1$), giving $d_2 = -1$ and $Z_2 = \{0, 1 0^q 1\}$ ($|Z_2| = 2$, infinite index). For all $2 \le p < q$, $\lceil q/p \rceil \le q - 1 < N - 2$, so $d_2 = 0$, $|Z_2| = 3$, and $Z_2$ is an index-2 free basis. The orbit-count parity dichotomy holds for all $1 \le p < q$ (two single-orbit and one two-orbit codes).

### 4.2 Proved Results and Constructions

All nine laws (**L1–L9**), six minimal counterexamples (**CE1–CE6**), and five exact constructions (**C1–C5**) are documented with complete self-contained proofs in:
- `library/laws/cyclic-dendric-bifix-codes.md`
- `library/constructions/cyclic-bifix-cut-advance.md`
- `research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/bifix_cyclic.py`

Two conjectures with strong finite computational evidence (**CJ1**, **CJ2**) are explicitly separated from proved results.

### 4.3 Final Reproducible Verification (`verify_all.py`)

Executed `python3 research/factorisation-and-periodicity/cyclic-dendric-bifix-codes/verify_all.py` (exact output stored in `verification-output.txt`):
- **Check 1:** 12,342 complete bifix codes verified across exhaustive binary $N \le 8$, exhaustive ternary $N \le 6$, non-primitive powers `(01)^2` and `(001)^2`, codewords with $|z| > N$, quaternary `01230132`, Tribonacci $T_5$ ($N=13$), and Fibonacci Christoffel(5,8) ($N=13$): 12,137 derived codes (`alg == geo`, degree $k-1$), 12,342 exact cardinality & Euler defect identities (0 mismatches), 6,496 acyclic-$I(Z)$ free bases ($G(Z)$ forest, $C(Z) = \mathrm{St}(Z)$ reversible), 1,434 connected-$I(Z)$ finite-index codes (222 with strict index $< k$), 946 tree-$I(Z)$ index-$k$ free bases.
- **Check 2:** 5,201 non-complete acyclic-$I(Z)$ bifix codes (all free bases with reversible $C(Z)$), 513 exact $L_2$ bi-implications (binary $N \le 9$, ternary $N \le 7$), 656 $L_k$ connected-horizon index-$k$ verifications.
- **Check 3:** All 99 binary Christoffel words ($3 \le N \le 25$, verifying exact $p=1$ vs $p \ge 2$ boundary, Degree-2 Parity Dichotomy, and exact uniform $L_2$ decoding horizon $\lfloor(M+2)/2\rfloor - 2$), plus 57 Tribonacci $T_5, T_6$ ($N=13, 24$) codes.
- **Check 4:** 111 factor-maximal internal surgery moves (exact cardinality delta and universal-cover transposition lift verified), 20/20 full BPR degree-$k$ graphs connected.
- **Check 5:** All 6 minimal counterexamples CE1–CE6 verified with exact invariants.

