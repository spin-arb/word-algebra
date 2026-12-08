+++
id = "law.appcw7-generating-operators-and-suffix-depth"
kind = "law"
notation = "source: stationary order-1 Markov chain on a finite alphabet (memoryless when every row equals the stationary law pi); P(x) the stationary probability of the word x; G the transition operator, P the projection on pi, N = G - P. Generalized pattern W = (W_1, ..., W_d), each W_j a finite set of nonempty words; Omega_n(W) the number of occurrences of W as a generalized subsequence of a random text of length n; P(W) = prod_j P(W_j); T(W) = sum_j sum_{w in W_j} |w| P(w)/P(W_j); c(B,C), m(B,C) as below. For one word w of length k: periods 1 <= i < k; S_w(z) = 1 + sum_{periods i} P(last i letters of w) z^i; D_w(z) = (1-z) S_w(z) + z^k P(w). D_n = typical suffix-trie depth (largest k such that the factor of length k at a uniformly chosen position occurs at least twice); D^T_n = typical depth in the trie of n independent infinite texts (longest common prefix with another text); h = -sum p_a ln p_a, h2 = sum p_a ln^2 p_a."
standing = "source-stated (Theorem 7.5.1, (7.5.1)-(7.5.16), Lemmas 7.6.3-7.6.11, Theorem 7.6.2, Problems and Notes of ch. 7); computational-evidence (Theorem 7.5.1(i) on 9 frozen and 60 random patterns, memoryless exact and Markov to 1e-12; the repaired variance coefficient on the same; (7.6.7) exhaustively; the Lemma 7.6.4 constants for k <= 14; the repaired Lemma 7.6.6 identity on 8 188 words; Lemma 7.6.3 exactly; the Lemma 7.6.7 expansions; the repaired constant of (7.6.3) to 6 digits); independently-proved (operator identities for finite Markov sources, (7.6.7), the repaired Lemma 7.6.6 identity, Problem 7.6.3 for real u > 0, the Lemma 7.6.7 first-order expansions)"
statement = "Generalized subsequence counts: E Omega_n = C(n+d,d) P(W) + C(n+d-1,d-1) P(W) (C(W) - T(W)) + O(n^{d-2}), with C(W) = sum_i c(W_{i-1}, W_i) and P(B)P(C) c(B,C) = sum_{k>=0} (P(B A^k C) - P(B)P(C)); Var Omega_n = sigma^2 n^{2d-1}(1 + O(1/n)) with sigma^2 = P(W)^2 [(d - 2T(W))/(d!(d-1)!) + m(W)/(2d-1)!], m(W) = sum_{i,j} C(i+j-2,i-1) C(2d-i-j,d-i) m(W_i,W_j), provided the overlap term of m(B,C) sums P(union word) over every consistent relative placement of x in B and y in C whose intervals meet (both orders, containment included), not over the set B-overlap-C as printed. Self-repetitive matching: a random word of length k over a memoryless source has period i with probability (sum p_a^{q+1})^r (sum p_a^q)^{i-r}, q = floor(k/i), r = k - qi; if i is the least period of w = u^q v then S_w(z) = sum_{m<q-1} (P(u)z^i)^m + (P(u)z^i)^{q-1} S_{uv}(z) (printed with q in place of q-1); and E D_n = ln(n)/h + gamma/h + h2/(2h^2) - 1 + oscillation + o(1) for the depth as defined (printed constant gamma/h + h2/h^2)."
hypotheses = ["sec. 7.5: the source states Theorem 7.5.1 for decomposable dynamic sources with stationary density and nondense languages (p. 381); checked here only for memoryless and one two-state stationary Markov source, with finite languages", "variance: the source proves only part (i) and leaves (ii) as Exercise 7.5.3 (p. 382); the repaired overlap term is computational evidence, not a proof", "sec. 7.6: memoryless source on a finite alphabet (p. 383); Theorem 7.6.2(i) needs a biased source, (ii) the uniform one", "D_n and D^T_n as defined on pp. 383 and 386 (longest repeated prefix length, not node depth plus one)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 377-378; ch. 7, sec. 7.5; generalized pattern, occurrences as disjoint intervals, (7.5.1)-(7.5.2)",
  "appcw; appcw-ms; manuscript pp. 378-381; ch. 7, sec. 7.5.1; generating operators B(z), (7.5.3)-(7.5.13), correlation coefficients (7.5.14)-(7.5.16)",
  "appcw; appcw-ms; manuscript pp. 381-383; ch. 7, sec. 7.5.2; Theorem 7.5.1, (7.5.17)-(7.5.21), proof of part (i)",
  "appcw; appcw-ms; manuscript pp. 385-386; ch. 7, sec. 7.6.1; Theorem 7.6.2 ((7.6.3), (7.6.4)), rendered p. 385 read visually",
  "appcw; appcw-ms; manuscript pp. 386-394; ch. 7, sec. 7.6.2; Lemma 7.6.3, (7.6.5), Lemma 7.6.4 ((7.6.6), (7.6.7)), Lemmas 7.6.5-7.6.11, (7.6.8)-(7.6.10)",
  "appcw; appcw-ms; manuscript pp. 394-397; ch. 7, Problems 7.2.1-7.6.3 and Notes",
]
dependencies = ["library/laws/appcw7-generating-operator-calculus.md", "library/realisations/appcw7-markov-generating-operators.md", "library/laws/pattern-occurrence-generating-functions.md", "library/laws/subsequence-occurrence-moments.md", "library/structures/period-set/period-set.md", "library/structures/suffix-index-structures.md"]
evidence = ["research/word-structures/appcw7-operators-suffix-depth/LOG.md", "research/word-structures/appcw7-operators-suffix-depth/findings.tsv", "research/word-structures/appcw7-operators-suffix-depth/runs/"]
+++

# Generalized subsequence counts and the depth of a random suffix trie (second reading)

Locators are `appcw-ms` manuscript pages; printed locators are unknown. Statements are paraphrased in the notation of the header.

**Relation to the first reading.** This is an independent second reading of pp. 377-397. It was made concurrently with law.appcw7-generating-operator-calculus (library/laws/appcw7-generating-operator-calculus.md, merged first as #106), without seeing it. That record stays the primary account of sec. 7.5 and of the sec. 7.6 reduction. Where the two readings meet, they agree:
- the mean of Theorem 7.5.1(i);
- the need to count strict containment in the overlap term of 7.5.1(ii). The "placements" reading here is that record's R4, and the "ordered" reading is its R2.
- (7.6.7), Lemma 7.6.3, the Lemma 7.6.4 constants and the Lemma 7.6.7 expansions.

This record adds the following, all new relative to the first reading:
- the Lemma 7.6.6 identity defect (sec. 2);
- the constant of (7.6.3) (sec. 3);
- proofs of (7.6.7) and of Problem 7.6.3 for real u;
- a seeded random panel for the variance repair.

The first reading's corrections are not repeated here: the window count on p. 384, the sign of κ in Lemma 7.6.11 and (7.6.10), and the p. 378 eigenvalue remark. Throughout, κ(u) denotes the real root of u Σ p_a^{1−κ} = 1, as there.

## 1. Generalized subsequences (sec. 7.5)

**The object (pp. 377-378).** A generalized pattern is a tuple W = (W_1, …, W_d) of languages. It occurs in a text X when X = u_0 w_1 u_1 ⋯ w_d u_d with w_j ∈ W_j. An occurrence is the tuple of the d intervals that carry w_1, …, w_d; the gaps u_j may be empty. Ω_n counts occurrences, so the language behind it is A*W_1A*⋯W_dA* (7.5.1). The source notes that this contains the earlier sections as special cases: d = 1 is string matching (sec. 7.2), d = 1 with a set is generalized string matching (sec. 7.3), and singleton letters W_j = {a_j} give hidden patterns (sec. 7.4).

**Generating operators (pp. 378-380).** A word w acts on densities by G_w[f] = |h_w′| f∘h_w. Concatenation composes the operators in reverse order, and ∫G_w[f] = P(w)∫f (7.1.2)-(7.1.3). A language B has B(z) = Σ_{w∈B} z^{|w|} G_w, and integrating B(z)[f] gives the ordinary generating function (7.5.3). For a decomposable source the alphabet operator splits as G = λP + N with P idempotent, PN = NP = 0 and so G^i = λ^i P + N^i (7.5.5)-(7.5.8). For a probability source λ = 1, and the resolvent splits as (I − zG)⁻¹ = P/(1 − z) + R(z) with R(z) = Σ_k z^k(G^k − P), analytic past z = 1 (7.5.9)-(7.5.10). The further identities are Nφ = 0, P[g] = φ∫g, ∫P[g] = ∫g, ∫N[g] = 0, and ∫P∘B∘P[g] = P(B)∫g for nondense B (7.5.11)-(7.5.13).

*For a finite Markov source (ours, independently proved).* G is the transition matrix acting on row vectors, P = 1·πᵀ and N = G − P. Then P² = P and PN = NP = 0, because π is a left and 1 a right eigenvector for eigenvalue 1. All of (7.5.5)-(7.5.12) follow by expanding powers. These are Problems 7.5.1-7.5.2 in this case. Checked exactly for one rational two-state chain (runs/check_gsub.out, H3).

**Correlation coefficients (pp. 380-381).** Write P(B)P(C) c(B, C) = Σ_{k≥0} [P(B A^k C) − P(B)P(C)] for "B then C after a gap of k letters" (7.5.14). For a Markov source this is a closed form: P(B)P(C)c(B,C) = Σ_{b∈B, c∈C} P(b) K[last(b), first(c)] P(c)/π(first(c)), with K = Σ_{k≥0}(G^{k+1} − P) = Z − I and Z = (I − G + P)⁻¹ the fundamental matrix. Checked against the truncated series to 15 digits. For a memoryless source every c vanishes. The derivation printed under (7.5.14) ends with P(B × A^k × B) where P(B × A^k × C) is meant (p. 380). The total coefficient is m(B, C) = c(B, C) + c(C, B) + d(B, C), where the source defines d(B, C) = P(B ↑ C)/(P(B)P(C)) and B ↑ C is "the set of words obtained by overlapping" (bu, uc) ∈ (B × C) ∪ (C × B) with u nonempty (7.5.15)-(7.5.16).

**Theorem 7.5.1 (pp. 381-382).** For a decomposable source started from its stationary density, and a nondense generalized pattern:

- (i) E Ω_n = C(n+d, d) P(W) + C(n+d−1, d−1) P(W)[C(W) − T(W)] + O(n^{d−2}). Here T(W) is the average total length (7.5.17) and C(W) = Σ_{i=2}^{d} c(W_{i−1}, W_i).
- (ii) Var Ω_n = σ² n^{2d−1}(1 + O(1/n)) with σ² = P(W)²[(d − 2T(W))/(d!(d−1)!) + m(W)/(2d−1)!] and m(W) = Σ_{1≤i,j≤d} C(i+j−2, i−1) C(2d−i−j, d−i) m(W_i, W_j) (7.5.18).

The source proves (i) by expanding (7.5.19) around z = 1 and leaves (ii) as Exercise 7.5.3. Its proof writes "pole of order r + 1" and L_r for what are d + 1 and L_d.

*Mean (computational evidence).* For a memoryless source, E Ω_n is exactly a polynomial in n once n exceeds the total maximal length. The reason is that each choice (w_1, …, w_d) contributes C(n − Σ|w_j| + d, d) Π P(w_j). Its two top coefficients equal those of (i) exactly, with C = 0. For the stationary Markov source with rows (2/3, 1/3) and (1/4, 3/4), the top two coefficients, extracted from exact moments at n ≈ 115-120, agree with (i) to 1e-12, and c ≠ 0 in every case. Both agreements hold on all 9 frozen patterns, including d = 3, sets of mixed lengths and a self-overlapping pair, and on 60 seeded random patterns (runs/check_gsub.out, runs/check_gsub_random.out). Exact moments come from a transfer recursion over pairs of paths of the occurrence automaton, cross-checked against text enumeration for n ≤ 9.

*Variance: the overlap term needs a repair (computational evidence).* Under the printed set reading of B ↑ C, the leading coefficient fails as soon as one pair of words overlaps in two ways. The smallest failure is d = 1, W_1 = {aa}. For uniform letters the true coefficient is 5/16, while the printed set reading gives 3/16. The failure persists when each overlap triple (b, u, c) is counted once instead of each word. What works is the following:

> d(B, C) · P(B)P(C) = Σ over x ∈ B, y ∈ C and every relative shift at which the intervals of x and y meet and agree letter for letter, of the probability of the union word.

So x starting first, y starting first and the coincident placement are counted separately, and so is one word lying strictly inside the other. With this term, σ² matches the exact n^{2d−1} coefficient on all 27 frozen pattern-source cases and all 120 random ones. Counting only the prefix-suffix overlaps in both orders (dropping strict containment) fixes every case except containment. For W = ({aba}, {b}) it gives 5/768 against the true 7/768 under uniform letters. This is the natural repair: in Σ_{I,J} Cov(Z_I, Z_J), the pairs whose i-th and j-th intervals meet contribute at order n^{2d−1}, one term for each placement. The binomial weights and the d − 2T(W) term are as printed. No proof of (ii) is claimed here.

## 2. Self-repetitive pattern matching (sec. 7.6)

The section studies D_n, the typical depth of a suffix in the (compact) suffix trie of one random memoryless text. Its main tool is D^T_n, the typical depth in a trie of n independent texts (pp. 383-386). Lemma 7.6.1 and the identity P(D_n ≥ k) = 1 − (1/n)Σ N′_{n,w}(0) were recorded by law.pattern-occurrence-generating-functions. The window-count correction is in law.appcw7-generating-operator-calculus.

**Lemma 7.6.3 (p. 386).** P(D^T_n(i) < k) = Σ_{|w|=k} P(w)(1 − P(w))^{n−1}. Hence D^T_n(u) = ((1 − u)/u) Σ_w u^{|w|} P(w)(1 − P(w))^{n−1} and D^T(z, u) = ((1 − u)/u) Σ_w u^{|w|} zP(w)/(1 − z + P(w)z)². *Checked* exactly by enumerating n truncated texts, for n ≤ 4 and k ≤ 4 with p_a = 1/3.

**Period probabilities, (7.6.7) (p. 387; Problem 7.6.2).** For a random word of length k, the probability that i (1 ≤ i < k) is a period is (Σ_a p_a^{q+1})^r (Σ_a p_a^q)^{i−r}, with q = ⌊k/i⌋ and r = k − qi. *Proof (ours).* Period i splits the positions into i residue classes mod i, r of size q + 1 and i − r of size q. Each class must be constant, and classes are independent. Consequently the probability is at most p^{k−i}, p = max p_a: a class of size s has probability Σ p_a^s ≤ p^{s−1}, and summing s − 1 over the i classes gives k − i. *Checked* exhaustively for k ≤ 12 at three binary laws and for k ≤ 8 at a ternary law: 226 (k, i) pairs, no mismatch.

**Lemma 7.6.4 (p. 387).** There are δ < 1, θ > 0 and ρ > 1 with ρδ < 1 such that, with probability at least 1 − θδ^k, a random word of length k has |S_w(ρ) − 1| ≤ (ρδ)^k θ (7.6.6). The proof takes δ = √p and θ = 1/(1 − p). It passes through P(least period ≤ k/2) ≤ p^{k/2}/(1 − p); the intermediate sum is garbled in the extraction (unknown). *Checked:* the bound P(least period ≤ k/2) ≤ p^{k/2}/(1 − p) and (7.6.6) with the proof's δ and θ, at ρ = 1 and at ρ = (1 + p^{−1/2})/2, hold for every k ≤ 14 at p_a ∈ {1/2, 1/3, 1/5}. The tightest case is k = 14 uniform, 0.01416 against 0.015625. Lemma 7.6.5 (analytic continuation of D(z, u) to |u| < 1/δ) uses (7.6.8), a weighted mean bound, and is recorded as a pointer.

**Lemma 7.6.6 (pp. 388-389), repaired.** The proof writes w = u^q v, with |u| = i and q = ⌊k/i⌋, and uses S_w(z) = (1 − x^q)/(1 − x) + x^q S_{uv}(z), where x = P(u)z^i. As printed, this fails for every binary word of length 2 to 12, starting with aa. It also fails when i is read as the source's max(P(w) − {k}), a border length. The correct identity, with i the least period, is

> S_w(z) = (1 − x^{q−1})/(1 − x) + x^{q−1} S_{uv}(z), x = P(u) z^i,

which holds for all 8 188 binary words of length 2 to 12 at p_a = 1/3. *Proof (ours).* w = u^{q−1}(uv), and uv is both a prefix and, by periodicity, a suffix of w. So the borders of w no longer than |uv| are exactly the borders of uv, which gives the periods ≥ (q − 1)i, shifted by (q − 1)i. A period j < (q − 1)i satisfies j + i < k, so by Fine-Wilf gcd(i, j) is a period, and j is a multiple of i because i is least. In the memoryless model the last mi letters of w have probability P(u)^m. The lemma's conclusion (|S_w(z)| ≥ α > 0 on |z| ≤ ρ′ for |w| ≥ K) is source-stated.

**Lemma 7.6.7 (p. 389).** For |w| ≥ K′, D_w has exactly one root A_w in |z| ≤ ρ′, by Rouché against (1 − z)S_w(z). Writing C_w = D_w′(A_w) and E_w = D_w″(A_w):

- A_w = 1 + P(w)/S_w(1) + O(P(w)²);
- C_w = −S_w(1) + (k − 2S_w′(1)/S_w(1))P(w) + O(P(w)²);
- E_w = −2S_w′(1) + (k(k−1) − 3S_w″(1)/S_w(1))P(w) + O(P(w)²).

The prose calls the second derivative D_w, the display E_w. *Proof of the expansions (ours).* Treat P(w) as a parameter ε in (1 − z)S(z) + εz^k. Then z = 1 + ε/S(1) + O(ε²), and substituting into D′ and D″ gives the three lines. *Checked* numerically for all binary words with 2 ≤ k ≤ 14 at p_a = 1/3: every error is at most 0.94 P(w)² k³. At ρ′ = 1.2 (pρ′ = 0.8), every such word with k ≥ 5 has exactly one root of D_w in the disc, and 8 words with k ≤ 4 do not.

**Lemmas 7.6.8-7.6.11 (pp. 390-393): pointers.** Q_n(u) = (u/(1 − u))(D_n(u) − D^T_n(u)) has the residue expansion of Lemma 7.6.8 (the printed |W| is |w|) and is (1 − u)O(n^{−ε}) uniformly on |u| ≤ β (Lemma 7.6.9, by a Mellin transform whose analyticity strip is Lemma 7.6.10). Lemma 7.6.11 then gives D^T_n(u) ≈ (1 − u)Γ(κ)n^{±κ(u)}/h(u) with the expansion (7.6.10) of κ(e^t). For the sign slips in both, see law.appcw7-generating-operator-calculus. The source attributes the lemma to Jacquet and Régnier (1986) and Theorem 7.6.2 to Jacquet and Szpankowski (1994) (Notes, p. 397). None of these were checked line by line.

**Problem 7.6.3 (p. 395), for real u > 0 (ours, proved).** If u Σ p_a^{1−s} = 1 then 1 ≤ u Σ p_a^{1−Re s}. The map x ↦ Σ p_a^{1−x} is increasing, so Re s ≥ κ(u). Newton searches from 9 600 complex starts, at 4 values of u and two laws, found no root left of κ (runs/check_kappa.out). For complex u the claim needs a definition of κ(u), which the problem does not give (unknown).

## 3. Theorem 7.6.2: the constant in E D_n is misprinted (computational evidence)

As rendered (p. 385), the theorem states E D_n = (1/h) ln n + γ/h + h2/h² + P₁(ln n) + O(n^{−ε}) for a biased source, with Var D_n = ((h2 − h²)/h³) ln n + O(1). For the uniform source it gives Var D_n = π²/(6 ln² V) + 1/12 + P₂ + O(n^{−ε}). The asymptotic normality is printed as "(D_n − E D_n)/Var(D_n)", without the square root. The displayed limit has it.

The exact law of Lemma 7.6.3 gives E D^T_n and Var D^T_n to double precision for n up to 10⁷ (runs/check_depth.out):

| source | E D^T_n − ln(n)/h at n = 10⁷ | printed γ/h + h2/h² | γ/h + h2/(2h²) | γ/h + h2/(2h²) − 1 |
|---|---|---|---|---|
| p_a = 1/3 | 0.5386012 | 2.1704 | 1.5386 | 0.5386010 |
| p_a = 1/2 | 0.3327471 | 1.8327 | 1.3327 | 0.3327461 |

For p_a = 1/3, ln 3/ln(3/2) is irrational, so the oscillation vanishes. The value is stable to 10⁻⁶ from n = 10⁵ on. The printed constant is wrong. The correct one, for the depth as the source defines it (a longest repeated length, i.e. leaf depth minus one), is γ/h + h2/(2h²) − 1. The form γ/h + h2/(2h²) is what one gets for depth counted as lcp + 1. The suffix trie itself agrees: a Monte Carlo estimate over 20 random texts of length 10⁵ at p_a = 1/3 gives E D_n − ln(n)/h = 0.528 ± 0.007. That is 1.5 standard errors from the repaired value, 136 from γ/h + h2/(2h²) and 221 from the printed constant. The variances agree with the source. Var D^T_n increases by 0.414014 per unit of ln n between 10⁶ and 10⁷, against (h2 − h²)/h³ = 0.414013. The uniform variance at n = 10⁵ to 10⁷ is 3.50704 ± 10⁻⁵, against π²/(6 ln² 2) + 1/12 = 3.507048.

## 4. Problems and Notes (pp. 394-397)

The problems are pointers only, with these cross-references:

- 7.2.1-7.2.5: sec. 7.2, recorded in law.pattern-occurrence-generating-functions.
- 7.3.1-7.3.6: generalized string matching and (ℓ, k) sequences, recorded in law.reduced-pattern-set-occurrences.
- 7.4.1-7.4.7: hidden patterns, recorded in law.subsequence-occurrence-moments. 7.4.6 (a set of subsequence patterns) and 7.4.7 (windowed subsequences, Gwadera, Atallah and Szpankowski 2003) are open-ended.
- 7.5.1-7.5.2: proved above for finite Markov sources.
- 7.5.3: only the repaired formula is evidenced.
- 7.5.4 (CLT and large deviations): not addressed.
- 7.6.1 (Markov sources): not addressed.
- 7.6.2: proved above for memoryless sources.
- 7.6.3: proved above for real u.

The Notes attribute the sections as follows:

- Sec. 7.2 follows Guibas and Odlyzko (1981) and Régnier and Szpankowski (1998a).
- Sec. 7.3 builds on Bender and Kochman (1993).
- Sec. 7.4 follows Flajolet, Guivarc'h, Szpankowski and Vallée (2001), with Janson's U-statistics treatment as an alternative.
- Sec. 7.5 follows Bourdon and Vallée (2002), with the operator method from Vallée (2001).
- Sec. 7.6 follows Jacquet and Szpankowski (1994), with a simplified proof. Lemma 7.6.1's proof is new in the book.

None of these papers were consulted here, so whether the misprints above are inherited is unknown.

## Use elsewhere

- The repaired d(B, C) is the overlap analogue of the autocorrelation polynomial for sets. With singleton letters it reduces to the hidden-pattern variance of law.subsequence-occurrence-moments (only coincident placements of equal letters).
- (7.6.7) and the repaired Lemma 7.6.6 identity express S_w through the least period, which ties occurrence statistics to the period-set structure (library/structures/period-set/period-set.md).
- D_n is the typical leaf depth of the suffix tries of library/structures/suffix-index-structures.md, in the lcp convention.
