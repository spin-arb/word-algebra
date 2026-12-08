# Numeration in Gaussian-integer and algebraic bases: residue systems, the bases -n +/- i, representability of the plane

```toml
id = "law:gaussian-integer-numeration"
kind = "law"
notation = "beta = a + bi in Z[i], N = a^2 + b^2 its norm, delta = gcd(a, b); A a finite digit set; (beta, A) an integral numeration system when every Gaussian integer has a unique representation d_k..d_0 over A (no leading zero); <z>_beta that representation; for an algebraic integer beta with minimal polynomial X^m + p_{m-1} X^(m-1) + ... + p_0, the same notion on Z[beta] (Problem 7.4.6)"
standing = "mixed: Theorems 7.4.1 (Gauss), 7.4.3 (Katai-Szabo), 7.4.4, 7.4.7 (Thurston), Prop 7.4.2 source-stated with proofs; a shorter case analysis for Theorem 7.4.3 independently-proved; Problems 7.4.1, 7.4.2, 7.4.6(1), 7.4.6(5) independently-checked; Prop 7.4.6 treated in construction:carry-normalisation-transducer (refuted as printed); all corroborated by computational-evidence (no second reader)"
statement = "With digits {0..N-1}, (a + bi, A) is an integral numeration system exactly for beta = -n +/- i (n >= 1); then every complex number has a (not necessarily unique) representation with a fractional part. Uniqueness given existence is equivalent to A being a complete residue system mod beta containing 0, and for a quadratic integer beta with digits {0..|p_0|-1} the system is integral iff p_0 >= 2 and -1 <= p_1 <= p_0."
hypotheses = "beta a non-zero Gaussian integer (or algebraic integer of modulus > 1 for Problem 7.4.6); digits as stated in each item."
sources = ["acow / acow-ms (livre.ps sha256 8b0beed1…20218), manuscript pp. 226-231, ch. 7 sec. 7.4: Theorem 7.4.1, Prop 7.4.2, Theorem 7.4.3 with proof (pp. 227-228), Theorem 7.4.4 with proof (pp. 228-229), Example 7.4.5 and Figure 7.5 (p. 230), Prop 7.4.6 (p. 230), sec. 7.4.2 Theorem 7.4.7 with proof (p. 231); printed pages unknown", "acow / acow-ms, manuscript pp. 233-234, Problems 7.4.1-7.4.6", "acow / acow-ms, manuscript pp. 235-236, Notes (Katai-Szabo 1975, Knuth 1988, Gilbert 1981/1994, Katai-Kovacs 1981, Thurston 1989, Kenyon 1992, Petronio 1994, Grabner et al. 1998, Safer 1998; the Notes pages were read, the works they cite are named only)"]
dependencies = ["construction:carry-normalisation-transducer (library/constructions/carry-normalisation-transducers.md: normalisation in base -n+i, Prop 7.4.6 and its refutation)"]
evidence = ["research/transformations-and-realisations/acow7-numeration-transducers/LOG.md", "research/transformations-and-realisations/acow7-numeration-transducers/numeration.py", "research/transformations-and-realisations/acow7-numeration-transducers/numeration.out (part f)"]
```

## Residue systems and uniqueness (source-stated, pp. 226-227)

**Theorem 7.4.1 (Gauss).** For beta = a + bi != 0 of norm N with delta = gcd(a, b), the set {p + iq : 0 <= p < N/delta, 0 <= q < delta} is a complete residue system of Z[i] modulo beta; when a, b are coprime this is {0, ..., N-1}. *Checked:* every Gaussian modulus of norm <= 100 (316 moduli): N elements, pairwise incongruent (z is divisible by beta iff z times the conjugate of beta is divisible by N componentwise).

**Prop 7.4.2.** If every Gaussian integer has an integer representation over A, these are unique iff A is a complete residue system mod beta containing 0. (Uniqueness: two representations differ first in the last digit, which then agree mod beta. Necessity: two congruent digits c, d give c - d = beta q, and q's representation followed by d is a second representation of c.) *Checked:* in base -1 + i (words of length <= 10) and -2 + i (length <= 5) no two words without leading zero share a value.

## The bases -n +/- i (source-stated, pp. 227-228, with a shorter case analysis)

**Theorem 7.4.3 (Katai-Szabo).** With A = {0, ..., N-1}, (beta, A) is an integral numeration system iff beta = -n +/- i, n >= 1.

*Source's argument.* For coprime a > 0, z = (1 - a) + ib has no representation: z(1 - beta) = a^2 + b^2 - 2a + 1 is a digit y, and expanding y = z - beta z along a representation forces all digits to vanish, so a = 1, b = 0. For a < 0 and b != +/-1: Im beta = b divides Im beta^k for every k, so b divides the imaginary part of every represented number, and i is not represented. For beta = -n + i: z = x + iy = y beta + (x + ny); beta^2 + 2n beta + n^2 + 1 = 0 lets one write z with nonnegative coefficients; the identity n^2 + 1 = beta^3 + (2n-1) beta^2 + (n-1)^2 beta (both sides have digit sum n^2 + 1) lets the division by n^2 + 1 carry upward without increasing the digit sum, which therefore stabilises, and the remainder must then be divisible by every power of beta, hence 0. The conjugate base -n - i follows by complex conjugation.

*Simplification (independently-proved).* The source treats a = 0 separately (beta = bi, |b| >= 2) through the fractional representation of i from Problem 7.4.2. That is unnecessary: the divisibility argument for a < 0 uses only Im beta = b, so it rules out every a <= 0 with |b| >= 2 directly; a = 0, |b| = 1 has |beta| = 1; and non-coprime (a, b) fails Prop 7.4.2 because {0..N-1} is not a complete residue system (Theorem 7.4.1).

*Checked:* among all a + bi with |a|, |b| <= 5 and N >= 2, the division algorithm (digit = the unique element of A congruent to z, then z := (z - digit)/beta, until 0 or a repeat) represents every z with |Re z|, |Im z| <= 30 exactly for the ten bases -n +/- i, n = 1..5; both identities hold and <n^2 + 1> = 1 (2n-1) (n-1)^2 0 for n <= 20; z = (1 - a) + ib is unrepresented for every coprime a > 0 tested.

**Theorem 7.4.4.** In base -n +/- i with A = {0..n^2} every complex number has a representation with finitely many integer digits and infinitely many fractional digits (not necessarily unique): approximate z by Gaussian integers divided by beta^k, bound their integer parts using the discreteness of Z[i], and extract a convergent digit sequence by a compactness (diagonal) argument. Pointed at; not computed.

**Example 7.4.5 / Figure 7.5.** The numbers with zero integer part in base -1 + i (fractional parts of bounded length, in the limit) form a tile with fractal boundary that tiles the plane (the twin dragon). Figure pointed at by number only; not recomputed.

**Prop 7.4.6** (normalisation by a right subsequential transducer in base -n + i, restricted to words without leading zero) is false as stated; see library/constructions/carry-normalisation-transducers.md, where the carry machine is checked and the obstruction (u_k = 1 2 2 0^k 1 versus v_k = 1 2 1 0^k 1 in base -1 + i) is proved.

## Representability of the plane (source-stated, p. 231)

**Theorem 7.4.7 (Thurston).** If |beta| > 1, 0 is in A, and some bounded neighbourhood V of 0 satisfies beta V contained in V + A, then every complex number has a representation sum_{j <= m} d_j beta^j. Proof: scale z into V by a power of beta, then repeatedly write beta z_j = z_{j+1} + d_{j+1} with z_{j+1} in V; the error z_j beta^-j tends to 0. Pointed at; not computed.

## Problems (pp. 233-234)

- **7.4.1.** (1) Base 3 with the nine digits {-1, 0, 1} + i{-1, 0, 1}: a complete residue system mod 3, and every Gaussian integer with |Re|, |Im| <= 40 is represented (hence uniquely, Prop 7.4.2); the two-row digit notation separates real and imaginary parts. (2) Base 2 with the same digits: not unique (1 = <1> = <1, -1>, since 2 - 1 = 1; also -1, i, -i have two representations of length <= 4). Checked.
- **7.4.2.** Base +/-bi (b >= 2) with digits {0..b^2-1}: every Gaussian integer has a unique representation d_k..d_0.d_-1 (one fractional digit). *Note (independently-proved):* {0..b^2-1} is not a complete residue system mod bi (Theorem 7.4.1 with delta = b), so the statement is not an instance of Prop 7.4.2. Integer representations in base bi reach only {w : b divides Im w}, and there the digit is forced to Re w mod b^2 (this keeps the quotient inside the same sublattice), which gives existence and uniqueness for beta z, hence for z with one fractional digit. Checked for +/-2i, +/-3i on |Re|, |Im| <= 25 (existence) and all words of length <= 7 (b = 2) or <= 5 (b = 3) (no duplicate value). The real-plane representability clause is pointed at.
- **7.4.3** (polygonal representations, base 2 with the fourth roots of unity), **7.4.4** (the fractional set W is the unique compact set with beta W = W + A), **7.4.5** (weakly proper representations are recognisable for complex Pisot bases): pointed at only.
- **7.4.6.** (1) For an algebraic integer beta with minimal polynomial ending in p_0, {0..|p_0|-1} is a complete residue system of Z[beta] mod beta. In the quadratic case, independently-proved: x + y beta is divisible by beta iff p_0 divides x (write x + y beta = beta(u + v beta) and use beta^2 = -p_1 beta - p_0). (2)-(4) uniqueness, field representability and the characterisation by conjugates and the congruence condition: pointed at. (5) For quadratic beta with digits {0..|p_0|-1}, (beta, A) is integral iff p_0 >= 2 and -1 <= p_1 <= p_0. *Checked:* for all 407 irreducible X^2 + p_1 X + p_0 with 2 <= |p_0| <= 12 and -6 <= p_1 <= 14, the division algorithm represents every x + y beta with |x|, |y| <= 20 exactly when the criterion holds (no disagreement), including real quadratic bases such as X^2 + 5X + 5.

## Boundaries

- All checks are on finite boxes; "every Gaussian integer" is source-stated or proved, never established by the boxes alone.
- Printed (2002) pages unknown; Figure 7.5 not recomputed.
