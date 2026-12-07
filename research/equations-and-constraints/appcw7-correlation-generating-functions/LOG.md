# appcw7-correlation-generating-functions: Lothaire III ch. 7, analytic pattern matching

Append-only investigation log. Claim: `equations-and-constraints--appcw7-correlation-generating-functions` (lease session recorded on the hold ref). Campaign lead 3, docs/campaigns/2026-12-07.md.

## Frozen before reading (2026-12-07T09:05Z)

**Question.** What constructions and laws does Lothaire III chapter 7 (Analytic approach to pattern matching, manuscript pp. 329-398) state, with which hypotheses; which carry beyond the chapter; and which finite or computable statements admit executable witnesses?

**Source pin.** `appcw` / `appcw-ms` (sources/representations.tsv): gzip sha256 `a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825`, verified after retrieval on 2026-12-07. Text extracted locally with Ghostscript `txtwrite` for PostScript pages 341-410 (= manuscript pp. 329-398 per sources/navigation.tsv: chapter 7 starts at PS page 341, manuscript p. 329). Extraction is a working copy only and is not committed. Printed-edition locators: unknown throughout.

**Range and completeness rule.** Read sections 7.0-7.3 (pp. 329-366) item by item; for 7.4-7.6 (pp. 366-394) record the numbered theorems/lemmas with their hypotheses, and the constructions they rest on. Every numbered Theorem/Lemma/Proposition/Corollary in the range is either recorded (paraphrased, located) or listed as seen-but-not-recorded with a reason. Problems (p. 394) and Notes (pp. 395-398) recorded as pointers only.

**Accuracy rule.** No transcription: statements are paraphrased in independent notation. Locators are manuscript page + section + item label as printed in the manuscript. Where the extraction garbles a formula and the meaning cannot be reconstructed with certainty, the record says `unknown` rather than guessing.

**Verification obligations.** For each exact (non-asymptotic) identity that is a statement about finite words over a finite alphabet with rational letter probabilities (memoryless model), check it by exhaustive enumeration over all texts up to a fixed length, with exact rational arithmetic, for a frozen panel of patterns. Panel (frozen): binary alphabet {a,b}, uniform and p(a)=1/3; patterns a, aa, ab, aaa, aba, abb, abab, aabaa, ababa, and all binary patterns of length <= 4; texts up to length 12. Asymptotic laws are recorded as source-stated with no claim of verification; finite checks are verification evidence, not proof.

**Budget.** About 4 h wall in this session; reading capped at the range above; computations capped at 10 min CPU each.

## Reading record (2026-12-07, against the frozen range)

Extraction sha256 of the concatenated txtwrite pages 341-410 (working copy, not committed): `3c8fd10da7ae139982ec9355f2a831ad8af38c455dca4202578afb7498f73fe4`. Ghostscript was installed from the Ubuntu archive in this container. Three pages (pp. 349, 351, 356) were also rendered to PNG and read visually, to confirm the displays whose extraction was ambiguous.

- **7.0-7.1 (pp. 329-335):** introduction and source models (B), (M), (DS), Example 7.1.1, generating operators (7.1.1)-(7.1.3). Recorded in law.pattern-occurrence-generating-functions (sources line).
- **7.2 (pp. 335-349):** every numbered item recorded: Examples 7.2.1, 7.2.2, 7.2.4, 7.2.13; Theorems 7.2.3, 7.2.5, 7.2.7, 7.2.8, 7.2.9, 7.2.11, 7.2.12; Lemmas 7.2.6, 7.2.10; (7.2.46). Exercises 7.2.1, 7.2.3 and 7.2.4 are referenced in the text but not recorded separately.
- **7.3 (pp. 349-365):** every numbered item recorded: Examples 7.3.1, 7.3.4 (and continuation), 7.3.11; Theorems 7.3.2, 7.3.3, 7.3.5, 7.3.7, 7.3.8, 7.3.9, 7.3.10; Lemma 7.3.6.
- **7.4 (pp. 366-377):** Examples 7.4.1-7.4.3 and 7.4.7, Theorems 7.4.4-7.4.6 recorded. The moment-method proof of 7.4.5 is summarised, not reproduced step by step.
- **7.5 (pp. 377-383):** only Theorem 7.5.1 and the correlation coefficients (7.5.14)-(7.5.16) are recorded, as pointers. The generating-operator identities (7.5.1)-(7.5.13) were seen but not read item by item; this is the main gap in the frozen range.
- **7.6 (pp. 383-393):** Lemma 7.6.1, Theorem 7.6.2 and Lemma 7.6.3 recorded. Lemmas 7.6.4-7.6.11 are recorded as labelled pointers only; their proofs were not read.
- **Problems (pp. 394-395) and Notes (pp. 395-398):** labels seen; not recorded. Notes attribute Example 7.2.13 to Denise, Régnier and Vandenbogaert (2001), p. 396.

## Results (check.py at L = 12; output check.out)

34 checks: 27 PASS, 7 FAIL. All 7 FAILs are expected: each tests a printed display that the corresponding PASS line shows to be a slip. Exact memoryless identities verified by exhaustive enumeration:

- (7.2.18)-(7.2.23), (7.2.34): N_0 and N_r for r ≤ 4;
- (7.2.25) mean and (7.2.30) variance;
- the duality on p. 349, with the r = 0 term included;
- (7.2.46);
- Theorems 7.2.3 and 7.2.5, as word multisets;
- Theorem 7.3.2 generating functions and Theorem 7.3.3(i) moments;
- Theorem 7.3.5 PGF;
- Lemma 7.3.6(ii) values at s = 0;
- (7.3.31) counts;
- (7.4.6) means;
- the (7.4.13) leading variance coefficients;
- the exact p. 384 identity for the suffix-trie depth.

Located discrepancies, each confirmed against the source's own definitions:

1. p. 349, display before (7.2.46): extra factor z^m in N_0(z). The value at z = 1 is unaffected.
2. p. 349: the duality needs N(z,u) to include the r = 0 term, whereas p. 336 defines it from r = 1.
3. p. 342/343: the variance formula (7.2.30) holds from n ≥ 2m − 2, not only from 2m − 1 (proof in the law record). Φ has degree ≤ 2m, not 2m − 2.
4. p. 351, Example 7.3.1: the off-diagonal correlation entries carry a spurious constant 1.
5. p. 356, Example 7.3.4: three u-exponents misplaced (u, u², 1 instead of u², u, u). The cycle weights on p. 358 follow the misprint; ψ_W = 1 either way.
6. p. 359, Lemma 7.3.6(ii): Λ(0) = 1 should be Λ(0) = 0, as the proof on p. 360 says.
7. p. 365, Example 7.3.11: the constants 0.594 and 0.189 do not match the source's own residue formula. The correct values are 0.532705… and 1/3. The error term is O(0.826ⁿ), not O(0.68ⁿ).
8. p. 384: P(D_n ≥ k) is off by (k − 1)/n. The exact form uses (n − k + 1).
9. p. 350 vs p. 365: (7.3.1) defines (l,k) sequences as avoiding runs with length in [l,k], while (7.3.30) counts words whose runs lie in [l,k]. This is a reading of the source, not a computation.
10. p. 357: T(u)^{-M} in (7.3.12) need not exist (T(1) is singular for W = {ab, aab, aba}). Read the formula as x^t T^{n−M} 1.

Independently proved here: the n ≥ 2m − 2 sharpening; the b = 1 consistency of κ² with c₁; the corrected forms 1, 2 and 8, each argued in the records. Not verified: every Markov and dynamic-source statement, and every asymptotic law (CLT, local limit, large deviations, Theorem 7.6.2).

## Next steps (not taken here)

- Read sec. 7.5 (pp. 377-383) item by item: the generating-operator calculus for dynamic sources, and the variance in Theorem 7.5.1.
- Markov-source checks of (7.2.13)-(7.2.17) and (7.2.26)-(7.2.28), by exact enumeration with rational transition matrices.
- Numerical checks of the large-deviation rate (7.3.21) against exact tails for moderate n.
- A cross-volume law: S(z) under the uniform source is a function of the period set, so the period-set classification (acow ch. 8) classifies occurrence-count laws. It is stated in the law record and could be developed with the population counts of period sets.
