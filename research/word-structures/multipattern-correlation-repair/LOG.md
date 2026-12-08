# One placement-correlation matrix behind the Lothaire III ch. 6 and ch. 7 multi-pattern repairs?

Investigation `word-structures--multipattern-correlation-repair`, mechanism `statistics:multipattern-correlation-repair`. Answers the idea claim `multipattern-correlation-repair` (frontier/claims/multipattern-correlation-repair.toml at 466adcf), raised as O1 in library/derivations/2026-12-08-explore--synthesis-561b16.md. Append-only: the frozen section is not edited after measurement; results and deviations are appended.

## Inputs (pinned at 466adcf; read, not re-read from the manuscript)

- library/laws/appcw6-s6-multiple-patterns.md and research/word-structures/appcw6-sections-6-6-to-6-8/ (models.py, r2_renewals.py: exact stationary competing-renewal rates; r1_cov.py: the p. 296 covariance).
- research/word-structures/appcw6-statistics-remainder/ (chains.py, c4c5_clumps_renewals.py: `window_rate` with the verbal mixed-clump definition, the exact clump-rate oracle; LOG.md C4: the printed (6.6.6) system with delta_{rs} added equals the competing-renewal rates on 13 186 of 13 186 families).
- library/laws/appcw7-generating-operator-calculus.md and research/word-structures/appcw7-operators-suffix-depth/gsub.py (`moments`: exact first and second moments of Omega_n by a transfer recursion; `printed_sigma2`, `c_coef`).
- Source locators come from those records: appcw-ms (June 23, 2004) pp. 295-296, 301-302 (ch. 6) and pp. 380-382 (ch. 7). This investigation reads no new source page; printed 2005 locators unknown.

## Frozen definitions and hypotheses (2026-12-08, before any computation)

**Placements.** For nonempty words x, y, a placement is an integer s (start of y minus start of x) with -|y| < s < |x| (the two intervals meet) such that x and y agree on their common positions. Its merged word is x ∪_s y (length max(|x|, s+|y|) - min(0, s)); its weight is μ(x ∪_s y), the stationary probability of the merged word. With e = s + |y| - |x| (end of y minus end of x), the placements fall into five strata:
- D (diagonal): s = 0 and e = 0 (then x = y);
- F (forward): s >= 0, e >= 0, not D (y starts no earlier and ends no earlier than x);
- B (backward): s <= 0, e <= 0, not D (the F-placements of x relative to y);
- I (inner): s > 0, e < 0 (y strictly inside x);
- O (outer): s < 0, e > 0 (x strictly inside y).
K(x, y) = sum of weights over all placements; K^+(x, y) = sum over D ∪ F. K(x, y) = K(y, x), and K = K^+(x,y) + K^+(y,x) - D + I + O.

**H1 (ch. 6 competing renewals, p. 302).** For a reduced family (no word a factor of another), the stationary competing-renewal rates ρ solve μ(w^s) = sum_r ρ_r K^+(w^r, w^s)/μ(w^r). Oracle: r2_renewals.stationary_rate (exact product chain). Families: those of r2_renewals (q <= 3, lengths 1-3, three models). Decision: exact rational equality on every family, or the first failing one. Also recorded: whether the printed matrix with its off-diagonal 1 equals K^+/μ(w^r) plus the weight of an inconsistent offset-0 placement, and whether the printed P_{r'}(p) equals the F-weight ratio exactly when |w^r| = |w^r'|.

**H2 (ch. 6 (6.6.6) as printed, p. 301).** For a first-order chain, δ_{rs} + e_{r,s} = K^+(w^r, w^s)/μ(w^r) identically on reduced families, so (6.6.6) with δ added is the H1 system. Exact equality of the two matrices on the H1 families.

**H3 (ch. 6 mixed clumps, the missing rate).** Verbal definition (as recorded at p. 301): position i is a mixed-clump start when some family word occurs at i and no occurrence of any family word starting at j < i covers position i. For a reduced family, the stationary rate of mixed-clump starts at which w^s occurs is
  y_s = μ(w^s) - sum_r sum_{F-placements s' > 0 of w^s relative to w^r that are principal} μ(w^r ∪_{s'} w^s),
where a placement is principal if no family word occurs in the merged word starting at a position strictly between 0 and s'. The total clump rate is sum_s y_s. Oracle: c4c5_clumps_renewals.window_rate with mixed_clump_starts_verbal (independent code, frozen at its merge), restricted to starts where w^s occurs. Families: reduced families over the four chains of that investigation, q <= 3, lengths 1-3 (binary) and 1-2 (ternary). Decision: exact equality on all, or the first failure.

**H4 (ch. 6 covariance beyond reduced pairs, p. 296).** For any two words u, v (factor relations allowed, u = v allowed) and n >= 1, Cov(N_n(u), N_n(v)) = sum over placements s of (u, v) of max(0, n - span(s) + 1) μ(u ∪_s v) + sum over gaps g >= 1 of placements of v after u and of u after v [count of positions] × μ(u)μ(v)Π^g(last, first)/μ(first) - E N_n(u) E N_n(v). Oracle: brute-force enumeration of all texts (models.py words()). Pairs: all words of length 1-3, binary M0 and M1 (n <= 9), ternary M1 (n <= 6). Decision: exact equality, or the first failure.

**H5 (ch. 7 variance, Thm 7.5.1(ii), p. 382).** d(B, C)P(B)P(C) = sum_{b in B, c in C} K(b, c) gives the exact leading variance coefficient, using code written here (not gsub's d_coef). Also: the readings of the ch. 7 records decompose as R2 ('ordered') = D + F + B and R3 = 2D + F + B, so the ch. 7 repair is adding I + O. Oracle: gsub.moments; memoryless p_a = 1/3 exact, the two-state Markov source of check_gsub to 1e-9 relative (as in that investigation: the Markov oracle is not exact). Panel: a new seeded random panel (seed 20261208065051, 80 patterns, binary words of length 1-4, |W_i| <= 3, d <= 3), plus every pattern of the form ({x}, {y}) and ({x, y}) with x, y binary of length <= 3 under the memoryless source. Decision: equality on every member, or the failing members.

**Verdict rule.** "One matrix" is affirmed if H1, H3, H4 and H5 all hold: then the single symmetric placement sum K and its strata give the ch. 6 covariance (all strata), the ch. 6 renewal system (D + F), the ch. 6 clump rate (principal F) and the ch. 7 variance (all strata). Any failure is recorded as the failing family and the verdict narrowed to the parts that hold.

**Budget.** One session; each script capped at about 20 minutes single-core. A cut run is reported as cut.

## Results (appended after the runs; nothing above was edited)

Run outputs are in `runs/`. Every script imports the oracles unchanged from the investigations named under Inputs and its own definitions from `placement.py`.

- H1 (runs/h1_h2.txt): the K^+ system equals the exact stationary competing-renewal rate on 175 + 175 + 6 370 = 6 720 of 6 720 reduced families (the r2_renewals panel). Every equal-length cross-overlap (694, 694, 18 591) has printed P_s(p) equal to the F-weight ratio; no reduced family has an I or O placement.
- H2 (runs/h1_h2.txt): δ_{rs} + e_{r,s} equals K^+(w^r, w^s)/μ(w^r) entrywise on 6 720 of 6 720 families. So (6.6.6) with δ added is literally the renewal system; this explains the statistics-remainder C4 observation (δ + e gives the competing-renewal rates on 13 186 of 13 186).
- H3 (runs/h3.txt): principal-F clump rates equal the exact per-word clump-start rates of the verbal definition on 175 + 169 + 175 + 169 = 688 of 688 reduced families over the four chains.
- H4 (runs/h4.txt): the all-strata finite-n covariance equals brute force on 945 + 945 + 4 680 = 6 570 of 6 570 (pair, n) cases, of which 1 836 have a factor relation or u = v.
- H5 (runs/h5.txt): K over all strata gives the leading variance coefficient on 80 of 80 random patterns (memoryless, exact), 80 of 80 (Markov, 1e-9 relative, as in the oracle's investigation) and 287 of 287 pair patterns (memoryless, exact). The appcw7 record's reading R2 ('ordered', gsub.d_coef) equals D + F + B for every block pair of every pattern. D + F + B alone fails on 29, 29 and 24 patterns, which are exactly the patterns with an I/O placement (D + F + B = K when there is none, and the counts are equal).

Deviations, all recorded here:
- The first H5 run skipped Markov patterns whose total maximal length exceeded 9 (a speed guard not in the frozen rule). It ran in seconds, so the guard was removed and the full frozen panel was rerun; runs/h5.txt is the full run. The skipped-run tallies (59 of 59, 16 with I/O) were consistent with it.
- Post-freeze additions, computational evidence only: H3b (runs/h3b.txt), the exact finite-n E(N^c_n) = Σ_s (n − l_s + 1)μ(w^s) − Σ_{principal F} (n − span + 1)^+ μ(merged), equal to brute force with the verbal definition on 1 750 + 1 750 + 1 014 = 4 514 of 4 514 (family, n) cases (binary n ≤ 10, ternary n ≤ 6); and mutants.py (runs/mutants.txt): dropping the principal condition is caught on 96 of 175 families per binary chain, taking principal with respect to the pair (w^r, w^s) instead of the whole family on 25 of 175, renewal with F only on 175 of 175, renewal with D + F + B on 166 of 175, covariance without I/O on 8 of 8 I/O pairs (M1 binary, n = 7). For q = 1, principal F-placements are the principal periods P'(w) of the clumps record on 2 046 of 2 046 binary words of length ≤ 10.
- h4_covariance.py was refactored after its run (a `main` guard, so mutants.py can import it); the rerun output is byte-identical to runs/h4.txt.

## Verdict

Affirmed under the frozen rule (H1, H3, H4, H5 all hold; H2 holds). The proofs are in library/derivations/multipattern-correlation-matrix.md. One symmetric placement sum K, split into five strata, carries all four statistics. The two chapters' printed formulas are wrong in different strata. Ch. 6 mishandles the offset-0 stratum (an off-diagonal 1 that weights an impossible placement) and the weights (P_{r'}(p) is the merged-word ratio only for equal lengths). Ch. 7 omits the I/O strata. Under (A1) those strata are empty, which is why ch. 6 never meets the ch. 7 error. Once (A1) is dropped, ch. 6's own p. 296 covariance needs them (H4). The missing mixed-clump rate is not a linear system. It is μ(w^s) minus the principal-F weights, and its finite-n form has the same (n − span + 1) counts as the covariance.

No second reader.
