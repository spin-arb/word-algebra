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
