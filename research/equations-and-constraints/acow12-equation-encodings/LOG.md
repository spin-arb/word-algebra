# acow12-equation-encodings — investigation log

Investigation `equations-and-constraints--acow12-equation-encodings` (session 1307dc1a1c68), entered 2026-12-07 as one peer of preference swarm 20261207T180037Z-c2f413 (preference Lothaire II.3 / II.12 / III.5). III.5 was already held by a sibling (`transformations-and-realisations--appcw5-network-expressions`, claimed 18:02Z); II.3 already has the Zimin records; II.12 had no record (frontier/surface.tsv row acow-12, 0 of 49 manuscript pages cited). `frontier.py evidence` for "word equation", "Makanin", "single equation" found only the conjugacy-equation record and a deferred mention in the independent-systems delta; no record states any reduction of 12.1.6–12.1.7.

## Source pin

`acow`, representation `acow-ms` (livre.ps.gz sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, downloaded 2026-12-07 over plain HTTP and hash-matched against sources/representations.tsv). Chapter 12 starts at manuscript p. 342 = PostScript ordinal 352 (sources/navigation.tsv). Converted locally with Ghostscript `pdfwrite` and `pdftotext -layout` for ordinals 352-400 (the glyphs c, fi, ff are lost; read around them). The conversion is a working copy and is not committed. Manuscript running-head page numbers only; printed (2002) locators unknown throughout. Statements are paraphrased with locators; no source text is transcribed.

## Bounded question

Which encodings of sections 12.1.6–12.1.7 — elimination of an inequality (Prop. 12.1.7), a system as one equation (Prop. 12.1.8), splitting into three-variable equations (Prop. 12.1.9), a disjunction as one equation (Prop. 12.1.10), reduction to two constants (Prop. 12.1.11), and the single-variable solver with its complete list of (p, r) pairs — hold under exactly which hypotheses, with proofs written out where the source leaves them to the reader or sketches them, and executable witnesses comparing solution sets of source and target on bounded instances?

## Frozen rules (written before any run)

- R1 (12.1.7). For every pair of ground words u, v over A = {a,b} and A = {a,b,c} with |u|, |v| <= 5: u != v iff the stated disjunction has a witness (x, y, z) over A. Any disagreement is a counterexample.
- R2 (12.1.8). For random systems of k = 2 or 3 equations in variables {x, y} over constants {a, b}, each side of length <= 4, and every assignment with |phi(x)|, |phi(y)| <= 3 (all of them, exhaustively): phi solves E iff phi solves the combined equation. Any disagreement is a counterexample. Control: the same with a = b (one separator letter used twice) must show disagreements, else the hypothesis a != b is not shown to be needed.
- R3 (12.1.9). For random equations of denotational length d <= 6 and all assignments of the original variables up to length 3: phi solves the equation iff the forced extension to y_1..y_d solves the system, and no other extension does.
- R4 (12.1.10). (a) Lemma: for every word U over {a,b} with |U| <= 12 and over {a,b,c} with |U| <= 7, U a U b has no period q with 1 <= q <= |U| + 1. (b) For random triples (L1, L2, R) over constants {a,b} and variables {x1, x2}, every assignment up to length 3: (phi(L1) = phi(R) or phi(L2) = phi(R)) iff phi(P^2 R P^2) is a factor of phi(P^2 L1 P^2 L2 P^2) at some offset (the existence of the two extra unknowns). Any disagreement is a counterexample.
- R5 (12.1.11). For random equations over three constants {a1, a2, a3} with one or two variables: (a) forward — each non-singular solution with variable images of length <= 3 yields a solution of the encoded equation; (b) converse — every solution of the encoded equation over {a, b} with images of length <= 7 found by exhaustive search decodes, by the factorisation in the basis {a} ∪ (aB+a without factor aa) and an arbitrary substitution of foreign atoms, to a non-singular solution of the original. Any failure is a counterexample.
- R6 (12.1.7, single variable). For random one-variable equations over {a, b} (sides of length <= 7 with 1-3 occurrences of x), after cancelling a common prefix so the sides start u x and x v: every non-singular solution with |phi(x)| <= 14 has the form p^alpha r with p the primitive root of u and r a proper prefix of p; and for each (p, r) the set {alpha in 2..12 : p^alpha r solves} is empty, a singleton, or all of 2..12. Violation of either is a counterexample to the record as stated.
- R7 (the three-prefix-squares fact quoted on manuscript p. 352). For all words over {a,b} of length <= 22 and over {a,b,c} of length <= 13: if u u, v v, w w are prefixes with u, v, w primitive and |u| < |v| < |w|, then |u| + |v| <= |w|. Any violation is a counterexample.
- R8 (worked examples). Example 12.1.1's stated assignment solves its equation; the minimal solution named for Figure 12.1 (x = a, y = aba of the equation read as abxcy = ycxba, the c glyph lost in extraction and restored from the figure's labels) solves it and is of least total length among all solutions with images of length <= 5.

Budget: two hours of wall time; every search exhaustive inside the stated bounds. Finite checks do not prove the general statements; proofs are written in the records.

## Results (2026-12-07, `python3 -I encodings.py` seed 20261207, runs/main.txt; about 31 s)

- R1: 136465 ordered pairs (all of {a,b}^{<=5} and {a,b,c}^{<=5}), 0 disagreements; the closed-form test also agreed with a literal search over x, y, z on the binary family.
- R2: 67500 assignments, 0 disagreements for separators a != b; the one-letter control disagreed on 112, so the hypothesis is shown necessary. Smallest hand example: system {X = eps, Y = a}, assignment X -> a, Y -> eps.
- R3: 45000 assignments, 0 disagreements (the y_i are forced, so uniqueness of the extension is by construction; argued in the record).
- R4: (a) 11471 words U, no period <= |U| + 1 of U a U b; proof via Fine and Wilf written in the record. (b) 67500 assignments, disjunction true on 9640, 0 disagreements.
- R5: forward 1526 solutions, 0 failures; converse 3973 solutions of encoded equations, 0 decoding failures, 3933 used foreign atoms (mostly singular images giving the atom a).
- R6: 400 random equations, only 81 solutions with |x| <= 14 and 2 + 4 pairs in the "one" / "all" classes: thin coverage. Supplement added after the frozen run (not a changed rule, an added family): equations with a planted solution, two seeds (runs/planted.txt), 277 equations, 1263 solutions, pairs 517 empty / 24 one / 87 all, 0 counterexamples to either completeness or the trichotomy.
- R7: 5788627 words (all binary of length 22, all ternary of length 13), 0 violations.
- R8: both worked examples verified; x -> a, y -> aba is the unique least-total-length solution of abxcy = ycxba among images of length <= 5.

No frozen rule fired. Findings are in findings.tsv; the records are library/constructions/word-equation-boolean-encodings.md and library/laws/single-variable-word-equations.md.

## Source-reading notes

- Prop. 12.1.10's primitivity claim is phrased for P as a word over A ∪ Omega; the argument uses it for phi(P) = U a U b. The record states and proves the lemma in that form (any U, a != b).
- Prop. 12.1.11 says "we may assume k > 2"; the construction works for every k >= 1 and is needed even for k <= 2, since the equivalence is with non-singular solvability.
- Prop. 12.1.9's first equation in each chain has shape x = y, not xy = z.
- 12.1.7 assumes x occurs on both sides after cancellation; the other shapes are handled in the record.

## Side observation outside this investigation's scope (appcw ch. 5, held by another investigation)

While choosing, appcw-ms pp. 231 and 233 were read. Hand-checked with a three-line script, not recorded here: on p. 231 the word AAAA is said not to be a solution for w = AAAAAACAC, d = 1, q = 4, but it has 1-occurrences at positions 0-4 (five, counting positions as the Speller algorithm does); on p. 233 the second example's claims (AbAc with three occurrences, ACAG with four) hold at star distance 2, not at the stated 1. Also the Speller pseudo-code on p. 236 counts an occurrence that ends at the end of w as a mismatched extension. Left as leads for the holder of `transformations-and-realisations--appcw5-network-expressions`.
