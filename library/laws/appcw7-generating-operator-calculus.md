+++
id = "law.appcw7-generating-operator-calculus"
kind = "law"
notation = "W = (W_1, ..., W_d) generalised pattern, W_i finite (nondense) languages; Omega_n number of occurrences (ordered disjoint blocks w_i in W_i) in a text of length n; P(B) = sum_{w in B} P(w); G_w generating operator (G_{wu} = G_u o G_w); G = sum_a G_a; decomposition G = Proj + N (lambda = 1); R(z) = (I - zN)^{-1} - Proj; c(B,C), d(B,C), m(B,C) correlation coefficients; T(W) = sum_i sum_{w in W_i} |w| P(w)/P(W_i); C(W) = sum_{i=2}^d c(W_{i-1}, W_i); D_n typical suffix-trie depth, D^T_n typical trie depth over n independent strings; S_w autocorrelation polynomial, D_w(z) = (1-z)S_w(z) + z^{|w|}P(w)"
standing = "source-stated (the calculus, Theorem 7.5.1, Theorem 7.6.2 and the Lemma 7.6.4-7.6.11 arguments); computational-evidence (Theorem 7.5.1(i) exact on 14 cases; Theorem 7.5.1(ii) exact on 20 cases under the corrected overlap reading; the 7.6 finite identities); independently-proved (the corrected chain before (7.6.1) and corrected Lemma 7.6.1, the sign of kappa via the Mellin residue); counterexamples (the p. 378 remark, the literal overlap set of (7.5.15), the printed chain on p. 384)"
statement = "For a decomposable source with stationary density, the generating operators of languages compose like the languages and split as G^i = Proj + N^i, so the generating function of E(Omega_n) has a pole of order d+1 at z = 1 with coefficients P(W) and P(W)[C(W) - T(W)]; the leading variance coefficient is sigma^2 = P(W)^2 [(d - 2T(W))/(d!(d-1)!) + m(W)/(2d-1)!]. The variance formula is exact on every case checked when the overlap set B up C counts every intersecting placement of a word of B and a word of C, including strict containment; with the printed (bu, uc) overlaps alone it fails as soon as one block word lies strictly inside another. In sec. 7.6, the reduction of the typical suffix-trie depth to occurrence counts omits a window count, so Lemma 7.6.1 holds after subtracting u + ... + u^n from n D_n(u); and the Mellin exponent of Lemma 7.6.11 has the opposite sign to the one printed, compensated in (7.6.10)."
hypotheses = ["sec. 7.5: decomposable dynamic source (unique positive dominant eigenvalue, spectral gap), stationary density, nondense languages; checks use the Markov realisation of library/realisations/appcw7-markov-generating-operators.md, which is outside strict (DS) smoothness unless memoryless", "sec. 7.6: memoryless source over a finite alphabet; Theorem 7.6.2(i) needs a biased source; checks use p_a = 1/3 and p_a = 1/2", "post-hoc reading R4 of the overlap set was formed after the frozen panel and is computational evidence only"]
sources = [
  "appcw; appcw-ms (sha256 of gzip a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825); manuscript pp. 377-383; ch. 7, sec. 7.5; (7.5.1)-(7.5.21), Theorem 7.5.1",
  "appcw; appcw-ms; manuscript pp. 383-394; ch. 7, sec. 7.6; (7.6.1)-(7.6.10), Lemmas 7.6.1, 7.6.3-7.6.11, Theorem 7.6.2",
  "appcw; appcw-ms; manuscript pp. 394-397; ch. 7, Problems 7.2.1-7.6.3 and Notes",
  "appcw; appcw-ms; manuscript p. 334; ch. 7, sec. 7.1; the continued-fraction (Gauss) source",
  "printed locators: unknown",
]
dependencies = ["library/realisations/appcw7-markov-generating-operators.md", "library/laws/pattern-occurrence-generating-functions.md", "library/laws/subsequence-occurrence-moments.md", "library/constructions/occurrence-language-decomposition.md"]
evidence = ["research/transformations-and-realisations/appcw7-generating-operators/LOG.md", "research/transformations-and-realisations/appcw7-generating-operators/findings.tsv", "research/transformations-and-realisations/appcw7-generating-operators/operators.out", "research/transformations-and-realisations/appcw7-generating-operators/posthoc.out", "research/transformations-and-realisations/appcw7-generating-operators/section76.out", "research/transformations-and-realisations/appcw7-generating-operators/gauss.out"]
+++

# The generating-operator calculus of Lothaire III ch. 7, and the suffix-trie depth argument

Locators are `appcw-ms` manuscript pages; printed locators are unknown. Paraphrased in our own notation. The finite model used for every check is library/realisations/appcw7-markov-generating-operators.md.

## Generalised subsequence patterns (pp. 377-378)

A generalised pattern is a tuple W = (W_1, …, W_d) of languages. An occurrence in a text X is a factorisation X = u₀w₁u₁⋯w_d u_d with w_i ∈ W_i, equivalently d ordered, disjoint intervals carrying words of W_1, …, W_d. The occurrences are enumerated by the language A*W_1A*⋯W_dA* (7.5.1), counted with multiplicity of factorisation, and Ω_n is the total count (7.5.2). The problem contains exact matching (d = 1, W_1 = {w}), matching a set of words (d = 1), and the hidden or subsequence patterns of sec. 7.4 (every W_i a single letter, or with gap constraints).

## The calculus (pp. 378-381)

- **Language operators.** B(z) = Σ_{w∈B} z^{|w|} G_w. Integrating against the source density gives the ordinary generating function Σ_{w∈B} P(w) z^{|w|} (7.5.3). Union is sum, and concatenation is composition in reverse order. A* has operator (I − zG)⁻¹.
- **Decomposable sources** have a unique positive dominant eigenvalue and a spectral gap. Then G = λProj + N with Proj² = Proj and Proj N = N Proj = 0, so Gⁱ = λⁱProj + Nⁱ ((7.5.5)-(7.5.8); Problem 7.5.1). For the density operator, λ = 1, ϕ is the stationary density and the constant 1 is the left eigenvector. Hence (I − zG)⁻¹ = Proj/(1 − z) + R(z) with R(z) = (I − zN)⁻¹ − Proj = Σ_k zᵏ(Gᵏ − Proj) ((7.5.9)-(7.5.10)). R is analytic for |z| < 1/ν, where ν < 1 is the spectral radius of N.
- **Consequences** (Problem 7.5.2): N[ϕ] = 0, Proj[g] = ϕ·∫g, ∫Proj[g] = ∫g, ∫N[g] = 0 (7.5.11)-(7.5.12). For a nondense language, ∫Proj∘B∘Proj[g] = P(B)∫g (7.5.13).
- **Correlations.** P(B)P(C)·c(B,C) = Σ_{k≥0}[P(B×Aᵏ×C) − P(B)P(C)] = ∫C∘R(1)∘B[ϕ] (7.5.14). This is the summed covariance of "B then, k letters later, C". The overlap coefficient is d(B,C) = P(B↑C)/(P(B)P(C)) (7.5.15), and the total is m(B,C) = c(B,C) + c(C,B) + d(B,C) (7.5.16).

**Checked** (exact, three sources): every identity above, in the Markov realisation. For (7.5.14), P(B Aᵏ C) was also summed word by word for k ≤ 4.

**Not as printed (p. 378).** The text infers from (7.1.2) that P(w)∫f = ∫G_w[f] "for any function f", and hence that P(w) is an eigenvalue of G_w. Identity (7.1.2) holds for the source's own density only. Counterexamples:
1. Memoryless binary source, p_a = 1/3, affine branches: ∫G_a[1_{I_b}] = 0, but P(a)·∫1_{I_b} = 1/3.
2. The continued-fraction source of p. 334, with the Gauss density, which is invariant. On the Taylor basis at its fixed point t* = (√5 − 1)/2, G_1 is triangular with diagonal φ⁻²(−φ⁻²)ᵏ, so its spectral radius is φ⁻² ≈ 0.38197. But P(1) = log₂(4/3) ≈ 0.41504. A 25-term truncation reproduces the predicted eigenvalues to 10 digits (gauss.out).
3. The Markov realisation M1: P(a) = 9/17, while G_a has eigenvalues 1/3 and 0. In general the nonzero eigenvalue of G_w there is the cyclic product of transition probabilities along w.

The remark is true for affine memoryless sources, where G_w[1] = P(w)·1. Nothing later in the section uses it.

## Theorem 7.5.1 (pp. 381-383)

Hypotheses: a decomposable dynamic source with stationary density, and a nondense generalised pattern.

**(i) Mean.** E(Ω_n) = binom(n+d, d) P(W) + binom(n+d−1, d−1) P(W)[C(W) − T(W)] + O(n^{d−2}). Here T(W) is the sum over blocks of the mean length of a word of W_i under P restricted to W_i (7.5.17), and C(W) = Σ_{i=2}^{d} c(W_{i−1}, W_i). Proof (source): in the operator (7.5.19), replace each (I − zG)⁻¹ by Proj/(1 − z) + R(z). With all Proj you get a pole of order d+1. Differentiating one W_i(z) at z = 1 gives the −T(W) term (7.5.20)-(7.5.21). Replacing one inner factor by R(z) gives the C(W) term. An outer R(z) contributes nothing, because ∫R(z)[g] = 0 and R(z)[ϕ] = 0. **Checked exactly**: pole order d+1 with these two Laurent coefficients, on 14 source-pattern cases (two Markov sources and one memoryless; d = 1, 2, 3). Sanity check: for single letters in a memoryless source, C = 0 and T = d, and the formula reduces to the exact binom(n, d)P(W) up to O(n^{d−2}).

**(ii) Variance.** Var Ω_n = σ²(W) n^{2d−1}(1 + O(1/n)) (7.5.18), with σ² = P(W)²[(d − 2T(W))/(d!(d−1)!) + m(W)/(2d−1)!] and m(W) = Σ_{1≤i,j≤d} binom(i+j−2, i−1) binom(2d−i−j, d−i) m(W_i, W_j). The source leaves the proof as Problem 7.5.3.

**Which overlap set makes (ii) true.** Section 7.5 defines B↑C as the words obtained by overlapping words of B and C, meaning triples (b, u, c) with u ≠ ε and (bu, uc) ∈ (B×C) ∪ (C×B). Its multiplicity is not specified. The exact leading coefficient of Var Ω_n was computed in ℚ, and the frozen readings were compared with it:
- R1 (the union as a set): fails on 7 of 14 cases.
- R3 (both orders, a full coincidence counted twice): fails on all 14.
- R2 (both orders, a full coincidence b = c = ε counted once): exact on all 14 frozen cases.

None of those cases has a word strictly inside a word of another block. When one does, R2 fails. For example, for the memoryless source p_a = 1/3 and W = ({aba}, {b}), the exact σ² is 8/729, but R2 gives 64/6561. Reading **R4** counts every placement where a word of B and a word of C share at least one position and agree there, once per ordered pair (word of B, word of C) and offset. R4 is exact on all 20 cases tried (post hoc, so computational evidence only). When no word of one language occurs strictly inside a word of the other, R4 = R2. Why containment must count: two occurrences of W are correlated whenever some block of one intersects some block of the other, and the (bu, uc) shape only sees intersections in which neither word contains the other in its interior.

The proof sketch of (i) has the slips listed in the LOG: r for d, B×Aᵏ×B for B×Aᵏ×C, and m(W_i, W_{i+1}) for m(W_i, W_j).

## Section 7.6: typical depth in a suffix trie (pp. 383-394)

The setting is a memoryless source with alphabet size V and maximum letter probability p. D_n(i) is the largest k such that the length-k factor at position i occurs at least twice. D_n is D_n(i) at a uniform position. D^T_n is the same depth in a trie of n independent strings.

**The reduction (p. 384), corrected.** The source writes P(D_n ≥ k) = 1 − (1/n)Σ_{|w|=k} P(N_n(w) = 1). This is false: for k ≥ 2, only n − k + 1 positions have a length-k window. The correct form is P(D_n ≥ k) = (n − k + 1)/n − (1/n)Σ_{|w|=k} P(N_n(w) = 1). Proof: summing r·P(N_n(w) = r) over r ≥ 2 gives (n − k + 1)P(w) − P(N_n(w) = 1), then sum over |w| = k. The window-free form ignores this count. Consequently Lemma 7.6.1 holds as Σ_n [n·E(u^{D_n}) − (u + u² + ⋯ + uⁿ)] zⁿ = ((1−u)/u) Σ_{w∈A*} (zu)^{|w|} P(w)/D_w(z)² (7.6.2). The extra term has generating function uz/((1 − uz)(1 − z)). Both forms were checked exactly against enumeration: the printed one fails at every n ≤ 6, and the corrected one passes. The discrepancy in P(D_n ≥ k) is (k − 1)/n. That is O(log n/n) at the scale k ≈ (log n)/h that Theorem 7.6.2 uses, so the theorem's conclusions are not affected. The building block Σ_n P(N_n(w) = 1) zⁿ = z^{|w|}P(w)/D_w(z)² checks exactly. This supersedes the statement of Lemma 7.6.1 in library/laws/pattern-occurrence-generating-functions.md (sec. 7.6 paragraph).

**Lemma 7.6.3** (checked exactly by enumeration): P(D^T_n < k) = Σ_{|w|=k} P(w)(1 − P(w))^{n−1}. Its bivariate form follows.

**Lemma 7.6.4.** With δ = √p, θ = 1/(1 − p) and any ρ > 1 with ρδ < 1, words of length k satisfy |S_w(ρ) − 1| ≤ θ(ρδ)ᵏ with probability at least 1 − θδᵏ (7.6.6). The proof uses (7.6.7): the probability that a random word of length k has period i is (Σ_j p_j^{q+1})ʳ (Σ_j p_j^q)^{i−r}, where k = qi + r. This is at most p^{k−i}. **Checked**: (7.6.7) exactly for k ≤ 14, and (7.6.6) with ρ = 1.1 for k ≤ 16, both at p_a = 1/3 and 1/2. The printed bound for S_w(ρ) omits the constant term 1.

**Lemmas 7.6.5-7.6.7** (source-stated arguments). Lemma 7.6.5: D(z,u) continues analytically to |u| < 1/δ, by comparison with 1/((1 − uz)(1 − z)²), using Lemma 7.6.4 and the averaging bound (7.6.8). Lemma 7.6.6: for long words, |S_w| is bounded below on a disc of radius ρ′ > 1, by splitting on the largest proper border. Lemma 7.6.7: for long words, D_w has exactly one root A_w in that disc, by Rouché. Its expansions A_w = 1 + P(w)/S_w(1) + O(P²), C_w = D_w′(A_w) = −S_w(1) + (|w| − 2S_w′(1)/S_w(1))P(w) + O(P²) and E_w = D_w″(A_w) = −2S_w′(1) + (|w|(|w|−1) − 3S_w″(1)/S_w(1))P(w) + O(P²) were **checked symbolically**. The text names the second derivative D_w, then uses E_w.

**Lemma 7.6.8.** Q_n(u) = (u/(1−u))(D_n(u) − D^T_n(u)) equals (1/n)Σ_w u^{|w|}P(w)[A_w^{|w|−n−1}((n+1−|w|)/(C_w²A_w) + E_w/C_w³) − n(1 − P(w))^{n−1}] + O(B^{−n}). These are the residues at the double poles A_w and 1/(1 − P(w)). The residue at A_w was **checked numerically** (relative error < 1e−8, three words, n = 10, 25). Slips: |W| for |w|, and a stray 1/u in the proof.

**Lemmas 7.6.9-7.6.10** (source-stated). Q_n(u) = (1 − u)O(n^{−ε}) uniformly for |u| ≤ β < 1/δ, via the Mellin transform of a regularised f̄_w. Lemma 7.6.10 gives analyticity of the transformed series in −1 < ℜs < c.

**Lemma 7.6.11 and (7.6.10), sign corrected.** The Mellin transform of D^T_n(u) is Γ(s)·uΣp_i^{1−s}/(1 − uΣp_i^{1−s}) plus a part analytic further left. Let κ(u) solve uΣp_i^{1−κ} = 1. Then the dominant residue gives D^T_n(u) ≈ (1 − u)Γ(κ)n^{−κ(u)}/h(u), up to sign conventions, plus periodic terms when the log p_i are rationally related. The printed n^{κ(u)} has the opposite sign. Consistently, κ(e^t) = −t/h + O(t²), not +t/h as printed in (7.6.10). **Checked numerically** on the exact D^T_n(u) for p_a = 1/3. The log₁₀-slope from n = 10⁴ to 10⁵ is −0.3406070 at u = 0.8 (−κ = −0.3406026) and −0.0800455 at u = 0.95 (−κ = −0.0800441). Also κ(e^t)/t = −1.5731 at t = 0.01, against 1/h = 1.5711. The two slips cancel, so E e^{tD_n} ≈ n^{t/h} and the normal limit with mean (log n)/h and variance ((h₂ − h²)/h³) log n stand. The statement's error term O(n^ε) should read O(n^{−ε}), as in (7.6.9).

**Theorem 7.6.2** is recorded in library/laws/pattern-occurrence-generating-functions.md (source-stated).

## Problems (pp. 394-395), by subject

- **7.2.1-7.2.5:** (7.2.9); positivity of the Markov variance coefficient; convergence in moments; positivity of ρ(t); the θ_a of Theorem 7.2.12.
- **7.3.1-7.3.6:** multisets of patterns; the language relations of 7.3; θ_a in 7.3.3(iv); mean and variance with and without forbidden words; σ_a, θ_a in 7.3.10; (ℓ,k) sequences over larger alphabets.
- **7.4.1-7.4.7:** the generating function of B₂[p]; a dynamic-programming algorithm for the correlation κ₂(W); the Berry-Esseen rate; large deviations in the fully unconstrained case; the proof of Theorem 7.4.6; disjunctions of subsequence patterns; windowed subsequence matching.
- **7.5.1-7.5.4:** (7.5.5)-(7.5.8); (7.5.11)-(7.5.13); the variance (7.5.18); a CLT and large deviations for Ω_n.
- **7.6.1-7.6.3:** Theorem 7.6.2 for Markov sources; (7.6.7) and its Markov form; ℜκ_k(u) ≥ κ(u).

In the Markov realisation, 7.5.1 and 7.5.2 reduce to the matrix proofs in the realisation record. 7.5.3 is answered computationally, in the corrected form above, not proved. The (7.6.7) part of 7.6.2 is checked by enumeration.

## Notes (pp. 395-397)

Bibliographic pointers only. The generating-operator method is due to Vallée (2001). Section 7.5 follows Bourdon and Vallée (2002). Theorem 7.6.2 is due to Jacquet and Szpankowski (1994), with a simplified proof, and the proof of Lemma 7.6.1 is new to the chapter. Lemma 7.6.11 is due to Jacquet and Régnier (1986), with a Markov extension by Jacquet and Szpankowski (1991). Page 398 is blank.
