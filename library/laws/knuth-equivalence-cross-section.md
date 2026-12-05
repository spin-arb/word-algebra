# Knuth congruence: the tableau cross-section and the observations that descend

```toml
id = "knuth-equivalence-cross-section"
kind = "law"
notation = "≡ the plactic (Knuth) congruence on A*; P(w) Schensted tableau (library/constructions/schensted-insertion.md); l_k(w), l'_k(w) Greene invariants; w|_B the subword of letters in B"
standing = "source-stated (acow Theorem 5.2.5, Propositions 5.2.3-5.2.4, Theorem 5.2.1, Lemma 5.4.4, Lemma 5.3.5); proofs below independently-proved; descent table rows marked individually; computational-evidence for the finite checks"
statement = "u ≡ v iff P(u) = P(v); hence tableaux are normal forms of Pl(A) = A*/≡ and multiplication is t·t' = P(tt'). Shape (via Greene invariants), evaluation, restriction to alphabet intervals, standardisation and reversal-with-order-complement descend through ≡; restriction to a non-interval subalphabet, plain reversal, order-complement alone and the recording tableau Q do not."
hypotheses = ["A totally ordered"]
sources = ["acow / acow-ms ms pp. 147-149, ch. 5 sec. 5.2: Theorem 5.2.1, Definition 5.2.2, Propositions 5.2.3 and 5.2.4, Theorem 5.2.5", "acow-ms ms p. 152, sec. 5.3, Lemma 5.3.5", "acow-ms ms p. 156, sec. 5.4, Lemma 5.4.4", "acow-ms ms p. 169, Problems 5.2.1, 5.2.4", "printed 2002 locators unknown"]
dependencies = ["library/constructions/schensted-insertion.md", "library/structures/plactic-monoid.md", "research/algebra-and-congruences/plactic-cross-section/"]
```

## The congruence

On a totally ordered alphabet `A`, the **Knuth relations** are the length-3 rewrites

- (K1) `x z y ≡ z x y` whenever `x ≤ y < z`;
- (K2) `y x z ≡ y z x` whenever `x < y ≤ z`.

`≡` is the congruence of `A*` they generate (acow Definition 5.2.2, ms p. 148). Operationally, K1 swaps the first two letters of an adjacent triple `abc` exactly when `min(a,b) ≤ c < max(a,b)`, and K2 swaps the last two exactly when `min(b,c) < a ≤ max(b,c)`. Each move permutes letters, so the evaluation (multiset of letters) is constant on classes. The asymmetry of the inequalities matters: requiring `x < y` in K1 merges strictly fewer words (on `{1,2}^4`, 12 classes instead of 9; mutation test in the investigation log).

## Theorem (cross-section)

**`u ≡ v` if and only if `P(u) = P(v)`.** Each class therefore contains exactly one tableau, its reading word `P(w)`, and `Tab(A)` is a cross-section of `A* → Pl(A)` (acow Theorem 5.2.5, ms p. 149). The proof has four steps. Steps 1 and 3 follow the source's route in independent wording. Step 2 is written out case by case. Step 4 is a variant that removes all occurrences of the largest letter at once, which handles repeated maxima explicitly.

**Step 1: `w ≡ P(w)` (acow Proposition 5.2.3).** It suffices that for a row `v` and letter `x`, `v x ≡ y v'` whenever row insertion of `x` into `v` bumps `y` and leaves `v'`. Then, because `≡` is a congruence, a tableau `t = v_1 … v_k` satisfies `t x ≡ v_1 … v_{k-1} y v_k'`, and the same step applies to `v_{k-1} y`, and so on up the rows, giving `t x ≡ P(t x)`. Induction on length then gives `w x ≡ P(w) x ≡ P(P(w) x) = P(wx)`. For the row step write `v = u y s`, where every letter of `u` is `≤ x`, `y > x` and every letter of `s` is `≥ y`. Moving `x` leftwards through `s` uses K2 on each triple `(s_{j-1}, s_j, x)`, and on `(y, s_1, x)` for the last step, since `x < s_{j-1} ≤ s_j`. So `u y s x ≡ u y x s`. Moving `y` leftwards through `u` uses K1 on `(u_j, y, x)` and then on `(u_{j-1}, y, u_j)`, since `u_j ≤ x < y` and `u_{j-1} ≤ u_j < y`. So `u y x s ≡ y u x s = y v'`. If `vx` is already a row there is nothing to prove.

**Step 2: Greene invariants are class invariants (acow Proposition 5.2.4).** Let `l_k(w)` be the largest total length of `k` pairwise disjoint (in positions) nondecreasing subwords of `w`, and `l'_k(w)` the same for strictly decreasing subwords. It is enough to treat one rewrite.

- *K1: `w = u x z y v`, `w' = u z x y v`, `x ≤ y < z`.* A nondecreasing subword of `w'` cannot use both the `z` and the following `x` (`z > x`), so each one is also a subword of `w`, and `l_k(w') ≤ l_k(w)`. Conversely, in a family of disjoint nondecreasing subwords of `w`, at most one member uses both the `x` and the `z`, say `α x z β` with `α` in `u` and `β` in `v`. It cannot use the `y`, which is smaller than `z`. If no member uses `y`, replace it by `α x y β`. If a member `γ y δ` uses `y` (then `γ` lies in `u` and `δ` in `v`), replace the pair by `α x y δ` and `γ z β`. Both are nondecreasing (`α ≤ x ≤ y ≤ δ`, `γ ≤ y < z ≤ β`), both are subwords of `w'`, and the total length is unchanged.
- *K2: `w = u y x z v`, `w' = u y z x v`, `x < y ≤ z`.* In `w'` a nondecreasing subword cannot use `z` then `x`, nor `y` then `x`, so it is a subword of `w`. Conversely, at most one member of a family in `w` uses `x` and `z`, say `α x z β`, and then `α` avoids `y > x`. If no member uses `y`, replace it by `α y z β`. If `γ y δ` does (then `δ` lies in `v`), replace the pair by `γ y z β` and `α x δ`. Both are nondecreasing (`δ ≥ y > x`), both are subwords of `w'`, and the length is unchanged.

The strictly decreasing invariants `l'_k` need their own exchange, because K1 and K2 are not symmetric under reversing the order.

- *K1.* A strictly decreasing subword of `w = u x z y v` cannot use `x` then `z`, so it is a subword of `w'`. Conversely, in `w' = u z x y v` a member `α z x β` cannot use `y ≥ x`. If `y` is free, use `α z y β` (`β < x ≤ y`). Otherwise `γ y δ` (`γ` in `u`, `δ` in `v`) and `α z x β` become `α z y δ` and `γ x β`, using `γ > y ≥ x`. All of these are subwords of `w`.
- *K2.* In `w = u y x z v`, a strictly decreasing subword cannot use `x` then `z`, nor `y` then `z`, so it is a subword of `w' = u y z x v`. Conversely, a member `α z x β` of `w'` has `α` in `u`. If `y` is free, use `α y x β` (`α > z ≥ y`). Otherwise `γ y δ` (`δ` in `v`) and `α z x β` become `α z δ` (`δ < y ≤ z`) and `γ y x β`. All of these are subwords of `w`.

The finite check C3 confirms both families.

**Step 3: Greene's theorem (acow Theorem 5.2.1, ms p. 147).** For a tableau `t` of shape `λ` with conjugate `λ'`: `l_k(t) = λ_1 + … + λ_k` and `l'_k(t) = λ'_1 + … + λ'_k`. In the reading word, which runs from the top row down, each planar column appears strictly decreasing. So a nondecreasing subword uses at most one cell per column, and `k` disjoint ones use at most `Σ_j min(k, λ'_j) = λ_1 + … + λ_k` cells. The `k` bottom rows attain this bound. Dually, a strictly decreasing subword uses at most one cell per row (rows are nondecreasing), so `k` of them use at most `Σ_i min(k, λ_i) = λ'_1 + … + λ'_k` cells, and the first `k` columns attain it. By Steps 1 and 2, **the shape of `P(w)` is determined by the Greene invariants of `w`**. In particular the bottom row has the length of a longest nondecreasing subword and the first column has the height of a longest strictly decreasing subword (acow Theorem 5.1.1).

**Step 4: `u ≡ v ⇒ P(u) = P(v)`, by erasing the largest letter.** Induct on length. Let `z` be the largest letter occurring in `u` (the same as for `v`, since the evaluations agree) and write `w^- = w|_{<z}` for the word with every `z` erased. (a) `u^- ≡ v^-`: in a K1 instance only the `z`-slot can hold the global maximum, and erasing it leaves `xy` on both sides. In K2 either `z` alone or both `y` and `z` can be maximal, leaving `yx = yx` or `x = x`. (b) In Schensted insertion a copy of the maximum letter only ever sits at the right end of a row: it is appended when inserted, and when bumped it is appended to the next row. When a smaller letter is inserted, it bumps the same smaller letter it would bump in the absence of the `z`s, or, where only `z`s exceed it, it takes the place of the leftmost `z` while the `z`-free part grows exactly as if it had been appended. Hence the cells of `P(w)` holding letters `< z` form `P(w^-)`, and the `z`s fill exactly the skew shape `λ/μ`, with `λ` the shape of `P(w)` and `μ` that of `P(w^-)`. (c) Thus `P(w)` is determined by `P(w^-)` and `λ`. By induction `P(u^-) = P(v^-)`, and by Steps 2–3 the shapes of `P(u)` and `P(v)` agree, so `P(u) = P(v)`.

Together with Step 1, `P(u) = P(v)` gives `u ≡ P(u) = P(v) ≡ v`, which completes the theorem. **Multiplication descends**: the product in `Pl(A)` of the classes of tableaux `t, t'` is the class of `P(t t')`, computed by inserting the letters of `t'` into `t`.

## Descent table: which observations factor through `Pl(A)`

"Descends" means `u ≡ v ⇒ f(u) ≡ f(v)` (or `f(u) = f(v)` for set-valued `f`), so `f` induces a map on `Pl(A)`.

| observation `f` | descends? | standing and argument | finite evidence |
|---|---|---|---|
| evaluation (letter multiset) | yes, monoid morphism to `ℕ^A` | independently-proved: rewrites permute letters | implied by C1 |
| Greene invariants `l_k`, `l'_k`, equivalently the shape of `P` | yes | source-stated (Prop. 5.2.4, Thm 5.2.1); proved above | C3 |
| `P` itself | yes, and it is a complete invariant | Theorem above | C1, C2 |
| restriction `w ↦ w|_I` to an interval `I` of `A` | yes, monoid morphism `Pl(A) → Pl(I)` | source-stated (Lemma 5.4.4, ms p. 156). Independent proof: erasing all letters `> c` hits an upper set of `{x,y,z}` in each relation instance, leaving equal words (K1: `xy`, `x`, `ε`; K2: `yx`, `x`, `ε`), and erasing all letters `< c` hits a lower set (K1: `zy`, `z`; K2: `yz`, `z`); an interval is the composite of the two | C6 on `n ≤ 4`, A4 on `{1,2,3}^{≤9}` |
| restriction to a **non-interval** subalphabet | **no** | counterexample (independently found): `132 ≡ 312` by K1 (`x=1, y=2, z=3`) but `13 ≢ 31` on `{1,3}` (distinct words of length 2) | C6 |
| standardisation `std` | yes (not a morphism: `std(uv) ≠ std(u) std(v)` in general) | source-stated (Lemma 5.3.5, ms p. 152; "immediate" there). Independent proof: a rewrite swaps two adjacent letters with distinct values, so it does not change the left-to-right order among equal letters. Hence `std` of the two sides differ by the same swap. In the standardised triple the inequalities become strict, `x' < y' < z'`, because in K1 `x` precedes `y` on both sides and in K2 `y` precedes `z` on both sides. So the swap is again a K1 or K2 instance | C11 |
| reversal followed by order complement `a_i ↦ a_{n+1-i}` | yes, an involutive anti-automorphism of `Pl(A)` | independently-proved: it sends the K1 instance `xzy ≡ zxy` to `ȳz̄x̄ ≡ ȳx̄z̄` with `z̄ < ȳ ≤ x̄`, which is K2, and symmetrically K2 to K1 | C7 |
| plain reversal | **no** | counterexample: `121 ≡ 211` (K1 with `x=y=1, z=2`) but reversals `121`, `112` have different tableaux (`112` is a row; `121` has shape `(2,1)`). For **standard** words reversal transposes `P` (acow Problem 5.2.1, ms p. 169; computational-evidence only, C7 on `S_{≤8}`) | C7 |
| order complement alone | **no** | counterexample: `121 ≡ 211` maps to `212`, `122` (shape `(2,1)` versus a row) | A3 |
| recording tableau `Q` | **no** | a class of shape `λ` meets all `f^λ` standard tableaux of that shape (Robinson–Schensted bijection, construction record) | C4 |
| column reading `C(t) ≡ t` | (a normal-form identity, not a descent) | source-stated (acow Problem 5.2.4, ms p. 169); computational-evidence only, no proof given here | C8 |

The pattern behind the table: an observation descends when it respects the order structure that the inequalities in K1/K2 refer to. Intervals are order-convex, so erasure acts on each relation instance by deleting an order-convex part of `{x ≤ y < z}` or `{x < y ≤ z}`, and the asymmetric pair of inequalities is exactly what makes those deletions balanced. Reversal on its own exchanges which side is strict, so it needs the order complement to restore it. This explanation is a heuristic reading of the proofs above, not a separate theorem.

## Evidence and limits

All finite checks: `research/algebra-and-congruences/plactic-cross-section/` (`check_plactic.py` → `check-output.txt`, `check_addendum.py` → `addendum-output.txt`), run under rules frozen in `log.md` before execution. They support but do not prove general statements; the general statements rest on the arguments above. Sections 5.4–5.6 of the source (Schur functions, coplactic operations, cyclage) are not covered.
