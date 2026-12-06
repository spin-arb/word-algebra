# acow ch. 11 first pass: shape and type statistics on permutations and words

Investigation `transformations-and-realisations--acow11-shape-type-statistics` (claimed 2026-12-06, session 4589454f7490). Append-only: the frozen rule below is not edited after measurement; deviations and results are appended.

## Source pins

- `acow-ms` (sources/representations.tsv): `livre.ps.gz` sha256 `24d07369…abd8e` re-fetched 2026-12-06 over plain HTTP, digest matched; decompressed `livre.ps` sha256 `8b0beed1…20218` matched.
- Chapter 11 = manuscript pp. 323-341 (sources/navigation.tsv row `acow-11`: ms 323 = PostScript page 333). Rendered PostScript pages 333-351 with Ghostscript `pdfwrite` and `pdftotext -layout`; working copy only, not committed. Ligatures (c, fi, ff) drop out of the extraction; labels, numbers and displayed examples were read from it. Manuscript page numbers only; printed 2002 locators unknown.
- Page map read from running heads: 323 (11.0, 11.1 begins), 324 (Props 11.1.1, 11.1.2), 325 (11.2; Example 11.2.1; Prop 11.2.2), 326 (proof; 11.3 begins), 327 (Example 11.3.1, standard normalisation, Thm 11.3.2), 328 (Example 11.3.3, Cors 11.3.4, 11.3.5), 329 (Example 11.3.6, Prop 11.3.7, 11.4, Example 11.4.1), 330 (Props 11.4.2, 11.4.3, Thm 11.4.4), 331 (11.5, Thm 11.5.1), 332 (Examples 11.5.2, 11.5.3, Gessel normalisation), 333 (Lemma 11.5.4, Prop 11.5.5), 334 (Example 11.5.6; 11.6; Thm 11.6.1), 335-336 (proof; Example 11.6.2; Cors 11.6.3, 11.6.4), 337-340 (Problems 11.1.1-11.6.x), 341 (notes; not yet read at freeze time).

## Bounded question

Are the chapter's constructions implementable as stated, and are its stated results correct on exhaustive small families: shape factorisation and W(a, N) (11.2), the determinantal series (Prop 11.2.2), standard normalisation (Thm 11.3.2), the imaj series (Cor 11.3.5, Prop 11.3.7), Lehmer encoding (Props 11.4.2-11.4.3), Foata-Schützenberger shape equidistribution (Thm 11.4.4), Gessel normalisation (Prop 11.5.5, Thm 11.6.1, Cors 11.6.3-11.6.4), and the closing claim that inv is in general not equidistributed with descents on types? Do the worked examples reproduce? How does Gessel normalisation sit beside the existing Gessel-Reutenauer / eBWT records (draws on `library/laws/ebwt-multi-necklace-first-return.md`, `library/laws/maj-den-equidistribution.md` at a039ca9)?

## Hypotheses and frozen decision rules

Conventions fixed now: words over N_k = {0..k}; permutations of [n] as words; shape of a word = lengths of maximal nonincreasing factors; shape of a permutation = lengths of maximal increasing runs (source convention, p. 327); BS = backstep set {i : i+1 left of i}, imaj its sum; DES, maj; inv; Lyndon factorisation of a permutation for the reversed order (p. 332).

- H1 (examples). Each of Examples 11.2.1, 11.3.1, 11.3.3, 11.3.6, 11.4.1, 11.5.2, 11.5.3, 11.5.6, 11.6.2 reproduces from the definitions. Rule: any mismatch is recorded as a source discrepancy with the computed value, after one re-read of the page.
- H2 (Prop 11.2.2). S(a, X) = det M as polynomials, for every composition a of n <= 5 and every nondecreasing b with b_k <= 2. Rule: exact polynomial equality (sympy) or a counterexample.
- H3 (Thm 11.3.2). phi is a bijection from words of shape a onto pairs (sigma of shape a, s nonincreasing compatible with BS sigma), for all words of length n <= 6 over N_k, k <= 2 (letters 0..k), checked as: injective, every image pair satisfies the conditions, and the image count equals the count of admissible pairs with letters in N_k.
- H4 (Cor 11.3.5 / Prop 11.3.7). sum_{sigma shape a} q^imaj = (q)_n det N, for all compositions a of n <= 7, as exact rational functions.
- H5 (Props 11.4.2-11.4.3). Lehmer encoding is a bijection onto {0 <= l_i <= i-1}, preserves shape, sum = inv, and restricted to shape a is a bijection onto W(a, N) with the stated alphabet sequence; all permutations n <= 7.
- H6 (Thm 11.4.4). inv and imaj are equidistributed on each shape class; all compositions of n <= 8.
- H7 (Prop 11.5.5, Thm 11.6.1). Gessel normalisation preserves type, and Phi is a bijection from words of type lambda onto pairs (sigma of type lambda, s nonincreasing compatible with DES sigma), for all words of length n <= 6 over N_k, k <= 2; same three-part check as H3.
- H8 (Cor 11.6.4). sum_{type lambda} q^maj = sum q^imaj = (q)_n L(lambda, {1, q, q^2, ...}) for all partitions lambda of n <= 6, with L computed as a power series truncated at degree D = n(n-1)/2 + n (a polynomial identity must hold up to that degree, and (q)_n L must have no terms in degrees n(n-1)/2+1..D).
- H9 (closing claim, p. 336-337). Rule: report, for each n <= 7, the partitions lambda on which inv and maj are equidistributed and those on which they are not, and the smallest counterexample. The claim "in general different" is confirmed by any one counterexample.
- H10 (problems). 11.2.1 (two-part shape), 11.3.1 (one descent at k gives [n,k]_q - 1), 11.6.1 (Lyndon generating series by Möbius inversion, letters <= 3, n <= 6), 11.3.3 (q-Eulerian: coefficient of u^k counts permutations with k-1 descents by imaj, n <= 7), 11.3.2 and 11.4.1 (q-Euler numbers enumerate alternating permutations by imaj and by inv, n <= 9; the quadratic recurrence of 11.4.1 holds). Rule: exact series coefficients; a stated formula garbled by extraction is reconstructed from the surrounding text and the reconstruction stated, never guessed silently.
- H11 (bridge). Gessel normalisation sigma satisfies sigma(pi(a)) = pi(succ(a)), where succ is the cyclic successor inside a Lyndon factor and pi the rank in the order of (11.5.1); i.e. sigma is the standard (FL) permutation of the eBWT of the multiset of Lyndon factors, with the letter order reversed. Rule: exhaustive check on words of length <= 7 over 3 letters; the equivalence with the GR bijection is then argued in the record.

Budget: 60 min single-core CPU in total; any family not completed in budget is recorded with the completed range only. Two library records at most: `library/constructions/gessel-normalisation.md` and `library/laws/shape-determinant-equidistribution.md`.

## Run notes (appended after measurement; the frozen rule above is unchanged)

1. Scripts: `stats.py` (constructions from the definitions), `check.py` (H1-H10 except the series problems; output `results.txt`, about 2 s), `check_problems.py` (series problems 11.3.2, 11.3.3, 11.4.1 and H11; output `results_problems.txt`). Total CPU well under the 60-minute budget. Python 3 standard library only; H11 imports the existing `research/transformations-and-realisations/ebwt-multi-necklace-first-return/ebwt_first_return.py` unchanged as an independent eBWT implementation.
2. After freezing, pages 340-341 (Problems 11.6.2-11.6.4 and the notes) were read. Two further checks were added there, outside the frozen family and labelled as such: Problem 11.6.2 (derangements and desarrangements) and Problem 11.6.4 (symmetry, with its n = 4 example).
3. The quadratic recurrence of Problem 11.4.1 is garbled in the text extraction. It was read from a 110-dpi render of manuscript p. 339 (PostScript page 349): EUL_{n+1}(q) = Σ_{0≤j≤(n−1)/2} [n, 2j+1]_q q^{n−2j−1} EUL_{2j+1}(q) EUL_{n−2j−1}(q). The render shows the subscript typeset as `EUL_{2j(+1 q)}`, a misplaced parenthesis for EUL_{2j+1}(q).
4. Problem 11.3.3's q-Eulerian generating function was rewritten before expansion as (1−u)/(1 − u e((1−u)t; q)) = 1/(1 − u Σ_{a≥1} (1−u)^{a−1} t^a/(q)_a). This is an algebraic identity, since e has constant term 1.

## Results

| H | verdict | range |
|---|---|---|
| H1 | all 12 example items reproduce (11.2.1, 11.3.1, 11.3.3, 11.3.6 BS and d, 11.4.1, 11.5.2, 11.5.3 both directions, 11.5.6 order and π/σ, 11.6.2) | as printed |
| H2 | Prop 11.2.2 holds: 271 (a, b) cases, 0 failures | compositions n ≤ 5, nondecreasing b, b_k ≤ 2 |
| H3 | Thm 11.3.2 holds: injective, conditions hold, image = admissible pairs | words n ≤ 6 over N_1, N_2 |
| H4 | Prop 11.3.7 / Cor 11.3.5 hold exactly: 127 compositions, 0 mismatches. Each determinant term (q)_n/Π(q)_{m_j} is a q-multinomial, so the comparison is between exact polynomials | n ≤ 7 |
| H5 | Props 11.4.2-11.4.3 hold: 0 failures. The W(a, N) counts equal the shape-class counts | all permutations n ≤ 7 |
| H6 | Thm 11.4.4 holds: 255 shape classes, 0 failures | n ≤ 8 |
| H7 | Prop 11.5.5 and Thm 11.6.1 hold: type preserved, compatibility holds, injective, image = admissible pairs | words n ≤ 6 over N_1, N_2 |
| H8 | Cor 11.6.4 holds up to the stated degree D, for every partition | n ≤ 6 |
| H9 | the claim is confirmed. The smallest counterexample is n = 3, type (3): inv distribution [0,0,2], maj [0,1,1]. For n ≤ 7, inv and maj are equidistributed only on (1^n), on (2) (n = 2) and on (2,2) (n = 4: both give {2, 4, 6}). They differ on every other type, including (2,2,2) | n ≤ 7 |
| H10 | 11.2.1, 11.3.1 (n ≤ 8), 11.6.1 (Lyndon series, letters ≤ 4, n ≤ 6; n-cycles by imaj, n ≤ 7), 11.3.3 (n ≤ 8), and 11.3.2 with 11.4.1 (EUL_n(q) enumerates alternating permutations by imaj and by inv, n ≤ 9; the recurrence holds for n+1 ≤ 9; the q-differential equation holds in t-degrees ≤ 8) all agree | as stated |
| H11 | confirmed on 3,533 words. Gessel normalisation σ satisfies σ(π(a)) = π(succ(a)), and σ equals the FL-map of the eBWT of the Lyndon factors of w with the letter order reversed, as computed by the existing eBWT code | words n ≤ 7 over N_1, N_2 |

Added after reading pp. 340-341, outside the frozen family:

- Problem 11.6.2 holds for n ≤ 7 when a desarrangement is read as "first ascent at an even position, with σ(n+1) = +∞". Under that reading, derangements and desarrangements have the same number of permutations for each backstep set, and the imaj series equals d_n(q). The text's parenthetical gloss is "its shape starts with an odd number of 1's", with the chapter's shape convention σ(n+1) = 0 (p. 327). That gloss misclassifies exactly one permutation, the decreasing one, for every n. For n = 1..7 the counts become 1, 0, 3, 8, 45, 264, 1855 against the derangement counts 0, 1, 2, 9, 44, 265, 1854. **Boundary discrepancy.** The definition in words ("first ascent is even") is the correct one, provided the ascent convention σ(n+1) = +∞ is used.
- Problem 11.6.4: the symmetry holds on shape classes and type classes for n ≤ 6. Its example reproduces: the five permutations of shape (2,2) and their backsteps, and 3 permutations for each of the sets {2,3}, {1,3}, {1,2}.

Locator discrepancies (labels only, not mathematics):
- Problem 11.2.1 calls Prop 11.2.2 "Theorem 11.2.2" (p. 337).
- The proof of Cor 11.3.4 calls Thm 11.3.2 "Proposition 11.3.2" (p. 328).
- Problem 11.4.1 cites "Theorem 11.4.3" for the Foata-Schützenberger statement, which is Thm 11.4.4 (p. 339). Prop 11.4.3 is the Lehmer/W(a, N) bijection.
- The proof of Prop 11.4.2 writes "0 ≤ ℓ_i ≤ i", where the statement has the sharper ℓ_i ≤ i−1 (p. 330).

Whether the printed 2002 edition carries the same slips is **unknown**. The author's errata were not consulted in this pass.

Standing: the source proofs of Props 11.2.2 and 11.5.5 and of Thms 11.3.2 and 11.6.1 were read and found complete at the level of the checks. Thm 11.4.4 is proved in the source by equality of the two determinants, and that argument was re-derived here (record `library/laws/shape-determinant-equidistribution.md`). H11 is argued in `library/constructions/gessel-normalisation.md`. The finite checks are evidence, not proofs of the general statements.
