# Statistics on words, second pass: multiple patterns, DNA applications and tools (appcw ch. 6, secs. 6.6-6.8)

Investigation `word-structures--appcw6-sections-6-6-to-6-8` (session 9d49b3025d54), entered 2026-12-07 under the preference "Lothaire sections the regenerated census shows uncited or thin". Draws on `research/word-structures/appcw6-statistics-on-words` at 9eff962, which read secs. 6.1-6.5 and 6.7.2 and left secs. 6.6, 6.7.1 and 6.8 as pointers or unread (frontier/surface.tsv row appcw-6: pp. 296-306 and 315-323 pointers only, pp. 306-311 unread).

Source: appcw, representation `appcw-ms` (gzip sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, decompressed sha256 6822f3c06158a53fe962344886f8a7fd9961b88b777d499c2e64a43743733a34, both matching sources/representations.tsv; downloaded 2026-12-07 over plain HTTP). Manuscript pp. 294-328 = PostScript ordinals 306-340 (sources/navigation.tsv: ms 251 = PS 263). Text via Ghostscript `pdfwrite` and `pdftotext -layout`; formulas the text layer garbles are read on renders and marked "render-read". Manuscript page numbers only; printed locators unknown. No source text is transcribed beyond identifiers and formula shapes.

## Question, rules and budget (frozen 2026-12-07, committed at c42e0ef before reading the body)

Question: which numbered statements of secs. 6.6-6.8 (Theorems 6.6.1-6.6.8 and their corollaries, sec. 6.7.1, Theorem 6.7.2, Theorems 6.8.1-6.8.7) can be recorded as located library records with hypotheses and standing, and which finite statements admit exact executable witnesses?

Rules:
- R1 (located statements). Every library assertion names the manuscript page and numbered item, or is `unknown`. Arguments are restated independently.
- R2 (exact identities). Every exact finite identity stated in the range (expectations, covariances, overlap sets, counting decompositions, generating-function identities) is checked by exact rational arithmetic against brute-force enumeration of all words of length n over the alphabet under Bernoulli (M0) and first-order Markov (M1) models with stated rational parameters. Any disagreement is recorded as a candidate defect only after a second, independent implementation reproduces it.
- R3 (approximation bounds). Where a stated error bound and the distribution it bounds are both exactly computable for small n (total variation distance between an exact count distribution and the stated Poisson or compound Poisson law), compute both exactly and report whether the inequality holds on the enumerated range; this is computational evidence, not proof. Bounds whose constants are not explicit in the source are recorded as source-stated pointers with their hypotheses, constants unchecked.
- R4 (data analyses). Sec. 6.7.1 analyses of real genomes depend on data not pinned here; they are recorded as pointers with what the source claims, standing `source-stated`, not reproduced.

Budget: about two and a half hours wall clock; single-core Python with `fractions`; exhaustive enumeration up to the lengths stated in each run file (binary up to n = 14, four letters up to n = 8).

## Reading (2026-12-07, after c42e0ef)

Read in full: pp. 294-325 (end of sec. 6.5, secs. 6.6, 6.7.1, 6.8, start of the Notes). Render-read at 110 dpi: pp. 296 (Sigma_m and the covariance), 301 (mixed clumps and e_{r,s}), 302 (competing renewals, Q_{r,r'}, Delta, Lambda, K), 318 ((6.8.4) and q_jk). The remaining Notes (pp. 326-327) were read by the first investigation.

Exact statements found in the range: P(w1, w2) and its example (p. 295); the covariance of two counts and "L_n is invertible" (p. 296); the mixed-clump expectation (6.6.6) (p. 301); the competing-renewal example and mean rates (p. 302); the end-effect bounds on P(I^c != Y~) (p. 304); the Chen-Stein inequality of Theorem 6.8.2 (p. 317), which is computable exactly for small n; the coefficient recurrence of sec. 6.8.4 (p. 321); the canonical compound Poisson parameters (6.8.4) and (6.8.6) (pp. 318, 320); the numerical tables and quoted figures of sec. 6.7.1 (pp. 309-310). Everything else in the range is an approximation theorem with unspecified or implicit constants, or a data analysis (R3, R4).

## Results (2026-12-07, finished 23:20Z)

All runs in `runs/`; exact rational arithmetic (`fractions`) except the Poisson laws of r3 (a). Three models: M0 binary with mu(a) = 1/3; M1 binary with rows (1/3, 2/3), (3/4, 1/4); M1 ternary with rows (1,1,2)/4, (2,1,1)/4, (1,3,1)/5 (`models.py`).

- R2, covariance (r1_cov.py): the p. 296 formula holds in all 1230 (pair, n) cases. "In particular, L_n is invertible" fails for {a, b} (counts sum to n) at every n; nothing else singular among 980 binary family cases.
- R2, competing renewals (r2_renewals.py, second implementation r2b_renewals_bruteforce.py): p. 302 example reproduced. Printed Lambda K agrees with the exact stationary rate only for single words; every multi-word family fails or has singular Delta. A derived system (delta on the diagonal, index l_s - l_r + p) agrees in all 6720 families; the brute-force increments E R_14 - E R_13 converge to it, not to the printed values (which can be negative). Both implementations agree, so this is recorded as a candidate erratum.
- R2, mixed clumps (r2_renewals.py (c), runs/r2c_single_word.txt): (6.6.6) with e_{r,s} as printed fails even for q = 1, where it must reduce to the clump rate (1 - A)mu, and is singular for non-self-overlapping words. Recorded as a candidate erratum; the correct system is not derived here (budget).
- R3, Chen-Stein (r3_tools.py (a)): Theorem 6.8.2's count bound holds in 118 cases; tight (equality) at n = l.
- Sec. 6.8.4 (r3_tools.py (b)): recurrence reproduces the waiting-time laws. The section's "moment-generating function" is expanded in t as a probability generating function; noted.
- (6.8.4) vs (6.8.6) (r3_tools.py (d)): (6.8.4)'s lambda = sum k nu_k is inconsistent with CP(lambda, nu) and with (6.8.6); exact declumped parameters show sum nu_k = 1, lambda sum k nu_k = E N.
- Tables (r3_tools.py (c)): internally consistent; the text's "191 under M2" for ccat matches the M1 column (M2: 168.6).

## Not done (next steps, unclaimed)

- Derive the correct mixed-clump system replacing (6.6.6) and check it against r2_renewals.mixed_clumps (the brute-force rates are already computed there).
- The end-effect bounds of p. 304 on P(I^c != Y~) need M(w^r, w^r') of (6.6.2), whose printed form (p. 298) is garbled in the text layer; render-read it and check the bounds per position as the first investigation did for (6.4.10)-(6.5.4).
- Theorem 6.6.2 / Corollary 6.6.3 under M0 (where alpha = 0 and the gamma terms vanish) can be checked exactly for two short words and n <= 12 by the joint law of the declumped counts.
- The asymptotic covariance Sigma_{l-2}(w^r, w^r') of sec. 6.6.1 could be checked by the variance of N - Nhat_{l-2} at large n through the exact transfer matrix.
