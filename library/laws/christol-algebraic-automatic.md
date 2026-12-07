+++
id = "law.christol-algebraic-automatic"
kind = "law"
notation = "p prime, q = p^alpha, F_q the field with q elements; F_q[[X]] power series, F_q((X)) Laurent series; F algebraic over F_q(X) when some nonzero polynomial in F with coefficients in F_q[X] vanishes; lambda_r(sum u_i X^i) = sum u_{qi+r} X^i for 0 <= r < q (the Cartier-type decimation operators, the series form of the kernel maps D_r); Frobenius F^q = F(X^q) over F_q; Pi_q = prod_{k>=1} (1 - (X^{q^k} - X)/(X^{q^{k+1}} - X)) (Carlitz); psi_k(n) = number of primitive words of length n over k letters; mu the Moebius function; d(n) the number of divisors"
standing = "source-stated (Remark 10.3.1, Lemma 10.3.2, Proposition 10.3.3, Theorem 10.3.4, Remark 10.4.1, Theorem 10.4.2, Proposition 10.5.1, Remark 10.5.2, Theorem 10.6.1 (Ridout, cited without proof), Corollary 10.6.2, Theorem 10.6.3; Problems 10.4.1, 10.5.1, 10.5.2; appcw-ms pp. 496-506, 525-527); computational-evidence (the Thue-Morse quadratic to X^4096, a paperfolding quadratic derived here, Lemma 10.3.2 over F_2, F_3, F_5, the Catalan-mod-2 example in both directions, c(q^n - 1) = d(n), the primitive-word count and its reduction mod p, the square-free density, the overlap hypothesis of Theorem 10.6.3 on three words; automatic.out); counterexample (Problem 10.4.1 as printed)"
statement = "Christol: for p prime, a sequence over a finite alphabet is p-automatic iff, after injecting the alphabet into some F_{p^alpha}, its generating series is algebraic over F_{p^alpha}(X). Equivalently, a series over a finite field is transcendental iff the kernel of its coefficient sequence is infinite. Applications: the Carlitz series Pi_q is transcendental over F_q(X) (its logarithmic derivative would make (c(m)) q-automatic, but c(q^n - 1) = d(n) mod p is not ultimately periodic); the generating series of primitive-word counts is transcendental over Q(X) (reduction mod p | k gives mu(n) mod p, whose zero set has the irrational density 1 - 6/pi^2); a real number whose base-b expansion is a non-ultimately-periodic fixed point of a uniform morphism and contains an overlap is transcendental (Ridout's theorem through repetitions)."
hypotheses = ["Theorem 10.3.4 concerns p-automaticity for a prime p and algebraicity over a finite field of characteristic p; the alphabet map iota must be injective", "Proposition 10.3.3 is printed with 'alpha >= 1' and 'q := p^t', reusing t as the number of Frobenius terms; read q = p^alpha", "Theorem 10.6.3 is stated for base b and the proof writes base k; the overlap is w w a with a the first letter of w and may occur anywhere, the prefix U being arbitrary", "Problem 10.4.1 as printed is false; the identity used in Theorem 10.4.2 (q^m - 1 | q^n - 1 iff m | n) follows from the corrected form"]
sources = [
  "appcw; appcw-ms; manuscript pp. 496-497; ch. 10, sec. 10.3.1; K[[X]], K((X)), algebraicity, Remark 10.3.1 (rational, sums and products, derivative of an algebraic series is algebraic)",
  "appcw; appcw-ms; manuscript p. 497; ch. 10, sec. 10.3.2; the Thue-Morse series satisfies (1+X)^3 F^2 + (1+X)^2 F + X = 0 over F_2",
  "appcw; appcw-ms; manuscript pp. 498-501; ch. 10, sec. 10.3.3; lambda_r, Lemma 10.3.2 (proof left to the reader), Proposition 10.3.3 with proof, Theorem 10.3.4 with proof of both directions",
  "appcw; appcw-ms; manuscript pp. 502-503; ch. 10, sec. 10.4; Carlitz series, Remark 10.4.1, Theorem 10.4.2 with proof via c(m), Proposition 10.2.4 and Dirichlet's theorem",
  "appcw; appcw-ms; manuscript pp. 503-504; ch. 10, sec. 10.5; Proposition 10.5.1 with proof, Remark 10.5.2 (Chomsky-Schutzenberger: the primitive words, if context-free, form an inherently ambiguous language)",
  "appcw; appcw-ms; manuscript pp. 504-506; ch. 10, sec. 10.6; Theorem 10.6.1 (Ridout, without proof), Corollary 10.6.2 with proof, overlap, Theorem 10.6.3 with proof",
  "appcw; appcw-ms; manuscript pp. 525-527; ch. 10, Problems 10.4.1, 10.5.1 (a-h), 10.5.2 (exercise statements; 10.4.1 tested, 10.5.1f-h tested numerically)",
  "appcw; appcw-ms; manuscript pp. 531-532; ch. 10, Notes (Christol 1979; Christol, Kamae, Mendes France, Rauzy 1980; Wade 1941; Allouche 1990, 1997; Petersen 1994, 1996; Ridout 1957; Ferenczi and Mauduit 1997; Allouche and Zamboni 1998; the works cited were not consulted)",
]
dependencies = ["library/structures/automatic-sequences-and-kernels.md"]
evidence = ["research/word-structures/appcw10-words-in-number-theory/automatic.py", "research/word-structures/appcw10-words-in-number-theory/automatic.out", "research/word-structures/appcw10-words-in-number-theory/findings.tsv"]
+++

# Christol's theorem and three transcendence arguments

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. Checks are in `automatic.out`.

## The dictionary: kernel maps are decimation operators

Over F_q, Frobenius acts as F^q = F(X^q). The operators λ_r pick out the coefficients in a residue class mod q.

**Lemma 10.3.2 (p. 498, proof left to the reader).** Every series splits as A = Σ_{r<q} X^r λ_r(A)^q, and λ_r(A^q B) = A λ_r(B). The second identity is the "Frobenius semi-linearity" that lets λ_r pull a q-th power out. *Check:* both identities on random series over F_2, F_3, F_5 (q = p only; q = p^t with t > 1 was not run).

On coefficient sequences, λ_r is exactly the decimation D_r of the kernel record (library/structures/automatic-sequences-and-kernels.md). Finiteness of the q-kernel therefore becomes finiteness of a λ-stable set of series.

**Proposition 10.3.3 (pp. 498-499).** F is algebraic over F_q(X) iff some relation Σ_{i=0}^{t} B_i F^{q^i} = 0 holds with polynomial B_i not all zero. One can take B_0 ≠ 0.
- The powers F, F^q, F^{q²}, … are linearly dependent over F_q(X) when F is algebraic.
- Minimality and λ_r: if the lowest nonzero coefficient is B_j with j >= 1, choose r with λ_r(B_j) ≠ 0. Applying λ_r lowers every Frobenius exponent by one and gives a shorter relation.
- *Printed slip:* "α >= 1 … q := p^t" reuses t, which then counts the Frobenius terms. Read q = p^α.

**Theorem 10.3.4 (Christol, pp. 499-501).** Take p prime and an injection ι of the alphabet into F_{p^α}. Then u is p-automatic iff Σ ι(u_n) X^n is algebraic over F_{p^α}(X).
- *Automatic ⇒ algebraic.* u is p^α-automatic (Cor 10.2.10). Let F_1, …, F_t be the generating series of its p^α-kernel. Each F_j lies in the F(X)-span of the F_i(X^{p^α}) = F_i^{p^α}. Iterating, the t + 1 series F_1, F_1^{p^α}, …, F_1^{p^{tα}} lie in a space of dimension <= t, so they satisfy a linear relation.
- *Algebraic ⇒ automatic.* Normalise to G = F/B_0 with G = Σ_{i>=1} C_i G^{q^i}. Then the finite set H = {Σ D_i G^{q^i} : deg D_i <= N} contains F. It is λ_r-stable because deg λ_r(P) <= deg P / q. So the q-kernel is finite.

**Examples checked as power-series identities (precision X^4096):**
- Thue–Morse: (1 + X)³F² + (1 + X)²F + X = 0 over F_2 (p. 497).
- Paperfolding (derived here from z_{4n} = 0, z_{4n+2} = 1, z_{2n+1} = z_n): F = X F(X²) + X²/(1 + X⁴), i.e. (1 + X)⁴F + X(1 + X)⁴F² + X² = 0 over F_2.
- The reverse direction on an example: the root of C = 1 + XC² over F_2 has coefficients [n + 1 is a power of 2] (Catalan numbers mod 2). Its 2-kernel stops growing at 3 members (k <= 6, 32 terms).

## Carlitz's Π_q is transcendental (Theorem 10.4.2, pp. 502-503)

Π_q lies in F_q((X^{−1})) (Remark 10.4.1). If Π_q were algebraic, the following chain would hold:
1. Π'_q/Π_q would be algebraic (Remark 10.3.1: derivatives and quotients of algebraic series are algebraic).
2. Hence Σ_k 1/(X^{q^k} − X) would be algebraic.
3. Expanding gives (1/X) Σ_m c(m) X^{−m}, where c(m) = #{k >= 1 : q^k − 1 | m}.
4. Christol in the variable X^{−1} would make (c(m) mod p) q-automatic.
5. By Prop 10.2.4 (with q = d), c(q^n − 1) mod p would be ultimately periodic.
6. But c(q^n − 1) = d(n), the number of divisors of n. *Check:* q = 2..5, n <= 15.
7. Ultimate periodicity of d(n) mod p fails: with period t, Dirichlet gives a prime p' = 1 + k't >= n_0, so d(p'²) ≡ d(p'), i.e. 3 ≡ 2 mod p.

The divisibility q^k − 1 | q^n − 1 ⇔ k | n is meant to come from Problem 10.4.1, which is **printed wrongly**: gcd(q^m − 1, q^n − 1) = gcd(m, n). It fails already for q = 2, m = n = 2 (gcd(3, 3) = 3 ≠ 2). The true identity is gcd(q^m − 1, q^n − 1) = q^{gcd(m,n)} − 1, checked for q <= 5 and m, n <= 24. The printed hint (one Euclidean step on exponents) proves the true identity, and the divisibility criterion follows from it.

## Primitive words have a transcendental counting series (Proposition 10.5.1, pp. 503-504)

The identity k^n = Σ_{d|n} ψ_k(d), with each word a unique power of a primitive root, inverts by Möbius to ψ_k(n) = Σ_{d|n} μ(d) k^{n/d} (Problem 10.5.1h; checked by brute force for k = 2, n <= 10 and k = 3, n <= 7).

The transcendence argument:
- If R = Σ_n ψ_k(n) X^n were algebraic over Q(X), so would be Σ (ψ_k(n)/k) X^n. Its reduction mod p would be algebraic over F_p(X) (Problem 10.5.2, an exercise statement here).
- For p | k, ψ_k(n)/k ≡ μ(n) mod p, because every term with n/d >= 2 carries a factor k. *Check:* k ∈ {2, 3, 4, 6, 9, 10}, every prime p | k among 2, 3, 5, n < 60.
- Christol would then make μ(n) mod p p-automatic. By Cobham (Prop 10.2.15) the density of {μ(n) = 0} would be rational.
- But that density is 1 − 6/π² (Problem 10.5.1f-g; the square-free proportion up to 10^6 is 0.607926 against 6/π² = 0.607927).
- *Printed slip:* the series is printed as Σ_{k>=1} ψ_k(n) X^n; the sum is over n.

Remark 10.5.2 adds that, with the Chomsky–Schützenberger theorem, the language of primitive words over two or more letters is inherently ambiguous if it is context-free.

## Repetitions give transcendence of real numbers (sec. 10.6, pp. 504-506)

**Theorem 10.6.1 (Ridout, cited without proof).** Rational approximations of an algebraic ξ whose numerators and denominators are, up to bounded powers λ, μ, products of a fixed finite set of primes, cannot approximate to an exponent ρ > λ + μ.

**Corollary 10.6.2 (Ferenczi–Mauduit; p. 505).** Suppose that for every n the base-k expansion of an irrational ξ begins U_n V_n V_n V'_n, where V'_n is a prefix of V_n, |V_n| → ∞, |U_n| <= α|V_n| and |V'_n| >= β|V_n|. Then ξ is transcendental. The eventually periodic rational t_n = 0.U_n V_n V_n V_n ⋯ has denominator k^{r_n}(k^{s_n} − 1) and approximates ξ to k^{−(r_n + 2s_n + s'_n)}. Ridout with the primes of k then forces a contradiction.

**Theorem 10.6.3.** If the base-b expansion of ξ ∈ (0, 1) is a non-ultimately-periodic fixed point of a d-morphism (d >= 2) and contains an overlap w w a, with a the first letter of w, then ξ is transcendental. Apply h^n to the prefix U V V a: lengths scale by d^n, so the corollary applies with α = |U|/|V| and β = 1/|V|.

*Hypothesis checks:* Thue–Morse is overlap-free (no overlap starting before 256 with |w| < 128), so the theorem does **not** apply to it. Run 1 wrongly expected one; that was a check design error, kept in `automatic.run1.out`. The binary Rudin–Shapiro word (111 at position 0) and the paperfolding word (an overlap with |w| = 1 at position 7) satisfy it. Both are standardly known not to be ultimately periodic (not established here). Granting that, the theorem makes both binary numbers transcendental.
