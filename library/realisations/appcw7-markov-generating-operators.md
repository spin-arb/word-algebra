+++
id = "realisation.appcw7-markov-generating-operators"
kind = "realisation"
notation = "A finite alphabet of size V; first-order Markov source with transition matrix P = (p_ab) (row a = law of the letter after a) and stationary row vector pi; mass coordinates m = (m_a), m_a = mass of the density on the fundamental interval I_a; 1 = all-ones row; G_b, G, Proj = pi^T 1, N = G - Proj, R(z) = (I - zN)^{-1} - Proj; for a finite language B, B(z) = sum_{w in B} z^{|w|} G_w and B = B(1); W = (W_1, ..., W_d) a generalised pattern of finite languages; Omega_n its number of occurrences (ordered disjoint blocks) in a text of length n"
standing = "independently-proved (the realisation and its operator identities: short matrix arguments given below); computational-evidence (exact rational checks on three sources, 14 frozen source-pattern cases and 6 post-hoc ones; the moment realisation against brute force for n <= 7 and 9); source-stated (the dynamic-source framework it realises)"
statement = "A first-order Markov source realises the generating operators of Lothaire III sec. 7.5 as V x V matrices acting on step functions: G_b is the matrix whose column b is the row of P indexed by b and whose other columns vanish. Then G = P^T, integration is the all-ones row, the dominant projector is pi^T 1, and every identity of the operator calculus becomes a finite matrix identity. The moments of the generalised-subsequence count Omega_n are realised exactly by a transfer matrix on (Markov state) x (occurrence automaton)^k, whose spectrum lies in {0} together with the spectrum of P; annihilating the non-unit spectrum gives the exact polynomial parts of E(Omega_n) and E(Omega_n^2), hence the exact leading variance coefficient."
hypotheses = ["P irreducible and aperiodic, so 1 is a simple dominant eigenvalue of G with a spectral gap (the 'decomposable' hypothesis of appcw-ms p. 379)", "the dynamic system realising P has piecewise-affine branches: h_b maps each I_a affinely onto a subinterval of I_b of length pi_b p_ba; these branches are C^2 on each piece but not on the whole of I, so the realisation lies outside the strict (DS) definition of appcw-ms p. 333 unless all rows of P are equal (memoryless), in which case each branch is affine", "patterns: finite languages of nonempty words (hence nondense in the sense of p. 380)", "stationary start: initial mass vector pi"]
sources = [
  "appcw; appcw-ms (sha256 of gzip a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825); manuscript pp. 333-335; ch. 7, sec. 7.1; (M), (DS), Example 7.1.1, (7.1.1)-(7.1.3)",
  "appcw; appcw-ms; manuscript pp. 377-383; ch. 7, sec. 7.5; (7.5.1)-(7.5.21), Theorem 7.5.1",
  "printed locators: unknown",
]
dependencies = ["library/laws/appcw7-generating-operator-calculus.md", "library/laws/pattern-occurrence-generating-functions.md", "library/constructions/occurrence-language-decomposition.md"]
evidence = ["research/transformations-and-realisations/appcw7-generating-operators/LOG.md", "research/transformations-and-realisations/appcw7-generating-operators/operators.py", "research/transformations-and-realisations/appcw7-generating-operators/operators.out", "research/transformations-and-realisations/appcw7-generating-operators/posthoc.py", "research/transformations-and-realisations/appcw7-generating-operators/posthoc.out"]
+++

# Generating operators of a Markov source, as matrices

Lothaire III sec. 7.5 analyses the generalised subsequence problem for *dynamic sources*. A word w acts on densities by the generating operator G_w[f] = |h_w'| · f∘h_w, and P(w) = ∫ G_w[f] (appcw-ms p. 334, (7.1.1)-(7.1.2)). The calculus is stated for operators on a function space. This record gives a finite model in which every statement becomes a matrix identity, so that each one can be computed exactly and tested.

## The construction

Take a Markov source with transition matrix P and stationary vector π. Give the fundamental interval I_a length π_a. Inside I_b, cut out consecutive subintervals J_{b,a} of length π_b·p_{ba}, and let the inverse branch h_b map I_a affinely onto J_{b,a}. If x is uniform on I_b, then T(x) lands in I_a with probability p_{ba}. The emitted sequence is therefore the Markov chain.

A density that is constant on each I_a stays constant on each I_a under every G_b. In mass coordinates (m_a = mass on I_a, read as "the next letter is a"):

- **G_b** sends m to m_b·(p_{ba})_a: its column b is row b of P, and its other columns are 0. It is rank one.
- **G = Σ_b G_b = Pᵀ**, **∫ = the all-ones row 1**, and the stationary density is **ϕ = π**.
- **G_{w·u} = G_u G_w** (7.1.3): the first letter acts first. Then P(w) = 1·G_w·π = π_{w₁} ∏ p_{w_i w_{i+1}} (7.1.2).
- **Projector** Proj = π 1 (rank one). **N = G − Proj** has the non-unit eigenvalues of P, and 0.

The operator identities of p. 379-380 then have one-line proofs. Proj² = Proj because 1·π = 1. Proj N = N Proj = 0 because 1·G = 1 and G π = π. Hence Gⁱ = Proj + Nⁱ for i ≥ 1, (I − zG)⁻¹ = Proj/(1 − z) + R(z) with R(z) = (I − zN)⁻¹ − Proj = Σ_{k≥0} zᵏ(Gᵏ − Proj). For a finite language B, 1·Proj·B·Proj·g = P(B)·(1·g), and Σ_{k≥0}[P(B Aᵏ C) − P(B)P(C)] = 1·C·R(1)·B·π. The series converges geometrically with ratio ν, the spectral radius of N.

**Boundary cases.** If P has equal rows (a memoryless source), then N = 0, R(z) = I − Proj, every correlation c(B,C) vanishes, and each branch h_b is affine on all of I, so this is a genuine dynamic source. If P is periodic, then N has an eigenvalue of modulus 1, the spectral gap fails and R(1) diverges. This construction does not cover that case, and neither does the source.

## What it costs and what it answers

- **Building.** G_b costs O(V) entries. G_w is a product of |w| rank-one matrices. Its only nonzero eigenvalue is the cyclic product p_{w₁w₂}⋯p_{w_{k−1}w_k}·p_{w_k w₁}, which is generally not P(w) (see the law record).
- **Generating function of E(Ω_n).** F(z) = 1·(I − zG)⁻¹ W_d(z) (I − zG)⁻¹ ⋯ W_1(z) (I − zG)⁻¹ π (7.5.19) is a V×V rational computation. Its Laurent coefficients at z = 1 give Theorem 7.5.1(i) exactly.
- **Second moment.** Build the occurrence automaton of W. Its states are "i blocks done" and "inside block i+1, having read prefix s", and its accepting paths on a text are in bijection with occurrences. Then Ω_n = (number of accepting paths) and Ω_n² = (number of accepting paths of the automaton squared). E(Ω_nᵏ) is a linear recurrence on (Markov state) × (automaton)ᵏ. The automaton's diagonal entries are 1 on gap states and 0 inside blocks, so this transfer matrix is block-triangular, with diagonal blocks equal to Pᵀ or 0. Its spectrum is therefore contained in {0} ∪ spec(P). Apply g(E) = Eᴺ·h(E)ᴺ, with h = charpoly(P)/(x − 1) and N the dimension. This annihilates every non-unit term and leaves a polynomial. Inverting g(E) on polynomials (g(1) ≠ 0) gives the exact polynomial parts Q₁(n), Q₂(n). The leading coefficient of Q₂ − Q₁² is the exact σ² of (7.5.18). Everything stays in ℚ when P is rational, even when the eigenvalues are irrational (source M2: (−2 ± √79)/30).

## Checked

Sources: M1, a binary Markov chain with rows (1/3, 2/3) and (3/4, 1/4). M2, a ternary Markov chain. B1, binary memoryless with p_a = 1/3. Patterns W1-W7 were frozen in the LOG, and W8-W11 were added post hoc. All identities above hold exactly. F(z) agrees with brute force over all texts of length ≤ 9. The automaton moments agree with brute force for n ≤ 7. Theorem 7.5.1(i) is exact on all 14 frozen cases. For Theorem 7.5.1(ii) and the overlap reading it needs, see library/laws/appcw7-generating-operator-calculus.md. These are finite checks on a panel, not proofs of the general theorem.

## Reuse

The same matrices realise any statement of the chapter phrased with generating operators, for Markov sources of order one. An order-r source becomes order one over Aʳ. This gives exact test oracles for the analytic results of secs. 7.2-7.4 in their Markov forms. Those forms are recorded as source-stated, and so far unchecked, in library/laws/pattern-occurrence-generating-functions.md. The occurrence-automaton step is the automaton counterpart of the language decomposition in library/constructions/occurrence-language-decomposition.md.
