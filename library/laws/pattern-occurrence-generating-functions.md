+++
id = "law.pattern-occurrence-generating-functions"
kind = "law"
notation = "memoryless source: letter a has probability p_a, P(x) = product of letter probabilities; S(z) = sum_{k in P(w)} P(w_{k+1..m}) z^{m-k} (autocorrelation polynomial); D(z) = (1-z)S(z) + z^m P(w); N_n = N_n(w) number of (possibly overlapping) occurrences in a random text of length n; N_r(z) = sum_n P(N_n = r) z^n; N(z,u) = sum_{r>=1} N_r(z) u^r; T_w waiting time; D_n typical suffix-trie depth"
standing = "source-stated (Theorem 7.2.7-7.2.12, Lemma 7.2.6, Lemma 7.2.10, (7.2.46), Lemma 7.6.1, Theorem 7.6.2, Lemma 7.6.3); computational-evidence (all exact memoryless identities below, every binary pattern of length <= 4 plus aabaa and ababa, two sources, all texts of length <= 12, exact rational arithmetic); independently-proved (variance formula holds from n >= 2m-2; corrected forms of three displays, with the argument given)"
statement = "For a memoryless source, the number of occurrences of a fixed pattern w has a rational bivariate generating function whose only data are P(w) and the autocorrelation polynomial S(z): N_0(z) = S(z)/D(z) and N_r(z) = z^m P(w) (D(z)+z-1)^(r-1) / D(z)^(r+1). Hence E N_n = (n-m+1)P(w) for n >= m-1, and Var N_n = n c1 + c2 exactly for n >= 2m-2, with c1 = P(w)(2S(1)-1-(2m-1)P(w)) and c2 = P(w)((m-1)(3m-1)P(w)-(m-1)(2S(1)-1)-2S'(1)). The expected waiting time is S(1)/P(w), the sum of 1/P(prefix) over border prefixes. Asymptotically (source-stated) N_n is Gaussian with local limit and precise large deviations, and P(N_n = r) for fixed r is governed by the smallest root of D, which lies outside the unit disc."
hypotheses = ["exact identities: memoryless source over a finite alphabet with every letter probability in (0,1) for at least one letter (appcw-ms p. 332); pattern fixed as n grows", "Markov-source versions (order one, ergodic and aperiodic) are source-stated only, with the extra term F(z) of (7.2.13); not checked here", "asymptotic laws: source-stated under the hypotheses of Theorem 7.2.8 (n P(w) -> infinity) and, for the local limit, all transition probabilities positive"]
sources = [
  "appcw; appcw-ms; manuscript pp. 332-335; ch. 7, sec. 7.1; memoryless (B), Markov (M) and dynamic (DS) sources, Example 7.1.1, generating operators (7.1.1)-(7.1.3)",
  "appcw; appcw-ms; manuscript pp. 335-341; ch. 7, secs. 7.2-7.2.2; N_n(w), waiting times, duality (7.2.2)-(7.2.3), Example 7.2.1, F(z) (7.2.13), Lemma 7.2.6 ((7.2.14)-(7.2.16)), Theorem 7.2.7 ((7.2.17)-(7.2.24))",
  "appcw; appcw-ms; manuscript pp. 341-348; ch. 7, sec. 7.2.3; Theorem 7.2.8 ((7.2.25)-(7.2.28)), memoryless variance (7.2.30), Theorem 7.2.9, Lemma 7.2.10, Theorem 7.2.11 ((7.2.36)-(7.2.37)), Theorem 7.2.12 ((7.2.42)-(7.2.44)), Example 7.2.13 and Table 7.1",
  "appcw; appcw-ms; manuscript pp. 348-349; ch. 7, sec. 7.2.4; duality for T(u,z), E(T_w), (7.2.46)",
  "appcw; appcw-ms; manuscript pp. 383-393; ch. 7, sec. 7.6; typical depth D_n, (7.6.1), Lemma 7.6.1 ((7.6.2)), Theorem 7.6.2, Lemma 7.6.3, Lemmas 7.6.4-7.6.11 (recorded as pointers)",
  "appcw; appcw-ms; manuscript pp. 394-398; ch. 7, Problems and Notes (pointers only)",
]
dependencies = ["library/constructions/occurrence-language-decomposition.md", "library/structures/period-set/period-set.md", "library/laws/reduced-pattern-set-occurrences.md"]
evidence = ["research/equations-and-constraints/appcw7-correlation-generating-functions/LOG.md", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.py", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.out"]
+++

# Occurrence counts of a pattern: generating functions, moments, limit laws

Locators are `appcw-ms` manuscript pages; printed locators are unknown. Paraphrased; notation is in the header. Section 7.2 of the source works for Markov sources of order one. Every exact identity is recorded here for memoryless sources, where the extra term F(z) of (7.2.13) vanishes, and that is the case checked.

## From languages to generating functions (Lemma 7.2.6, Theorem 7.2.7)

Weight a word by P(x) z^{|x|}, and condition the languages M, U on a preceding w. The relations of library/constructions/occurrence-language-decomposition.md then become, for memoryless sources, 1/(1 − M_w(z)) = S(z) + z^m P(w)/(1 − z), U_w(z) = (M_w(z) − 1)/(z − 1) and R(z) = z^m P(w) U_w(z). Solving:

- M_w(z) = 1 + (z − 1)/D(z), U_w(z) = 1/D(z), R(z) = z^m P(w)/D(z), with D(z) = (1 − z)S(z) + z^m P(w) (7.2.21)-(7.2.24);
- N_0(z) = S(z)/D(z) (7.2.18); N_r(z) = R(z) M_w(z)^{r−1} U_w(z) = z^m P(w)(D(z) + z − 1)^{r−1}/D(z)^{r+1} (7.2.19), (7.2.34); N(z,u) = R(z) u U_w(z)/(1 − u M_w(z)) (7.2.20).

**Checked:** N_0 and N_r for r = 1, …, 4 against exhaustive enumeration, coefficient by coefficient. The panel is every binary pattern of length ≤ 4 plus aabaa and ababa, at p(a) = 1/2 and 1/3, for n ≤ 12 (`check.py`, `check.out`). For Example 7.2.1 (w = aba, unbiased binary), S(z) = 1 + z²/4.

The autocorrelation polynomial is the only place the pattern's internal structure enters. Two patterns with the same length, the same probability and the same S(z) have identically distributed occurrence counts at every n. In the uniform model, S(z) depends only on the period set, so the period-set classification (library/structures/period-set/period-set.md) classifies occurrence-count laws for uniform texts.

## Moments (Theorem 7.2.8, (7.2.30))

E N_n = (n − m + 1)P(w), for n ≥ m in the source and in fact for n ≥ m − 1. In the memoryless case Var N_n = n c₁ + c₂, with c₁ and c₂ as in the header. The source asserts it "for n ≥ 2m − 1".

**Sharpening (independently proved; computational evidence agrees).** The formula already holds at n = 2m − 2. Proof: E[N_n(N_n − 1)] = [zⁿ] Φ(z)/(1 − z)³, with Φ(z) = 2z^m P(w)(D(z) + z − 1). D has degree ≤ m, so Φ has degree ≤ 2m. Write Φ = Φ(1) + (z−1)Φ′(1) + (z−1)²Φ″(1)/2 + (z−1)³f(z) with deg f ≤ 2m − 3. Then [zⁿ]Φ/(1−z)³ differs from the polynomial expression in n only by −[zⁿ]f(z), which vanishes for n ≥ 2m − 2. The mean formula holds from n ≥ m − 1 ≤ 2m − 2. In the panel, the formula fails at n = 2m − 3 for every pattern with m ≥ 2 (check.out, "least n" notes). The source's remark (p. 342) that Φ has degree 2m − 2 is not right as stated: Φ has degree up to 2m, and it is f that has degree ≤ 2m − 3.

Markov case (source-stated, not checked): Var N_n = n c₁ + c₂ + O(R^{−n}) for some R > 1, with corrections through E₁ = [(P − Π)Z]_{w_m,w_1}/µ_{w_1} and E₂ = [(P² − Π)Z²]_{w_m,w_1}/µ_{w_1}, where Z = (I − (P − Π))^{−1} is the fundamental matrix ((7.2.26)-(7.2.28)).

## Waiting time and duality (p. 349)

{T_j ≤ n} = {N_n ≥ j}, hence E T_w = Σ_n P(N_n = 0) = N_0(1) = S(1)/P(w) = Σ_{k∈P(w)} 1/P(w_1⋯w_k) (7.2.46). For example E T_{aa} = 6 and E T_{ab} = 4 in a fair coin, because aa overlaps itself and ab does not.

**Corrections (computational evidence; arguments given).**
1. The p. 349 display "N_0(z) = z^m S(z)/((1 − z)S(z) + z^m P(w))" has a spurious factor z^m. The generating function is S(z)/D(z), as in (7.2.18): at n = 0, P(N_0 = 0) = 1, while the display's coefficient is 0. The value at z = 1, and so (7.2.46), is unaffected. check.py: (7.2.18) PASS; the display FAIL, as expected.
2. The duality (1 − u)T(u,z) + u(1 − z)N(z,u) = 1 holds when N(z,u) includes the r = 0 term N_0(z), i.e. N(z,u) = Σ_n E(u^{N_n}) zⁿ. With N(z,u) = Σ_{r≥1} as defined on p. 336, it is off by u(1 − z)N_0(z). Proof: (1 − u)Σ_j u^j P(N_n ≥ j) = 1 − u E u^{N_n}, then difference in n. Both readings were checked: the full version PASS, the r ≥ 1 version FAIL.

## Asymptotic laws (source-stated; not verified here)

- **Lemma 7.2.10:** D(z) has at least one root, and all roots have modulus > 1. Argument: z = 1 is a simple pole of 1/(1 − M_w), and the coefficients are nonnegative.
- **Theorem 7.2.9 (r = O(1)):** P(N_n = r) = Σ_{j=1}^{r+1} (−1)^j a_j binom(n, j−1) ρ_w^{−(n+j)} + O(ρ′^{−n}), where ρ_w is the root of D of least modulus (real, > 1, assumed simple) and a_{r+1} = ρ_w^m P(w)(ρ_w − 1)^{r−1}/D′(ρ_w)^{r+1}. Sign and index conventions as printed (7.2.31)-(7.2.33).
- **Theorem 7.2.11:** a central limit theorem with O(1/√n) error, and a local limit theorem when all transition probabilities are positive. The proof is a quasi-power: N_n(e^t) = C(t) e^{−(n+1−m)ρ(t)} + O(R^{−n}), where ρ(t) solves 1 − e^t M_w(e^ρ) = 0 (7.2.39)-(7.2.40).
- **Theorem 7.2.12 (large deviations):** P(N_n = (1+δ)E N_n) ∼ e^{−(n−m+1)I(a)+θ_a}/(σ_a √(2π(n−m+1))), with I(a) = aω_a + ρ(ω_a), where −ρ′(ω_a) = a and −ρ″(ω_a) = σ_a². The proof is by a shift of the mean. Example 7.2.13 and Table 7.1 contrast Z-scores with large-deviation p-values for 9-mers in an A. thaliana fragment. These are empirical figures from the source and are not reproduced.

## Self-repetitive matching: typical suffix-trie depth (sec. 7.6)

D_n(i) is the largest k such that the length-k factor at position i occurs at least twice in the text. D_n is D_n(i) at a uniform random position. The source reduces D_n to the exact-matching generating functions. Lemma 7.6.1: Σ_n n E(u^{D_n}) zⁿ = ((1−u)/u) Σ_{w∈A*} u^{|w|} z^{|w|} P(w)/D_w(z)² (7.6.2). Theorem 7.6.2 (source-stated): for a biased memoryless source, E D_n = (1/h) log n + γ/h + h₂/(2h²) + P₁(log n) + O(n^{−ε}), Var D_n = ((h₂ − h²)/h³) log n + O(1), and D_n is asymptotically normal, where h is the entropy and h₂ = Σ p_i log² p_i. For the unbiased source, Var D_n = π²/(6 log² V) + 1/12 + P₂(log n) + O(n^{−ε}), with no limit law but a Gumbel-type approximation. The proof compares D_n with the depth in a trie of n independent strings (Lemma 7.6.3) through Lemmas 7.6.4-7.6.11 (analytic continuation, Mellin transform), recorded here as pointers only.

**Correction (computational evidence; argument given).** The derivation on p. 384 writes P(D_n ≥ k) = 1 − (1/n)Σ_{|w|=k} P(N_n(w) = 1). The step uses Σ_w Σ_{r≥2} r P(N_n(w) = r) = Σ_w (E N_n(w) − P(N_n(w) = 1)), and it replaces E N_n(w) by nP(w), whereas E N_n(w) = (n − k + 1)P(w). The exact identity is P(D_n ≥ k) = ((n − k + 1) − Σ_{|w|=k} P(N_n(w) = 1))/n. It was checked exhaustively for n ≤ 10, both sources (PASS). The printed form fails for k ≥ 2 (FAIL, as expected). The discrepancy is (k − 1)/n. Summed over the k ≲ log n that matter, it changes E D_n by O(log² n / n). On this argument the asymptotic statements of Theorem 7.6.2 are unaffected, but that is not checked here.
