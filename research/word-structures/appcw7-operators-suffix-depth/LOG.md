# appcw ch. 7 remainder: generalized subsequences (sec. 7.5), suffix-trie depth lemmas (7.6.4-7.6.11), Problems and Notes

Investigation `word-structures--appcw7-operators-suffix-depth`, mechanism `appcw7-sec-7-5-operators-7-6-lemmas-problems`. Append-only: the frozen section below is not edited after measurement; deviations and results are appended. Draws on `research/equations-and-constraints/appcw7-correlation-generating-functions/` at 1e9f76d (its reading record names sec. 7.5 and the proofs of Lemmas 7.6.4-7.6.11 as "the main gap", and Problems and Notes as unrecorded).

## Source pin

- `appcw-ms` (sources/representations.tsv): gzip sha256 `a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825`, decompressed sha256 `6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34`, both matching; re-fetched over plain HTTP on 2026-12-08T02:15Z.
- Manuscript pp. 376-398 = PostScript pages 388-410 (sources/navigation.tsv row `appcw-7`: ms 329 = PS 341). Converted with Ghostscript `pdfwrite` and `pdftotext -layout`; working copy only, not committed. Manuscript p. 385 rendered at 110 dpi and read visually to settle the constants of (7.6.3). Manuscript page numbers only; printed 2005 locators unknown.
- Page map from running heads: 377-383 sec. 7.5 (7.5.1 generating operators pp. 378-381, (7.5.1)-(7.5.16); 7.5.2 Theorem 7.5.1 and proof of (i) pp. 381-383); 383-394 sec. 7.6 (Lemma 7.6.1 p. 385, Theorem 7.6.2 p. 385, Lemma 7.6.3 p. 386, Lemma 7.6.4 and (7.6.7) p. 387, Lemma 7.6.5 pp. 387-388, Lemma 7.6.6 pp. 388-389, Lemma 7.6.7 with the expansions of A_w, C_w, E_w p. 389, Lemma 7.6.8 pp. 390-391, Lemma 7.6.9 pp. 391-392, Lemma 7.6.10 pp. 391-392, Lemma 7.6.11 pp. 392-394, (7.6.10) p. 393); Problems 7.2.1-7.6.3 pp. 394-395; Notes pp. 395-397; p. 398 blank.

## Bounded question (frozen 2026-12-08T02:20Z, before any computation)

Which statements of sec. 7.5, of Lemmas 7.6.3-7.6.11 and of the chapter's Problems and Notes can be recorded as located, locally usable statements, and which of their exact finite consequences survive exhaustive enumeration with exact rational arithmetic (or, for limit statements, a stated high-precision or Monte Carlo comparison)?

Conventions fixed now. A source on a finite alphabet is either memoryless (letter probabilities p_a) or a stationary irreducible Markov chain of order 1 (the simplest decomposable dynamic source: G is the transition operator, lambda = 1, P projects on the stationary law). A generalized pattern W = (W_1, ..., W_d) is a tuple of finite nonempty languages of nonempty words. An occurrence is a d-tuple of consecutive-in-order, pairwise disjoint intervals with the j-th interval spelling a word of W_j (p. 378). P(W) = prod P(W_j); T(W) as (7.5.17); c, d, m as (7.5.14)-(7.5.16). For a word w of length k, the autocorrelation set is the set of border lengths (k included) and S_w(z) = sum over periods i of w (0 included) of P(w_{k-i+1..k}) z^i.

Hypotheses and decision rules:

- H1 (Thm 7.5.1(i), p. 381). E(Omega_n) = C(n+d, d) P(W) + C(n+d-1, d-1) P(W) [C(W) - T(W)] + O(n^{d-2}). Memoryless: E(Omega_n) is exactly a polynomial in n for n at least the total maximal length; its n^d and n^{d-1} coefficients must equal those of the display exactly (C(W) = 0). Markov: the n^{d-1} coefficient, extracted exactly from finite differences of E(Omega_n) computed by an exact transfer recursion at n up to 120 (decaying terms bounded and reported), must agree with the display to 1e-12. One disagreement on the frozen panel refutes the display under the stated reading.
- H2 (Thm 7.5.1(ii), p. 382). Var(Omega_n) = sigma^2 n^{2d-1} (1 + O(1/n)) with sigma^2 as printed. Two readings of P(B up-arrow C) are tested, both frozen now: (R-set) the probability of the set of words bu'c... formed by overlapping, each word once; (R-mult) the sum over all triples (b, u, c), u nonempty, (bu, uc) in B x C or C x B, of P(buc), with the triple b = c = empty counted once when B = C... in general the sum of P(buc) over every overlap triple in both orders, a full coincidence bu = uc counted once. Memoryless: Var is exactly polynomial for n large; the leading coefficient is compared exactly. Markov: compared to 1e-9 from an exact fit at n near 120. The display is confirmed on the panel under a reading only if it agrees on every panel member; otherwise the failing members and the smallest one are recorded, together with what the leading coefficient actually is.
- H3 (7.5.5)-(7.5.13) and (7.5.14) (Problems 7.5.1-7.5.2) for finite Markov sources: G = P + N with P idempotent, PN = NP = 0, G^i = P + N^i, the resolvent split (7.5.9)-(7.5.10), (7.5.11)-(7.5.13), and the operator form of c(B, C). Exact matrix identities with rational transition matrices, plus the series in (7.5.14) summed in closed form and compared with a direct truncated sum.
- H4 ((7.6.7), Problem 7.6.2, p. 387). For a memoryless source, the probability that a random word of length k has period i (1 <= i < k) is (sum_j p_j^{q+1})^r (sum_j p_j^q)^{i-r}, q = floor(k/i), r = k - qi; and it is at most p^{k-i}, p = max p_j. Exhaustive over all words for k <= 12 (binary) and k <= 8 (ternary), exact rationals, probability panel binary p_a in {1/2, 1/3, 1/5}, ternary (1/2, 1/3, 1/6).
- H5 (Lemma 7.6.4 and its proof, p. 387). (a) P(shortest period <= k/2) <= p^{k/2}/(1-p). (b) The inequality (7.6.6) with the proof's constants delta = sqrt(p), theta = 1/(1-p), at rho = 1 and at rho = (1 + p^{-1/2})/2 (so rho delta < 1). Exhaustive for k <= 14 binary on the panel above. Any k at which (b) fails is a counterexample to the proof's choice of constants (not to the lemma, which only asserts some constants exist); recorded as such.
- H6 (Lemma 7.6.6 decomposition, pp. 388-389). For w = u^q v with |u| = i the smallest period of w and q = floor(k/i), S_w(z) = (1 - (P(u) z^i)^q)/(1 - P(u) z^i) + (P(u) z^i)^q S_{uv}(z), as polynomials in z with exact coefficients, for all binary words k <= 12. The source defines i as max(P - {k}) (a border length); that reading is tested too and the reading that holds is recorded.
- H7 (Lemma 7.6.7 expansions, p. 389). For D(z) = (1-z) S(z) + eps z^k with eps a formal parameter, the root near 1 and the first two derivatives there have the printed first-order expansions; checked by exact first-order perturbation (rational arithmetic on the coefficients of S) for all binary words k <= 8, and numerically for actual P(w). The uniqueness of the root in |z| <= rho' is checked numerically for all binary words k <= 14 at p_a = 1/3 and rho' = 1.2, reporting the smallest k from which it holds.
- H8 (Lemma 7.6.3, p. 386). P(D^T_n(i) < k) = sum_{|w|=k} P(w)(1 - P(w))^{n-1}, and the two generating functions; exhaustive over n texts truncated at length k (n <= 4, k <= 4, binary, exact).
- H9 (Thm 7.6.2(i)-(ii), (7.6.3)-(7.6.4), p. 385). The printed constant term is gamma/h + h2/h^2 (read from the rendered page). Compared with (a) E(D^T_n) computed from the exact formula of Lemma 7.6.3 at n = 10^3..10^7 (binary p_a = 1/3 and 1/2, double precision with log1p) and (b) a Monte Carlo estimate of E(D_n) for the suffix trie of one random text (n = 2*10^4, 40 texts, p_a = 1/3), with standard errors. The rule: a printed constant is refuted if both (a) at n = 10^7 and (b) differ from it by more than 5 standard errors (for (a), more than 0.01, as the oscillation P_1 vanishes for p_a = 1/3 since log 3 / log(3/2) is irrational); the alternative gamma/h + h2/(2 h^2) is tested by the same rule. Variance (7.6.4) and the unbiased variance pi^2/(6 log^2 V) + 1/12 are compared to (a) only, as limits plus bounded oscillation.
- H10 (Problem 7.6.3, p. 395). Re kappa_k(u) >= kappa(u) for real u > 0: proved here (ours), and spot-checked numerically by locating roots. For complex u the statement's meaning is unknown and is not asserted.
- Problems 7.2.1-7.4.7 and 7.5.4, 7.6.1 and the Notes: located pointers only, with the cross-reference to earlier records where one exists.

Accuracy rule: no transcription; statements paraphrased in our notation with manuscript page and item. A formula garbled in extraction and not settled by a render is `unknown`. Finite checks are computational evidence, not proof; asymptotic statements are source-stated unless a finite check bears on them.

Budget: about 2.5 h wall clock in this session, single core Python standard library; each run capped at 10 min CPU. Records: one library file, `library/laws/appcw7-generating-operators-and-suffix-depth.md`.

## Run notes (appended after measurement; the frozen section above is unchanged)

1. Scripts: `gsub.py` (occurrence automaton, exact transfer moments over pairs of paths, text-enumeration oracle, printed coefficients), `check_gsub.py` (H1-H3, `runs/check_gsub.out`), `check_gsub_random.py` (post-freeze extension, `runs/check_gsub_random.out`), `check_suffix.py` (H4-H8, `runs/check_suffix.out`, about 4 min), `check_kappa.py` (H10, `runs/check_kappa.out`), `check_depth.py` (H9, `runs/check_depth.out`). Standard library plus numpy (H9 only). Total CPU about 10 min.
2. Deviations from the frozen rule, all labelled in the code. (a) H2: the two frozen readings of B ↑ C ("set" and the triple-once "union") both failed. Two readings were added after measurement: "ordered" (prefix-suffix overlaps counted once per order, full coincidence once) and "placements" (every consistent relative placement whose intervals meet, containment included). They are reported beside the frozen ones, and the frozen verdicts stand. (b) H2: a seeded panel of 60 random patterns (seed 20261208) was added after the frozen panel, to test the "placements" reading on cases it was not designed from. (c) H6: the printed identity failed under both frozen readings of i. A third, repaired form (exponent q − 1) was added and proved. (d) H10: the first grid search had a loop bug (one imaginary start per real part) and overflowed. It was moved to `check_kappa.py` with a coarser full grid; the output before the fix is not used. (e) H9: both the printed constant and the alternative named in the frozen rule are refuted by the rule. The value the computation supports, γ/h + h2/(2h²) − 1, is recorded as observed, not as a pre-registered hypothesis.
3. Rendered page 385 was read for (7.6.3); the extraction of the constant was ambiguous.

## Results (verdicts under the frozen rules)

- H1 confirmed. On all 27 frozen pattern-source cases, the n^d and n^{d−1} coefficients agree exactly (memoryless) or to 1e-12 (Markov). The 120 random cases agree too.
- H2 refuted under both frozen readings. The smallest failure is W = ({aa}), uniform: 5/16 against 3/16. The post-freeze "placements" reading matches all 27 + 120 cases. "Ordered" fails exactly on the containment cases (34 of 120 random, plus P7).
- H3 confirmed (exact).
- H4 confirmed: 226 (k, i) pairs, no formula mismatch, no bound violation.
- H5 confirmed for k ≤ 14 on the panel. The tightest case for (a) is k = 14 uniform, 0.01416 against 0.015625.
- H6 refuted as printed under both readings (first failure aa). The repaired form (q − 1) holds on all 8 188 words and is proved in the library record.
- H7: expansions confirmed (scaled error ≤ 0.94). The root in |z| ≤ 1.2 is unique for every word from k = 5 (8 exceptions at k ≤ 4).
- H8 confirmed: 12 of 12.
- H9: the printed constant γ/h + h2/h² is refuted (2.1704 against 0.5386 at p_a = 1/3, and against 0.528 ± 0.007 by Monte Carlo, 221 s.e.). The alternative γ/h + h2/(2h²) is refuted too (136 s.e.). Observed: γ/h + h2/(2h²) − 1, to 1e-6 at both laws. Both variance statements confirmed.
- H10: proved for real u > 0. No root left of κ in 8 cases.

## What remains

- A proof of Theorem 7.5.1(ii) with the repaired d(B, C) (Exercise 7.5.3). The covariance decomposition in the library record is a sketch, not a proof.
- Whether the three defects are inherited from the cited papers (Bourdon and Vallée 2002; Jacquet and Szpankowski 1994) is unknown. Those papers were not consulted.
- law.pattern-occurrence-generating-functions records Theorem 7.6.2 as source-stated with the printed constant. It should point to this correction. That file is outside this investigation's declared paths and was not edited.
- No second reader.

## Reconciliation with a concurrent reading (appended 2026-12-08T02:50Z)

While this investigation ran, `transformations-and-realisations--appcw7-generating-operators` read the same pages under a different mechanism and merged first, as #106 (master 7b8312c). That investigation is `research/transformations-and-realisations/appcw7-generating-operators/`, recorded in `library/laws/appcw7-generating-operator-calculus.md`. Neither investigation saw the other's work before measuring. The frozen verdicts above are unchanged. The comparison:

- **Agreements, now two independent readings:**
  - Theorem 7.5.1(i).
  - The containment repair of 7.5.1(ii). Its R4 is this investigation's "placements" reading and its R2 is "ordered". Both investigations independently found W = ({aba}, {b}) as the containment witness.
  - (7.6.7), its bound, the Lemma 7.6.4 constants, Lemma 7.6.3 and the Lemma 7.6.7 expansions.
  - The slips B×A^k×B, r for d, and D_w/E_w.
- **New here:**
  - The Lemma 7.6.6 identity (exponent q − 1), which #106 left as a source-stated argument.
  - The constant of (7.6.3); #106 kept Theorem 7.6.2 as source-stated.
  - Proofs of (7.6.7) and of Problem 7.6.3 for real u.
  - The 60-pattern seeded random panel.
  - The Var checks of Theorem 7.6.2.
- **New there, not repeated here:** the p. 384 window count, the κ sign slips of Lemma 7.6.11 and (7.6.10), the p. 378 eigenvalue remark, and the Lemma 7.6.8 residue.

The library record was reframed as a second reading. The surface row keeps #106's text and appends this reading.
