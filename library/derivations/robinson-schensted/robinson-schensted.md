+++
id = "robinson-schensted"
kind = "derivation"
notation = "RS: A* → ⊔_λ Tab(λ, A) × STab(λ), w ↦ (P(w), Q(w)); RSK: biletter monomials → pairs of same-shape tableaux"
standing = "source-stated bijection (acow Thm 5.3.1); inverse, naturality and symmetries as marked"
statement = "Robinson–Schensted is a bijection from words over A to pairs (insertion tableau, recording standard tableau) of the same shape. Its first component is the plactic projection and its second component parametrises each plactic class. It is natural for order embeddings and standardisation, and it intertwines inversion of permutations with swapping the pair."
hypotheses = "A totally ordered; counting statements for finite A."
sources = ["acow / acow-ms, manuscript pp. 149–154 (§5.3: Thm 5.3.1, Cor 5.3.2, (5.3.1), Thm 5.3.3, Lemmas 5.3.4–5.3.6, Cor 5.3.7, Def 5.3.8, Prop 5.3.9, Thm 5.3.10, Cor 5.3.11); problems pp. 169–170; printed locators unknown"]
dependencies = ["plactic-monoid", "schensted-insertion"]
evidence = "research/algebra-and-congruences/plactic-monoid/witness.py"
+++

# Robinson–Schensted as a natural bijection

## Relation

- **from:** A* (words over a totally ordered alphabet)
- **to:** ⊔_λ Tab(λ, A) × STab(λ). Pairs consist of a tableau over A of shape λ and a standard tableau of the same shape, with entries 1..|λ|.
- **relation:** a bijection (acow Thm 5.3.1, p. 150; source-stated). The first component P is the plactic projection, followed by the cross-section. The second component Q is a coordinate on each plactic class.

## Forward construction

Insert w = a₁⋯a_m letter by letter (schensted-insertion). The shapes of P(a₁), P(a₁a₂), …, P(w) form a chain of partitions, each obtained from the previous one by adding one box. Q(w) is the standard tableau that writes k in the box added at step k (acow p. 149). Worked check (witness `example-p146-P`): P(132541) has rows 114 / 25 / 3 and Q(132541) has rows 124 / 35 / 6.

## Inverse construction and verification

Given (t, s) of a common shape with |λ| = m: for k = m, m−1, …, 1, find the box holding k in s. Reverse-bump t from that corner (schensted-insertion) and record the ejected letter as a_k. The output is a₁⋯a_m.

*Verification* (independently-proved). Each insertion step and the reverse bump from the corner it created are mutually inverse (operator record). Q records exactly those corners. Hence inverse ∘ RS = id on A*. Conversely, starting from any (t, s), each reverse bump yields a tableau with one box fewer, of the shape obtained by removing the box of k from s. Re-inserting the ejected letters rebuilds (t, s). So RS ∘ inverse = id. *Computational evidence* (witness `thm-5.3.1-RS-bijection`): the forward map is injective; the inverse round-trips; and the image equals the full set of same-shape pairs counted independently. This covers all 15 822 words with |A| ≤ 3 and length ≤ 8, and with |A| = 4 and length ≤ 6, including the empty word.

## Consequences derived (with derivation links)

1. **Plactic class sizes** (acow Cor. 5.3.2). Fix P = t. Then Q gives a bijection from the class of t onto STab(shape t), so the class has f^λ elements. Standing: source-stated; witness `cor-5.3.2-class-size`.
2. **Frobenius' identity** n! = Σ_{|λ|=n} (f^λ)². Restrict RS to permutations, viewed as standard words: P is then standard too, giving S_n ≅ ⊔ STab(λ)² (acow (5.3.1), p. 150). Standing: source-stated; witness `frobenius-identity`, n ≤ 9.
3. **Inversion symmetry** (acow Thm 5.3.3, p. 150; Schützenberger). For σ ∈ S_n, Q(σ) = P(σ⁻¹), equivalently RS(σ⁻¹) = (Q(σ), P(σ)). The source proves it through Lemma 5.3.4. A biword (u over v) has two lexicographic rearrangements: v′, sorted with priority on the top row, and u″, sorted with priority on the bottom row. Their tableaux have the same shape, because a nondecreasing subword of one corresponds to a nondecreasing subword of the other, and Greene's theorem applies. Apply this to each left factor σ₁⋯σ_k. P(σ₁⋯σ_k) then has the shape of P of the restriction of σ⁻¹ to the values 1..k, so the two shape chains coincide. Standing: source-stated with this argument; witness `thm-5.3.3-Q-is-P-of-inverse`, all permutations of length ≤ 8.
4. **Involutions.** σ = σ⁻¹ iff P(σ) = Q(σ). So the number of involutions equals the number of standard tableaux of size n, with EGF e^{z+z²/2} (acow Problem 5.3.1, p. 170). Solution standing: independently-proved from item 3; witness `prob-5.3.1-involutions`, n ≤ 9.
5. **Standardisation** (acow Lemmas 5.3.5–5.3.6, Cor. 5.3.7, p. 152). P(std w) = std P(w), Q(w) = Q(std w), and hence Q(w) = P(std(w)⁻¹). Standing: source-stated; witnesses `lemma-5.3.5-std-commutes`, `lemma-5.3.6-Q-std`, `cor-5.3.7`.
6. **Erdős–Szekeres** (acow Problem 5.1.1). See the plactic-monoid record.

## Naturality

| transformation | effect on (P, Q) | standing |
|---|---|---|
| order embedding φ: A → B applied letterwise | (φP, Q) | independently-proved: insertion only compares letters, so bumping paths and recording are unchanged; RS is a natural transformation between the functors A ↦ A* and A ↦ ⊔ Tab(λ, A) × STab(λ) on order embeddings |
| standardisation w ↦ std w | (std P, Q) | source-stated (item 5) |
| inversion σ ↦ σ⁻¹ on S_n | (Q, P) | source-stated (item 3) |
| mirror σ ↦ σ_m⋯σ₁ on S_n | P ↦ Pᵀ (transpose) | acow Problem 5.2.1 (p. 169): computational-evidence, permutations of length ≤ 7; the shape statement follows from Greene; false for repeated letters (witness `prob-5.2.1-needs-standard`); the effect on Q is not recorded here |
| merging map of alphabets | no induced map on P | counterexample in the plactic-monoid record |

**Information preserved and forgotten.** P keeps exactly the Knuth class (cross-section theorem). Q keeps exactly the position of w inside its class. Shape keeps exactly Greene's invariants (l_k)_k, equivalently (l′_k)_k. The evaluation of P is the evaluation of w. Q forgets the letters and keeps only the order in which boxes were created, which depends on w only through std w.

## Knuth's extension to biletter monomials

A monomial in commuting biletters (u_i over v_i) is a multiset of pairs. Let v′ be its bottom row after sorting by (top, bottom), and u″ its top row after sorting by (bottom, top). **RSK** sends it to (P(v′), P(u″)) (acow Def. 5.3.8, p. 153).

| statement | standing | evidence |
|---|---|---|
| P(v′) and P(u″) have the same shape. | source-stated (Lemma 5.3.4) | `def-5.3.8-knuth-correspondence-bijective` |
| RSK is a bijection from degree-m monomials over A × A to pairs of same-shape tableaux over A with m boxes. | source-stated (p. 153, "it will follow"); computational-evidence, |A| ≤ 3, m ≤ 5 | same |
| P(u″) is the unique tableau of its evaluation whose standardisation is Q(v′). | source-stated (Prop. 5.3.9) | `prop-5.3.9` |
| Exchanging top and bottom rows exchanges the pair. | source-stated (built into the definition, p. 153) | `def-5.3.8-symmetry` |
| Symmetric monomials correspond to the pairs (t, t). Counting them gives Σ_α d_α ξ^α = ∏_i(1−ξ_i)^{−1}∏_{i<j}(1−ξ_iξ_j)^{−1}. | source-stated (Thm 5.3.10) | `thm-5.3.10-generating-function` |

Inverse RSK (p. 153): apply the inverse of RS to (t, std t′) to recover v′, then pair it with the nondecreasing word of evaluation ev(t′) as top row. Standing: provisional. The extracted text of this formula is partly garbled, so this is a reading of it. The bijectivity check above does not use it.

## Boundaries

The empty word ↔ (∅, ∅). For length 1, a ↔ (a, 1). A row ↔ a one-row pair with Q = 1 2 ⋯ m. A column (strictly decreasing word) ↔ a one-column pair. For a one-letter alphabet every Q is a single row.
