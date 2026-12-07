+++
id = "law.reduced-pattern-set-occurrences"
kind = "law"
notation = "W = {w_1..w_K} reduced (equal length m, no w_i a factor of w_j, i != j); S(z) = (S_ij(z)) correlation matrix, S_ij(z) = sum_{k: suffix_k(w_i) = prefix_k(w_j)} P(w_j[k+1..m]) z^(m-k); w = (P(w_1)..P(w_K))^t; 1 = all-ones vector; D(z) = (1-z)S(z) + z^m 1 w^t; general W: de Bruijn matrix T(u) on A^M, M = max|w| - 1, [T(u)]_{b,b'} = P(a) u^{phi(b,a)} [b' = b_2..b_M a]; psi_W = gcd of cycle weights; Lambda(s) = log lambda(e^s), lambda the Perron root"
standing = "source-stated (Theorems 7.3.2, 7.3.3, 7.3.5, 7.3.7-7.3.10, Lemma 7.3.6, (7.3.29)-(7.3.31), Example 7.3.11); computational-evidence (Theorem 7.3.2 generating functions for r = 1..3, Theorem 7.3.3(i) mean and variance for n >= 2m-1, Theorem 7.3.5 PGF, Lemma 7.3.6(ii) values at s = 0, (7.3.31) counts, Example 7.3.11 expansion; exhaustive binary texts of length <= 12, exact arithmetic); independently-proved corrections to Examples 7.3.1, 7.3.4 and 7.3.11 and to Lemma 7.3.6(ii) (each a direct computation from the source's own definitions)"
statement = "For a reduced set of equal-length patterns in a memoryless text, the occurrence-count generating function is a matrix analogue of the single-pattern one. With M(z) = (D(z) + (z-1)I) D(z)^(-1), N_r(z) = R^t(z) M(z)^(r-1) U(z), where U(z) = (I - M(z)) 1/(1-z) and R^t(z) = z^m w^t (I - M(z))/(1-z). Hence E N_n(W) = (n-m+1)P(W) and Var N_n(W) is exactly linear in n for n >= 2m-1. For an arbitrary finite pattern set, the probability generating function is a weighted path sum in the de Bruijn automaton: E u^{N_n(W)} = x^t(u) T(u)^(n-M) 1. The Perron root lambda(u) of T(u) yields mean n P(W) + O(1), variance n Lambda''(0) + O(1), a Gaussian law with O(1/sqrt n) error, and large deviations with rate a log w_a - log lambda(w_a). The local limit law needs the cycle-weight gcd psi_W to be 1. Forbidding a set W_0 deletes de Bruijn edges, and run-length constrained words have capacity -log rho, rho the least root of 1 - z^(l+1) - ... - z^(k+1)."
hypotheses = ["memoryless source with P(w_i) > 0 (all exact identities); the source assumes a non-degenerate memoryless source throughout sec. 7.3 (p. 350)", "Theorem 7.3.2/7.3.3: equal lengths and reduced (no pattern a factor of another); Theorem 7.3.5 onwards: arbitrary finite W, lengths may differ, forbidden set W_0 empty unless stated", "Lemma 7.3.6, Theorem 7.3.10: u > 0 real for Perron-Frobenius; primitivity psi_W = 1 for the strict domination and local limit"]
sources = [
  "appcw; appcw-ms; manuscript pp. 349-351; ch. 7, sec. 7.3 and 7.3.1; generalized pattern (W_0, W), (7.3.1), correlation set and polynomial, correlation matrix, Example 7.3.1, set language relations",
  "appcw; appcw-ms; manuscript pp. 352-355; ch. 7, sec. 7.3.1; Theorem 7.3.2 ((7.3.2)-(7.3.7)), Theorem 7.3.3 (i)-(iv) with proofs by determinant and eigenvalue methods ((7.3.8)-(7.3.9))",
  "appcw; appcw-ms; manuscript pp. 355-364; ch. 7, sec. 7.3.2; de Bruijn automaton (7.3.10), Figure 7.2, Example 7.3.4 and continuation, (7.3.11), Theorem 7.3.5 ((7.3.12)-(7.3.13)), primitivity, Lemma 7.3.6 (i)-(iv), (7.3.15)-(7.3.17), Theorems 7.3.7, 7.3.8, 7.3.9, 7.3.10",
  "appcw; appcw-ms; manuscript pp. 364-365; ch. 7, sec. 7.3.3; forbidden words (7.3.29), (l,k) sequences, (7.3.30)-(7.3.31), Shannon capacity, Example 7.3.11",
]
dependencies = ["library/constructions/occurrence-language-decomposition.md", "library/laws/pattern-occurrence-generating-functions.md"]
evidence = ["research/equations-and-constraints/appcw7-correlation-generating-functions/LOG.md", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.py", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.out"]
+++

# Occurrences of a set of patterns: correlation matrices and the de Bruijn automaton

Locators are `appcw-ms` manuscript pages; printed locators are unknown. Paraphrased in the header's notation.

## Reduced sets: matrix generating functions (Theorems 7.3.2, 7.3.3)

N_n(W) counts all occurrences of all patterns. The set relations of library/constructions/occurrence-language-decomposition.md translate, entry by entry, into (7.3.2)-(7.3.7): N_r(z) = R^t(z) M(z)^{r−1} U(z), and N(z,u) = R^t(z) u (I − uM(z))^{−1} U(z), where

- (I − M(z))^{−1} = S(z) + (z^m/(1 − z)) 1 w^t, equivalently M(z) = (D(z) + (z − 1)I) D(z)^{−1};
- U(z) = (I − M(z)) 1/(1 − z), R^t(z) = (z^m/(1 − z)) w^t (I − M(z)).

D(0) = S(0) = I, since distinct patterns of equal length have no full-length overlap. So D(z) is invertible as a power series and every formula is a well-defined power series. **Checked** for r = 1, 2, 3 against enumeration for {ab, ba}, {aa, bb}, {aab, aba}, {aba, bab} and {abb, bba, bab}, at p(a) = 1/2 and 1/3, n ≤ 12.

Theorem 7.3.3(i), with P(W) = Σ P(w_i) and Ṡ the derivative:

- E N_n(W) = (n − m + 1)P(W);
- Var N_n(W) = (n − m + 1)(P(W) + P(W)² − 2mP(W)² + 2w^t(S(1) − I)1) + m(m − 1)P(W)² − 2w^t Ṡ(1) 1.

**Checked** exactly for n ≥ 2m − 1 on the same panel. The source states no range of n for this formula. With K = 1 it reduces to the single-pattern c₁, c₂ (library/laws/pattern-occurrence-generating-functions.md). The two agree term by term, which is a consistency check on both. Parts (ii)-(iv) are source-stated: Poisson-like behaviour for r = O(1) from the least root ρ_W of det D(z); a local limit theorem; and large deviations through the root τ(t) of det(I − e^t M(e^τ)) = 0. The proof is sketched two ways: by determinants and by Perron-Frobenius eigenvalues of M(x), which is positive for real x.

**Correction (independently computed from the definition).** Example 7.3.1 (p. 351) takes A, C, G, T with probabilities 1/5, 3/10, 3/10, 1/5 and patterns w₁ = ATT, w₂ = TAT. It prints S(z) with off-diagonal entries 1 + z²/25 and 1 + z/5. By the definition of S_{w,u}, the off-diagonal entries have no constant term, because a constant term would need a full-length overlap of two distinct words. The matrix is S(z) = [[1, z²/25], [z/5, 1 + z²/25]]. With the printed constants, D(0) would be the all-ones matrix, which is singular, and (7.3.4) would not define a power series. check.py: definition PASS; printed form FAIL, as expected.

## Arbitrary finite sets: de Bruijn automaton (Theorem 7.3.5)

For any finite W, with lengths possibly different, let M = max|w| − 1 and run the de Bruijn automaton on A^M (construction in library/constructions/occurrence-language-decomposition.md). Let x(u)_b = P(b) u^{N_M(W,b)}. Then E u^{N_n(W)} = x^t(u) T(u)^{n−M} 1 for n ≥ M, and Σ_n N_n(u) zⁿ = b^t(u)(I − zT(u))^{−1} 1 with b^t = x^t T^{−M}, as printed in (7.3.12)-(7.3.13). **Checked** for W = {ab, aab, aba}, M ≤ n ≤ 12, in the form x^t T^{n−M} 1. **Caveat (observation):** T(u)^{−M} need not exist. For this W, T(1) is the de Bruijn transition matrix and has two equal rows (states aa and ba), so it is singular. Read (7.3.12) as x^t T^{n−M} 1 for n ≥ M.

Spectral facts (Lemma 7.3.6, source-stated with proof). For u > 0, T(u) is irreducible: every g-th power with g ≥ M is positive. It therefore has a simple dominant Perron root λ(u) > 0 with a positive eigenvector, both analytic near the positive axis. Λ(s) = log λ(e^s) is strictly increasing and strictly convex, by a Cauchy-Schwarz argument. |λ| on the circle |u| = x is maximal only at u = x when ψ_W = 1. When ψ_W = d > 1, the maximum is attained exactly at the d-th roots of unity times x, and the characteristic polynomial is a polynomial in u^d.

**Correction.** Lemma 7.3.6(ii) prints Λ(0) = 1. Since T(1) is stochastic (each row sums to Σ_a P(a) = 1), λ(1) = 1 and Λ(0) = 0, as the proof itself says on p. 360. check.py also confirms Λ′(0) = λ′(1) = P(W) exactly: with the stationary vector P(b), π^t T′(1) 1 = P(W), here 10/27 at p(a) = 1/3.

Consequences, all source-stated:

- Theorem 7.3.7: E N_n = nP(W) + O(1), Var N_n = nσ²(W) + O(1) with σ² = Λ″(0), and P(N_n = 0) = Cλ(0)ⁿ(1 + O(Aⁿ)).
- Theorem 7.3.8: a central limit theorem with O(1/√n) error, by quasi-powers.
- Theorem 7.3.9: large deviations with rate I(a) = a log ω_a − log λ(ω_a), where ω_a λ′(ω_a) = aλ(ω_a).
- Theorem 7.3.10: a local limit law and precise large deviations when ψ_W = 1.

The second matrix of p. 358, [[P(a), P(b)u⁴], [P(a)u², P(b)u³]], has cycle weights 0, 6 and 3, so ψ = 3. It shows that irreducibility does not give a lattice-free law.

**Correction (Example 7.3.4).** The printed T(u) misplaces three exponents. Rule (7.3.10) gives the exponents 2, 1, 1 for aa→ab, ab→ba, ba→ab; the printed matrix has 1, 2, 0. The cycle weights quoted on p. 358 are those of the printed matrix. Details and the corrected weights are in the construction record. ψ_W = 1 holds either way.

## Forbidden words and run-length constraints (sec. 7.3.3)

A forbidden set W_0 is handled by deleting every de Bruijn edge whose window contains a word of W_0 (7.3.29). The previous results carry over, but without explicit mean and variance (Exercise 7.3.4). For words whose 0-runs all lie in [l,k], D(z) = z^l + ⋯ + z^k gives T_{l,k}(z) = D(z)/(1 − zD(z)) = z^l(1 − z^{k+1−l})/(1 − z − z^{l+1} + z^{k+2}) (7.3.31). The capacity is C_{l,k} = −log ρ, ρ the least root of 1 − z^{l+1} − ⋯ − z^{k+1}. **Checked:** the series agrees with direct counts for (l,k) ∈ {(1,3), (0,2), (2,4), (1,1)}, n ≤ 12. See the construction record for the inconsistency between (7.3.1) and this count.

**Correction (Example 7.3.11, independently computed; computational evidence).** For (l,k) = (1,3), the denominator 1 − z² − z³ − z⁴ = −(z + 1)(z − ρ₀)(z − ρ₁)(z − ρ̄₁) has ρ₀ = 0.6823278… and |ρ₁| = 1.2106…, as printed. The source's own residue expressions evaluate to [zⁿ]T_{1,3} = 0.532705…·(1.465571…)ⁿ + (1/3)(−1)^{n+1} + O(0.826ⁿ). The printed constants 0.594 and 0.189 do not match. Against the exact counts at n = 40, 41, the printed approximation is about 10% off. The remainder decays like |ρ₁|^{−n} ≈ 0.826ⁿ, not 0.68ⁿ as printed. check.py computes the exact integer counts to n = 199. Past the two leading terms, the residual shrinks from 2.4·10⁻⁶ (n = 60-65) to 1.2·10⁻¹⁴ (n = 160-165), a factor matching 0.826¹⁰⁰.
