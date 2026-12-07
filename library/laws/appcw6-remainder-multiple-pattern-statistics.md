+++
id = "law.appcw6-remainder-multiple-pattern-statistics"
kind = "law"
notation = "w = (w^1, ..., w^q) a family of words, l_r = |w^r|, l = max l_r, l_min = min l_r; (A1) reduced: no w^r is a factor of another; X stationary first-order Markov chain (M0 included) with transition matrix Pi, stationary mu; mu(u) = probability that u occurs at a given position; N(u) = overlapping occurrences in X_1..X_n; u^(k) prefix of length k, u_(k) suffix of length k; P(u, v) = {p in 1..|u|-1 : v_i = u_{i+p} for i <= min(|u|-p, |v|)} (v overlaps u from the right at shift p); P(u) = P(u, u); Y~_i(w^r): clump start of w^r at i; I^c_i(w^r): competing renewal of w^r at i (greedy by start: an occurrence counts iff it starts after the end of the last counted occurrence of any family word); Y^c_i(w): mixed clump start (an occurrence of some family word at i and no earlier occurrence of any family word covering position i); P_r(j) = mu(w^r)/mu((w^r)^(l_r - j)); D_1, D_2, ...: distances between successive occurrences of one word (end positions)"
standing = "source-stated (appcw ch. 6, secs 6.3.2, 6.6, 6.8); independent second reading of law.appcw6-s6-multiple-patterns (made concurrently without sight of it; agreements and differences listed in the body); independently-proved (the pair decomposition of Cov(N(u), N(v)); the corrected competing-renewal equation; the 0-1 bound of p. 304 as a union bound); computational-evidence (exact rational checks by full enumeration and exact stationary product chains, research/word-structures/appcw6-statistics-remainder/runs/); candidate errata against the manuscript (mixed clumps (6.6.6) and the typeset Y^c_i window, p. 301; the competing-renewal correlation matrix, p. 302; the 1-0 bound, p. 304); printed edition not consulted"
statement = "For a reduced family in a stationary first-order chain: (i) Cov(N(u), N(v)) is given exactly for every n by the p. 296 formula (overlap pairs through P(u, v) and P(v, u), separated pairs through Pi^d), and in the tested range (q <= 3, word lengths >= 2) the covariance matrix L_n of the counts is singular only when n < l, while law.appcw6-s6-multiple-patterns shows it can be singular for every n (the family {a, b}); (ii) in the maximal model (equal lengths l, m = l - 2) the asymptotic covariance of n^{-1/2}(N(w^r) - N^_{l-2}(w^r)) is the indicator formula of p. 295, which is the delta-method covariance of the estimator; (iii) the limiting competing-renewal rates x_r solve mu(w^s) = sum_r x_r Delta_{r,s} with Delta_{r,s} = delta_{rs} + sum_{p in P(w^r, w^s)} P_s(l_s - l_r + p), not the printed Delta (off-diagonal 1 and P_s(p)); (iv) the printed mixed-clump system (6.6.6) is singular or wrong already for one word; with the identity added it returns the competing-renewal rates, not the mixed-clump rate; (v) the distances between successive occurrences of a word are independent (the premise of the r-scan bound); (vi) the 0-1 bound of p. 304 holds, the 1-0 bound does not."
hypotheses = ["(A1) reduced family; first-order stationary chain with positive stationary probabilities (the four chains of research/word-structures/appcw6-statistics-on-words/chains.py: binary and ternary M0 and M1)", "exact checks over every reduced family of 1, 2 or 3 words of lengths 2..4 (binary; 3-word families up to length 3) and 2..3 (ternary); texts n <= 10 (binary) / 7 (ternary) for moments, n <= 9 / 6 for the p. 304 bounds; limits computed exactly, not estimated", "the Chen-Stein, Stein, compound-Poisson and large-deviation theorems (6.3.2, 6.4.6, Theorems 6.6.1-6.6.8, 6.8.1-6.8.7) are source-stated pointers; their constants are not checked"]
sources = [
  "appcw; appcw-ms; manuscript pp. 251-253; ch. 6, contents and sec. 6.0 introduction; the two questions (where, how often), models Mm and Mm-3, fitted parameters (context only)",
  "appcw; appcw-ms; manuscript pp. 268-270; ch. 6, sec. 6.3.2; r-scans D_i^(r), W^-(d), duality {W^-(d) < k} = {m_k > d}, neighbourhoods B_i, the independence premise, Chen-Stein bound via Theorem 6.8.2 with b3 = 0",
  "appcw; appcw-ms; manuscript pp. 289-290; ch. 6, sec. 6.4.6; large deviations for N(w)/(n-l+1) via the l-block chain and Theorem 6.8.6 (pointer)",
  "appcw; appcw-ms; manuscript pp. 294-296; ch. 6, sec. 6.6, 6.6.1; P(w1, w2) and its example, (A1), (6.6.1), Sigma_{l-2} and the conditional-approach Sigma_m, the family-total corollary, Cov(N(u), N(v)) and 'L_n is invertible'",
  "appcw; appcw-ms; manuscript pp. 297-298; ch. 6, sec. 6.6.1; Theorem 6.6.1 (pointer)",
  "appcw; appcw-ms; manuscript pp. 298-301; ch. 6, sec. 6.6.2; Omega, M(w^r, w^r'), T1-T3 (6.6.2), gamma_1, gamma_2, index sets (6.6.3)-(6.6.5), Theorem 6.6.2, Corollary 6.6.3, (A2), Theorem 6.6.4, Corollary 6.6.5 (pointers)",
  "appcw; appcw-ms; manuscript p. 301 (110 dpi render checked); ch. 6, sec. 6.6.2; mixed clumps Y^c_i, N^c, e_{r,s}, (6.6.6)",
  "appcw; appcw-ms; manuscript pp. 302-303; ch. 6, sec. 6.6.3; the example cgtatattaaaaatattaga, P_r(j), Q_{r,r'}(z), Delta, Lambda, K, the means Lambda K; Theorem 6.6.6 and its covariance C (pointer)",
  "appcw; appcw-ms; manuscript pp. 304-306 (p. 304 render checked); ch. 6, sec. 6.6.3; bounds on P(I^c != Y~), Corollary 6.6.7, Theorem 6.6.8 and its asymptotic remark (pointers except the p. 304 bounds)",
  "appcw; appcw-ms; manuscript pp. 315-323; ch. 6, sec. 6.8; Theorems 6.8.1-6.8.7 (pointers)",
  "appcw; appcw-ms; manuscript pp. 323-325 and 328; ch. 6, Notes (attributions for secs 6.2-6.4 and 6.8, general tools, genome analysis)",
]
dependencies = ["library/laws/appcw6-s6-multiple-patterns.md", "library/laws/appcw6-s6-tools-and-dna-applications.md", "library/laws/appcw6-occurrence-statistics.md", "library/constructions/appcw6-clumps-and-principal-periods.md", "library/laws/pattern-occurrence-generating-functions.md"]
evidence = ["research/word-structures/appcw6-statistics-remainder/LOG.md", "research/word-structures/appcw6-statistics-remainder/c1c2_covariance.py", "research/word-structures/appcw6-statistics-remainder/c3_sigma.py", "research/word-structures/appcw6-statistics-remainder/asym.py", "research/word-structures/appcw6-statistics-remainder/c4c5_clumps_renewals.py", "research/word-structures/appcw6-statistics-remainder/c6c7_bounds_scans.py", "research/word-structures/appcw6-statistics-remainder/runs/", "research/word-structures/appcw6-statistics-remainder/findings.tsv"]
relates = "second reading of library/laws/appcw6-s6-multiple-patterns.md (#82) and library/laws/appcw6-s6-tools-and-dna-applications.md, and completion of the pointer sentence on sec. 6.6 in library/laws/appcw6-occurrence-statistics.md; no earlier verdict is withdrawn"
+++

# Several patterns: covariances, competing renewals, mixed clumps (appcw ch. 6, sec. 6.6 and the remaining pages)

Manuscript pages of `appcw-ms`; printed locators unknown. This record completes the single-word record [law.appcw6-occurrence-statistics](appcw6-occurrence-statistics.md), where sec. 6.6 was a pointer. It was made at the same time as, and without sight of, [law.appcw6-s6-multiple-patterns](appcw6-s6-multiple-patterns.md) (#82), so on their common statements it is an independent second reading.

## Second reading of law.appcw6-s6-multiple-patterns

- **Agree, independently:** the two-word covariance (p. 296) is exact; the printed competing-renewal means ΛK (p. 302) are right only for q = 1, and both arrive at the same repaired equation, δ_{rs} off the diagonal and P_s(l_s − l_r + p), each with its own proof; (6.6.6) fails already for one word (both find y = 1/3 against 2/27 for aa when μ(a) = 1/3, and singularity without periods); the p. 302 example reproduces. The two records use different chains (only the binary M0 chain is shared) and different checkers (here an exact stationary product chain and exact window rates).
- **Complementary on "L_n is invertible":** #82's {a, b} makes L_n singular for every n (N(a) + N(b) = n). Here, with words of length 2..4 and q ≤ 3, L_n is singular only when n is below the longest length. A correct hypothesis excludes affine relations among the counts; this record does not state one.
- **New here:** the repair of (6.6.6), which with δ_{rs} added computes competing-renewal rates rather than mixed clumps; the typeset window of Y^c_i (p. 301); the p. 304 bounds (the 1-0 bound fails, the 0-1 bound holds); Σ_{l−2} (p. 295) matched exactly; the r-scan independence premise (p. 269); and Tables 6.1-6.2 recomputed from the genome (construction.appcw6-remainder-exceptional-word-scores). The genome also supports #82's reading of the p. 309 ccat figure: N̂_1(ccat) = 191.2 and N̂_2(ccat) = 168.5, so "191 under M2" is the M1 value.
- **Not re-read here:** #82's (6.8.4) λ, the p. 318 index slips, Theorem 6.8.2's count bound and the sec. 6.8.4 recurrence. As in that record, the chapter's content splits into **exact** statements (finite-n identities, limiting rates, combinatorial facts), checked here, and **approximation theorems** with explicit but non-identity error bounds, recorded as pointers.

## The overlap sets of a family

For two words, P(u, v) is the set of shifts p, 1 ≤ p < |u|, at which v can start inside u consistently; it is not symmetric (the source's example: P(aaagaagaa, aagaatca) = {4, 7, 8}, P(aagaatca, aaagaagaa) = {7}). Under (A1), v never ends inside u, so every p ∈ P(u, v) makes u^(p)v a word of length p + |v| containing u at 0 and v at p, and every way for an occurrence of v to overlap an occurrence of u from the right is of this form.

## Exact covariance of two counts (p. 296) — proved and checked

For u ≠ v reduced, in a stationary first-order chain and every n,

Cov(N(u), N(v)) = Σ_{p∈P(u,v)} E N(u^(p)v) + Σ_{p∈P(v,u)} E N(v^(p)u) − E N(u) E N(v) + μ(u)μ(v) Σ_{d=1}^{n−l_u−l_v+1} (n − l_u − l_v + 2 − d) [Π^d(u_{l_u}, v_1)/μ(v_1) + Π^d(v_{l_v}, u_1)/μ(u_1)].

*Proof (pair decomposition, written here).* E[N(u)N(v)] = Σ_{i,j} P(u at i, v at j). (A1) excludes j = i. If v starts p > 0 after u and overlaps it, p ∈ P(u, v) and the pair is an occurrence of u^(p)v at i; summing over i gives E N(u^(p)v). If v starts after u ends, put d = j − (i + l_u − 1) ≥ 1; the Markov property gives μ(u)Π^d(u_{l_u}, v_1)μ(v)/μ(v_1), and there are n − l_u − l_v + 2 − d admissible i. The mirrored cases give the other two terms. ∎ The formula is the two-word version of (6.4.1) in the single-word record.

*Check (runs/c1c2.txt):* 6 938 (chain, pair, n) cases with n ≥ l_u + l_v − 1, all reduced pairs of lengths 2..4 (binary) / 2..3 (ternary), n ≤ 10 / 7, against the exact law from all texts: 0 mismatches.

**"In particular, L_n is invertible."** The full covariance matrix of (N(w^1), …, N(w^q)) was computed exactly for q = 2, 3 over the same ranges (runs/c1c2.txt). It is singular only when n is smaller than the longest word, so that one count is identically 0; it was invertible in every case with n ≥ l. Lengths ≥ 2 and q ≤ 3 cannot produce #82's counterexample {a, b}, whose counts sum to n; so the sentence is false as stated, and this range only shows that the failures need such an affine relation or a short text.

## Maximal-model covariance Σ_{l−2} (p. 295) — checked against an independent limit

For equal lengths l in the model M_{l−2}, with N̂_{l−2}(w) = N(w^−)N(^−w)/N(^−w^−) (6.4.2), the source states

Σ_{l−2}(w, w′) = μ(w)μ(w′) [1{w = w′}/μ(w) − 1{w^− = w′^−}/μ(w^−) − 1{^−w = ^−w′}/μ(^−w) + 1{^−w^− = ^−w′^−}/μ(^−w^−)],

reducing to the single-word σ² on the diagonal. *Independent computation (asym.py):* lim Cov(N(x), N(y))/n = Σ_k [P(x at 0, y at k) − μ(x)μ(y)] exactly, the far tail through the fundamental matrix (I − Π + Π^∞)^{−1} − I; N̂_m is linearised at its mean (delta method), N − N̂_m ≈ N(w) − μ(w)[Σ_j N(w_j⋯w_{j+m})/μ(·) − Σ_j N(w_{j+1}⋯w_{j+m})/μ(·)]. *Check (runs/c3.txt):* 2 098 ordered pairs (l = 3 and 4 binary, l = 3 ternary, all four chains), 0 mismatches. So the printed Σ_{l−2} is exactly the delta-method covariance of the maximal-model estimator. The general Σ_m (conditional approach) is a pointer: its typeset form was not transcribed; the independent route does reproduce the source's numerical σ_1 for 4-letter words in M1 (construction.appcw6-remainder-exceptional-word-scores).

## Competing renewals (pp. 302-303) — corrected and checked

The example reproduces: in cgtatattaaaaatattaga with {tat, tta, aa}, competing renewals are tat at 3 and 14, tta at 7, aa at 10 and 12 (runs/c4c5.txt).

*Corrected statement (proved here).* Let x_r be the limiting probability of a competing renewal of w^r at a position. Then, for every s,

μ(w^s) = x_s + Σ_r Σ_{p∈P(w^r, w^s)} x_r P_s(l_s − l_r + p),

so x = (Δ^T)^{−1} (μ(w^1), …, μ(w^q))^T with Δ_{r,s} = δ_{rs} + Σ_{p∈P(w^r,w^s)} P_s(l_s − l_r + p). *Proof.* An occurrence of w^s at i is either a renewal or covered by exactly one counted renewal (counted renewals do not overlap), say of w^r at j < i; by (A1), w^s cannot end inside w^r, so p = i − j ∈ P(w^r, w^s) and the remaining l_s − l_r + p letters of w^s follow the end of w^r. Whether j is a renewal of w^r depends only on X up to j + l_r − 1: an earlier renewal reaching beyond that would contain w^r, against (A1). The Markov property then gives the factor P_s(l_s − l_r + p) = μ(w^s)/μ((w^s)^(l_r − p)), and stationarity of the limit gives the equation. ∎ Since K_r = μ(w^r_1)P_r(l_r − 1) = μ(w^r), this is the source's (μ^c_R) = ΛK with Λ = (Δ^{−1})^T, **except** that the source's Δ has 1 + Σ_p z^p P_{r′}(p) in *every* entry, including off the diagonal, and uses P_{r′}(p) where the number of new letters is l_{r′} − l_r + p.

*Check (runs/c4c5.txt):* the exact limiting rates from a stationary product chain (window of l − 1 letters × blocked length), over 13 186 (chain, family) cases with q = 1, 2, 3: the corrected Δ agrees in all 13 186; the printed Δ fails in 13 058 (it agrees only for q = 1); δ alone fails 4 690, all of them families of unequal lengths (it holds for all 7 220 equal-length families, runs/c5c.txt); the length fix alone fails 13 058. For q = 1 the product chain returns μ(w)/Q(1) in all 128 words, the single-word (6.5.1). Candidate erratum against the manuscript; the printed edition was not consulted. Theorem 6.6.6 (joint CLT with covariance C built from Λ, H = Λ′(1), K, L and Z̃) depends on the same Δ and is a pointer.

## Mixed clumps (p. 301) — the printed formula does not compute them

The source defines a mixed clump start in words as an occurrence of a family word at i with no earlier occurrence of any family word overlapping position i, and states (6.6.6) E(N^c) = (n − l + 1)Σ_r y_r with Σ_r y_r e_{r,s} = μ(w^s), e_{r,s} the probabilities of completing w^s after the end of w^r at the shifts P(w^r, w^s).

- *The typeset indicator* (a product over j from i − l_r + 1, l_r the length of the word at i) disagrees with the verbal definition when a longer earlier word covers i (e.g. aba then aa in abaa); 231 876 of 14 300 490 (text, family) cases (runs/c4c5.txt). The window must run over the covering word's length, j ≥ i − l_{r′} + 1.
- *(6.6.6) fails for one word already:* for w = aa (M0, μ(a) = 1/3) it gives y = 1/3 against the exact clump rate 2/27; for words without periods the system is singular (e_{1,1} = 0). Exact E(N^c) by enumeration disagrees in all 55 078 finite-n cases, and the exact limiting mixed-clump rate (stationary window of 2l − 1 letters) disagrees with Σ y_r in all 13 186 cases.
- *With the identity added* (δ_{rs} + e_{r,s}), the system is exactly the corrected competing-renewal equation above (e_{r,s} = Σ_p P_s(l_s − l_r + p)); its solution equals the competing-renewal rates in all 13 186 cases, and equals the mixed-clump rate only in 1 500 (families without the relevant overlaps). The source's Theorem 6.6.8, a Poisson approximation for the *competing renewal* total, uses E(N^c) from (6.6.6), which fits this reading. Candidate erratum: (6.6.6), as a statement about mixed clumps, is wrong; as a statement about competing renewals, it needs the identity.

## The p. 304 bounds between renewals and clump starts

The source bounds P(I^c_i(w^r) = 0, Y~_i(w^r) = 1) ≤ μ(w^r) Σ_{r′} μ(w^{r′})M(w^{r′}, w^r) and P(I^c_i(w^r) = 1, Y~_i(w^r) = 0) ≤ μ(w^r)² Σ_{p∈P(w^r)} μ((w^r)^(l_r−p))^{−1} Σ_{r′} μ(w^{r′})M(w^{r′}, w^r), and sums them (with M from (6.6.2): Σ_{p∈P(w^r′,w^r)} 1/μ of the overlap, 0 on the diagonal).

- *0-1 bound:* holds in all 272 694 pointwise cases (runs/c6c7.txt). It is a union bound: a clump start of w^r that is not a renewal is covered by a counted renewal of a *different* word overlapping it from the left.
- *1-0 bound:* fails in 9 403 of 272 694 pointwise cases, and in 12 512 further cases where no other word can overlap w^r at all (so the printed bound is 0). Example: {aa, ab} in M0, n = 4, w = aa, i = 3: in aaaa, aa is a renewal at 1 and 3, but 3 is not a clump start; probability 1/81 against a bound of 0. The argument's step "this occurrence cannot be a competing renewal, so there must be another word overlapping it" overlooks renewals of w^r itself (the single-word gap between renewals and clump starts that (6.5.4) bounds). The summed bound fails in 3 096 of 54 404 cases. A valid replacement is the overlap probability itself, Σ_{p∈P(w^r)} μ((w^r)^(p) w^r) (union bound, written here, weaker). Corollary 6.6.7 inherits the defect; it is a pointer.

## r-scans (pp. 268-270) — the independence premise holds

The Chen-Stein bound for the k-th smallest r-scan takes b3 = 0 because the successive distances D_1, …, D_h "are independent". In a first-order chain, once w has just ended the future depends only on w itself (all its letters are known), so successive distances form an i.i.d. renewal sequence. *Check (runs/c6c7.txt):* P(D_1 = d_1, D_2 = d_2) = f(d_1)f(d_2) for every word of length 2..3 and d_i ≤ 6 (binary) / 4 (ternary), 2 016 cases, 0 failures. The duality {W^−(d) < k} = {m_k > d} is immediate. The bound itself is a pointer.

## Pointers (read, not checked)

- *Theorem 6.6.1* (p. 297): multivariate normal approximation of the count vector on convex sets, with an explicit B_s and constants C_1-C_3 from the spectral decomposition of Π.
- *Theorem 6.6.2, Corollary 6.6.3* (pp. 299-300): Poisson process approximation of declumped counts of a reduced family (one index block per word, (6.6.3)-(6.6.5)); *Theorem 6.6.4, Corollary 6.6.5* (pp. 300-301): compound Poisson for the counts under the further assumption (A2) that no word is a factor of a two-occurrence clump of another.
- *Theorem 6.6.6* (p. 303): joint CLT for competing renewals; *Corollary 6.6.7* (p. 305; inherits the 1-0 bound above); *Theorem 6.6.8* (p. 305): Poisson approximation of the competing renewal total, of order l^(n)/n when the mean converges.
- *Sec. 6.4.6* (pp. 289-290): large deviations of N(w)/(n − l + 1) through the l-block chain and Theorem 6.8.6.
- *Sec. 6.8* (pp. 315-323): Stein's method for normal approximation (Theorem 6.8.1, used for 6.6.1), Chen-Stein with b1, b2, b3 (Theorem 6.8.2), direct compound Poisson (6.8.3-6.8.4), the moment-generating function, the δ-method (6.8.5), an LDP for Markov chains (6.8.6) and a martingale CLT (6.8.7).
- *Introduction* (pp. 251-253): the chapter asks where words occur and how often, in homogeneous Markov models Mm (and the codon-phase models Mm-3), with attention to estimated parameters; heterogeneous (hidden Markov) models are outside its results.
- *Notes* (pp. 323-325, 328): attributions (the clump identities to Schbath, the distance recursion to Robin and Daudin after Blom and Thorburn, and so on); nothing to check.
