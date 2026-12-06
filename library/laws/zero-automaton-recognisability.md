# When is the zero automaton of a linear numeration system finite?

```toml
id = "law:zero-automaton-recognisability-minimal-polynomial"
kind = "law"
notation = "U = (u_n) strictly increasing integers, u_0 = 1, sup u_{n+1}/u_n < ∞; K the largest digit of a greedy U-representation; π_U(d_k…d_0) = Σ d_i u_i; Z(U,γ) = {f ∈ {−γ,…,γ}* : π_U(f) = 0}; E the shift (Eu)_n = u_{n+1}; P_U ∈ Z[X] the minimal (monic) polynomial annihilating U under E; M_β the minimal polynomial of β; Φ_k the k-th cyclotomic polynomial; [p]_X = 1 + X + … + X^{p−1}"
standing = "mixed: (iii) source-stated for P_U = M_β (acow Thm 7.3.9) with an independently-proved X^e extension; (i), (ii), the corollaries and the canonical-system closed form independently-proved (no second reader yet); all corroborated by computational-evidence"
statement = "(i) If P_U has a cyclotomic factor, Z(U,γ) is not recognisable for every γ ≥ max(K, ‖P_U/Φ_k‖_∞). (ii) If P_U has a simple root β > 1 strictly dominating all its other roots in modulus, and an irreducible factor R ∉ {X, M_β}, then Z(U,γ) is not recognisable for every γ ≥ max(K, ‖P_U/R‖_∞). (iii) If P_U = X^e M_β with β Pisot, Z(U,γ) is recognisable for every γ. Hence, for β simple, strictly dominant and Pisot, Z(U,γ) is recognisable for all γ iff P_U = X^e M_β. For a canonical system U_β with eventually periodic d*_β(1) = s_1…s_N (s_{N+1}…s_{N+p})^ω, P_U = B / gcd(B, [p]_X), where B is the extended beta polynomial."
hypotheses = "U linear recurrent; integer digits; recognisable = accepted by a finite automaton (equivalently finitely many residuals)"
sources = ["acow / acow-ms, manuscript pp. 222–225, ch. 7 §7.3.3, Theorem 7.3.9, Propositions 7.3.10–7.3.11, Corollary 7.3.12; printed pages unknown", "acow / acow-ms, manuscript pp. 221–222, Theorem 7.3.8 (canonical systems U_β)", "acow / acow-ms, manuscript p. 212, Corollary 7.2.10 (Parry condition)", "acow / acow-ms, manuscript p. 233, Problem 7.3.1 (extended beta polynomials; Hollander 1998)", "acow / acow-ms, manuscript p. 235, Notes (Frougny 1992, Frougny–Solomyak 1996, Bruyère–Hansel 1997 cited; not read here)"]
dependencies = ["construction:linear-numeration-zero-automaton (library/constructions/numeration-zero-automata.md: carry automaton, Fibonacci window, minimality, normaliser)", "Myhill–Nerode: a language is recognisable iff it has finitely many residuals", "Kronecker: a monic integer polynomial with all roots of modulus ≤ 1 and non-zero constant term is a product of cyclotomic polynomials"]
evidence = ["research/transformations-and-realisations/linear-numeration-zero-automata/log.md", "research/transformations-and-realisations/linear-numeration-zero-automata/verify.py", "research/transformations-and-realisations/linear-numeration-zero-automata/results.txt", "research/transformations-and-realisations/linear-numeration-zero-automata/census.py", "research/transformations-and-realisations/linear-numeration-zero-automata/census.tsv"]
```

## What the source states

Lothaire, *Algebraic Combinatorics on Words*, ch. 7, §7.3.3 (manuscript `acow-ms`, pp. 222–225;
standing **source-stated**). Let U = U_β be the canonical numeration system of a Pisot number β
and suppose U obeys a linear recurrence whose characteristic polynomial **is the minimal
polynomial** of β. Then normalisation on any alphabet of non-negative integers is computed by a
finite transducer (Theorem 7.3.9). The core is Proposition 7.3.11, which shows that Z(U,γ) is
recognisable. On prefixes f of zero words it bounds the values π_U(f0^n), n < m, using
u_n = Σ λ_i α_i^n and |α_i| < 1 for the conjugates. The text adds, without proof, that the result
extends to non-canonical U with the same characteristic polynomial (p. 225). The Notes (p. 235)
attribute a negative result for minimal polynomials of non-Pisot Perron numbers to
Frougny–Solomyak 1996. That paper was not read here, and its content beyond the one-line summary is
**unknown**.

The source does not say what happens when the recurrence polynomial of U has extra factors.
This happens even for canonical systems: for the smallest Pisot number, d_β(1) = 10001, and the
recurrence polynomial is X⁵ − X⁴ − 1 = (X³ − X − 1)(X² − X + 1).

## Relation to existing library records

[numeration-zero-automata](../constructions/numeration-zero-automata.md)
(`construction:linear-numeration-zero-automaton`, merged in #32) gives the carry automaton for any
linear U, the exact Fibonacci window, minimality and the normaliser. It refutes the hypothesis on
two examples: u_n = n + 1, with P_U = (X − 1)², and u_n = 2F_n − 1, with P_U = (X − 1)(X² − X − 1).
In both, the digit sum separates classes. Both are instances of (i) with the factor Φ_1 = X − 1.
For u_n = n + 1, z = P_U/Φ_1 = X − 1 is the word 1 1̄, and π_U(z^j 0^n) = j. This record
supplies the general mechanism. It covers every root of unity, not only 1, where no digit-sum
invariant is available: for Φ_6 the separating invariant is the 6-periodic functional c. It also
covers non-cyclotomic extra factors, and gives the converse (iii). Together these yield the
dichotomy and the classification of canonical systems.

## One identity drives everything

For a digit word z = z_k…z_0, write z(X) = Σ z_i X^i. Then

  π_U(z 0^n) = Σ_i z_i u_{i+n} = (z(E)u)_n.        (★)

Appending zeros multiplies z(X) by X, and concatenation acts as
z(X)·w(X) ↦ z(X)X^{|w|} + w(X). The module Q[X]·u is isomorphic to Q[X]/(P_U), because the
annihilator of u is (P_U). Hence (z(E)u) has minimal polynomial P_U / gcd(P_U, z).
For z = P_U/R with R an irreducible factor of P_U, the sequence c(n) = π_U(z0^n) is **non-zero
and annihilated exactly by R**.

## (i) Cyclotomic factors kill recognisability (independently-proved)

Let Φ_k | P_U. Take z(X) = X^s P_U(X)/Φ_k(X) with s chosen so that |z| ≡ 0 (mod k), and assume
γ ≥ ‖P_U/Φ_k‖_∞ so that z is a word over {−γ,…,γ}. Then c(n) = π_U(z0^n) is non-zero and
k-periodic, because Φ_k | X^k − 1. By (★) and |z| ≡ 0 mod k,

  π_U(z^j 0^n) = Σ_{i<j} c(n + i|z|) = j·c(n).

Fix n₀ with c(n₀) ≠ 0. For each j, let h_j be the greedy representation of |j c(n₀)|, negated
if j c(n₀) > 0 and padded with leading zeros to a length ≡ n₀ (mod k). Its digits lie in
{−K,…,K} ⊆ {−γ,…,γ}. Then z^j h_j ∈ Z, while π_U(z^{j′} h_j) = (j′ − j)c(n₀) ≠ 0 for
j′ ≠ j. The prefixes z^j therefore have pairwise distinct residuals, so Z(U,γ) is not
recognisable. ∎ No dominance or Pisot hypothesis is used.

## (ii) Non-cyclotomic extra factors kill recognisability (independently-proved)

Assume β is a simple root of P_U whose modulus strictly exceeds that of every other root. Then
u_n ~ λβ^n with λ > 0. Let R ∉ {X, M_β} be an irreducible factor of P_U; case (i) already covers
cyclotomic R. Put z = P_U/R and c(n) = π_U(z0^n). The roots of R are simple and have modulus
< β, so |c(n)| ≤ C r^n for some r < β, which is o(u_n). The sequence c is not eventually
periodic: otherwise R | X^N(X^p − 1), which forces R = X or R cyclotomic. For t < t′ there are
therefore arbitrarily large L with c(t+L) ≠ c(t′+L). Choose one with |c(t+L)| < u_L, and let h
be the negated greedy representation of c(t+L), padded to length L. Then z0^t h ∈ Z and
π_U(z0^{t′}h) = c(t′+L) − c(t+L) ≠ 0. The prefixes z0^t, t ≥ 0, have pairwise distinct
residuals. ∎

## (iii) The positive side (source-stated, extended)

If P_U = M_β with β Pisot, Proposition 7.3.11 gives recognisability for every γ. Its argument uses
only that U obeys the recurrence of M_β, not that U is canonical. A factor X^e changes nothing
essential: the closed form u_n = Σ λ_i α_i^n then holds for n ≥ e. The finitely many
exceptional terms add at most γ·Σ_{j<e}|u_j − Σλ_iα_i^j| to the bound of Claim 1, and Claims 2–3
go through unchanged. (Independently-proved extension; routine.)

**Corollary (dichotomy).** Let β be a simple, strictly dominant root of P_U, and let β be Pisot.
Then Z(U,γ) is recognisable for every γ iff P_U = X^e M_β. Every other monic integer factor Q of
P_U/(X^e M_β) has either a cyclotomic factor or a root of modulus > 1 (Kronecker), and
(i) or (ii) applies.

**Corollary (normalisation).** When Z(U,γ) is not recognisable:
- Normalisation on the signed alphabet {−γ,…,γ} is not computed by any finite transducer. With the
  normal representation of 0 equal to ε, Z(U,γ) is the preimage of {ε}, and preimages of rational
  sets under rational relations are rational.
- Normalisation on {0,…,γ} is not computed by any letter-to-letter finite transducer working on
  inputs padded with leading zeros. Such a transducer has a synchronous graph G. Then G∘G⁻¹ is
  synchronous, and Z(U,γ) is its image under the letter-to-letter map (a,b) ↦ a − b.

Whether every finite transducer computing normalisation can be synchronised here would need a
bounded-length-difference synchronisation theorem from outside the pinned source: **unknown**
in this record.

## Canonical systems: which factors survive (independently-proved)

Let d*_β(1) = s_1…s_N (s_{N+1}…s_{N+p})^ω be the quasi-greedy expansion of 1. The recurrence of
Theorem 7.3.8 reads (1 − D(X))U(X) = 1/(1 − X) with D(X) = Σ s_i X^i. Clearing the period gives

  U(X) = [p]_X / Q(X),   Q(X) = (1 − X^p)(1 − Σ_{i≤N} s_i X^i) − X^N Σ_{i=1}^{p} s_{N+i} X^i.

Q(0) = 1, so the reciprocal B of Q is the extended beta polynomial of Problem 7.3.1. Since
deg [p]_X < deg Q, no X-factor appears, and

  **P_{U_β} = B / gcd(B, [p]_X).**

For a finite d_β(1) = t_1…t_m one has p = m and B = X^m − Σ t_i X^{m−i}. A cyclotomic factor
Φ_k (k > 1) of B keeps its multiplicity when k ∤ p and loses exactly one copy when k | p
([p]_X is squarefree). Φ_1 = X − 1 is never cancelled, since [p]_X(1) = p ≠ 0.

## Examples

| system | P_U | verdict |
|---|---|---|
| Fibonacci, Tribonacci | M_β | recognisable; minimal trim Z sizes γ=1,2,3: 5, 29, 65 (as in #32) and 7, 91, 337 (γ=3 new here) |
| U_β, d_β(1) = 1101 (β ≈ 1.75488) | B = M_β·Φ_2, but Φ_2 ∣ [4]_X, so P_U = M_β | recognisable although the source's literal hypothesis fails; sizes 13 (γ=1), 153 (γ=2) |
| U_β, d_β(1) = 10001 (smallest Pisot, β ≈ 1.32472) | (X³ − X − 1)Φ_6, Φ_6 ∤ [5]_X | **not recognisable already for γ = 1**; z = 1 0 1̄ 1̄ 0 0, c = (−1,−1,0,1,1,0) periodic |
| u_n = F_{n+1} − 1 = 1,2,4,7,12,… | (X² − X − 1)(X − 1) | not recognisable for γ = 1; z = 1 1̄ 1̄ gives π(z^j 0^n) = j (same mechanism as #32's 2F_n − 1) |
| u_n = G_n + 2^{⌊n/2⌋} = 1,2,3,4,7,9,16,… | (X² − X − 1)(X² − 2) | not recognisable for γ = 1 by (ii); z = 1 1̄ 1̄ |

Census (`census.tsv`) of all 17,342 admissible d*_β(1) with digits ≤ 3 and |pre| + |per| ≤ 7.
Berlekamp–Massey over Q agrees with the closed form on all of them. Among the 4,637 Pisot cases:

- 4,377 have P_U = M_β, so Z is recognisable for every γ; in 294 of these the source's literal
  hypothesis fails and cancellation by [p]_X rescues it;
- 257 have a surviving cyclotomic factor;
- 3 have a surviving non-cyclotomic factor, X³ + X² − 1, e.g. d*_β(1) = 22(20101)^ω.

In the last two groups Z is not recognisable for large γ.

## Boundaries and what remains open

- Trim = minimal. When P_U = M_β is Pisot, every instance computed here had pairwise
  inequivalent trim carry vectors (Tribonacci γ = 1, 2, 3; d_β(1) = 1101 with γ = 1, 2, 3; 597
  states at γ = 3). Under the extra factor X − 1 they are not: 1,533 trim vectors collapse to 1,013
  classes. #32 proves minimality for Fibonacci. The general case is a **conjecture**: the
  difference of two carry sequences is a non-zero M_β-sequence dominated by its β-term, so it
  vanishes only finitely often, but the missing step is #32's open ingredient, infinitely many
  accepted lengths from every useful state.
- The thresholds γ₀ above are sufficient, not proved sharp. When γ₀ = 1 (three examples above)
  the result covers every non-trivial alphabet.
- Not settled here (**unknown**): P_U = X^e M_β with β not Pisot, and roots of equal maximal
  modulus. The source attributes a negative result in the first case to Frougny–Solomyak 1996,
  which was not read here.
- Relation of (i)–(ii) to the literature cited in the Notes: **unknown** (not read). These are
  independent proofs, not reconstructions of those papers.
