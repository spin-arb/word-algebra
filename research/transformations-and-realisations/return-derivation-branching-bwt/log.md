# Investigation Log: Return-Word Derivation Functoriality, Context Branching, and BWT-Clustering Separation

- **Investigation ID:** `transformations-and-realisations--return-derivation-branching-bwt`
- **Mechanism:** `dendric:return-derivation-branching-bwt`
- **Branch / Checkpoint:** `work/return-derivation-branching-bwt`
- **Draws on (provenance):**
  - `library/laws/ebwt-multi-necklace-first-return.md@df39ac1a877cd2e870253b4a07203eedd16c7003`
  - `library/constructions/central-words.md@df39ac1a877cd2e870253b4a07203eedd16c7003`
  - External journal provenance: `lmmx/mibz2` `docs/journal/2026-12-05-algebra-of-computational-structures/derivation-composition-and-branching.md` and `compatible-cuts-and-equivariant-clocks-synthesis-reviews.md` (§3).
- **Primary classical precedents pinned (bibliographical):**
  - Lothaire, *Algebraic Combinatorics on Words* (`acow`, `acow-ms`), ch. 2 (Sturmian/central words).
  - Berthé, De Felice, Dolce, Leroy, Perrin, Reutenauer, Rindone (2015), *Acyclic, connected and tree sets* (Return Theorem for dendric shifts).
  - Gheeraert, Goulet-Ouellet, Leroy, Stas (2025), *Algebraic characterization of dendricity*, EJC 32(1) #P1.51.
  - Balková, Pelantová, Steiner (2008), *Sequences with constant number of return words*.
  - Mantaci, Restivo, Sciortino (2003), *Burrows–Wheeler transform and Sturmian words*, IPL 86.
  - Mantaci, Restivo, Rosone, Sciortino (2007), *An extension of the Burrows–Wheeler transform*, TCS 387 (eBWT).
  - Simpson, Puglisi (2008), *Words with simple Burrows–Wheeler transforms*, EJC 15(1).
  - Ferenczi, Zamboni (2013), *Clustering words and interval exchanges*, JCTA 120; Ferenczi, Zamboni (2023), *Clustering and Arnoux–Rauzy words* (arXiv:2305.18986); Ferenczi, Zamboni (2025), *Clustering, order conditions, and languages of interval exchanges* (arXiv:2507.17370).
  - Dolce, Hughes (2025), *Extended branching Rauzy induction* (arXiv:2511.22588).

## Frozen Bounded Question, Hypotheses, and Stop Test

### Bounded Question
For finite primitive cyclic words and multi-necklace eBWT systems over an ordered alphabet $A$ of size $d \ge 2$:
1. Establish exact functoriality of return-word derivation (complete-return prefix-code order isomorphism, primitivity and power transport, strict composition $D_v(D_w(\mathcal{M})) = D_{\eta_w(v)w}(\mathcal{M})$, and multi-necklace eBWT lift).
2. Characterise exact right-extension branching $w \prec x$ into contiguous derived-context intervals, the exact piece-count formula, and the minimal spelling-dictionary depth required to locate $U$ and order $D_x(\mathcal{M})$.
3. Establish the exact relationship between dendric branching width, BWT-clustering preservation under derivation, and the quantitative separation between BWT run-complexity $r(\mathrm{BWT}(T))$ and return-word rank across Christoffel, finite Arnoux–Rauzy/Tribonacci, and finite IET/$\pi$-clustering cyclic words, with minimal counterexamples wherever transfer fails.

### Frozen Hypotheses
- **H1 (Complete-Return Prefix-Code & Multi-Necklace eBWT Functoriality):**
  Complete return words $\{r w : r \in \mathcal{R}_{\mathcal{M}}(w)\}$ always form a prefix code; $\eta_w$ is a strict $\omega$-order isomorphism from rotations of $D_w(\mathcal{M})$ to $w$-rotations of $\mathcal{M}$; $D_w(U^m) = D_w(U)^m$ (preserving primitivity); composition $D_v(D_w(\mathcal{M})) = D_{\eta_w(v)w}(\mathcal{M})$ holds identically across single and multi-necklace systems including self-overlapping and $|w| > |T|$ boundary cases.
- **H2 (Branching Interval Decomposition & Minimal Spelling-Dictionary Depth):**
  For any proper right extension $x = w z$, splitting $x$ at all occurrences of $w$ gives a unique $x = \eta_w(v) x'$ (with $x'$ starting with $w$ and having no other occurrence of $w$); the $x$-rows in $D_w(\mathcal{M})$ are exactly the contiguous context union $\{v c : c \in I_w(x') \cap \mathrm{Ext}^+_{D_w}(v)\}$ where $I_w(x') = \{c \in B_w : x' \text{ is a prefix of } \eta_w(c)w\}$. Test whether the complete-return order of $D_x(\mathcal{M})$ is determined solely by $(D_w(\mathcal{M}), U)$ or whether prefix-collisions among $U$-return words require extra bytes of $\eta_w$ (and compute the exact minimal depth).
- **H3 (Dendric Branching-Width Dichotomy):**
  Verify the sum-of-widths identity $\sum_{b \in E^+_T(w)} |I_w(wb)| = |\mathcal{R}_T(w)|$ (with exact boundary adjustment when $w = b^m$ and $wb = b^{m+1}$), and prove the exact Arnoux–Rauzy (width 1 at full $d$-right-special factors) vs binary-splitting IET (width $\ge \lceil d/2 \rceil \ge 2$ for $d \ge 3$) separation.
- **H4 (BWT Run-Count Transport & Clustering Preservation Under Derivation):**
  Prove $r(\mathrm{BWT}(D_w(T))) \ge r(\mathrm{BWT}(T)|_w)$; test whether BWT-clustering ($r(T) = d$) is preserved under derivation $T \mapsto D_w(T)$ for $d=2$ (Christoffel) and $d \ge 3$ (perfectly clustering vs general $\pi$-clustering); search exhaustively for minimal counterexamples where clustering fails to survive derivation or where $r(D_w(T)) > r(T)$.
- **H5 (Quantitative BWT-Run vs Return-Rank Separation):**
  Determine the exact BWT run count $r(\mathrm{BWT}(t_n))$ on Tribonacci standard words $t_n$ ($d=3$) and Quadribonacci standard words $q_n$ ($d=4$) vs constant return rank $d$, and prove any closed-form law discovered.

### Finite Effort Budget & Proof Obligations
- **Budget:** Exhaustive exact enumeration over all primitive binary necklaces $n \le 14$, all primitive ternary necklaces $n \le 10$, all ternary clustering words $n \le 12$ (and sampled longer words), multi-necklace eBWT systems up to total length $N \le 12$, plus exact computation on Fibonacci ($n \le 16$), Tribonacci ($n \le 15$, $|t_{15}| \approx 5768$), and Quadribonacci ($n \le 14$) standard words. Total compute budget < 5 minutes CPU.
- **Proof obligations:** Every universal claim promoted to `library/` must carry a complete self-contained mathematical proof (marked `independently-proved`), checked against all boundary cases ($w=\varepsilon$, $|w|>|T|$, $k_w=1$, self-overlaps, multi-necklaces). Every finite check is clearly distinguished as `computational-evidence` with explicit domain and bounds. Any refuted hypothesis is recorded honestly with a minimal witness.

## Progress Log

- **2026-12-06 (Entry):** Acquired atomic hold `transformations-and-realisations--return-derivation-branching-bwt` (session `3bfc298b8dbb`) and verified live lease. Established non-overlap with live `word-structures--cyclic-dendric-return-words` (`dendric:cyclic-return-theorem-and-s-adic-graph`). Next: implement exact reference engine and run exploratory experiments on H1–H5.

- **2026-12-06 (Exploration & Proof Discovery):**
  - Implemented exact reference library `return_derivation.py` and ran `explore.py`, `explore_deep.py`, `explore_kbonacci_and_clustering.py`.
  - **H1 confirmed and proved (Theorem L1):** Complete return words `{rw : r in R_M(w)}` always form a prefix code; `eta_w` is a strict omega-order isomorphism onto the `w`-block of `eBWT(M)`; `D_w(U^m) = D_w(U)^m` preserves primitivity (including `|w| > |U|`, proving `nonprim = 0` unconditionally in the provenance script); strict composition `D_v(D_w(M)) = D_{eta_w(v)w}(M)` holds across multi-necklace eBWT systems (resolving provenance open #1).
  - **H2 confirmed, sharpened, and proved (Theorem L2, Construction C2):** While plain lex order on `U`-return words `s in B_w^+` disagrees with `eta_w(s) x` in 607/6,000 cases (because `R_{D_w}(U)` is not generally a prefix code in `B_w^*`), padding with `v c^*` for ANY representative `c^* in I_w(x')` (or `s v` when `x' = w`) restores the prefix-code property and matches `eta_w(s) x` identically. This yields the **Zero-Extra-Depth Order Theorem**: reading `eta_w(c) w` to exact depth `|x'|` (`|x'| - |w|` bytes past `w`) determines BOTH `U` AND the complete return-alphabet order `<_x` of `D_x(M)` (resolving provenance open #2).
  - **H4 sharpened beyond initial conjecture and proved (Theorem L3, Construction C3):** Backward-LF run-boundary injection `Psi` proves universal eBWT run-count monotonicity `r(eBWT(M)|_w) <= r(eBWT(D_w(M))) <= r(eBWT(M)) - b_fb(M)` (for `w != eps`), the universal return-alphabet bound `|R_M(w)| <= r(eBWT(M))`, and **universal closure of BWT-clustering under derivation** (`r(eBWT(D_w(M))) = |R_M(w)|` whenever `r(eBWT(M)) = |alph(M)|`). In contrast, **perfect clustering** is NOT preserved by non-palindromic derivation for `d >= 3`: exhaustive clustering enumeration establishes exact minimal failure lengths `n = 9` for `d = 3` (witness `T = 010110102`, `w = 10` -> `D = 102`, `L_D = 120`, and its dual `021211212`, `w = 12`) and `n = 10` for `d = 4`.
  - **H3 and H5 proved in full generality (Proposition L4a, Theorem L4b, Construction C4):** Sum-of-widths identity separates Arnoux–Rauzy full `d`-right-special factors (width 1) from binary-splitting `d`-IET factors (width `>= ceil(d/2) >= 2` for `d >= 3`). Applying `k`-fold return-word derivation (L1) to `k`-bonacci standard words `sigma_k^n(0)` proves the exact nested BWT shell identity `BWT(t_n) = (prod_{j=1}^{k-1} j^{a_j(n)}) BWT(t_{n-k}) (prod_{j=k-2}^0 j^{b_j(n)})` (centered on the exact `w_k`-block of length `2^k - 1`), exact closed-form run count `r(BWT(t_n)) = 2(k-1)q + 1 + min(j, k-2)` for `k >= 3, n = kq+j >= k` (quantitative `Theta(log |t_n|)` vs constant return rank `k` separation), and an `O(n)` RLE generator `kbonacci_bwt_rle(k, n)` avoiding exponential word materialisation.
- **2026-12-06 (Final Verification & Record Integration):**
  - Ran `verify_all.py` (deterministic output saved to `verification-output.txt`): all checks passed with 0 failures.
  - Wrote `library/laws/return-derivation-branching-bwt.md`, `library/constructions/derived-ebwt-branching-oracle.md`, `findings.tsv`, and delta `frontier/deltas/2026-12-06-transformations-and-realisations--return-derivation-branching-bwt.md`.
