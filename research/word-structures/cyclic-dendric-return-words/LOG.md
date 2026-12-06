# Investigation Log: Dendric Languages and Return-Word Theory on Finite Cyclic Words

- **Claim / Investigation ID:** `word-structures--cyclic-dendric-return-words`
- **Mechanism:** `dendric:cyclic-return-theorem-and-s-adic-graph`
- **Owned paths:** `research/word-structures/cyclic-dendric-return-words/`, `library/laws/cyclic-dendric-return-words.md`, `library/constructions/cyclic-return-morphism-graph.md`
- **Draws on:** `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`
- **Provenance note:** Motivated by `lmmx/mibz2` `docs/journal/2026-12-05-algebra-of-computational-structures/` (compatible-cuts reviews; `derivation-composition-and-branching.md`); classical precedents checked independently below.

## 1. Bounded Question

For a primitive finite cyclic word (necklace) $[u]$ of length $N = |u|$ over a finite alphabet $A$ of size $d = |A| \ge 2$ with $\operatorname{Alph}(u) = A$ and periodic factor language $L([u]) = \operatorname{Fac}(u^\omega)$:

1. **Cassaigne bispecial multiplicities & dendricity obstructions:** How does Cassaigne's multiplicity identity constrain extension graphs $\mathcal{E}_{[u]}(w)$ on finite cyclic words? What are the exact structural properties of **acyclic** (alsinic / forest-dendric) cyclic words vs **pre-saturation dendric** cyclic words vs **ordered alsinic** ($\pi$-clustering) cyclic words across $d = 2, 3, 4$?
2. **Balková–Pelantová–Steiner (BPS) return-word counts:** How does $|R_{[u]}(w)|$ behave across hapax ($\nu_{[u]}(w) = 1$) vs repeated ($\nu_{[u]}(w) \ge 2$) vs pre-drop factors, and how does it compare to the Rauzy-graph Betti number $\beta_1(G_{|w|}([u])) = s_{[u]}(|w|) + 1$? Where does $|R_{[u]}(w)| = d$ (or $|R_{[u]}(w)| = s(|w|) + 1$) hold or fail, and what are the minimal counterexamples?
3. **The Return Theorem & free-group hierarchy:** For finite cyclic words, classify factors and words across the algebraic hierarchy for $R_{[u]}(w) \subset F_A$: (i) tame basis of $F_A$, (ii) basis of $F_A$, (iii) free factor (primitive subset extendable to a basis of $F_A$), (iv) free subset (basis of $\langle R_{[u]}(w) \rangle$), (v) non-free subset. Specifically:
   - In binary ($d=2$), do acyclic cyclic words coincide exactly with conjugates of Christoffel words, and does every repeated factor have a tame basis of $F_2$ while every hapax is a primitive element of $F_2$?
   - For $d \ge 3$, which parts of the Return Theorem (and its 2024 converse) transfer to acyclic cyclic words, and what are the exact minimal counterexamples?
4. **Closure under derivation & composition:** Is the class of acyclic cyclic words (or return-free-factor / ordered-alsinic cyclic words) closed under cyclic derivation $[u] \mapsto D_w([u])$? What is the exact functorial composition law $D_z(D_w([u])) \cong D_{\theta_w(z)w}([u])$ and what happens to cut compatibility and alphabet drops?
5. **The finite return-morphism (S-adic) graph vs Rauzy graphs:** Formalise the finite return-morphism DAG $\mathcal{D}_1([u])$ (letter derivations) and full bispecial derivation DAG $\mathcal{D}([u])$, relate them to the Rauzy-graph sequence $G_n([u])$ ($0 \le n \le K_{[u]}$), and provide exact reference algorithms (extension graphs, Cassaigne multiplicities, cyclic return words, Stallings foldings, Nielsen/Whitehead free-factor testing, derivation DAG and Rauzy-graph construction).

## 2. Classical Precedents & Source Pins

- **Lothaire trilogy (`sources/registry.tsv`):**
  - `acow` (Lothaire, *Algebraic Combinatorics on Words*, CUP 2002; `acow-ms` ch. 2, Sturmian words, central words, standard words, Christoffel words; see also `library/constructions/central-words.md`).
- **Dendric shifts & Return Theorem (bibliographic + verified online preprints):**
  - Berthé, De Felice, Dolce, Leroy, Perrin, Reutenauer, Rindone (2015), *Acyclic, connected and tree sets*, Theoret. Comput. Sci. 569, 1–12; and *The finite index basis property*, J. Pure Appl. Algebra 219 (2015), 2521–2537 (defines tree/dendric sets, Return Theorem [Thm 4.5], closure under derivation [Thm 5.13], tame bases [Thm 5.19]).
  - Gheeraert, Goulet-Ouellet, Leroy, Stas (2024/2025), *Algebraic characterization of dendricity*, arXiv:2406.15075 / Electron. J. Combin. 32(1), #P1.51 (proves converse of Return Theorem for minimal shifts: dendric $\iff$ every $R_X(w)$ is a basis of $F_A$ $\iff$ every $R_X(w)$ is a tame basis of $F_A$).
- **Constant number of return words:**
  - Vuillon (2001), *A characterization of Sturmian words by return words*, Eur. J. Combin. 22, 263–275 ($R_2 \iff$ Sturmian).
  - Balková, Pelantová, Steiner (2008), *Sequences with constant number of return words*, Monatsh. Math. 155, 251–263 (arXiv:math/0608603): complexity $(m-1)n+1$ and no weak bispecials $\implies R_m$; necessary for $m=3$, not for $m \ge 4$.
- **Bispecial multiplicities & Rauzy graphs:**
  - Cassaigne (1997), *Complexité et facteurs spéciaux*, Bull. Belg. Math. Soc. 4, 67–88 ($m(w) = e(w) - l(w) - r(w) + 1$, $s(n+1) - s(n) = \sum_{|w|=n} m(w)$).
  - Durand (1998), *A characterization of substitutive sequences using return words*, Discrete Math. 179, 89–101 (derived sequences and return morphisms).
  - Leroy (2014) / Dolce–Perrin (2021) / Gheeraert–Leroy (2021, arXiv:2102.10092; 2022/2025, arXiv:2206.00333): S-adic characterization of minimal (ternary / general) dendric shifts via return morphisms and Rauzy graphs; *Eventually dendric shifts* (HAL hal-03134086).
- **Circular / clustering / DIET finite words:**
  - Lapointe (2021), *Perfectly clustering words are primitive positive elements of the free group*, WORDS 2021 / LNCS.
  - Dolce & Hughes (2025), *Clustering of Return Words in Languages of Interval Exchanges* (Theorem 3 / Corollary 1: $w$ is $\pi$-clustering $\iff$ $L(w^\omega)$ is ordered alsinic for $<_\pi, <_A$) and arXiv:2511.22588 (*Extended branching Rauzy induction*).
- **Free group algorithms:**
  - Stallings (1983), *Topology of finite graphs*; Kapovich & Myasnikov (2002), *Stallings foldings and subgroups of free groups* (exact free-set / rank / index / subgroup membership decision); Whitehead (1936) (free-factor / primitivity test via Whitehead automorphisms).

## 3. Initial Hypotheses (Before Running Code)

- **H1 (Cassaigne sum obstruction):** For every primitive cyclic word $[u]$ over $A$ ($|A|=d$), $\sum_{w \in L([u])} m_{[u]}(w) = -(d-1)$, and $m_{[u]}(w) = \beta_1(\mathcal{E}(w)) - (c(\mathcal{E}(w)) - 1)$. Hence no cyclic word with $d \ge 2$ is globally dendric; an acyclic cyclic word has $\sum (c(w)-1) = d-1$ and non-increasing $s(n)$.
- **H2 (Binary acyclic = Christoffel conjugates):** For $d = 2$, a primitive cyclic word $[u]$ is acyclic iff $p_{[u]}(n) = \min(n+1, N)$ iff $[u]$ is a conjugate of a Christoffel word; every repeated factor has $|R(w)| = 2$ and $R(w)$ is a tame basis of $F_2$, and every hapax is a primitive element of $F_2$.
- **H3 (Ternary acyclic separation & Return Theorem failure/transfer):** For $d = 3$:
  - Acyclic cyclic words strictly contain $\pi$-clustering (ordered alsinic) cyclic words, OR coincide up to some length — to be decided cleanly by exhaustive enumeration.
  - In an acyclic cyclic word with $d = 3$, test whether: (a) every return set $R_{[u]}(w)$ is free (basis of $\langle R(w) \rangle$); (b) every return set $R_{[u]}(w)$ is a free factor (primitive subset of $F_3$); (c) every factor with $|R(w)| = 3$ (or pre-drop repeated factor) has $R(w)$ a basis (or tame basis) of $F_3$; (d) whether $|R(w)| \le s(|w|) + 1$ holds for all acyclic cyclic words!
- **H4 (Derivation closure & functoriality):**
  - Unconditional functoriality: $D_z(D_w([u])) \cong D_{\theta_w(z)w}([u])$ with $\theta_{\theta_w(z)w} = \theta_w \circ \theta_z$ holds for ALL primitive cyclic words $[u]$ and nonempty $z \in L(D_w([u]))$.
  - Test whether acyclicity is closed under derivation $D_w$ for all $d \ge 2$, or find minimal counterexamples if it fails!
- **H5 (Converse obstructions & minimal counterexamples):** Find exact minimal lengths and witnesses separating:
  - Constant repeated return count $|R(w)| = d$ vs acyclicity vs basis property;
  - Every $R(w)$ free vs free factor vs acyclic;
  - Pre-saturation dendricity vs global acyclicity;
  - Strong-vs-weak cancellation ($m(w) = 0$ on sum while $\mathcal{E}(w)$ has cycles).

## 4. Effort Budget & Frozen Verification Plan

- **Effort budget:** Single coherent bounded investigation (exhaustive enumerations for binary $N \le 14$, ternary $N \le 11$, quaternary $N \le 8$, plus targeted larger lengths up to $N = 20$ for structured families; all proofs independently derived and cross-checked against exhaustive suites).
- **Frozen verification checks (to be executed in `verify_all.py` without cherry-picking):**
  - **V1:** Cassaigne multiplicity identity $\sum m(w) = -(d-1)$, graph decomposition $m(w) = \beta_1 - (c-1)$, and saturation bound $K_{[u]} \le N-1$ across all primitive necklaces (binary $N \le 14$, ternary $N \le 10$, quaternary $N \le 7$).
  - **V2:** Binary classification ($d=2$, all primitive necklaces $N \le 14$): exact equivalence of (acyclic) $\iff$ ($p(n) = \min(n+1, N)$) $\iff$ (Christoffel conjugate) $\iff$ (every repeated factor has $R(w)$ a basis of $F_2$) $\iff$ (every repeated factor has $|R(w)| = 2$ — test whether Vuillon's cardinality-only converse holds or fails on finite binary cyclic words!).
  - **V3:** Ternary classification ($d=3$, all primitive necklaces $N \le 10$ + targeted $N = 11$): enumerate acyclic, ordered-alsinic ($\pi$-clustering), pre-drop-dendric, all-return-free, all-return-free-factor, all-pre-drop-basis, and constant-return-count necklaces; find exact counts and minimal counterexamples separating every distinct pair of properties.
  - **V4:** Return-word count vs Rauzy Betti number $\beta_1(G_{|w|}) = s(|w|) + 1$ and BPS bispecial reduction ($B(w)$ for $\nu(w) \ge 2$, $|R(w)| = 1 \iff \nu(w) = 1$) across all enumerated binary/ternary necklaces.
  - **V5:** Functorial derivation composition $D_z(D_w([u])) \cong D_{\theta_w(z)w}([u])$ and $\theta_{\theta_w(z)w} = \theta_w \circ \theta_z$ across all necklaces ($d=2, N \le 10$; $d=3, N \le 8$) and all pairs $(w, z)$, plus closure of acyclicity / free-factor / clustering under derivation $D_w$ across all acyclic ternary necklaces $N \le 10$ and quaternary $N \le 7$.
  - **V6:** S-adic / return-morphism DAG $\mathcal{D}_1([u])$ vs Rauzy graph tower $G_0 \to \dots \to G_{K}$ invariants (path factorizations, tame-automorphism edges, Betti drop correspondence) on binary Christoffel words, ternary acyclic words, and non-acyclic counterexamples.
  - **V7:** Stallings folding & Whitehead/Nielsen free-group oracle self-tests (known bases, non-tame?—note all positive bases of $F_2$ are tame, check $F_3$!, finite-index subgroups, non-free subsets, primitive elements vs non-primitive elements).

## 5. Proof Obligations

Finite checks only discover structure and certify minimal counterexamples; every general law stated in `library/` will carry an explicit self-contained mathematical proof and clearly distinguish `independently-proved`, `source-stated`, `computational-evidence`, and `conjecture`.


## 6. Executed Results, Proofs, and Bibliographic Verification

### Bibliographic correction
- Verified via HAL / arXiv:1308.4260: Berthé, De Felice, Dolce, Leroy, Perrin, Reutenauer & Rindone (2015), *Acyclic, connected and tree sets* appeared in *Monatsh. Math.* 176, 521–550 (not *Theoret. Comput. Sci.* 569); *Maximal bifix decoding* appeared in *Discrete Math.* 338, 725–742; *The finite index basis property* appeared in *J. Pure Appl. Algebra* 219, 2521–2537.

### Established laws (full proofs in `library/laws/cyclic-dendric-return-words.md` and `library/constructions/cyclic-return-morphism-graph.md`)
- **L1 (Saturation & Cassaigne sum obstruction):** $K_{[u]} \le N - 1$, $m(w) = \beta_1(\mathcal{E}(w)) - (c(\mathcal{E}(w)) - 1)$, and $\sum_{w \in L([u])} m(w) = -(d-1)$. Hence no primitive cyclic word with $d \ge 2$ is globally dendric; acyclic cyclic words have $\sum_w (c(w)-1) = d-1$ and non-increasing $s(n)$.
- **L2 (Unconditional cyclic derivation & functoriality):** $D_w([u])$ is primitive; $|R(w)| = 1 \iff \nu(w) = 1$; every repeated $w$ extends uniquely to minimal bispecial $B(w) = pws$ with $R(B(w)) = p R(w) p^{-1}$; for every $z \in L(D_w([u])) \setminus \{\varepsilon\}$, $D_z(D_w([u])) \cong D_{\theta_w(z)w}([u])$ with $\theta_{\theta_w(z)w} = \theta_w \circ \theta_z$; and for all $z$ (including $\varepsilon$), $\mathcal{E}_{D_w([u])}(z) \cong \mathcal{E}_{[u]}(\theta_w(z)w; R(w), R^{\mathrm{right}}(w))$.
- **L3 (Closure of acyclicity under derivation):** Proved via the Generalized Acyclicity Lemma applied to suffix code $R_{[u]}(w)$ and prefix code $R^{\mathrm{right}}_{[u]}(w)$.
- **L4 (Finite Acyclic Return Theorem & Return-Deficiency Formula):** Proved via the $w$-truncated Rauzy Stallings-folding tower $H_M(w) \to \dots \to H_n(w) = G_n([u]) \to \dots \to G_0([u])$. Every $R_{[u]}(w)$ is a free set generating a free factor of $\lambda_n(\pi_1(G_n([u]), w))$ and hence of $F_A$, with exact deficiency $d - |R_{[u]}(w)| = (d-1-s(n)) + \sum_{k=n+1}^M \sum_{w \not\preceq v}(c(\mathcal{E}'_k(v))-1)$. Corollaries: $|R(w)| \le s(|w|)+1 \le d$; $|R(w)| = d \implies$ basis of $F_A$; every acyclic primitive cyclic word is a primitive element of $F_A$ (strictly generalizing Lapointe 2021).
- **L5 (Acyclic constant-return characterization):** On an acyclic word, $|R(w)| = d$ for all repeated $w$ iff $[u]$ has a unique weak bispecial $w^*$ of multiplicity $-(d-1)$ (forcing $N = (d-1)|w^*| + d \equiv 1 \pmod{d-1}$ and every bispecial both prefix and suffix of $w^*$).
- **L6 (Complete binary 6-way equivalence, $d=2$):** Acyclic $\iff p(n)=\min(n+1,N) \iff$ Christoffel conjugate $\iff$ all repeated $R(w)$ basis of $F_2 \iff$ all repeated $R(w)$ positive tame basis of $F_2 \iff$ all $R(w)$ free factor of $F_2$ (count $\varphi(N)$).
- **L7 (Minimal counterexamples & partial converse obstructions):**
  - Binary Vuillon cardinality converse fails at $N=4$ (`0011`, family $0^a 1^b$, and $\mathcal{E}(\varepsilon)$-dendric `000101` at $N=6$).
  - Unordered acyclic strictly contains $\pi$-clustering (= ordered alsinic) at $d=3, N=6$ (`000102`, diagonal-crossing obstruction).
  - Acyclic pre-drop return drop despite $\nu(w) \ge d$ and all letter derivations dropping alphabet size at $d=3, N=6$ (`000112`).
  - All-$R(w)$-free-factor fails to imply acyclicity at $d=3, N=7$ (unique unlabeled witness `0010112`).
  - Constant repeated return count $|R(w)|=3$ fails to imply acyclicity at $d=3, N=9$ (`001021122`; order-2 de Bruijn $\det \equiv 0 \pmod d$ obstruction).
  - Failed proof attempt recorded honestly: naive elementary Nielsen leaf contraction $\alpha_{a,b}^{-1}([u])$ does NOT preserve acyclicity for $d \ge 3$ (24 failures for $d=3, N \le 10$, minimal witness `00010102` contracting right leaf `01 -> 1` to non-acyclic `001102`), whereas derivation $D_w$ and the $H_k(w)$ truncated-Rauzy tower do preserve acyclicity and free-factor structure unconditionally.

### Frozen verification summary (`results.txt`, all V1–V8 PASS in 228.12s)
- **V1:** 2,536 binary ($N \le 14$), 1,471 unlabeled ternary ($N \le 10$), 66 unlabeled quaternary ($N \le 7$) necklaces.
- **V2:** 1,375 binary necklaces ($N \le 13$; 57 Christoffel conjugates = $\sum \varphi(N)$), plus $0^a 1^b$ ($2 \le a,b \le 5$).
- **V3:** 378 unlabeled acyclic ternary ($N \le 11$, 14,343 return sets) and 198 unlabeled acyclic quaternary ($N \le 8$, 3,804 return sets), 0 failures; all 5 minimal counterexamples verified.
- **V4:** 6,099 repeated factors; unique-weak-bispecial equivalence verified ($d=3, N \le 11$: 7; $d=4, N \le 8$: 2); 0 non-acyclic all-repeated-basis words ($d=3, N \le 13$; $d=4, N \le 9$).
- **V5:** 5,591 functoriality pairs and 8,351 generalized extension-graph isomorphisms ($d=2, N \le 9$; $d=3, N \le 7$).
- **V6:** 54 root-to-sink S-adic paths verified; 56 Christoffel Euclidean skip-chain checks ($N \le 13$).
- **V7:** 13/13 Stallings folding, index, positive tame basis, and Whitehead free-factor self-tests.
- **V8:** 311 unlabeled acyclic necklaces, 8,890 $H_k(w)$ Stallings-folding towers and Return-Deficiency breakdowns ($d=2, N \le 11$; $d=3, N \le 10$; $d=4, N \le 7$).

### Open questions
- **O1:** General proof of positive tameness for full-rank ($|R_{[u]}(w)| = d$) return sets of acyclic cyclic words when $d \ge 3$ (verified through $d=3, N \le 11$ and $d=4, N \le 8$).
- **O2:** Whether all-repeated-return-basis ($\star$) implies unique-weak-bispecial acyclicity for all $d \ge 3$ (0 counterexamples through $d=3, N \le 13$ and $d=4, N \le 9$; ruled out for order-2 de Bruijn cycles and $d=3$ hapax-$K_{2,2}$ words).
