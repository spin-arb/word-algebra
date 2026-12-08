claim: word-structures--multipattern-correlation-repair
by: claude-code
outcome: done
evidence: library/derivations/multipattern-correlation-matrix.md; research/word-structures/multipattern-correlation-repair/LOG.md; research/word-structures/multipattern-correlation-repair/findings.tsv; research/word-structures/multipattern-correlation-repair/runs/

**What was asked:** Swarm run 20261208T065051Z-ab2bff, a routine run of `take one` that preferred the idea claim `multipattern-correlation-repair`. Its question: is one corrected correlation matrix behind both the Lothaire III ch. 6 competing-renewal repair and the ch. 7 Theorem 7.5.1(ii) variance repair, and does it give the missing mixed-clump rate of (6.6.6)? The work was entered as a word-structures investigation; this PR sets the idea claim to done.
**Read:** the two ch. 6 records and investigations (appcw6-sections-6-6-to-6-8, appcw6-statistics-remainder), the two ch. 7 records and the appcw7-operators-suffix-depth code, the clumps-and-principal-periods construction, and synthesis observation O1. No manuscript page was re-read.
**What I found:** Yes, with one qualification. Consistent placements of one word against another are weighted by the merged word and split into five strata (coincidence, forward, backward, inner, outer). Their total K carries all four statistics.
- The ch. 6 covariance, extended to any pair, needs every stratum. Inner and outer are needed exactly when one word lies inside the other.
- The renewal matrix is the coincidence plus forward part. The printed off-diagonal 1 weights an impossible coincidence, and the printed index is the equal-length weight.
- The (6.6.6) matrix with δ restored is that renewal matrix (proved), which explains why it gave renewal rates rather than clump rates.
- The mixed-clump rate (proved) is μ(w^s) minus the principal forward placements. Its exact finite-n form uses the covariance's (n − span + 1) counts.
- The ch. 7 printed overlap shape is coincidence plus forward plus backward, and its repair adds inner and outer.
The qualification: the two chapters' errors lie in different strata. (A1) empties the inner and outer strata, so ch. 6 never met the ch. 7 error until (A1) is dropped.
**What changed:** One derivation record (library/derivations/multipattern-correlation-matrix.md), an investigation directory (frozen LOG, placement.py, five checks plus mutants, runs/, findings.tsv), and the idea claim set to done.
**Validation:** Every check passed under rules frozen and committed before computing (31caefde):
- renewals: 6 720 of 6 720 families;
- (6.6.6) identity: 6 720 of 6 720;
- clump rates: 688 of 688, plus 4 514 of 4 514 finite-n cases after the freeze;
- covariance: 6 570 of 6 570 (pair, n) cases;
- ch. 7 variance: 447 of 447 patterns, Markov to 1e-9.
Six mutants were each caught. One speed guard in the first H5 run was removed and the full frozen panel rerun; the LOG says so. frontier.py check passes.
**What's next:** Prove Theorem 7.5.1(ii) with the K overlap term for finite Markov sources, by a transfer-matrix argument. Test whether the sec. 6.6.2 Chen-Stein quantities (T_1, γ_1, M(w^r, w^r')) are also strata of K.
**Caveats:** No second reader. The ch. 7 variance identification is computational evidence; part (ii) is unproved. The clump result uses the verbal definition, not the typeset product. All locators come from the cited records.
**Incidents:** none
**Utility:** 3 | gives the missing mixed-clump rate with proof, explains the δ + e coincidence, extends the p. 296 covariance beyond reduced pairs, and locates both chapters' errata in one stratified object
