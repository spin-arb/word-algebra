+++
id = "derivation.multipattern-correlation-matrix"
kind = "derivation"
notation = "Stationary first-order chain on a finite alphabet; mu(x) the stationary probability of the word x at a fixed position; Pi^g the g-step transition matrix. For nonempty words x, y a placement is an offset s (start of y minus start of x) with -|y| < s < |x| at which x and y agree on their common positions; x ∪_s y is the merged word, span(s) its length, weight mu(x ∪_s y). With e = s + |y| - |x|, strata D (s = e = 0, so x = y), F (s, e >= 0, not D), B (s, e <= 0, not D), I (s > 0 > e: y strictly inside x), O (s < 0 < e: x strictly inside y). K(x, y) = sum of weights over all placements; K+(x, y) = sum over D and F. A family w = (w^1, ..., w^q) is reduced (A1) if no w^r is a factor of another; P(w^r, w^s) the cross-overlap set of appcw p. 295; P_s(j) = mu(w^s)/mu((w^s)^(l_s - j)). A forward placement s > 0 of w^s after w^r is principal for the family if no family word occurs in w^r ∪_s w^s starting strictly between 0 and s."
standing = "independently-proved (the stratification identities; the competing-renewal matrix as K+; (6.6.6) with delta as the renewal system; the mixed-clump rate and the exact finite-n E N^c_n; the covariance of two counts for arbitrary pairs); computational-evidence (all of these checked exactly against oracles of other investigations; the ch. 7 variance with K over all strata, memoryless exact and one Markov source to 1e-9, part (ii) itself still unproved); source-stated only through the records cited (no manuscript page re-read here). No second reader."
statement = "One placement sum K, split into five strata, carries the multi-pattern statistics of Lothaire III ch. 6 and ch. 7. (a) Covariance of two counts, any words u, v: Cov(N_n(u), N_n(v)) = sum over all placements of (n - span + 1)^+ mu(merged) + the non-meeting gap terms of appcw p. 296 - E N_n(u) E N_n(v); p. 296 is the case of a reduced pair, where I, O and off-diagonal D are empty. (b) Competing renewals of a reduced family: mu(w^s) = sum_r rho_r K+(w^r, w^s)/mu(w^r). The printed matrix of p. 302 counts an impossible offset-0 placement off the diagonal (its 1) and uses P_s(p), which equals the forward weight ratio only for equal lengths. (c) The printed (6.6.6) matrix satisfies delta_{rs} + e_{r,s} = K+(w^r, w^s)/mu(w^r), so with delta it is the renewal system, not a clump system. (d) Mixed clumps of a reduced family (verbal definition): the clump-start rate at w^s is y_s = mu(w^s) - sum over principal forward placements of w^s after any w^r of mu(merged), and exactly E N^c_n = sum_s (n - l_s + 1) mu(w^s) - sum over principal forward placements of (n - span + 1)^+ mu(merged). (e) Theorem 7.5.1(ii) holds on every case checked with d(B, C)P(B)P(C) = sum_{b, c} K(b, c); the printed overlap shape (bu, uc) is D + F + B, and the ch. 7 repair is adding I + O. The ch. 6 and ch. 7 printed errors lie in different strata; (A1) empties I and O, so ch. 6 never meets the ch. 7 error until (a) drops (A1)."
hypotheses = ["stationary first-order Markov chain on a finite alphabet (order m reduces to order 1 on A^m); i.i.d. included", "(b), (c), (d): reduced family (A1); (d): the verbal mixed-clump definition (occurrence at i, no earlier occurrence of a family word covering i), not the typeset product, which differs from it (appcw6-statistics-remainder C4)", "(e): checked for the memoryless source p_a = 1/3 exactly and for one two-state Markov source numerically; the variance theorem itself is not proved here", "exact checks: word lengths 1-3 (1-4 in (e)), q <= 3, the chains of the oracle investigations; finite checks do not prove (e)"]
sources = [
  "appcw; appcw-ms (June 23, 2004); manuscript p. 295 (P(w1, w2), (A1)), p. 296 (covariance of two counts), p. 301 (mixed clumps, e_{r,s}, (6.6.6)), p. 302 (competing renewals, Q_{r,r'}, Delta, Lambda, K), as recorded in library/laws/appcw6-s6-multiple-patterns.md and research/word-structures/appcw6-statistics-remainder/LOG.md; not re-read here",
  "appcw; appcw-ms; manuscript pp. 380-382 ((7.5.14)-(7.5.16), Theorem 7.5.1), as recorded in library/laws/appcw7-generating-operator-calculus.md and library/laws/appcw7-generating-operators-and-suffix-depth.md; not re-read here",
  "printed 2005 locators: unknown",
  "evidence: research/word-structures/multipattern-correlation-repair/ (LOG.md with the frozen rules, placement.py, h1_h2_renewals.py, h3_clumps.py, h3b_clumps_finite.py, h4_covariance.py, h5_variance.py, mutants.py, runs/, findings.tsv)",
]
dependencies = ["library/laws/appcw6-s6-multiple-patterns.md", "library/laws/appcw7-generating-operator-calculus.md", "library/laws/appcw7-generating-operators-and-suffix-depth.md", "library/constructions/appcw6-clumps-and-principal-periods.md", "library/derivations/2026-12-08-explore--synthesis-561b16.md"]
+++

# One placement matrix for the multi-pattern repairs of Lothaire III ch. 6 and ch. 7

The synthesis record (library/derivations/2026-12-08-explore--synthesis-561b16.md, observation O1) noticed that two chapters' multi-pattern formulas fail only at their interaction terms. In ch. 6 the competing-renewal matrix needs a Kronecker delta and a length shift (library/laws/appcw6-s6-multiple-patterns.md). In ch. 7 the variance of Theorem 7.5.1(ii) needs containments counted among the overlaps (library/laws/appcw7-generating-operator-calculus.md, reading R4). This record shows that both repairs, the ch. 6 covariance, and the mixed-clump rate missing from (6.6.6) are all read off one object: the set of consistent placements of one word against another, weighted by the probability of the merged word and split by how the two intervals sit. Locators are those of the cited records; no manuscript page was re-read.

## The object

For words x and y, a placement puts y at offset s from x so that the two intervals meet and the letters agree where they overlap. Its weight is μ(x ∪_s y). With e the difference of the end points, there are five strata: D, the coincidence (s = e = 0, so x = y); F, y starts no earlier and ends no earlier; B, the mirror of F; I, y strictly inside x; and O, x strictly inside y. Write K(x, y) for the total weight and K⁺(x, y) for D + F. Then K(x, y) = K(y, x) and

  K(x, y) = K⁺(x, y) + K⁺(y, x) − D + I + O.

For a reduced family (A1), only D (on the diagonal), F and B occur. The F-placements with s > 0 are exactly the cross-overlaps p ∈ P(w^r, w^s) of p. 295. An F-placement with s = 0 or e = 0 would make one word a prefix or suffix of the other, and I or O would make it a factor.

**Weights in a first-order chain.** If the overlap has length k ≥ 1, then μ(x ∪_s y) = μ(x) · μ(y)/μ(y^(k)), where y^(k) is the prefix of y of length k. After x has been read, the remaining |y| − k letters of y follow by transitions from the last letter of x, which is the k-th letter of y. For an F-placement of w^s after w^r at offset p, k = l_r − p and the ratio is P_s(l_s − l_r + p). This ratio is the printed P_s(p) exactly when l_r = l_s, as checked on every equal-length cross-overlap of the panel (runs/h1_h2.txt).

## (a) The covariance of two counts, for any pair

Cov(N_n(u), N_n(v)) = Σ_{i,j} [P(u at i, v at j)] − E N_n(u) E N_n(v). Split the pairs (i, j) by whether the intervals meet.
- **Pairs that meet.** They are placements. For a placement s, the event has probability μ(u ∪_s v) by stationarity if the letters agree, and 0 otherwise. It occurs at (n − span(s) + 1)⁺ positions.
- **Pairs that do not meet**, v starting g ≥ 1 letters after u ends (or symmetrically). By the Markov property these contribute μ(u) Π^g(u_last, v_1) μ(v)/μ(v_1) at n − l_u − l_v + 2 − g positions.

This is p. 296 with its two overlap sums replaced by all strata. On a reduced pair u ≠ v, the D, I and O strata are empty and the formula is p. 296's. Without (A1), I and O are present whenever one word sits strictly inside the other. The diagonal u = v gives the variance, with D contributing E N_n(u). *Check:* exact equality with brute force on 6 570 of 6 570 (pair, n) cases, 1 836 of them with a factor relation (runs/h4.txt). Dropping I and O is caught on 8 of 8 pairs that have such a placement (runs/mutants.txt).

## (b) Competing renewals

The renewal equation proved in library/laws/appcw6-s6-multiple-patterns.md reads μ(w^s) = Σ_r ρ_r [δ_rs + Σ_{p∈P(w^r,w^s)} P_s(l_s − l_r + p)]. By the stratification and the weight identity, the bracket is K⁺(w^r, w^s)/μ(w^r). D gives δ_rs, because an offset-0 placement of two different words of a reduced family is impossible, and F gives the sum. The two printed departures are therefore one in each stratum. The off-diagonal 1 of p. 302 weights an offset-0 coincidence that cannot occur. The printed index p uses the weight of an equal-length overlap. *Check:* the K⁺ system equals the exact stationary rate (the product chain of the ch. 6 investigation) on 6 720 of 6 720 reduced families (runs/h1_h2.txt). Mutants with F alone, or with D + F + B, fail on 175 of 175 and 166 of 175 binary families (runs/mutants.txt).

## (c) What (6.6.6) as printed computes

The printed coefficient is e_{r,s} = Σ_{p∈P(w^r,w^s)} μ(z)/μ(w^r_{l_r}), where z is the suffix of w^s of length l_s − l_r + p + 1. That suffix begins at the last overlap letter, which is the last letter of w^r. In a first-order chain, μ(z)/μ(z_1) is the product of transitions along the l_s − k letters still to be read. That is the weight ratio of the F-placement. Hence δ_rs + e_{r,s} = K⁺(w^r, w^s)/μ(w^r) identically, which held entrywise on 6 720 of 6 720 families. So (6.6.6) with the δ restored is the competing-renewal system of (b). This explains why the statistics-remainder investigation found that δ + e reproduces the renewal rates on all 13 186 of its families while failing for clumps. As printed, without δ, it is neither: it fails for q = 1 and is singular for a word with no self-overlap.

## (d) The mixed-clump rate

Take the verbal definition of p. 301: i is a mixed-clump start if some family word occurs at i and no occurrence of a family word starting before i covers position i.

**Lemma (A1).** If two occurrences in a text start at j₁ < j₂, then they end in the same order. Otherwise the second word would be a factor of the first.

**Proposition.** Let w^s occur at i, with i ≥ l = max l_r. The occurrence is not a clump start iff, for exactly one pair (w^r, p) with p ∈ P(w^r, w^s), w^r occurs at i − p and the merged word w^r ∪_p w^s has no family occurrence starting strictly between its offsets 0 and p (the placement is principal).

*Proof.* Suppose some occurrence starting at j < i covers i. Let j* be the latest start of any occurrence before i. By the lemma it ends no earlier than the one at j, so it also covers i. Say it is w^r at i − p. Covering means p < l_r. Consistency with w^s at i, with w^s not inside w^r, means p ∈ P(w^r, w^s). Any occurrence starting strictly between i − p and i ends, by the lemma, after w^r and before w^s, so it lies inside the merged word. Its absence, which is what makes j* the latest start, is therefore a property of the merged word. The pair is unique because it is determined by j*. Conversely, a principal configuration is an earlier occurrence covering i. ∎

By stationarity,

  y_s = μ(w^s) − Σ_r Σ_{principal F-placements p of w^s after w^r} μ(w^r ∪_p w^s),

and over the whole text, counting the positions at which each merged word fits,

  E N^c_n = Σ_s (n − l_s + 1) μ(w^s) − Σ_{principal F} (n − span + 1)⁺ μ(merged),

with the same (n − span + 1)⁺ counts as the covariance in (a). For q = 1 the principal placements are the principal periods P′(w) of library/constructions/appcw6-clumps-and-principal-periods.md (2 046 of 2 046 binary words of length ≤ 10), and y = (1 − A(w))μ(w). *Checks:* the per-word rates equal the exact window oracle of the statistics-remainder investigation on 688 of 688 families over four chains (runs/h3.txt). The finite-n formula equals brute force on 4 514 of 4 514 (family, n) cases (runs/h3b.txt, added after the freeze). Two mutants are caught: dropping the principal condition (96 of 175), and testing it against the pair instead of the family (25 of 175). The second shows that a third family word can break a clump chain between two others.

The rate is explicit, not a linear system. The source's form Σ_r y_r e_{r,s} = μ(w^s) does not come from it. Whatever the source intended, the correct answer is the principal-forward sum above.

## (e) Theorem 7.5.1(ii)

For generalised patterns, the overlap coefficient d(B, C) of (7.5.15) is exact on every case tried when d(B, C)P(B)P(C) = Σ_{b∈B, c∈C} K(b, c), all five strata, each placement once. This was computed here with code independent of the ch. 7 investigations' own. The ch. 7 record's reading R2 (the printed (bu, uc) shape in both orders, coincidence once) equals D + F + B for every block pair tested. D + F + B fails on exactly the patterns that have an I or O placement. *Checks:* 80 of 80 seeded random patterns (memoryless, exact), the same 80 for the Markov source (to 1e-9, the oracle's own standard), and 287 of 287 one- and two-word patterns of words of length ≤ 3 (runs/h5.txt). Why containment must count: two occurrences of a generalised pattern are correlated whenever any block of one meets any block of the other, and the (bu, uc) shape sees only the D, F and B ways of meeting. Part (ii) itself remains unproved (Problem 7.5.3). This record identifies its overlap term; it does not supply the proof.

## What this changes

- The two repairs are one correction in kind: replace a hand-picked overlap shape by all consistent placements, weighted by the merged word. They are not one correction in substance, because they touch disjoint strata. Ch. 6 errs in D and in the F weights; ch. 7 errs by omitting I and O. Under (A1), I and O are empty, which is why ch. 6's single-pattern and reduced-family results never met the ch. 7 error. Ch. 6's own covariance meets it as soon as (A1) is dropped, as (a) shows.
- Ch. 7 with d = 1 and W = (B) is the variance of the ch. 6 family total, and its d(B, B) is the ch. 6 covariance kernel. So K is literally shared by the two chapters, not merely analogous.
- The mixed-clump rate of (6.6.6), which neither ch. 6 reading could derive, is now proved with an exact finite-n form.

Open: a proof of Theorem 7.5.1(ii) with the K overlap term (for finite Markov sources, a transfer-matrix argument would do); and whether the Chen-Stein quantities of sec. 6.6.2 (T_1, γ_1, M(w^r, w^r')) are also strata of K, which was not examined.
