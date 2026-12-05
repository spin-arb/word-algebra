# Investigation log: the plactic monoid (acow chapter 5, sections 5.0–5.3)

Lease: `hold/algebra-and-congruences--plactic-monoid`; mechanism `acow:ch5:plactic`. Append-only below the frozen section.

## Frozen before substantive work (2026-12-05)

**Question.** Construct the plactic monoid Pl(A) as the quotient of the free monoid A* on a totally ordered alphabet by the Knuth congruence; give Schensted insertion as an operator; establish, with arguments written independently of the source text, that the Schensted tableau P(w) is a complete invariant of the Knuth class (the cross-section theorem), that Greene's invariants are plactic invariants determining the shape, and that Robinson–Schensted w ↦ (P(w), Q(w)) is a bijection onto pairs of same-shape tableaux, with explicit inverse; record the transport behaviour of Pl under maps of alphabets and the symmetries of the correspondence.

**Hypotheses going in.** (H1) The source's proof of the cross-section theorem (acow Theorem 5.2.5) leaves the repeated-greatest-letter case implicit; a reduction through standardisation closes it. (H2) Pl(−) is functorial for order embeddings and for restriction to intervals, but not for arbitrary order-preserving (merging) maps. (H3) Reverse-and-complement is an anti-automorphism of Pl(A) exchanging the two Knuth relation families.

**Source pins.** `acow` / representation `acow-ms` (gzip sha256 `24d07369…abd8e`, decompressed `livre.ps` sha256 `8b0beed1…c20218`, both verified locally on 2026-12-05 against `sources/representations.tsv`), manuscript pages 144–154 (PostScript ordinals 154–164) for sections 5.0–5.3; problems on manuscript pages 169–170; notes 171–172. Printed-page correspondence: unknown. No other source is used.

**Completeness and accuracy rule.** Every statement of 5.1–5.3 (Theorem 5.1.1; Theorem 5.2.1; Definition 5.2.2; Propositions 5.2.3–5.2.4; Theorem 5.2.5; Theorem 5.3.1; Corollary 5.3.2; Theorem 5.3.3; Lemmas 5.3.4–5.3.6; Corollary 5.3.7; Definition 5.3.8; Proposition 5.3.9; Theorem 5.3.10; Corollary 5.3.11) is either recorded with a locator and standing or explicitly listed as not recorded. Each recorded law carries either an independently written argument (standing `independently-proved`, unchecked by a second reader) or is marked `source-stated` / `computational-evidence`. Every law and every transport claim is additionally tested exhaustively on the finite ranges fixed below; any single failure of a claimed law refutes the record and is logged. Forward/inverse maps are verified to compose to identities on both sides over the whole range. Empty word and length ≤ 2 boundaries are included in every range.

**Finite ranges (frozen).** Alphabets {1..n}. Knuth classes vs P-fibres: all words with n ≤ 3, length ≤ 8, and n = 4, length ≤ 6. RS bijection round trip: same ranges, plus all permutations of length ≤ 7. Q(σ) = P(σ⁻¹): permutations of length ≤ 8. Greene invariants: n ≤ 3, length ≤ 7. Generating-function counts (Theorem 5.3.10, Corollary 5.3.11): n ≤ 4, degree ≤ 8 by enumeration of tableaux against coefficient extraction. Transport claims: the Knuth-class ranges.

**Effort bound.** One working session (≤ 4 hours wall clock) and ≤ 10 CPU minutes of enumeration. Sections 5.4–5.6 (Schur functions, coplactic operations, cyclage) are out of scope.

## Attempts

### A1 — read and locate (2026-12-05)

Converted PostScript ordinals 154–182 locally (Ghostscript pdfwrite, then pdftotext); working copy only, not committed. Ligature glyphs (c, fi, ff) drop out of the extracted text but mathematics is legible. Page map established from running heads: 144 (5.0, 5.1 begins), 147 (Theorem 5.1.1; 5.2 begins; Theorem 5.2.1; relations (5.2.1)–(5.2.2)), 148 (Definition 5.2.2; Propositions 5.2.3, 5.2.4), 149 (Theorem 5.2.5; 5.3 begins), 150 (Theorem 5.3.1, Corollary 5.3.2, (5.3.1), Theorem 5.3.3), 151 (biwords; Lemma 5.3.4), 152 (proof of 5.3.3; standardisation; Lemmas 5.3.5–5.3.6; Corollary 5.3.7), 153 (Definition 5.3.8; Proposition 5.3.9), 154 (Theorem 5.3.10; Corollary 5.3.11). Problems 5.1.1–5.2.5 on p. 169; 5.3.1 on p. 170.

Convention observed (p. 145): rows are nondecreasing words; a tableau is the word u1 u2 … uk factored into maximal rows with u1 ▷ u2 ▷ … ▷ uk (each row strictly dominates, i.e. is no longer than and entrywise strictly greater than, the next); the planar picture puts the last (longest) row at the bottom ("French" convention), and the tableau word is read top row first.

Reading of the source proofs: the step in Proposition 5.2.3 (move the inserted letter left through the larger part of the row by (5.2.4), then the bumped letter left through the smaller part by (5.2.3)) checks out letter by letter. The case "of type (5.2.4)" in Proposition 5.2.4 is left to the reader; it is completed in the records. The converse of Theorem 5.2.5 erases "z", the greatest letter, writing w = uzv with no z in v; when z is repeated, which box of P(w) is erased is not stated. H1 targets this.

### A2 — exhaustive witnesses (2026-12-05)

`witness.py` (pure Python, standard library) runs every frozen-range check in about 2 s. Its full output is in `witness-output.txt`: 34 checks, all PASS, no failures at any stage. Rules and ranges were not changed after any result was seen. Three checks were *added* after the first run. They extend the range of claims; none replaces a failing check:

- `H3-mirror-fails-with-repeats`. A record draft asserted that mirror image alone fails, citing the witness pair 132 ≡ 312 ↦ 231, 213. Running the pair showed that 231 ≡ 213, so the cited witness was wrong. An exhaustive search found the correct minimal witness 121 ≡ 211 ↦ 121, 112. For permutations, mirror image does respect ≡ (Problem 5.2.1). The draft was corrected before any commit.
- `nonstrict-relations-needed`. A mutation test showed that the strict-only versions of (K1)/(K2) do not reproduce the P-fibres: two letters, length 3. The test was recorded as a check.
- `two-letter-bicyclic-embedding`. This tests the new construction Pl({x<y}) ↪ B × ℕ through bicyclic normal form and length, for all words of length ≤ 12, including the exact image.

Hypotheses: H1 confirmed. The erasure box is the z ending the lowest row that ends in z. The standardisation route is proved in the record. H2 confirmed: interval restriction descends, merging maps do not. H3 confirmed: reverse-complement descends, mirror alone does not.

### Outcome

Records: `library/structures/plactic-monoid/plactic-monoid.md`, `library/operators/schensted-insertion/schensted-insertion.md` and `library/derivations/robinson-schensted/robinson-schensted.md`. All are provisional or independently proved, and none is second-read. Every item of the frozen list is recorded. Problems 5.1.1, 5.2.1, 5.2.4 and 5.3.1 are recorded with the standing of their solutions. Problems 5.2.2, 5.2.3 and 5.2.5 were not attempted. Next eligible actions for anyone: a second reading of the three records against acow pp. 144–154; proofs of Problems 5.2.1 (tableau equality) and 5.2.4; and §§5.4–5.6, which are outside this investigation.
