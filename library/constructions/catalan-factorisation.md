+++
id = "construction.catalan-factorisation"
kind = "construction"
notation = "walks on the line as words over {u, d}, delta(u) = 1, delta(d) = -1; height after a prefix v is delta(v); depth of w = -min over prefixes of delta(v); D the Dyck language (delta = 0, all prefixes >= 0); Dyck prefix = word of depth 0; C_n = C(2n, n)/(n+1)"
standing = "source-stated (Lemma 9.1.1, Propositions 9.1.2-9.1.4 with their bijective proofs, Problem 9.1.3 as an exercise statement; appcw-ms pp. 447-449, 477); computational-evidence (factorisation, its non-ambiguity, every bijection forward and inverse, and the counts, exhaustively to the bounds in walks.out); the reading of 'area' under which Problem 9.1.3 holds is computational-evidence only"
statement = "Every word over {u, d} factors uniquely as D_0 d D_1 d ... d D_l u D_{l+1} u ... u D_{2l+j} with all D_i Dyck words, where l is the depth and j the final height: {u,d}* = (Dd)* D (uD)*. The d letters are the first passages to the levels -1, ..., -l, and the u letters are the last passages from the levels -l, ..., j-1. Exchanging some separator letters u <-> d while keeping the Dyck factors gives bijections: Dyck prefixes of length 2n with loops of length 2n (so the number of Dyck prefixes of length m is C(m, floor(m/2))); pairs (v, v') with vv' in D_n and v empty or ending in u with loops (so (n+1) C_n = C(2n, n)); and Dyck prefixes of length 2n+j ending at j number (j+1)/(n+j+1) C(2n+j, n)."
hypotheses = ["unit steps +1/-1 (one-dimensional simple walk)", "the factorisation is of a word (an occurrence-free statement about values); the separators are occurrences fixed by first/last passage rules", "Problem 9.1.3 is an exercise statement; its solution is not in the source"]
sources = [
  "appcw; appcw-ms; manuscript pp. 445-447; ch. 9, sec. 9.1.1-9.1.2; walks as words, depth, Dyck words and Dyck prefixes, Figure 9.2",
  "appcw; appcw-ms; manuscript pp. 447-448; ch. 9, sec. 9.1.2; Lemma 9.1.1 (Catalan's factorisation) with proof, Figure 9.3",
  "appcw; appcw-ms; manuscript pp. 448-449; ch. 9, sec. 9.1.2; Proposition 9.1.2 with proof and the reorganisation principle stated after it; Proposition 9.1.3 with two proofs; Proposition 9.1.4 with proof",
  "appcw; appcw-ms; manuscript p. 466; ch. 9, sec. 9.2.5; use of Catalan's factorisation with Florentine rejection to sample S(a^n b^n) with about 2n random bits",
  "appcw; appcw-ms; manuscript p. 477; ch. 9, Problems; Problem 9.1.3 (total area under Dyck words is 4^n; attributed to Chottin and Cori 1982)",
]
dependencies = ["library/laws/cycle-lemma.md", "library/laws/lattice-walk-sector-counts.md"]
evidence = ["research/transformations-and-realisations/counting-coding-sampling/walks.py", "research/transformations-and-realisations/counting-coding-sampling/walks.out"]
+++

# Catalan's factorisation of one-dimensional walks

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages.

## Construction (Lemma 9.1.1, p. 447)

Let w have depth l and final height j. Cut w at the first step that reaches each of the levels -1, -2, ..., -l in turn: each such step is a d. Then cut at the last step from level i to i+1, for each i = -l, ..., j-1: each such step is a u. These l + (j + l) separators occur in this order. The 2l + j + 1 pieces between them are Dyck words. Each piece starts and ends at the same height and never goes below it, since a lower point would contradict a first passage before the piece or a last passage after it.

*Inverse.* Concatenate any 2l + j + 1 Dyck words with separators d^l u^(j+l) in this order. The result has depth l and final height j, and its first/last-passage cuts give back the same pieces.

*Non-ambiguity.* A strict prefix of a word in Dd has nonnegative height, so it is not itself in Dd. Hence (Dd)* factors uniquely, and symmetrically (uD)* does too. As a language identity, {u, d}* = (Dd)* D (uD)*.

Value or occurrence: the statement concerns the word's value. The separators are particular occurrences of d and u, fixed by the passage rules. Changing a separator's letter changes the depth and final height but not the Dyck factors.

## The reorganisation principle (p. 448)

Fix the Dyck factors and change only some separator letters. This moves between (depth, final height) classes of the same length and gives bijective proofs of counting formulas.

- **Proposition 9.1.2.** A Dyck prefix of length 2n ends at some height 2j and is D(uD)^(2j). Turn its first j separators into d and you get (Dd)^j D(uD)^j, a loop of depth j. The map is a bijection between Dyck prefixes of length 2n and loops of length 2n. The odd case is similar. So there are C(m, floor(m/2)) Dyck prefixes of length m.
- **Proposition 9.1.3, second proof.** Pairs (v, v') with vv' a Dyck word of length 2n and v empty or ending with u form (Du)^l × D(dD)^l. Loops of depth l form (Dd)^l D(uD)^l. Swapping the separators gives (n + 1) C_n = C(2n, n). The first proof removes the last step of odd Dyck prefixes: C(2n+1, n) = 2 C(2n, n) − Card D_n.
- **Proposition 9.1.4.** There are (j+1)/(n+j+1) C(2n+j, n) Dyck prefixes of length 2n + j ending at height j. The proof marks one of the j+1 Dyck factors of a walk of final height j, or one of the n+j+1 letters u of uw', and rotates factors. The source's description is compressed; the count is checked exhaustively below, the rotation itself is not re-implemented.

## Evidence (`walks.out`)

- The factorisation exists, its factors are Dyck, its separator word is d^l u^(j+l), and it rebuilds w: all words of length <= 14. Non-ambiguity: for every (depth, final height) class up to length 14, the class size equals the number of (2l+j+1)-tuples of Dyck words of the right total length.
- Proposition 9.1.2: the count for m <= 16; the separator-flip map is a bijection onto loops for 2n <= 16.
- Proposition 9.1.3: the count for n <= 8; the second-proof bijection, forward and onto, for n <= 6.
- Proposition 9.1.4: the count for n, j <= 6.

## Problem 9.1.3 (exercise statement, p. 477)

The exercise says that the total area under the Dyck words of length 2n is 4^n, area meaning "the number of integer points between the horizontal axis and the walk". Four readings were computed for n <= 10 in the stretched representation. Counting the lattice points (t, y) with 0 <= y <= h_t at every abscissa 0 <= t <= 2n, axis and walk included, gives 4^n exactly. The geometric area and the strict readings do not: for n = 1..6 they give 1, 6, 29, 130, 562, 2380. Standing: the closed-point reading is computational-evidence for n <= 10. No proof is written here.

## Reach

Separator surgery is the template for the bijective proofs in this chapter. Unimodal (Proposition 9.2.4) is its Motzkin analogue, with δ even and Motzkin factors instead of Dyck factors (library/constructions/conjugation-and-rejection-samplers.md). The source also pairs it with Florentine rejection to sample S(a^n b^n) with about 2n random bits on average, against about n log n for RandPerm (p. 466).
