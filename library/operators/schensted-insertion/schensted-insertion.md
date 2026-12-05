+++
id = "schensted-insertion"
kind = "operator"
notation = "row insertion r ← x; tableau insertion t ← x; P(w) = (⋯((∅ ← a₁) ← a₂)⋯) ← a_m; reverse bump t ↤ (corner)"
standing = "source-stated definition (acow p. 146); properties as marked"
statement = "Schensted insertion is a right action of the free monoid A* on the set of tableaux over A that computes the plactic normal form; it adds exactly one box at an outer corner, and reverse bumping from a specified outer corner inverts it."
hypotheses = "A totally ordered alphabet."
sources = ["acow / acow-ms, manuscript p. 146 (definition and examples), p. 150 (reverse bumping, proof of Thm 5.3.1); printed locators unknown"]
dependencies = ["plactic-monoid (library/structures/plactic-monoid/plactic-monoid.md)"]
evidence = "research/algebra-and-congruences/plactic-monoid/witness.py"
+++

# Schensted insertion

Tableaux follow the French convention of the plactic monoid record: a list of rows, bottom (longest) row first, rows nondecreasing, columns strictly increasing upwards.

## Domain, operands, construction

- **Row insertion** (acow p. 146). Operands: a row r = y₁⋯y_s and a letter x. If x ≥ y_s (or r is empty) the result is the row rx and nothing is bumped. Otherwise let y_i be the *leftmost* letter of r with y_i > x (strictly). The result is r with y_i replaced by x, and y_i is *bumped*.
- **Tableau insertion** t ← x. Insert x into the bottom row. If a letter is bumped, insert it into the row above, and continue. Stop when a letter is appended at the end of a row, or when a new top row of length one is created.
- **P(w)** inserts the letters of w from left to right into the empty tableau. This is a right action: P(wx) = P(P(w)x), with P(∅) = ∅.

Existence conditions: none. The operator is total on (tableaux) × A.

**Well-definedness** (independently-proved). Bumped letters strictly increase as they move up: a letter y bumped from row j by x satisfies y > x, and in row j + 1 it displaces a letter > y. The column of the box changed in row j + 1 is no further right than the column changed in row j. This holds because, in the original tableau, the entry of row j + 1 above the changed cell is strictly greater than the original entry y. So the result is a tableau, and it has one new box at an outer corner of the shape.

**Worked check** (acow p. 146, witness `example-p146-insert`). Inserting 3 into the tableau with rows 1112444, 223357, 4556, 68 bumps 4, then 5, then 6, then 8. The 8 starts a new top row.

## Inverse: reverse bumping

Operands: a tableau t and an outer corner of its shape, given as a row index r whose last box is a corner. Remove the last letter y of row r. In each lower row in turn, replace the **rightmost** letter that is strictly smaller than y by y, and continue with the displaced letter. The letter displaced from the bottom row is output.

**Inverse verification** (independently-proved; witness `thm-5.3.1-RS-bijection`). Row insertion and reverse row-bumping are mutually inverse on one row. Insertion sends (r, x) to (r′, y), where y is the leftmost letter of r greater than x and its slot now holds x. In r′, x is the rightmost letter less than y, because the letters after that slot are ≥ y and the letters before it are ≤ x < y. So reverse-bumping y out of r′ restores r and x. For a whole tableau, the corner that tableau insertion creates records where the path ends. Reverse bumping from that corner retraces the path row by row. Conversely, insertion of the output letter recreates the original tableau. Both compositions are identities. This holds for every (tableau, corner) pair and every (tableau, letter) pair over the witness range, including the empty tableau.

The source states the inverse in one sentence: given a row v and a letter y, there are a unique row v′ and letter x with yv ≡ v′x (p. 150). The operator above is that statement made explicit.

## Algebraic meaning

| statement | standing | evidence |
|---|---|---|
| t ← x ≡ tx in A*, so P(w) ≡ w. | source-stated (acow Prop. 5.2.3, p. 148); independently-proved in the plactic-monoid record | witness `prop-5.2.3-P-is-tableau-word` |
| t · t′ := P(tt′), computed by inserting the letters of t′ in order, is the multiplication of Pl(A) transported to Tab(A). | independently-proved | cross-section theorem |
| Insertion commutes with standardisation: P(std w) = std P(w). | source-stated (acow Lemma 5.3.5, p. 152; "immediate" there); argument: equal letters already present were inserted earlier and so are numbered lower; "strictly greater" therefore selects the same slot after numbering | witness `lemma-5.3.5-std-commutes` |
| Insertion commutes with order embeddings φ: φ(t ← x) = φt ← φx. It does not commute with letter-merging maps. | independently-proved (only comparisons are used); counterexample to merging | witness `H2-merging-map-counterexample` |
| If z is the greatest letter and the last z of w is erased, P(uv) is P(uzv) with the z at the end of the lowest row ending in z removed. | independently-proved for permutations (plactic-monoid record, cross-section argument (d)); computational-evidence in general | witness `H1-erase-last-greatest` |

## Cost (realisation)

Building P(w) for |w| = m inserts m letters. Each insertion touches at most one letter per row, and each row lookup is a binary search for the leftmost strictly greater entry. Over a fixed alphabet of n letters there are at most n rows, so construction is O(m n log m), or O(m n) with per-letter run lengths. Querying the length of the longest nondecreasing subword (Theorem 5.1.1) then costs O(1), the length of the bottom row. Materialising a longest such subword is a separate cost. The bottom row is in general *not* a subword of w (acow p. 147: for w = 132541 the bottom row 114 is not a subword), so a back-pointer structure is needed. That procedure is not recorded here.
