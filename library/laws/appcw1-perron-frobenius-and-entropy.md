+++
id = "law.appcw1-perron-frobenius-and-entropy"
kind = "law"
notation = "M a nonnegative Q x Q matrix, rho_M its spectral radius; M irreducible when every (p, q) has some k with M^k[p, q] > 0, primitive when some M^k > 0; pi a probability distribution on words (pi(eps) = 1, sum_a pi(xa) = pi(x)), stationary when also sum_a pi(ax) = pi(x); H_n = -sum_{|x| = n} pi(x) log pi(x), H = lim H_n/n; h(S) = limsup (1/n) log s_n the topological entropy of a set S with s_n words of length n; for a word w, Q(w) = {q : |q| < |w|, wq ends with w} and C the prefix code of words ending with w for the first time"
standing = "source-stated (appcw ch. 1, secs. 1.7.2-1.9.1 and Problems 1.7.1, 1.8.1, 1.8.2, appcw-ms pp. 68-89, 93-94); computational-evidence (exact rational arithmetic for the distributions, waiting times and generating functions; numerical linear algebra with fixed tolerances for the spectral statements on 4000 random matrices; probability.out); counterexamples to eleven printed statements, with repairs"
statement = "Perron-Frobenius: for nonnegative M, rho_M is an eigenvalue; for irreducible M it is simple with a positive eigenvector, it is the only eigenvalue with a nonnegative eigenvector, and it strictly increases with M; for primitive M every other eigenvalue is smaller in modulus and (M/rho)^n -> v w. For a trim deterministic automaton with strongly connected graph and adjacency matrix M, h(S) = log rho_M, and the Parry chain P_ij = v_j M_ij/(rho v_i), pi_i = v_i w_i is stationary with entropy log rho; every stationary pi supported by S has H(pi) <= h(S). Letter and block frequencies of a primitive fixed point are the normalised left Perron vectors of its (block) substitution matrices. Under a Bernoulli source the expected waiting time for w is T(w) = pi(Q(w))/pi(w), and the first-occurrence series is C(z) = pi(w) z^m/(pi(w) z^m + Q(z)(1 - z)) with Q(z) the autocorrelation polynomial."
hypotheses = [
  "assertions 2 and 3 of p. 68 are stated 'for any nonnegative matrix' but need irreducibility (M = 0 <= N = [[0,1],[0,0]] has rho_M = rho_N = 0; diag(1, 2) has the nonnegative eigenvector (1, 0) for the eigenvalue 1 < rho); the reduction paragraph of p. 69 says only assertion 4 fails for reducible M",
  "M irreducible iff (I + M)^n > 0 holds for n >= 2; for n = 1 it depends on whether k = 0 is admitted in the definition (the zero 1 x 1 matrix)",
  "DominantEigenvalue with the printed simultaneous assignment (y, x) <- (Mx, y) multiplies the same x0 twice and stops at r = min_i (M x0)_i/(x0)_i (2 instead of 3.196 for [[2,2,0],[1,0,1],[2,0,1]]); the power iteration x <- y, y <- Mx/r converges to rho on all random primitive M tested",
  "h(S) = log lambda needs a trim automaton (or the restriction to its accessible and co-accessible part): the complete automaton of a* with a sink has lambda = 2 while h(a*) = 0",
  "Example 1.8.3's distribution is not stationary (pi(a) = 1/2 but pi(aa) + pi(ba) = 1/4), so Example 1.8.9 does not exhibit a stationary non-ergodic source; the mixture of the uniform Bernoulli source and the point mass on b^omega, each with weight 1/2, does (checked stationary on words <= 10); the example's text also mislabels two edges (pi(1, b, 2) for pi(1, b, 3), pi(2, b, 2) = 1 for pi(3, b, 3) = 1)",
  "Example 1.8.4's desubstitution must allow mu(v) = xwy with x != y for even |w| (aabb is a Thue-Morse factor with mu(bab) = baabba but no v with mu(v) in {aabb, xaabbx}; 32 factors of length 4..12 have no printed v); with xwy, v is unique for 4 <= |w| <= 12 and pi(w) = pi(v)/2 matches the frequencies; the printed recursion also writes delta(pi(w)) for pi(delta(w))",
  "Figure 1.52 shows a distribution started in state 1, not the stationary chain it illustrates, and its b-subtree is mislabelled (ba, bab are 1/phi^3, bb is 1/phi^2, bba 1/phi^4, bbb 1/phi^3 for that chain)",
  "Entropy(n) of p. 86 divides frequencies by the number of distinct n-grams instead of the number of n-gram occurrences and omits the minus sign (text aab, n = 1: -0.5 instead of 0.918)",
  "the tail series of p. 86: with q_n = sum_{m >= n} p_m as printed, g(z) = (1 - z f(z))/(1 - z) and g(1) = E(X) + 1; (1 - f(z))/(1 - z) is the series of P(X > n); and p. 87 has a sign slip: 1 - C(z) = P(z)(1 - z), as used on p. 88",
  "Problem 1.8.2's printed U has wrong rows 2 and 3 (the printed matrix gives v2 U = (4,4,4,4,2,6,6,2,4,6,2,4)); the correct U gives v2 U = (4, ..., 4); Problem 1.8.1's M(l)_{x,y} = |f(x)|_y must count only the first |f(x_1)| blocks, as Example 1.8.11 does, or the dominant eigenvalues differ (6 and 3 for l = 5 and 2)",
  "the waiting-time and C(z) formulas assume a Bernoulli source; Example 1.9.1's C(z) numerator reads p^n where p^m is meant",
]
sources = [
  "appcw; appcw-ms; manuscript pp. 68-71; ch. 1, sec. 1.7.2; nonnegative, irreducible, primitive and aperiodic matrices, the Perron-Frobenius assertions 1-5 with Wielandt's proof, DominantEigenvalue, approximate eigenvectors, Example 1.7.3",
  "appcw; appcw-ms; manuscript pp. 71-75; ch. 1, sec. 1.8.1; distributions on words, Bernoulli and Markov sources, Examples 1.8.1-1.8.5, stationarity, the fundamental theorem of Markov chains (cited), Kolmogorov extension (cited), Figure 1.49",
  "appcw; appcw-ms; manuscript pp. 75-80; ch. 1, secs. 1.8.2-1.8.4; entropy, inequalities (1.8.1)-(1.8.4), entropy of a stationary source by subadditivity, Bernoulli and Markov entropies, Example 1.8.6, topological entropy, Example 1.8.7, maximal-entropy (Parry) chain, Example 1.8.8, Figures 1.51-1.52",
  "appcw; appcw-ms; manuscript pp. 80-86; ch. 1, secs. 1.8.5-1.8.7; ergodic sources, Examples 1.8.9-1.8.10, the asymptotic equipartition property (Shannon-McMillan, cited), unique ergodicity and letter frequencies of primitive fixed points, Example 1.8.11, Table 1.2-1.3 entropy estimates (cited from Shannon 1951, pointed at), Entropy(n)",
  "appcw; appcw-ms; manuscript pp. 86-89; ch. 1, sec. 1.9.1; tail generating series, prefix codes and lambda(C) = pi(P), unambiguous operations, waiting time (1.9.1), (1.9.2), (1.9.3), autocorrelation polynomial, Example 1.9.1, the abaab automaton (Figure 1.53), first return of a random walk",
  "appcw; appcw-ms; manuscript pp. 93-94; ch. 1, Problems 1.7.1, 1.8.1, 1.8.2; Notes pp. 98-99 (Gantmacher 1959, Wielandt, Queffelec 1987, Lind and Marcus 1996, Shannon 1948 and 1951, Schutzenberger 1964, Guibas and Odlyzko 1981; not consulted)",
]
dependencies = ["library/constructions/appcw1-automata-constructions.md", "library/laws/pattern-occurrence-generating-functions.md", "library/laws/appcw6-occurrence-statistics.md", "library/laws/cycle-lemma.md"]
evidence = ["research/transformations-and-realisations/appcw1-algorithms-on-words/LOG.md", "research/transformations-and-realisations/appcw1-algorithms-on-words/probability.py", "research/transformations-and-realisations/appcw1-algorithms-on-words/probability.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/probability.run1.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv"]
+++

# Perron-Frobenius, entropy and waiting times in Lothaire III, chapter 1

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages.

## Perron-Frobenius (pp. 68-70)

The chapter proves the theorem by Wielandt's method. r_M(v) = min over v_i != 0 of (Mv)_i/v_i is the largest r with Mv >= rv. It is homogeneous and continuous on the nonnegative unit sphere, so it reaches a maximum rho there. For irreducible M, applying (I + M)^n > 0 to Mx - rho x shows that a maximiser is an eigenvector, and |Mv| <= M|v| bounds every eigenvalue. Simplicity comes from p'(rho) = sum_i det(rho I - M_i) > 0, where M_i has its i-th row and column deleted and the strict monotonicity of assertion 2 gives each term its sign. For primitive M, |M^k v| = M^k |v| shows that an eigenvalue of modulus rho is rho itself. The proof assumes irreducibility from its second paragraph on, but assertions 2 and 3 are stated for every nonnegative matrix, and for reducible matrices both fail (see the hypotheses).

Checked numerically on 4000 random nonnegative integer matrices of order at most 4, 638 of them irreducible: assertions 1, 4 and 5; assertions 2 and 3 under irreducibility; irreducible iff (I + M)^n > 0 for n >= 2; primitive iff irreducible and aperiodic; and (M/rho)^n -> v w with wv = 1. Also Problem 1.7.1's identity 1/(1 - f(z)) = (I - Mz)^{-1}[1, 1] with f(z) = uz + v(I - zN)^{-1}w z^2. That identity is a Schur-complement computation. Example 1.7.3 reproduces.

## Sources, entropy and topological entropy (pp. 71-78)

A distribution on words is a probability on each A^n, consistent under extension to the right. It is stationary when it is also consistent under extension to the left. A Markov chain with matrix P and initial law pi is stationary iff pi P = pi. Examples 1.8.1, 1.8.2 and 1.8.6 reproduce exactly. For the stationary chain of Example 1.8.6, H_n = H_1 + (n - 1)(2/3) holds exactly for every n <= 14, which is the chain rule (1.8.3) with H(X_{k+1} | X_k) = sum_a pi(a) H^a.

H = lim H_n/n exists by subadditivity, and H(pi) <= h(supp pi) because H_n <= log s_n. For a regular set, h(S) = log rho_M for the adjacency matrix of a trim deterministic automaton. The trim hypothesis is needed, since completing an automaton with a sink can raise rho. For the Golden mean set, h = log phi.

## The maximal-entropy chain (pp. 79-80)

For a strongly connected trim automaton, take right and left Perron vectors v, w with w.v = 1. Then P_ij = v_j M_ij/(rho v_i) is stochastic, pi_i = v_i w_i is stationary, and every path of length n from i to j has probability w_i v_j/rho^n. So the entropy is log rho = h(S), and the measure lives on the same automaton (Shannon; Lind-Marcus). All of this was checked on the Golden mean (Example 1.8.8), every path to length 7 included. The tree of Figure 1.52 shows the chain started in state 1, not in pi, and its b-subtree is mislabelled.

## Frequencies in fixed points (pp. 73-74, 83-84, Problems 1.8.1-1.8.2)

For a primitive substitution f with matrix M[a, b] = |f(a)|_b, the letter frequencies of a fixed point are the normalised left Perron vector. Block frequencies come from the substitution induced on overlapping blocks of length l, which keeps the first |f(x_1)| blocks of f(x). For Thue-Morse, mu2 = x -> yz, y -> yt, z -> zx, t -> zy has left vector (1/6, 1/3, 1/3, 1/6) (Example 1.8.11). Figure 1.49's values (aa, bb 1/6; ab, ba 1/3; all length-3 factors 1/6; abba, baab 1/6; the other eight length-4 factors 1/12) agree with the frequencies in a prefix of length 2^16.

The recursive description of Example 1.8.4 holds once the even case is written xwy. A length-l factor w >= 4 then has a unique ancestor v, and pi(w) = pi(v)/2, because occurrences of w correspond to occurrences of v at doubled positions. Problem 1.8.2's conclusion, that all 12 factors of length 5 have frequency 1/12, holds with the correctly computed U.

## Waiting times and first occurrences (pp. 86-89)

For a prefix code C with pi(C) = 1, the mean length is lambda(C) = pi(P), where P = A* - CA* is the set of words with no prefix in C (pp. 86-87). Let C be the words ending with w for the first time and V the words avoiding w. Then Vw = CQ unambiguously, which gives T(w) = pi(Q)/pi(w) (1.9.1) and C(z) = pi(w) z^m/(pi(w) z^m + Q(z)(1 - z)) (1.9.3), where Q(z) = 1 + sum over periods p of w of pi(suffix of length p) z^p is the autocorrelation polynomial. *Checked exactly:* T(w) against the expected hitting time of the Knuth-Morris-Pratt automaton, solved over the rationals for every binary w of length at most 4 with pi(a) = 1/3. C(z) for w = a^m (m <= 4) against first-occurrence probabilities to z^29. T(a^m) = (1 - p^m)/(q p^m), which is 2^(m+1) - 2 for the fair coin, so T(aa) = 6 and T(ab) = 4, the 'paradox' of p. 88. The abaab automaton and Q(abaab) = {eps, aab} also check. The same autocorrelation calculus is developed in chapters 6 and 7 (library/laws/appcw6-occurrence-statistics.md, library/laws/pattern-occurrence-generating-functions.md).

**First return of a random walk (p. 89).** The Dyck primes satisfy D = aD*b, so D(z)^2 - D(z) + pq z^2 = 0. This gives f_2n = C(2n-2, n-1)/n p^n q^n (checked exactly for n <= 7 and p in {1/2, 1/3}) and D(1) = (1 - |p - q|)/2, which is 1/2 exactly when p = q.
