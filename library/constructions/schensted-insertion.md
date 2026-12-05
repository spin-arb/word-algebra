# Schensted insertion and the Robinson–Schensted correspondence

```toml
id = "schensted-insertion"
kind = "construction"
notation = "A totally ordered alphabet; row = nondecreasing word; column = strictly decreasing word; tableau t stored by rows, reading word = rows from top (shortest) to bottom (longest); P(w) insertion tableau; Q(w) recording tableau"
standing = "source-stated (acow 5.1, 5.3.1); proofs below independently-proved; computational-evidence for the finite checks named"
statement = "Row insertion is invertible given the bumped letter; iterated insertion gives a tableau P(w); with the recording tableau Q(w), w -> (P(w), Q(w)) is a bijection from A^m onto pairs (tableau, standard tableau of size m) of equal shape, with explicit inverse by reverse bumping."
hypotheses = ["A totally ordered (finite for the counting statements)"]
sources = ["acow / acow-ms, ms pp. 145-147, ch. 5 sec. 5.1 (insertion, Theorem 5.1.1); ms pp. 149-150, sec. 5.3, Theorem 5.3.1, Corollary 5.3.2; printed 2002 locators unknown"]
dependencies = ["library/laws/knuth-equivalence-cross-section.md (uses this construction)", "research/algebra-and-congruences/plactic-cross-section/check_plactic.py"]
```

## Objects

A **row** is a nondecreasing word, a **column** a strictly decreasing word. Write a word uniquely as `w = u_1 u_2 … u_k` with each `u_i` a maximal row. Then `w` is a **tableau** when `u_1` dominates `u_2`, …, `u_{k-1}` dominates `u_k`, where a row `x_1…x_r` dominates `y_1…y_s` when `r ≤ s` and `x_i > y_i` for `i ≤ r`. Stacking the rows with `u_k` at the bottom gives the planar (French) picture: rows weakly increase to the right, columns strictly increase upwards, row lengths weakly decrease upwards. The row lengths read from the bottom form the **shape**, a partition `λ`. A tableau is **standard** when its letters are `1,…,m`, each once. (Source: ms p. 145.)

Boundary cases: the empty word is the empty tableau of shape `()`. Every row and every column is a tableau (one row, resp. one column); for words of length ≤ 2 every word is one or the other.

## Row insertion and its inverse

*Forward.* For a row `v` and a letter `x`: if `vx` is a row, the result is `vx` with nothing bumped. Otherwise let `y` be the leftmost letter of `v` strictly greater than `x`; replace that occurrence by `x` to get the row `v'`, and bump `y`.

*Inverse.* Given the result row `v'` and the bumped letter `y`, the replaced position is the **rightmost** position of `v'` holding a letter `< y`, and restoring `y` there recovers `v`, with `x` the letter removed. Argument: in `v` every letter left of the replaced position is `≤ x < y`, the position now holds `x < y`, and every letter to its right is `≥ y` (it was `≥` the old letter `y`). So the position is characterised by `v'` and `y` alone. Conversely any pair `(v', y)` with some letter of `v'` below `y` arises exactly once. When nothing is bumped, the inverse needs instead the position of the new box (the last cell of the row).

## Tableau insertion

To insert `x` into a tableau, row-insert it into the bottom row; if a letter is bumped, row-insert that letter into the next row up, and so on, until a letter is placed at the end of a row (possibly a new top row of length 1). Define `P(ε) = ε` and `P(wx) = P(P(w) x)`, i.e. insert the letters of `w` from left to right. The **recording tableau** `Q(w)` places `i` in the cell created when the `i`-th letter is inserted.

**Insertion preserves the tableau property (independently proved).** Suppose `x` bumps `y` from row `r` at column `i` (columns 0-indexed). In row `r+1`, either its length `L ≤ i` and `y` is appended at column `L ≤ i`, or its letter at column `i` lies above the old `y` and so exceeds `y`, making the leftmost letter `> y` sit at a column `j ≤ i`. In both cases `y` lands at a column `j ≤ i`. Below it, row `r` holds either a letter left of column `i` (all such letters are `≤ x < y`) or, when `j = i`, the new `x < y`: columns stay strict. Above it, the displaced letter exceeded `y` and was below the row-`r+2` letter, so strictness holds there too. Rows stay nondecreasing because only the leftmost letter exceeding the inserted one is replaced. An appended cell at column `j ≤ i` sits on an existing cell of row `r`, so the shape remains a partition. Exactly one cell is added per inserted letter, so `Q(w)` is a standard tableau of the same shape as `P(w)`.

Worked example (checked by `check_plactic.py`): `P(132541)` has rows, bottom first, `114`, `25`, `3`, so reading word `325114` and shape `(3,2,1)`; `Q(132541)` has rows `124`, `35`, `6`. The source gives the same example (ms p. 146, p. 150).

## Robinson–Schensted correspondence

**Theorem (acow Theorem 5.3.1, ms p. 150).** For each `m`, `w ↦ (P(w), Q(w))` is a bijection from `A^m` onto the set of pairs `(t, q)` with `t` a tableau over `A`, `q` a standard tableau with entries `1..m`, and `t`, `q` of the same shape.

*Inverse (independently written).* Given `(t, q)`, for `ℓ = m, m-1, …, 1`: find the cell of `q` labelled `ℓ` (it is a corner, since `q` is standard and `ℓ` is its largest remaining entry), remove the letter `z` from the same cell of `t`, then descend row by row: in each lower row replace the rightmost letter strictly smaller than the carried letter by it and carry the replaced letter down. The letter carried out of the bottom row is the `ℓ`-th letter of `w`. Each step is the inverse of one tableau insertion by the row-level inverse above, so the composite in either order is the identity. The intermediate pairs stay tableau/standard pairs of equal shape, because they are exactly the pairs produced at the corresponding forward step.

**Consequences.** (i) For each tableau `t` of shape `λ`, `Q` restricted to the fibre `P^{-1}(t)` is a bijection onto standard tableaux of shape `λ`, so the fibre has `f^λ` elements (acow Corollary 5.3.2), with `f^λ` given by the hook-length formula. (ii) Restricted to permutations of `{1..n}`, the map is a bijection `S_n → ⊔_λ STab(λ) × STab(λ)`, whence `n! = Σ_λ (f^λ)²`.

**Symmetry (source-stated, computational-evidence only here).** For a permutation `σ`, `Q(σ) = P(σ^{-1})` (acow Theorem 5.3.3, ms p. 150; proved there through Greene's invariants). Here only checked on all of `S_0 … S_8`. For a general word, `Q(w) = Q(std(w)) = P(std(w)^{-1})` (acow Lemma 5.3.6 and Corollary 5.3.7, ms p. 152; checked for C11 of the frozen rule).

## What the construction remembers and forgets

`P` forgets exactly the Knuth class (see the law record): it is the normal-form map of the plactic monoid. `Q` forgets the letters but keeps the growth of shapes; it is **not** constant on plactic classes (a class of shape `λ` meets `f^λ` different values of `Q`). The pair forgets nothing.

## Cost of realisation

Inserting one letter visits at most `h + 1` rows, where `h` is the current height, which by Greene's theorem (law record) is the length of the longest strictly decreasing subword read so far. Locating the bumped position by binary search costs `O(log s)` in a row of length `s`. So `P(w)` and `Q(w)` cost `O(m (h+1) log m)` comparisons, at most `O(m² log m)`. Inversion costs the same. This bound is elementary and independently proved. No cost statement is attributed to the source.

## Evidence

`research/algebra-and-congruences/plactic-cross-section/check_plactic.py`, check C4: for alphabets of size 1–4 and all lengths in the frozen range (125 109 words), the pair `(P, Q)` is injective, `Q` is standard of the same shape and reverse bumping reconstructs every word. Fibre sizes equal the hook-length count. C5 covers `S_0 … S_8`. Output: `check-output.txt` in that directory.
