+++
id = "structure.central-local-periods-of-infinite-words"
kind = "structure"
notation = "one-sided x = x_0 x_1 ...; two-sided x = ... x_{-1} x_0 x_1 ...; position j: the cut between x_j and x_{j+1}; ord(z) = |z|/p(z); rho_alpha(x, j) in N u {+inf}: least period of a central repetition of order >= alpha at j; M_alpha(x) = sup_j rho_alpha(x, j); U(x) = sup of the lengths of unbordered factors; ell_alpha(x, i): least period of a left repetition of order >= alpha at the prefix of length i; L_alpha(x) = sup_i ell_alpha(x, i)"
standing = "source-stated definitions (acow ch. 8, secs. 8.1-8.3, manuscript pp. 238, 249-255, 258-260); window criterion and the order < 2 lemma independently proved here (no second reader); computational evidence in research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.out"
statement = "On a one-sided infinite word, a central repetition of order >= alpha with period p exists at position j iff x_t = x_{t+p} for every t in [max(0, j - h + 1), j + h - p], h = ceil(alpha p / 2); letters left of x_0 are free, and no repetition is right external. On a two-sided word the same test holds without the clamp at 0. Consequence (proved here): on every one-sided infinite word, every position carries a left-external central repetition of every order alpha < 2, so rho_alpha(x, j) is finite for all j when alpha < 2; central repetitions of order < 2 carry information about one-sided words only when they are required to be internal."
hypotheses = ["alphabet arbitrary", "alpha > 1 real (rational in the computations; phi^2 handled exactly by integer square roots)", "'a repetition of order alpha' read as order >= alpha, as in the definition of rho_alpha (ms p. 250)"]
sources = [
  "acow; acow-ms; manuscript p. 238; ch. 8, sec. 8.1.1; order ord(w) = |w|/p(w), borders, unbordered words",
  "acow; acow-ms; manuscript pp. 249-251; ch. 8, sec. 8.2, 8.2.1; pointed word, matching pair, central repetitions (internal, left and right external), rho_alpha, P_alpha, C_alpha, Z_alpha, S_alpha; Examples 8.2.1-8.2.2",
  "acow; acow-ms; manuscript pp. 254-255; ch. 8, sec. 8.2.2; left repetitions, ell_alpha, Q_alpha, K_alpha; Examples 8.2.9-8.2.10",
  "acow; acow-ms; manuscript pp. 258-260; ch. 8, sec. 8.3.1; one-sided and two-sided infinite words, periodic, eventually periodic, recurrent; rho_alpha may be +inf; the abbb... and ...bbabb... examples; M_alpha",
  "acow; acow-ms; manuscript p. 263; ch. 8, sec. 8.3.1; U(x)",
  "acow; acow-ms; manuscript p. 267; ch. 8, sec. 8.3.2; L_alpha(x)",
]
dependencies = ["library/constructions/critical-factorisation/local-period.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/laws/infinite-word-local-period-characterisations.md"]
evidence = ["research/factorisation-and-periodicity/acow8-infinite-words-local-periods/LOG.md", "research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.py", "research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.out"]
+++

# Central and left local periods of infinite words

Manuscript pages of `acow-ms`; printed-edition locators unknown. This record carries the finite-word notion of [central local period](../constructions/critical-factorisation/local-period.md) to one-sided and two-sided infinite words, where the two ends behave differently. The characterisations that use it are in [infinite-word-local-period-characterisations](../laws/infinite-word-local-period-characterisations.md).

## Formation (source-stated, pp. 249-250, 258-260)

A pair (x, y) *matches* the cut j when x is suffix-comparable with the part to the left of the cut and y is prefix-comparable with the part to the right. A *central repetition of order α* at j is z = xy with |x| = |y| matching j and ord(z) = |z|/p(z) ≥ α. It is internal when x is a suffix of the left part, left external when the left part is a proper suffix of x, right external symmetrically. ρ_α(x, j) is the least p(z) over such z, +∞ if there is none.

- **One-sided** x = x_0 x_1 ⋯: the left part at j is x_0 ⋯ x_j, the right part is infinite, so nothing is right external. Letters of z to the left of x_0 are unconstrained.
- **Two-sided**: both parts are infinite; every central repetition is internal, and ρ_α can still be +∞ (the source's example …bbbabbb… at the cuts beside a, for α ≥ 2).
- Indexing: the source writes one-sided words both as x_0 x_1 ⋯ (Theorems 8.3.4-8.3.12, 8.3.18) and as a_1 a_2 ⋯ (Theorem 8.3.17), and for the two-sided example it calls the cuts beside y_0 "positions 0 and 1". Statements below are invariant under the choice; constants such as k are reported with their indexing.

## Window criterion (independently proved; agrees with the finite-word record)

Fix p and α, and let h = ⌈αp/2⌉. A word z of length 2h centred at j with period p and order ≥ α exists iff every pair of *known* letters p apart inside the window agrees: x_t = x_{t+p} for t ∈ [max(0, j−h+1), j+h−p] (one-sided; drop the max for two-sided). Sufficiency: fill each free letter z_t (t < 0) with the known letter z_{t+p} when t + p is known, otherwise arbitrarily, consistently along each residue class mod p; then z has period p and |z|/p(z) ≥ 2h/p ≥ α. Necessity is immediate. A larger h only adds constraints, so ρ_α(x, j) is the least p passing the test with h = ⌈αp/2⌉, and the repetition found is internal iff j − h + 1 ≥ 0. The implementation reproduces the ρ_2 and ρ_1.6 rows of Example 8.2.2 and the ℓ_2 and ℓ_2.65 rows of Example 8.2.10 exactly (K0 in `lp.out`).

## Order below 2 is free on one-sided words (independently proved here)

**Lemma.** Let x be any one-sided infinite word, j ≥ 0 and 1 < α < 2. Then x has a left-external central repetition of order ≥ α at j; in particular ρ_α(x, j) < ∞.

*Proof.* Choose p > 2(j + 2)/(2 − α). Then h = ⌈αp/2⌉ < αp/2 + 1, so p − h > p(1 − α/2) − 1 > j + 1, i.e. j + h − p < 0. The test range [max(0, j−h+1), j+h−p] is empty, so the window criterion holds, and j − h + 1 < 0 makes the repetition left external. ∎

Checked (K8b): 300 random ternary words, positions j < 30, α ∈ {3/2, 19/10, 39/20}, no failure. Consequences:

- The source's statement that abbb⋯ has, at position 0, "no central repetition of order α for any α > 1" (p. 259) holds exactly for α ≥ 2; for 11/10, 3/2 and 19/10 the least periods are 3, 4 and 20 (K7). The two-sided example …bbbabbb… (p. 260) fails in the same way without free letters: at either cut beside a, z = b^{h−1}a·b^h has period h + 1 and order 2h/(h+1), which exceeds any α < 2 for large h; the computed least periods for α = 11/10, 3/2, 19/10 are again 3, 4, 20, and none exists for α ∈ {2, 5/2}. Under the "order exactly α" reading both statements fail too (abbb⋯ at 0: bba·bbb has period 4, order exactly 3/2).
- In Theorem 8.3.7 the direction "recurrent ⇒ a central repetition of every order α < 2 at every position" needs no hypothesis, and the non-recurrent word a^m b a^ω, offered as tightness, has repetitions of every order below 2 everywhere for the same reason (K8 confirms order ≥ 2 − 1/m at every checked position).
- For order α < 2 the informative one-sided notions are the *internal* repetitions, which is what Lemma 8.3.13 and Theorem 8.3.12 use.
- For α ≥ 2 nothing is free: a central z of order ≥ α ≥ 2 has p ≤ 2h/α ≤ h, its right half is entirely known and x_j is known, so the known stretch [max(0, j−h+1), j+h] has length ≥ h + 1 and period p, hence order ≥ (h + 1)/p > α/2 ≥ 1, and, when α ≥ 2 + 2ε, order > 1 + ε. This is the argument behind the source's remark that a (1+ε)-power-free recurrent word has no central repetition of order ≥ 2 + 2ε anywhere (p. 262, source-stated, sketch here).

## Left local periods (source-stated, pp. 254-255, 267)

At the prefix a_1 ⋯ a_i a left repetition of order α is a word z of order ≥ α suffix-comparable with the prefix; ℓ_α(x, i) is the least p such that the suffix of length min(i, ⌈αp⌉) has period p (internal iff ⌈αp⌉ ≤ i). For order > φ² (φ² = (3+√5)/2 irrational) the required length is ⌊φ²p⌋ + 1, computed exactly as (3p + ⌊√(5p²)⌋) div 2 + 1. Unlike ρ_α, ℓ_α is defined at every point of a one-sided word for every α > 1 (the whole prefix, extended leftwards, is a repetition of its own period).

## Boundary cases

- ρ_α(x, j) ≤ p whenever x is periodic with period p and j ≥ p − 1 (internal square of period p); for j < p − 1 the left-external square of period p exists as well, so ρ_2 ≤ p everywhere on a periodic word (K2).
- On a periodic word with period P, ρ_2(x, j) depends only on j mod P once j ≥ P − 1, and every unbordered factor has length ≤ P (a longer factor has period P < its length, hence a border): this is what makes K2 exact.
- U(x) = +∞ does not mean unbordered factors of every length exist: a(ab)^ω has none of length 4, yet has unbordered factors of length ≥ 40 in its prefix of length 200 (K3b, K3b′).
