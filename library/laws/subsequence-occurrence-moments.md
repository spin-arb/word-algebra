+++
id = "law.subsequence-occurrence-moments"
kind = "law"
notation = "hidden pattern (W,D): W = w_1..w_m, D = (d_1..d_{m-1}) in (N+ u {inf})^(m-1), d_j bounding i_{j+1} - i_j; Omega_n = number of position tuples i_1 < ... < i_m <= n satisfying D with x_{i_j} = w_j; b = 1 + #{j : d_j = inf} (number of blocks); F = {j : d_j < inf}; P(W) = product of p_{w_j}; kappa^2(W) correlation coefficient (7.4.11)-(7.4.13)"
standing = "source-stated (Theorems 7.4.4, 7.4.5, 7.4.6, 7.5.1; (7.4.6), (7.4.12), (7.4.13); sec. 7.4.2); computational-evidence ((7.4.6) exactly for seven constrained and unconstrained hidden patterns; leading variance coefficient (7.4.13) exactly for five unconstrained patterns, two sources); independently-proved (b = 1 consistency of kappa^2 with the exact-matching c1)"
statement = "For a memoryless text, the expected number of occurrences of a hidden pattern has the rational generating function (1/(1-z))^(b+1) P(W) z^m prod_{j in F} (1 - z^{d_j})/(1-z), so E Omega_n = (prod_{j in F} d_j) P(W) n^b/b! (1 + O(1/n)). Var Omega_n = sigma^2 n^(2b-1)(1 + O(1/n)) with sigma^2 = P(W)^2 kappa^2(W)/(2b-1)!. kappa^2 sums the correlation numbers e(I,J) = [W agrees on I cap J]/P(W_{I cap J}) - 1 over full intersecting pairs meeting in exactly one block pair. In the unconstrained case kappa^2 = sum_{r,s} C(r+s-2, r-1) C(2m-r-s, m-r)([w_r = w_s]/p_{w_r} - 1). Omega_n is asymptotically normal (moment method); fully constrained patterns reduce to generalized string matching and inherit O(1/sqrt n) Gaussian error and large deviations."
hypotheses = ["memoryless non-degenerate source for sec. 7.4; dynamic (decomposable) sources for Theorem 7.5.1", "pattern fixed as n grows", "unconstrained: all d_j infinite (b = m); fully constrained: all d_j finite (b = 1)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 366-368; ch. 7, sec. 7.4; hidden pattern specification (W,D), Example 7.4.1 (blocks, aggregates), position tuples, (7.4.2)",
  "appcw; appcw-ms; manuscript pp. 368-372; ch. 7, sec. 7.4.1; (7.4.3)-(7.4.10), Figure 7.3, Example 7.4.2, degree beta(I,J), full pairs, Example 7.4.3, Figure 7.4, Theorem 7.4.4 ((7.4.11)-(7.4.13))",
  "appcw; appcw-ms; manuscript p. 373; ch. 7, sec. 7.4.2; autocorrelation polynomial revisited, C_w(z), B_2^[1](z) = P(w) z^m [A_w(z) - P(w) C_w(z)] (A_w not defined in the passage read)",
  "appcw; appcw-ms; manuscript pp. 373-376; ch. 7, sec. 7.4.3; Theorem 7.4.5 with moment-method proof ((7.4.14)-(7.4.21)), friendly families",
  "appcw; appcw-ms; manuscript pp. 376-377; ch. 7, sec. 7.4.4; Theorem 7.4.6 ((7.4.22)-(7.4.23)), Example 7.4.7",
  "appcw; appcw-ms; manuscript pp. 377-383; ch. 7, sec. 7.5; generalized subsequence problem, generating operators for dynamic sources, correlation coefficients (7.5.14)-(7.5.16), Theorem 7.5.1 (recorded as a pointer)",
]
dependencies = ["library/constructions/occurrence-language-decomposition.md", "library/laws/pattern-occurrence-generating-functions.md", "library/laws/reduced-pattern-set-occurrences.md"]
evidence = ["research/equations-and-constraints/appcw7-correlation-generating-functions/LOG.md", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.py", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.out"]
+++

# Hidden (subsequence) patterns: mean, variance and the correlation coefficient

Locators are `appcw-ms` manuscript pages; printed locators are unknown. Paraphrased.

## Setting

An occurrence of W under the constraint D is a tuple i₁ < ⋯ < i_m with x_{i_j} = w_j and i_{j+1} − i_j ≤ d_j, where d_j = ∞ leaves the gap free. Here d_j bounds the index difference, i.e. a gap of fewer than d_j letters (p. 366). The free gaps cut W into b **blocks**, each a fully constrained hidden pattern. Exact string matching is b = 1 with all d_j = 1. The source's example: "date" occurs four times as a subsequence of "hidden pattern" (p. 331).

## Mean (source-stated; exact identity checked)

Marking an occurrence decomposes a text as in (7.4.5): A* × {w₁} × A^{<d₁} × ⋯ × {w_m} × A*. In a memoryless source this gives O(z) = Σ_n E(Ω_n) zⁿ = (1/(1 − z))^{b+1} · Π_j p_{w_j} z · Π_{j∈F} (1 − z^{d_j})/(1 − z) (7.4.6). Hence E Ω_n = (Π_{j∈F} d_j) P(W) n^b/b! · (1 + O(1/n)) (7.4.7, Theorem 7.4.4). **Checked** coefficient by coefficient for n ≤ 12, at p(a) = 1/2 and 1/3, for ab, aa, aba and abb unconstrained, and for ab with d = 2, aba with D = (2, ∞) and aab with D = (∞, 3).

## Variance and the correlation coefficient (Theorem 7.4.4)

Centre Y_I = Z_I − P(W). Then E(Y_I Y_J) = P(W)² e(I,J), with e(I,J) = [W agrees on I ∩ J]/P(W_{I∩J}) − 1, which is 0 for disjoint I, J (7.4.10). Pairs are graded by the number β of blocks of the merged aggregate. Translation invariance in the memoryless model factors the pairs of degree 2b − p as (A*)^{2b−p+1} × (full pairs), so only p = 1 contributes at order n^{2b−1}. The result is Var Ω_n = σ²(W) n^{2b−1}(1 + O(1/n)) with σ² = P(W)² κ²(W)/(2b − 1)! (7.4.11). Here κ² sums e(I,J) over full intersecting pairs whose aggregates meet in exactly one block pair. (7.4.12) reduces κ² to block-pair correlations κ(W_r, W_s), weighted by binomial counts of how the other blocks interleave. In the unconstrained case (b = m) this is (7.4.13): κ² = Σ_{r,s} C(r+s−2, r−1) C(2m−r−s, m−r)([w_r = w_s]/p_{w_r} − 1).

**Checked (exact leading coefficient).** For W ∈ {ab, aa, aba, abb, aab}, unconstrained, at p(a) = 1/2 and 1/3, Var Ω_n was computed exactly by enumeration (n ≤ 12, or ≤ 14 for m = 3). In every case it is a polynomial in n of degree 2m − 1 from n = 0 on: the (2m)-th finite differences vanish over the whole computed range. Its leading coefficient equals P(W)²κ²/(2m − 1)! exactly; for ab uniform, 1/48, and for aba uniform, 1/1280 (check.out). That Var Ω_n is a polynomial in n from n = 0 is an observation on this panel, not a general claim.

**Consistency with exact matching (independently proved).** For b = 1 and a contiguous pattern, the full intersecting pairs are the overlaps at offsets −(m−1), …, m−1. The offset 0 contributes P − P². Each border k < m contributes P(w)P(w_{k+1..m}) twice, once per sign. Every offset subtracts P². Summing, P²κ² = P(2S(1) − 1 − (2m − 1)P), which is exactly c₁ of the exact-matching variance (library/laws/pattern-occurrence-generating-functions.md). Sec. 7.4.2 states the corresponding polynomial identity B₂^{[1]}(z) = P(w) z^m [A_w(z) − P(w)C_w(z)] with C_w(z) = Σ_{k∈P(w)} z^{m−k}. The symbol A_w is not defined in the pages read; presumably it is the autocorrelation polynomial S_w, but that is unknown, not assumed.

## Limit laws (source-stated)

- **Theorem 7.4.5:** (Ω_n − EΩ_n)/√Var Ω_n → N(0,1). The proof is by moments: only "friendly" families of position tuples, each meeting another, contribute. Odd moments are o(n^{r(b−1/2)}). Even moments are dominated by pairings, which give 1·3⋯(2s−1) σ^{2s} n^{(2b−1)s} (7.4.16), (7.4.21).
- **Theorem 7.4.6:** a fully constrained pattern is a generalized string-matching problem for the finite set of words that realise it. Theorems 7.3.8 and 7.3.10 (library/laws/reduced-pattern-set-occurrences.md) then give O(1/√n) Gaussian error and large deviations around the mean D·P(W)·n, where D = Π d_j.
- **Sec. 7.5, Theorem 7.5.1:** for a generalized pattern W = (W₁, …, W_d) of languages and a decomposable dynamic source, the mean is binom(n+d, d)P(W) + binom(n+d−1, d−1)P(W)[C(W) − T(W)] + O(n^{d−2}). Here T(W) is an average length and C(W) collects the correlation numbers c(B,C), d(B,C) and m(B,C) of (7.5.14)-(7.5.16). A variance statement follows in the source. Recorded as a pointer; the operator calculus of (7.5.1)-(7.5.13) was not read item by item (see LOG.md).
