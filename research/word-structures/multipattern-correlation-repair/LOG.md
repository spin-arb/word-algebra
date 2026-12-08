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
