# Evacuation and reverse-complement: Q(w#) = evac Q(w), proved from insertion, Knuth and Greene

```toml
id = "evacuation-reverse-complement"
kind = "law"
notation = "French tableaux (row 1 at the bottom, rows increase to the right, columns strictly upwards); reading word = rows from the top row down; P, Q Schensted insertion and recording tableaux; ≡ the Knuth congruence; w|_B the subword of letters in B; for a word w of length m over {1..N}, w# = (N+1−w_m)…(N+1−w_1) its reverse-complement (N = m for a permutation); std standardisation (equal letters numbered left to right); Δ jeu de taquin deletion of the least entry; evac Schützenberger evacuation; Rec(t) the i with i+1 in a strictly higher row; Des(w) the i with w_i > w_{i+1}; iDes(σ) the i with i+1 left of i in σ"
standing = "independently-proved here: Lemmas J1-J4, Theorems A and B, Corollaries C1-C4 (every step cites a library record or is proved in place; no recalled premise); computational-evidence: checks E1-E6 of research/algebra-and-congruences/evacuation-reverse-complement/ (zero exceptions; mutants M1-M5 caught); attribution of Theorems A and B to Schützenberger is recalled, not located in a pinned source; the word 'evacuation' does not occur in the pinned acow manuscript (library/derivations/2026-12-08-explore--synthesis-561b16.md)"
statement = "For every permutation σ, evac P(σ) = P(σ#); for every word w over {1..N}, Q(w#) = evac Q(w). Consequently evac is a shape-preserving involution of each STab(λ) with Rec(evac t) = m − Rec(t), it is the involution ε(P(w)) = P(w#) of library/structures/cyclage-charge.md, and Des(w) = Rec Q(w) (acow Problem 5.5.1(1)). Along the way: each jeu de taquin slide preserves the Knuth class of the reading word, Δ P(u) = P(u with its least letter erased), and Q(σ) = P(σ^{-1}) (acow Theorem 5.3.3)."
hypotheses = ["A totally ordered; Theorem A and Lemmas J1-J4 for words and tableaux with distinct letters (standard on their letter set)", "Theorem B and C4 for arbitrary words over {1..N}; # taken with respect to the same N on both sides"]
sources = [
  "acow / acow-ms (sha256 24d07369…78abd8e): ms p. 150, Theorem 5.3.3 (Q(σ) = P(σ^{-1})); ms p. 152, Lemma 5.3.6 (Q(w) = Q(std w)); ms p. 171, Problem 5.5.1(1) (Des = Rec Q), each as recorded in the library records named under dependencies; printed 2002 locators unknown",
  "the evacuation construction as stated in library/derivations/2026-12-08-explore--synthesis-561b16.md, R1",
  "no external source consulted (frozen budget: at most three; 0 used)"
]
dependencies = ["library/laws/knuth-equivalence-cross-section.md", "library/constructions/schensted-insertion.md", "library/derivations/robinson-schensted/robinson-schensted.md", "library/structures/cyclage-charge.md", "library/operators/coplactic-operations.md", "library/derivations/2026-12-08-explore--synthesis-561b16.md", "research/algebra-and-congruences/evacuation-reverse-complement/"]
```

## Objects

**Evacuation** (as constructed in [synthesis-561b16 R1](../derivations/2026-12-08-explore--synthesis-561b16.md)). Let `t` be a tableau with `m` distinct entries. **Deletion** `Δ t`: erase the entry in the corner cell `(1,1)`, which is the least entry, leaving a hole. While the hole has a right neighbour or an upper neighbour, move the smaller of the two into the hole (the only one, if just one exists); the hole moves to the cell it came from. When the hole has neither neighbour, delete the cell. For `t ∈ STab(λ)`, `evac t` is the filling of `λ` that writes `m + 1 − k` into the cell deleted by the `k`-th application of `Δ` (to `Δ^{k−1} t`), for `k = 1, …, m`.

**Reverse-complement.** For `w` of length `m` over `{1..N}`, `w#_p = N + 1 − w_{m+1−p}`. It is an involution. For a permutation `σ` of `{1..m}` (with `N = m`), `σ# = w₀ σ w₀` with `w₀(i) = m + 1 − i`, so `(σ#)^{-1} = (σ^{-1})#`.

**Initial-segment chains.** A standard tableau `t` of size `m` is determined by the shapes `sh(t|_{≤ j})`, `j = 0, …, m`, where `t|_{≤ j}` is the set of cells holding `1..j`: the cell of `j` is the difference of consecutive shapes. Conversely, a filling of `λ` by `1..m` is standard if every `t|_{≤ j}` is a partition shape.

## Library facts used

- **(F1) Cross-section.** `u ≡ v` iff `P(u) = P(v)`; in particular a tableau's reading word `r` has `P(r) = t`, and `≡` is a congruence ([knuth-equivalence-cross-section](knuth-equivalence-cross-section.md), Theorem).
- **(F2) Interval restriction descends.** `u ≡ v ⇒ u|_I ≡ v|_I` for an interval `I` of the alphabet (same record, descent table; acow Lemma 5.4.4).
- **(F3) Initial segments of `P`.** The cells of `P(w)` holding letters `< z` form `P(w|_{<z})` (same record, Step 4(b), for `z` the largest letter); iterating, `P(w)|_{≤ j} = P(w|_{≤ j})`.
- **(F4) Greene.** The shape of `P(w)` is determined by the invariants `l_k(w)` (largest total length of `k` disjoint nondecreasing subwords): `λ_1 + … + λ_k = l_k(w)` (same record, Steps 2–3).
- **(F5) Recording tableau.** The cells of `Q(w)` labelled `≤ k` form the shape of `P(w_1 … w_k)` ([schensted-insertion](../constructions/schensted-insertion.md), definition of `Q`).
- **(F6) Standardisation.** `Q(w) = Q(std w)` (acow Lemma 5.3.6, source-stated in [robinson-schensted](../derivations/robinson-schensted/robinson-schensted.md), item 5).
- **(F7) Inverse descents.** For a permutation `σ`, `iDes(σ) = Rec(P(σ))`, and `iDes(σ#) = m − iDes(σ)` ([cyclage-charge](../structures/cyclage-charge.md), "Equidistribution without evacuation", (a) and (c), proved there).

## J1. Jeu de taquin keeps a tableau with a hole

*Let `t` have partition shape `λ` and distinct entries, and run `Δ`. After every move, the entries increase strictly along each row and up each column when the hole is skipped; the final hole is an outer corner of `λ`; and `Δ t` is a tableau of shape `λ` minus that corner.*

*Proof.* Initially the hole is at `(1,1)` and skipping it leaves the rows and columns of `t` increasing. Suppose the invariant holds with the hole at `(r,c)`; write `x` for the left neighbour `(r, c−1)`, `w` for the lower neighbour `(r−1, c)`, `z` for the right neighbour `(r, c+1)` and `y` for the upper neighbour `(r+1, c)`, when they exist. Across the hole the invariant gives `x < z` and `w < y`.

- *Vertical move* (`y` exists and `z` is absent or `y < z`). `y` moves to `(r,c)`. In row `r`: `x < (r+1, c−1) < y` by the columns and rows, and `y < z`. In column `c`: `w < y`, and `y` is below the hole and below `(r+2, c)`, which exceeded `y`. In row `r+1` the hole now sits between `(r+1, c−1)` and `(r+1, c+1)`, which increase.
- *Horizontal move* (`z` exists and `y` is absent or `z < y`). `z` moves to `(r,c)`. In row `r`: `x < z < (r, c+2)`. In column `c`: `w < (r−1, c+1) < z` (the cell `(r−1, c+1)` exists because `λ` is a partition and `(r, c+1)` exists), and `z < y`. In column `c+1` the hole sits between `(r−1, c+1) < z < (r+1, c+1)`.

Each move increases `r + c`, so the process stops, at a cell with no right and no upper neighbour in `λ`: an outer corner. Deleting it leaves a partition shape whose filling increases along rows and columns. ∎ (Check E1: every deletion during `evac` of every standard tableau with `m ≤ 9`.)

## J2. Slides preserve the Knuth class of the reading word

*In J1, the reading word with the hole skipped stays in one Knuth class throughout. Hence `reading(Δ t) ≡ reading(t)` with its least letter erased.*

*Proof.* A horizontal move shifts a letter within its row and does not change the reading word. A vertical move changes only the two adjacent blocks `U` (row `r+1`) and `L` (row `r`) of the reading word, which are consecutive because the reading runs from the top row down. Write row `r+1` as `y_1 … y_q`, and row `r` as `x_1 … x_{c−1} ◦ z_{c+1} … z_p` with the hole `◦` at column `c`. Then `c ≤ q ≤ p` (the move is vertical, and `λ` is a partition), `x_j < y_j` for `j < c`, `z_j < y_j` for `c < j ≤ q`, and `y_c < z_{c+1}` when `p > c` (the move condition). The move gives

`U L = y_1 … y_q · x_1 … x_{c−1} z_{c+1} … z_p` ↦ `U' L' = y_1 … y_{c−1} y_{c+1} … y_q · x_1 … x_{c−1} y_c z_{c+1} … z_p`.

Compute `P(U L)` by inserting the letters of `L` into the one-row tableau `U`.
1. For `k = 1, …, c−1`, the bottom row is `x_1 … x_{k−1} y_k … y_q`, and `x_{k−1} < x_k < y_k`, so `x_k` bumps `y_k`, which is appended to the second row (it exceeds `y_1, …, y_{k−1}`).
2. For `j = c+1, …, q`, the bottom row is `x_1 … x_{c−1} y_c z_{c+1} … z_{j−1} y_j … y_q`, and the predecessor of `y_j` there (`y_c` if `j = c+1`, else `z_{j−1}`) is `< z_j < y_j`, so `z_j` bumps `y_j`, which is appended to the second row.
3. For `j = q+1, …, p`, `z_j` exceeds the last letter of the bottom row and is appended.

The result is the two-row array with bottom row `x_1 … x_{c−1} y_c z_{c+1} … z_p` and top row `y_1 … y_{c−1} y_{c+1} … y_q`. It is a tableau: the top row has `q − 1 < p` cells, and its columns read `x_j < y_j` (`j < c`), `y_c < y_{c+1}`, and `z_j < y_j < y_{j+1}` (`c < j < q`). Its reading word is `U' L'`. By F1, `U L ≡ U' L'`, and since `≡` is a congruence the whole reading words are congruent. ∎ (Check E2: every move of every deletion during `evac` of every standard tableau with `m ≤ 9`, 31 970 vertical moves, including the two-row identity.)

## J3. Deletion commutes with insertion

*For a word `u` with distinct letters and least letter `a`, `Δ P(u) = P(u|_{> a})`.*

*Proof.* `u ≡ reading(P(u))` (F1). The letters `> a` form an interval, so by F2 `u|_{>a} ≡ reading(P(u))|_{>a}`, and by J2 the right-hand side is `≡ reading(Δ P(u))`. `Δ P(u)` is a tableau (J1), so F1 gives `P(u|_{>a}) = Δ P(u)`. ∎ (Check E3: every permutation with `m ≤ 8`, and every distinct-letter word over `N ≤ 4`.)

## J4. Inversion symmetry (acow Theorem 5.3.3), proved in place

*For a permutation `σ` of `{1..m}`, `Q(σ) = P(σ^{-1})`.*

*Proof.* Fix `k`. The subword `σ^{-1}|_{≤ k}` lists, in increasing order of `v ∈ {σ_1, …, σ_k}`, the positions `σ^{-1}(v)`. As point sets, `{(i, σ_i) : i ≤ k}` and the points `(v, σ^{-1}(v))` of `σ^{-1}|_{≤ k}` are transposes. A subword with distinct letters is nondecreasing iff its points increase in both coordinates, a property invariant under transposition; so `σ_1 … σ_k` and `σ^{-1}|_{≤ k}` have the same Greene invariants `l_k`, and by F4 the same `P`-shape. By F5 and F3, `sh(Q(σ)|_{≤ k}) = sh P(σ_1 … σ_k) = sh P(σ^{-1}|_{≤ k}) = sh(P(σ^{-1})|_{≤ k})`. Equal initial-segment chains give equal standard tableaux. ∎ (Check E5a: all permutations with `m ≤ 9`.) The library previously held this as source-stated with computational evidence only; the source's own route goes through biword sorting (Lemma 5.3.4).

## Theorem A (P-form). `evac P(σ) = P(σ#)` for every permutation `σ`

*Proof.* Let `T = P(σ)`. By J3 and induction on `k`, `Δ^k T = P(σ|_{> k})` for `k = 0, …, m`: `σ|_{>k}` has distinct letters with least letter `k+1`, and erasing it gives `σ|_{>k+1}`.

*Left side.* The cells of `evac T` labelled `> j` are those deleted at steps `k ≤ m − j` (label `m + 1 − k > j`). So the cells labelled `≤ j` form the shape of `Δ^{m−j} T`, a partition by J1, and `evac T` is a standard tableau with `sh(evac T|_{≤ j}) = sh P(σ|_{> m−j})`.

*Right side.* By F3, `sh(P(σ#)|_{≤ j}) = sh P(σ#|_{≤ j})`. The letter `m + 1 − σ_{m+1−p}` of `σ#` is `≤ j` iff `σ_{m+1−p} > m − j`, so `σ#|_{≤ j}` is `σ|_{> m−j}` read backwards with each letter `x` replaced by `m + 1 − x`. Reversing positions and reversing the order of letters together carry increasing subwords to increasing subwords, so the two words have the same Greene invariants and, by F4, the same `P`-shape.

The two standard tableaux have the same initial-segment chain, so they are equal. ∎ (Check E4: all 409 114 permutations with `m ≤ 9`.)

## Theorem B (Q-form). `Q(w#) = evac Q(w)` for every word `w` over `{1..N}`

*Proof.* For a permutation, `Q(σ#) = P((σ#)^{-1}) = P((σ^{-1})#) = evac P(σ^{-1}) = evac Q(σ)`, by J4, `(σ#)^{-1} = (σ^{-1})#`, Theorem A and J4 again. For a word, first `std(w#) = (std w)#`: two positions of `w` with distinct letters are ordered alike by `w` and `std w`, and their mirror positions in `w#` by `w#` and `(std w)#` (both reverse the order). Two positions `p < q` with equal letters get `std(w)_p < std(w)_q`. In `w#` they become positions `m+1−q < m+1−p` with equal letters, so `std(w#)` numbers `m+1−q` first, and `(std w)#` gives it `m + 1 − std(w)_q < m + 1 − std(w)_p`, the same order. Then, with F6, `Q(w#) = Q(std(w#)) = Q((std w)#) = evac Q(std w) = evac Q(w)`. ∎ (Checks E5b, E5c, E5d: all permutations with `m ≤ 9`, and all 195 398 words over `N ≤ 4` letters of length `≤ 8` and over 5 letters of length `≤ 7`.)

## Corollaries

- **C1. `evac` is a shape-preserving involution of `STab(λ)`.** Every `t ∈ STab(λ)` is `P(σ)` for some permutation (for example its reading word, F1). Then `evac evac t = evac P(σ#) = P(σ##) = t`, and `evac t = P(σ#)` has the shape of `t` (the right side of Theorem A at `j = m`).
- **C2. `Rec(evac t) = m − Rec(t)`.** With `t = P(σ)`: `Rec(evac t) = Rec P(σ#) = iDes(σ#) = m − iDes(σ) = m − Rec(t)` (F7).
- **C3. `evac = ε`.** The involution `ε(P(w)) = P(w#)` of [cyclage-charge](../structures/cyclage-charge.md) is, by Theorem A, evacuation. The identification that record left recalled is proved.
- **C4. acow Problem 5.5.1(1): `Des(w) = Rec Q(w)`.** For a permutation, `Rec Q(σ) = Rec P(σ^{-1}) = iDes(σ^{-1}) = Des(σ)` (J4, F7; `i+1` is left of `i` in `σ^{-1}` iff `σ_i > σ_{i+1}`). For a word, `Des(w) = Des(std w)` (standardisation keeps strict comparisons and orders equal letters increasingly) and `Q(w) = Q(std w)` (F6). (Check E6b on the E5 word range.) This was checked, not proved, in [coplactic-operations](../operators/coplactic-operations.md); its solution of Problem 5.5.1(2a), which was conditional on (1), is now unconditional.

With C4 and Theorem B, every step of [synthesis-561b16 R1](../derivations/2026-12-08-explore--synthesis-561b16.md) is proved; see the successor note [2026-12-08-evacuation-reverse-complement-successor](../derivations/2026-12-08-evacuation-reverse-complement-successor.md). (Check E6a: involution, shape and recoil reversal on all 13 232 standard tableaux with `m ≤ 10`, counting the empty one.)

## Boundaries, transport and what is forgotten

- `m = 0, 1`: `evac` is the identity, `w# = w` for `N = 1`, and every statement is trivial.
- The proof uses only the row-insertion side of the library: the cross-section theorem, interval restriction, Greene invariants and the recording tableau. It needs no growth diagrams, dual Knuth relations or crystal operators. J2 is where the jeu de taquin enters, and it reduces to a single two-row insertion computation.
- Theorem A is stated for distinct letters. For words with repeated letters, `P(w#)` is not `evac P(w)` in any sense proved here; Theorem B, about `Q`, needs no such restriction because `Q` depends only on `std w`.
- `#` must be reverse **and** complement. Plain reversal transposes `P` on permutations (acow Problem 5.2.1, computational evidence in the library) and does not commute with evacuation (mutant M3, caught by E4, E5b, E5c).
- The labelling `m + 1 − k` matters: labelling the `k`-th deleted cell `k` gives a filling that is not even standard in general (mutant M2).
- What `evac` forgets: nothing (it is a bijection). What it transports: the shape, and recoils by `i ↦ m − i`; hence `maj ↔ comaj` on each `STab(λ)`.
