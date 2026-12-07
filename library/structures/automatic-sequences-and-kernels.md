+++
id = "structure.automatic-sequences-and-kernels"
kind = "structure"
notation = "A finite alphabet; u = (u_n)_{n>=0} in A^omega; h : A* -> A* a morphism, d-uniform (a d-morphism) when every |h(a)| = d; h^omega(a) the limit of h^j(a) when h(a) = a x and h^j(x) != empty for all j; morphic = letter-to-letter image phi(v) of a fixed point v of some morphism; d-automatic = the same with h d-uniform; D_j(z)_n = z_{dn+j}, j in [0, d-1] (decimations); K(d, u) = {(u_{d^k n + r})_n : k >= 0, 0 <= r < d^k}, the d-kernel; incidence matrix M_{ij} = |h(c_j)|_{c_i} (columns sum to d for a d-morphism); pi(w) = frequency of a factor w when it exists"
standing = "source-stated (Remarks 10.1.1-10.1.6, Propositions 10.1.3, 10.1.5, 10.2.2, 10.2.4-10.2.7, 10.2.9, 10.2.12, 10.2.15, Corollaries 10.2.10, 10.2.11, Lemma 10.2.13, Remarks 10.2.1, 10.2.3, 10.2.8, 10.2.14 and the examples of 10.1.4 and 10.2.3; appcw-ms pp. 483-496); computational-evidence (prefixes, Proposition 10.1.5 and the closed forms of the four example words, the three printed 2-kernels, the perturbed-symmetry characterisation of the paperfolding word, a Cauchy-product kernel, rational letter frequencies; automatic.out); independently-proved here: repairs of Lemma 10.2.13 and of the proof of Proposition 10.2.15, the reading q = d in Proposition 10.2.4, and a = d' in the proof of Corollary 10.2.10"
statement = "A sequence is d-automatic iff its d-kernel is finite iff some finite set of sequences containing it is closed under the d decimations D_j (Proposition 10.2.2). Fixed points of d-morphisms are exactly the sequences with u_{dn+r} = h_r(u_n) for d letter maps h_r (Proposition 10.1.5). d-automatic sequences are closed under pairing, letter maps, arithmetic subsequences u_{an+b}, shifts and finite modification, interleaving of residues mod a, images by uniform morphisms, termwise sums and products over a finite module or ring and Cauchy products over a finite commutative ring; d-automatic = d^alpha-automatic; ultimately periodic sequences are automatic in every base; (u_{d^n}) and (u_{d^n - 1}) are ultimately periodic. If a letter of a d-automatic sequence has a density, that density is rational (Cobham)."
hypotheses = ["d >= 2 throughout sec. 10.2 (Proposition 10.2.6 is printed 'for every d >= 1' and its period hypothesis 'T > 1', which should read T >= 1)", "Proposition 10.2.4 is printed with an undefined q; its proof places (u_{q^k n + q^k - 1}) in the d-kernel, which needs q a power of d; read here with q = d", "Lemma 10.2.13 needs primitivity (or a Cesaro/subsequence limit) to be true; see the repair below", "Proposition 10.2.15 is conditional: it says nothing when the density does not exist, and the counterexample below has no density"]
sources = [
  "appcw; appcw-ms; manuscript pp. 481-482; ch. 10, contents and sec. 10.0 Introduction (the chapter's plan: automatic sequences and Christol's theorem, then the Tribonacci word, the Rauzy fractal and simultaneous approximation)",
  "appcw; appcw-ms; manuscript p. 483; ch. 10, sec. 10.1.1-10.1.2; Remark 10.1.1 (distance 2^{-min{j : u_j != v_j}}, compactness of A^omega, embedding of A* via a padding symbol), Remark 10.1.2 (morphisms, iterates, uniform morphisms)",
  "appcw; appcw-ms; manuscript pp. 483-485; ch. 10, sec. 10.1.3; Proposition 10.1.3 with proof, Remark 10.1.4, Proposition 10.1.5 with proof, definitions of morphic and automatic sequences, Remark 10.1.6",
  "appcw; appcw-ms; manuscript pp. 485-487; ch. 10, sec. 10.1.4; examples: Fibonacci, Tribonacci, Thue-Morse, Rudin-Shapiro, regular paperfolding (with the perturbed-symmetry characterisation, proof left to the reader)",
  "appcw; appcw-ms; manuscript pp. 487-490; ch. 10, secs. 10.2.1-10.2.3; d-kernel, Remark 10.2.1, Proposition 10.2.2 with proof, Remark 10.2.3, kernels of the three 2-automatic examples",
  "appcw; appcw-ms; manuscript pp. 490-495; ch. 10, sec. 10.2.4; Propositions 10.2.4-10.2.7, Remark 10.2.8, Proposition 10.2.9, Corollaries 10.2.10-10.2.11, Proposition 10.2.12, each with proof",
  "appcw; appcw-ms; manuscript pp. 495-496; ch. 10, sec. 10.2.5; densities and frequencies, Lemma 10.2.13, incidence matrix and Remark 10.2.14, Proposition 10.2.15 with proof",
  "appcw; appcw-ms; manuscript p. 531; ch. 10, Notes (Lemma 10.2.13 classical, Gantmacher 1959; Proposition 10.2.15 due to Cobham 1972; Allouche and Shallit 2003; the works cited were not consulted)",
]
dependencies = ["library/laws/christol-algebraic-automatic.md", "library/constructions/tribonacci-numeration-and-rauzy-fractal.md", "library/constructions/numeration-zero-automata.md"]
evidence = ["research/word-structures/appcw10-words-in-number-theory/automatic.py", "research/word-structures/appcw10-words-in-number-theory/automatic.out", "research/word-structures/appcw10-words-in-number-theory/automatic.run1.out", "research/word-structures/appcw10-words-in-number-theory/findings.tsv"]
+++

# Automatic sequences and their kernels

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. Every check named here is in `automatic.out` (run 1, kept as `automatic.run1.out`, differs only where noted).

## Formation (sec. 10.1)

**Fixed points (Prop 10.1.3, p. 483).** If h(a) = a x and no iterate of h erases x, then h^{j+1}(a) = a x h(x) ⋯ h^j(x), each h^j(a) is a proper prefix of the next, and the limit h^ω(a) is a fixed point of h extended by continuity. The library uses "fixed point" only in this sense (Remark 10.1.4).

**Uniform fixed points as digit recursions (Prop 10.1.5, p. 484).** Write h(e) = h_0(e) ⋯ h_{d−1}(e) for a d-morphism. A sequence is a fixed point of h iff u_{dn+r} = h_r(u_n) for all n and r. The forward direction reads h^{k+1}(a) = h(h^k(a)) position by position. The converse builds h from the maps h_r and starts from a = u_0, which is fixed by h_0. *Check:* Thue–Morse, Rudin–Shapiro (four letters) and paperfolding (four letters) satisfy the recursion on 2^14 terms.

**Morphic and automatic.** A morphic sequence is a letter-to-letter image of a fixed point of some morphism. It is d-automatic when the morphism can be chosen d-uniform. Every automatic sequence is morphic. The name refers to generation by a finite automaton reading base-d digits (Remark 10.1.6). The library's numeration automata (library/constructions/numeration-zero-automata.md) are one such reading.

**The five example words (pp. 485-487), all prefixes as printed (checked):**

| word | morphism | closed form (checked to 2^14 terms) |
|---|---|---|
| Fibonacci | 0→01, 1→0 | Sturmian: n+1 factors of length n (Problem 10.7.1e; checked n <= 40) |
| Tribonacci | 1→12, 2→13, 3→1 | 2n+1 factors of length n (see the Tribonacci record) |
| Thue–Morse | 0→01, 1→10 | u_n = parity of the binary digit sum of n |
| Rudin–Shapiro | a→ab, b→ac, c→db, d→dc, then a,b↦+1, c,d↦−1 | (−1)^{number of overlapping 11 blocks in binary n} |
| paperfolding | a→ab, b→cb, c→ad, d→cd, then a,b↦0, c,d↦1 | z_{4n} = 0, z_{4n+2} = 1, z_{2n+1} = z_n; also lim P^j(0) with P(w) = w 0 w̄^R (p. 487, proof left to the reader; checked) |

## The kernel characterisation (sec. 10.2.1-10.2.3)

The d-kernel K(d, u) is the smallest set containing u that is closed under the decimations D_j (Remark 10.2.1).

**Proposition 10.2.2 (pp. 488-489).** The following are equivalent: (i) u is d-automatic; (ii) K(d, u) is finite; (iii) some finite set F of sequences containing u is closed under every D_j.

- (i)⇒(ii): iterating Prop 10.1.5 gives v_{d^k n + t} = f_t(v_n), where f_t composes the h_{t_i} along the base-d digits of t. There are finitely many maps A → A, so the kernel is finite.
- (iii)⇒(i): stack the members of F into a vector V(n). Closure gives V(dn + j) = Θ_j V(n), where each Θ_j selects coordinates (one 1 per row). By Prop 10.1.5, V is a fixed point of the d-morphism α ↦ (Θ_0 α)(Θ_1 α)⋯(Θ_{d−1} α) on the finite set of values of V. Then u is its first projection.
- *Printed slip:* this morphism is printed as (Θ_1 α)⋯(Θ_t α), indexing it by the t members of F instead of the d digits, and on A* instead of C*.

**Kernels of the examples (pp. 489-490), checked for k <= 6 on 256 terms:**
- Thue–Morse: {u, 1 + u}, size 2.
- Rudin–Shapiro: {v, (v_{2n+1}), −v, (−v_{2n+1})}, size 4.
- Paperfolding: {0, 1, z, (z_{2n})}, size 4.

The Fibonacci and Tribonacci words have 2-kernels that keep growing on the tested range: sizes 1, 3, 7, …, 127 for k <= 6 on 128 terms. This is consistent with their not being 2-automatic but does not prove it. For Tribonacci, Problem 10.7.2 proves non-automaticity through irrational letter frequencies (below).

## Closure properties (sec. 10.2.4, pp. 490-495)

All of these come from finiteness of kernels (Prop 10.2.2):

- **10.2.4.** (u_{d^n}) and (u_{d^n − 1}) are ultimately periodic. *Hypothesis repaired:* the proposition is printed with an undefined q in place of d. Its proof puts u_{q^k n + q^k − 1} in the d-kernel, which needs q to be a power of d. For q coprime to d the printed statement is not established by this argument; its truth is unknown here. *Observed:* for the three 2-automatic examples both sequences are constant or of period 2 for n < 14.
- **10.2.5.** Pairs (u_n, v_n) and letter maps f(u_n) are d-automatic.
- **10.2.6.** Ultimately periodic sequences are d-automatic, with |K| <= Card A^{n_0 + T}. The proposition is printed "for every d >= 1" and its proof assumes "T > 1"; read d >= 2 and T >= 1.
- **10.2.7.** u_{an+b} is d-automatic: kernel members u^{(i)}_{an+x} with x < a + b. So is a sequence with one letter prepended. Hence shifts and finite modifications preserve automaticity (Remark 10.2.8).
- **10.2.9.** If every residue subsequence u_{an+b}, 0 <= b < a, is d-automatic, so is u. The proof rewrites d^k(an + b) + ℓ = a(d^k n + r) + s with r < d^k.
- **10.2.10.** d-automatic ⇔ d^α-automatic for one α ⇔ for all α. *Printed slip:* the (ii)⇒(i) step takes v_n = u_{d'n+j} with d' = d^{α−1} and must apply Prop 10.2.9 with a = d', the number of residues, not a = d' − 1 as printed.
- **10.2.11.** The image of a d-automatic sequence under a uniform morphism of length d' is d-automatic, by Props 10.2.5 and 10.2.9 applied to the d' residues mod d'. *Printed slips:* the letter maps should be A → B, the last letter of each block is h_{d'−1}, and the recursion concerns the image sequence, not u.
- **10.2.12.** Over a finite module or ring, termwise sums, scalar multiples and products are d-automatic. So is the Cauchy product over a finite commutative ring: its kernel elements split into finitely many convolutions of kernel members, S_1 + S_2 on p. 494. *Check:* the Cauchy product of Thue–Morse and paperfolding over F_2 (FFT, cross-checked against the direct sum) has 2-kernel sizes 1, 3, 7, 13, 22, 31, 34, 36, 36, 36, 36 for k <= 10 on 48 terms. Run 1 stopped at k = 6 while the size was still growing; that was a bound too small for this sequence, not a defect of the source.

## Frequencies (sec. 10.2.5, pp. 495-496)

The incidence matrix of h^n is M^n (Remark 10.2.14). For a d-morphism, M/d is column-stochastic.

**Lemma 10.2.13 as printed is false.** It says the powers of any non-negative column-stochastic matrix converge with rational limits. The permutation matrix [[0,1],[1,0]] is such a matrix and its powers alternate (checked). The classical statement needs primitivity (the cited Perron–Frobenius theory). In general only the Cesàro means converge, or the powers along multiples of a suitable period L.

**Proposition 10.2.15 (Cobham) and its proof.** If a letter of a d-automatic sequence has a density, the density is rational. The proof's first step claims that (1/d^n) Card{m < d^n : v_m = c} converges, citing "Proposition 10.2.15" where Lemma 10.2.13 is meant. That step fails:
- *Counterexample:* the 2-morphism a→ab, b→cc, c→bb has fixed point a b cc bbbb c^8 ⋯. The share of b in the prefix of length 2^n alternates near 1/3 and 2/3 (exact values 21845/65536, 87381/131072, 87381/262144, … in automatic.out). b has no density there, so the proposition is not contradicted, but its proof's limit does not exist.

*Repair (independently-proved, sketch).* A non-negative column-stochastic rational matrix P has peripheral eigenvalues that are roots of unity, so some L >= 1 makes P^{nL} converge as n → ∞. The limit is the spectral projection of P^L for eigenvalue 1. It is a rational matrix because it is determined by rational linear equations: the kernel of P^L − I and the P^L-invariant complement. So (1/d^{nL}) Card{m < d^{nL} : v_m = c} converges to a rational number. If the density of {n : u_n = a} exists, it equals the limit along this subsequence of prefix lengths, so it is rational.

*Corollary used later (Problem 10.7.2).* The Tribonacci word has letter frequencies 1/β, 1/β², 1/β³ with β the Tribonacci constant, which is irrational. So it is not d-automatic for any d.
