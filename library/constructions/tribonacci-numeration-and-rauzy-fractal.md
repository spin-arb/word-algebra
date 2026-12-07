+++
id = "construction.tribonacci-numeration-and-rauzy-fractal"
kind = "construction"
notation = "sigma: 1->12, 2->13, 3->1 (Tribonacci morphism), u = sigma^omega(1); M_sigma = [[1,1,1],[1,0,0],[0,1,0]] incidence matrix, characteristic polynomial X^3 - X^2 - X - 1, beta > 1 its real root (Pisot), alpha, conj(alpha) the others, |alpha|^2 = 1/beta; T_n = |sigma^n(1)| = 1, 2, 4, 7, 13, ...; f: {1,2,3}* -> Z^3 abelianisation, f(sigma w) = M_sigma f(w); v_beta = (1/beta, 1/beta^2, 1/beta^3); P_0 = {x + y + z = 0}; pi_0 projection onto P_0 along v_beta; delta(N) = coordinates of pi_0 f(u_0...u_{N-1}) in the basis (e3 - e1, e3 - e2) = N (1/beta, 1/beta^2) - (|prefix|_1, |prefix|_2); B = [[-1/beta, -1/beta], [1 - 1/beta^2, -1/beta^2]], z = delta(1) = (1/beta - 1, 1/beta^2); R (Rauzy fractal) = closure of {delta(N)}; R_i = closure of {delta(N) : u_N = i}; Rauzy norm ||x|| = |(M x)_1| for M = [[conj(alpha) + 1/beta, 1/beta], [-(alpha + 1/beta), -1/beta]]; |||y||| = distance to Z^2 in that norm"
standing = "source-stated (Lemmas 10.7.1, 10.7.2, 10.8.2, 10.8.7, 10.8.8, 10.8.10, 10.8.13, 10.8.14, Propositions 10.7.4, 10.8.1, 10.8.5, 10.8.12, Theorems 10.8.3 (Kronecker, cited), 10.8.16, 10.8.18, 10.9.1, Remarks 10.7.3, 10.7.5, 10.8.4, 10.8.6, 10.8.9, 10.8.11, 10.8.15, 10.8.17, 10.8.19; Problems 10.7.1-10.7.5, 10.8.1-10.8.6; appcw-ms pp. 506-531); computational-evidence (tribonacci.out: normal representations, prefix decomposition, discrepancy, the matrix identities, the digit rule for u_N, the Rauzy-norm constants under the normalisation fixed here, Lemma 10.8.10 with C = 0.03, best approximations, the limit constant of Theorem 10.9.1(4), a finite proxy for the coding Theorem 10.8.16, complexity 2n + 1); repaired: the normalisation of the Rauzy norm"
statement = "Every N >= 0 has a unique representation N = sum eps_i T_i with eps_i in {0,1} and no three consecutive 1s, and the prefix of u of length N is the matching concatenation sigma^n(p_n) ... p_0 of words sigma^i(1). The letter counts of prefixes stay within bounded distance of N v_beta, so the projections delta(N) are bounded, and delta(N) = sum eps_i B^i z; their closure R, the Rauzy fractal, is compact, the closure of its interior, has 0 in its interior, and its Z^2-translates tile the plane up to measure zero. R splits into R_1 = B R, R_2 = z + B^2 R, R_3 = z + B z + B^3 R, the last digits of N decide u_N, and the exchange of pieces x -> x + pi_0(e_i) on R_i descends to the translation x -> x + (1/beta, 1/beta^2) of the torus, whose orbit of 0 is coded by u. Consequences: (1/beta, 1/beta^2) is badly approximable, its best approximations for the Rauzy norm are exactly the Tribonacci numbers T_n, and sqrt(T_n) |||T_n (1/beta, 1/beta^2)||| -> 1/sqrt(beta^2 + 2 beta + 3)."
hypotheses = ["the Rauzy norm on p. 516 is printed as the Euclidean norm of M x in C^2; with that reading every printed constant (||z|| = |alpha|^4, (10.8.4) < 1/2, ||delta(T_n)|| = |alpha|^{n+4}) is off by the factor sqrt(2) and (10.8.4) fails (0.698 > 1/2); the constants hold for ||x|| = |(M x)_1| = (Euclidean norm of M x)/sqrt(2), adopted here", "the tiling and coding statements are measure-theoretic: pieces overlap on boundaries (Remark 10.8.9), and the coding of Theorem 10.8.16 is read off interiors", "Kronecker's theorem (10.8.3) and the rational independence of 1, 1/beta, 1/beta^2 are cited, not proved", "Theorem 10.9.1(3) is proved for N >= T_8 with the small cases 'checked by a finite number of cases', which the source does not display"]
sources = [
  "appcw; appcw-ms; manuscript pp. 506-507; ch. 10, sec. 10.7.1; incidence matrix, Pisot root, eigenvectors, abelianisation f with f(sigma w) = M_sigma f(w), the Tribonacci broken line, Figure 10.1",
  "appcw; appcw-ms; manuscript pp. 507-509; ch. 10, sec. 10.7.2; Tribonacci numbers, normal T-representation, Lemma 10.7.1 with proof, Lemma 10.7.2 with proof, Remark 10.7.3",
  "appcw; appcw-ms; manuscript pp. 510-511; ch. 10, sec. 10.7.3; Proposition 10.7.4 with proof, Remark 10.7.5",
  "appcw; appcw-ms; manuscript pp. 511-514; ch. 10, secs. 10.8.1-10.8.2; pi_0, (10.8.1), R, L_0, Proposition 10.8.1 with Lemma 10.8.2 and Kronecker's theorem 10.8.3, Remark 10.8.4, delta and B, (10.8.3), Proposition 10.8.5, Remark 10.8.6, Figure 10.2",
  "appcw; appcw-ms; manuscript pp. 514-516; ch. 10, sec. 10.8.3; R_i, Lemma 10.8.7 with proof, Lemma 10.8.8 exchange of pieces with proof, Remark 10.8.9, Figures 10.3-10.4",
  "appcw; appcw-ms; manuscript pp. 516-519; ch. 10, sec. 10.8.4; Rauzy norm, Lemma 10.8.10 with proof, Remark 10.8.11, Proposition 10.8.12 with proof, Lemma 10.8.13 with proof",
  "appcw; appcw-ms; manuscript pp. 519-522; ch. 10, secs. 10.8.5-10.8.6; Lemma 10.8.14, Remark 10.8.15, Theorem 10.8.16, cut and project schemes, Remark 10.8.17, Theorem 10.8.18, Remark 10.8.19",
  "appcw; appcw-ms; manuscript pp. 522-524; ch. 10, sec. 10.9; best approximations, Theorem 10.9.1 with proof of its four assertions",
  "appcw; appcw-ms; manuscript pp. 527-531; ch. 10, Problems 10.7.1-10.7.5, 10.8.1-10.8.6 (exercise statements; 10.7.1c-e tested)",
  "appcw; appcw-ms; manuscript pp. 531-534; ch. 10, Notes (Rauzy 1982; Chekhova, Hubert and Messaoudi 2001 for Theorem 10.9.1; Arnoux-Rauzy words; Pisot conjecture; beta-numeration and the F-property, Frougny and Solomyak 1992; the works cited were not consulted)",
]
dependencies = ["library/structures/automatic-sequences-and-kernels.md", "library/constructions/numeration-zero-automata.md", "library/laws/fine-wilf-three-periods.md"]
evidence = ["research/word-structures/appcw10-words-in-number-theory/tribonacci.py", "research/word-structures/appcw10-words-in-number-theory/tribonacci.out", "research/word-structures/appcw10-words-in-number-theory/tribonacci.run1.out", "research/word-structures/appcw10-words-in-number-theory/tribonacci.run2.out", "research/word-structures/appcw10-words-in-number-theory/tribonacci.run3.out", "research/word-structures/appcw10-words-in-number-theory/findings.tsv"]
+++

# Tribonacci numeration, the Rauzy fractal and a toral translation

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. Every check is in `tribonacci.out` (double precision; tolerances beside each line). Earlier runs are kept: run 1 used the printed Euclidean reading of the Rauzy norm, run 2 asserted the wrong conjugacy and lacked a library, and run 3 had a lookup bug in the right-special test.

## Numeration (sec. 10.7.2)

T_n = |σ^n(1)| obeys T_{n+3} = T_{n+2} + T_{n+1} + T_n, because σ^{n+3}(1) = σ^{n+2}(1) σ^{n+1}(1) σ^n(1).

**Lemma 10.7.1 (p. 508).** Every N >= 0 is uniquely Σ ε_i T_i with ε_i ∈ {0, 1} and no factor 111 in the digits.
- Existence is by the greedy algorithm.
- Uniqueness follows from the bound: an admissible sum with top index k is < T_{k+1}.
- *Check:* the 0/1 strings of length 16 with no 111 hit every N < T_16 exactly once, and greedy output is admissible for N < 2·10^5.

**Lemma 10.7.2 (pp. 508-509).** The prefix of u of length N is σ^n(p_n) ⋯ σ(p_1) p_0, with p_i = 1 when ε_i = 1 and p_i empty otherwise. Conversely, every such admissible concatenation is a prefix. *Check:* N < 20000. Dumont and Thomas extend this to any morphism through its prefix automaton (Remark 10.7.3, Problem 10.7.3).

## Bounded discrepancy (sec. 10.7.3)

**Proposition 10.7.4 (pp. 510-511).** Each letter i has frequency 1/β^i, the coordinates of v_β, which sum to 1 because β³ = β² + β + 1. Moreover the discrepancy | |u_0 ⋯ u_{N−1}|_i − N/β^i | is bounded.
- *Argument:* f(σ^k(1)) = M^k e_1 decomposes along v_β and along the contracting eigenvectors of α and ᾱ. Summing over the digits of N, the contracting part is a convergent geometric series.
- *Check:* maximum discrepancies 0.776, 0.723, 0.848 for the three letters, N <= 10^6.
- *Printed slip:* the displayed sums use |p_n| where |p_k| is meant.

Generalisations: Pisot morphisms (Problem 10.7.4); bounded remainder is equivalent to uniform balance (Problem 10.7.5); the pieces R_i are bounded-remainder sets for the toral translation (Problem 10.8.1). Since 1/β is irrational, Cobham's rationality (library/structures/automatic-sequences-and-kernels.md) shows u is not automatic (Problem 10.7.2).

## The Rauzy fractal (secs. 10.8.1-10.8.2)

**Definition.** Project the broken line's vertices f(u_0 ⋯ u_{N−1}) onto P_0 along v_β and take coordinates in the basis (e_3 − e_1, e_3 − e_2). This gives δ(N) = N(1/β, 1/β²) − (|prefix|_1, |prefix|_2), the vector of letter-count errors. The Rauzy fractal R is the closure of these points.

**B is σ seen on P_0.** The coordinates of π_0 f(σ w) are B times those of π_0 f(w). B has eigenvalues α and ᾱ, det B = 1/β, and B³ = B² + B + I (all checked). Hence:
- **Proposition 10.8.5 (p. 513):** R = {Σ ε_i B^i z : (ε_i) ∈ {0, 1}^ω with no 111}. *Check of the finite form* δ(N) = Σ ε_i B^i z: N < 10^5, error < 10^{−11}.
- Equivalently, through B ~ diag(α, ᾱ), R is the set of Σ ε_i α^i ∈ C under the same rule (Remark 10.8.6). This is the "α-adic" description of the Rauzy fractal.

**Proposition 10.8.1 (p. 512).** R is compact and its L_0-translates cover P_0.
- Lemma 10.8.2: every integer point with x + y + z >= 0 is a vertex plus a lattice vector.
- Kronecker's theorem gives density of N(1/β, 1/β²) mod Z².
- Baire's theorem then puts interior in R.

**Self-similar pieces (Lemma 10.8.7, p. 514).** The last read letter splits R into R_1 = B R, R_2 = z + B² R, R_3 = z + Bz + B³ R, that is, R_1 = B(R_1 ∪ R_2 ∪ R_3), R_2 = z + B R_1, R_3 = z + B R_2. In digits: u_N = 1 iff ε_0 = 0, u_N = 2 iff ε_0 ε_1 = 10, u_N = 3 iff ε_0 ε_1 = 11. *Check:* the digit rule for N < 3·10^5. The general Pisot form is Problem 10.8.2.

**Exchange of pieces (Lemma 10.8.8, pp. 515-516).** The measures of the pieces are μ(R)/β, μ(R)/β², μ(R)/β³, which sum to μ(R). So the pieces meet only in measure zero, and E(x) = x + π_0(e_i) on Int R_i is well defined. In coordinates, δ(N + 1) = δ(N) + coords(π_0 e_{u_N}).

Points with several admissible expansions lie in several pieces (Remark 10.8.9; uses B³ = B² + B + I; "Z" printed for z).

## The Rauzy norm and the tiling (secs. 10.8.4-10.8.5)

**The norm, repaired.** M conjugates B to diag(α, ᾱ): checked, with the top-left entry ᾱ + 1/β as rendered on p. 516. For real x the two coordinates of Mx have equal modulus, the second being −conj(first). Then ||Bx|| = |α| ||x|| for any multiple of |(Mx)_1|.
- The printed constants pin the multiple: ||z|| = |α|⁴ = 1/β², (10.8.4) ||δ(N)|| <= ||z||/(1 − |α|³) < 1/2, and ||δ(T_n)|| = |α|^{n+4}.
- These hold for ||x|| = |(Mx)_1| (checked: the ratio is 1.000000000). They fail by √2 for the printed "Euclidean norm of Mx" read in C²: ||z|| = 0.418 and the bound becomes 0.698 (run 1).
- The adopted norm is 1/√2 times the printed reading. Every check below uses it.

**Lemma 10.8.10 (p. 517).** If ||N(1/β, 1/β²) − v|| < C with v ∈ Z², then v is the vector of letter counts, so the error vector is exactly δ(N). Take C = 0.03.
- Its proof needs R inside the open square max(|x|, |y|) < 1, through the ellipse {||x|| < 0.53}.
- *Checks:* the ellipse's largest coordinate is 0.9950 < 1 (tight). Every δ(N), N <= 2·10^5, has norm at most 0.4841 and coordinates below 0.7752. The implication holds for all 1717 pairs (N, v) within C, N <= 2·10^5.

**Proposition 10.8.12 and Lemmas 10.8.13-10.8.14 (pp. 518-520).** 0 and every δ(N) are interior points of R and of R_{u_N} respectively, so R is the closure of its interior. A small distance to Z² forces low digits to vanish: ||N(1/β, 1/β²) − v|| < Cβ^{−m/2} implies ε_i = 0 for i < m. Two interior points of R that differ by an integer vector coincide.
- So R is a fundamental domain of T² = R²/Z², and its translates tile up to measure zero (Remark 10.8.15).
- *Printed slip:* Prop 10.8.12 cites "Lemma 10.8.13" for the constant C of Lemma 10.8.10.

**Theorem 10.8.16 (p. 520).** u_N = i iff R_β^N(0) ∈ R_i, where R_β is the toral translation x ↦ x + (1/β, 1/β²). The exchange E, taken mod L_0, is this translation, and E^N(0) has coordinates δ(N).
- *Finite proxy check:* label δ(N), N < 2·10^5, by u_N. For every N in [2·10^5, 2.2·10^5), reduce N(1/β, 1/β²) mod Z² over nearby translates and take the label of the nearest labelled point. It equals u_N in 20000 of 20000 cases. This is evidence for the coding, not a proof; boundary cases are measure zero.

**Cut and project (Theorem 10.8.18, pp. 521-522).** The vertices of the broken line are exactly the integer points P with x + y + z >= 0 and π_0(P) ∈ Int R. So their projections to the expanding line form a model (Meyer) set for the scheme (R × R², Z³) with window Int R. They tile the half-line with three lengths coded by u, and match the β-integers Z_β^+ (Problem 10.8.6).

## Simultaneous approximation (sec. 10.9, pp. 522-524)

**Theorem 10.9.1** (proof due to Chekhova, Hubert and Messaoudi per the Notes):

| assertion | statement | check |
|---|---|---|
| 1 | √N |||N(1/β, 1/β²)||| >= K > 0 (badly approximable), from Lemma 10.8.13 and T_n ≍ β^n | min over N <= 2·10^5 under the Rauzy norm = 0.295598 = ‖z‖, attained at N = 1 |
| 2 | for every norm the ratios q_{n+1}/q_n of best-approximation denominators are bounded | not checked |
| 3 | for the Rauzy norm, the best approximations are exactly the T_n | record minima of |||N v||| for N <= 2·10^5 are 1, 2, 4, 7, 13, …, 121415, all Tribonacci numbers in range and nothing else |
| 4 | √T_n |||T_n v||| → 1/√(β² + 2β + 3) | 0.315259 against 0.315259 (ratio 1.000000) |

The constant in assertion 4 is a fact about the normalisation of the Rauzy norm. It holds under the |(Mx)_1| reading adopted here, and would be √2 times larger under the printed Euclidean reading.

## Complexity (Problem 10.7.1)

u has 2n + 1 factors of length n (checked n <= 40), and exactly one right special factor of each length n <= 20 (on a prefix of length 2·10^5). The Fibonacci word has n + 1 factors (n <= 40). The Notes place u among the Arnoux–Rauzy words, whose three-period Fine–Wilf connection is in library/laws/fine-wilf-three-periods.md.

## Not checked (handoff)

- Theorem 10.9.1(2), Problems 10.8.3-10.8.5 (diameter, β-expansions, F-property) and the Problem 10.8.6 tiling.
- Exactness of the toral coding beyond the finite proxy.
- Assertion 3 beyond 2·10^5.
- The printed small-case verification for N < T_8, which the source does not display.
