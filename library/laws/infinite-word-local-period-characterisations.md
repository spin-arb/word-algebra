+++
id = "law.infinite-word-local-period-characterisations"
kind = "law"
notation = "as in library/structures/central-local-periods-of-infinite-words.md: rho_alpha, M_alpha, U, ell_alpha, L_alpha; phi = (1+sqrt5)/2, phi^2 = (3+sqrt5)/2; x = w u^omega for an eventually periodic word with preperiod w and period word u"
standing = "source-stated (acow ch. 8, sec. 8.3, manuscript pp. 258-268; Problems 8.3.1-8.3.9, pp. 271-272); computational-evidence (exhaustive or long-prefix checks K1-K10 in research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.out); three printed defects located and confirmed by computation; no second reader"
statement = "For an infinite word x: x is periodic with least period P iff M_2(x) = P iff U(x) = P (one-sided and two-sided; Theorems 8.3.4, 8.3.5, 8.3.9, Corollary 8.3.10, Theorem 8.3.11). A one-sided x is recurrent iff it has a central square at every position (Theorem 8.3.7). A one-sided x is eventually periodic iff from some position on every position carries an internal central square (Theorem 8.3.12), iff L_{phi^2}(x) is finite (Theorem 8.3.17), iff from some point on every prefix ends with an internal repetition of order > phi^2 (Theorem 8.3.18; summary Theorem 8.3.20); and periodic iff it has a central square everywhere, external at only finitely many positions (Corollary 8.3.14). The constants 2 and phi^2 are tight; none of the one-sided eventually-periodic characterisations transfers to two-sided words (Examples 8.3.6, 8.3.16)."
hypotheses = ["alpha > 1; central repetitions read as order >= alpha", "one-sided words have free letters to the left of x_0 (definition of matching, ms p. 249)", "Theorem 8.3.7's second half needs alpha >= 2; for alpha < 2 the first half holds for every one-sided word (structure record, order-below-2 lemma)", "finite checks cover only the families named in the evidence"]
sources = [
  "acow; acow-ms; manuscript p. 259; ch. 8, sec. 8.3.1; periodic, eventually periodic, aperiodic, recurrent one-sided words; periodic two-sided words; rho_alpha may be +inf; the abbb... example",
  "acow; acow-ms; manuscript pp. 259-260; ch. 8, sec. 8.3.1; Example 8.3.1, Proposition 8.3.2 with its inductive proof; the two-sided ...bbbabbb... example",
  "acow; acow-ms; manuscript pp. 260-261; ch. 8, sec. 8.3.1; Proposition 8.3.3 (proof left to the reader), M_alpha, Theorem 8.3.4 with proof, Theorem 8.3.5 (proof left to the reader)",
  "acow; acow-ms; manuscript pp. 261-262; ch. 8, sec. 8.3.1; Example 8.3.6 (v_n = a^{n^2} b^n, y_m, two-sided x_m), Theorem 8.3.7 with proof and the two tightness paragraphs, two-sided remark",
  "acow; acow-ms; manuscript pp. 263-264; ch. 8, sec. 8.3.1; U(x), Proposition 8.3.8 with proof, Theorem 8.3.9 with proof, Corollary 8.3.10 with proof, Theorem 8.3.11",
  "acow; acow-ms; manuscript pp. 264-266; ch. 8, sec. 8.3.2; Theorem 8.3.12, Lemma 8.3.13 with proof, proof of Theorem 8.3.12, Corollary 8.3.14, Remark 8.3.15, Example 8.3.6 continued, Example 8.3.1 continued (Problem 8.3.3)",
  "acow; acow-ms; manuscript pp. 266-268; ch. 8, sec. 8.3.2; Example 8.3.16 (two-sided construction), left repetitions on infinite words, L_alpha, Theorem 8.3.17 with proof, Theorem 8.3.18 with proof, Remark 8.3.19, Example 8.3.1 continued (Problem 8.3.4), Example 8.3.16 continued, Theorem 8.3.20",
  "acow; acow-ms; manuscript pp. 271-272; Problems 8.3.1-8.3.9",
  "acow; acow-ms; manuscript pp. 273-274; Notes (Ehrenfeucht and Silberger 1979, Assous and Pouzet 1979, Duval 1982, Mignosi et al. 1995 and 1998, Duval et al. 2001, Holton and Zamboni 2000, Karhumaki, Lepisto and Plandowski 1998, Shallit and Breitbart 1996, Cassaigne 1997, 1999, Vandeth 2000, Rauzy 1983); not read",
]
dependencies = ["library/structures/central-local-periods-of-infinite-words.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/constructions/critical-factorisation/local-period.md", "library/laws/fine-wilf.md"]
evidence = ["research/factorisation-and-periodicity/acow8-infinite-words-local-periods/LOG.md", "research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.py", "research/factorisation-and-periodicity/acow8-infinite-words-local-periods/lp.out", "research/factorisation-and-periodicity/acow8-infinite-words-local-periods/findings.tsv"]
+++

# Local periods characterise periodic, recurrent and eventually periodic infinite words

Manuscript pages of `acow-ms`; printed-edition locators unknown. Statements are paraphrased with their hypotheses; "checked" means agreement with exact computation over the stated family (computational evidence, not proof). Definitions, conventions and the order-below-2 lemma are in [central-local-periods-of-infinite-words](../structures/central-local-periods-of-infinite-words.md).

## The ladder

| property of x | local characterisation | source | check |
|---|---|---|---|
| periodic, least period P | M_2(x) = P | Thm 8.3.4 (one-sided), 8.3.5 (two-sided) | K2: all 3007 primitive u (binary ≤ 10, ternary ≤ 6), one- and two-sided |
| periodic, least period P | U(x) = P | Thm 8.3.9, Cor 8.3.10, Thm 8.3.11 | K2, same family |
| recurrent (one-sided) | a central square at every position | Thm 8.3.7 | K10: Fibonacci (196 416 positions), Thue-Morse (8 192); K3a: 3 276 non-periodic w u^ω each have a square-free position |
| U(x) < ∞ ⇒ recurrent | — | Prop 8.3.8 | K3b′: every non-periodic w u^ω tested has unbordered factors of length ≥ 40 |
| eventually periodic | internal central square at every j ≥ k | Thm 8.3.12, Lemma 8.3.13 | K3c: least k ≤ \|w\| + \|u\| on all 3 276 words, and attained |
| eventually periodic | L_{φ²}(x) < ∞, and the period of the periodic tail is ≤ L_{φ²}(x) | Thm 8.3.17 | K3d |
| eventually periodic | internal left repetition of order > φ² at every point ≥ h | Thm 8.3.18, 8.3.20 | K3d: least h ≤ \|w\| + 3\|u\| (1-indexed points), attained |
| periodic (one-sided) | central square everywhere, external only finitely often | Cor 8.3.14 | follows from 8.3.7 and 8.3.12 |

## Arguments that carry elsewhere (source-stated, paraphrased)

- **Critical factorisation lifts to infinite words** (Thm 8.3.4). If x has period P but M_2 < P, a factor v of length 2P has P_2(v) ≤ M_2 < P; the [critical factorisation theorem](../constructions/critical-factorisation/critical-factorisation-theorem.md) makes P_2(v) a period of v, [Fine and Wilf](fine-wilf.md) gives v the period gcd(P, P_2(v)), and Prop 8.3.3 (a factor of length ≥ P with a period dividing P transmits it to x; Lemma 8.1.3 on infinite words) contradicts minimality. Conversely, from a position Z where M_2 is attained, any window around Z and i has Z as a critical point, so its period is M_2 and x_i = x_{i+M_2}.
- **Recurrence from squares** (Thm 8.3.7). Record positions j_i where ρ_2 strictly exceeds all earlier values; j_i is then the least critical point of the prefix ending at j_i + ρ_2(x, j_i), so by Cor 8.2.6 its minimal square is left external, i.e. x_0 ⋯ x_{j_i} reoccurs. Unboundedly many prefixes reoccur, hence all do.
- **Unbordered minimal squares** (Thm 8.3.9). The root of a minimal central square is unbordered (Prop 8.2.4), so U(x) bounds every ρ_2 once squares exist everywhere; Prop 8.3.8 provides them from U < ∞ by an induction on the length of a non-reoccurring prefix, through the shortest border of a long factor.
- **Internal squares bound local periods** (Lemma 8.3.13). Minimise j − ρ_2(x, j) over j ≥ k (positive by internality); the next position whose local period jumps would, by Cor 8.2.7 applied to the window between them, have a smaller value of j − ρ_2.
- **Left repetitions of order > φ²** (Thms 8.3.17-8.3.18) rest on Theorem 8.2.13 (not recorded here; sec. 8.2.2), by induction on L_{φ²}: infinitely many points with ℓ = Q force period Q, otherwise pass to a suffix with smaller maximum.

## Tightness and the two-sided failures (source-stated; checked where finite)

- **Fibonacci word** f (Prop 8.3.2): a central square at every position, and the minimal one is external exactly at j = F_n − 2 (F_0 = F_1 = 1), where ρ_2 = F_n. K1: confirmed at all 196 416 positions determined in the prefix of length F_27 = 317 811. Since f is aperiodic, M_2(f) = ∞ (the external squares have periods F_n).
- **Order 2 is tight in Lemma 8.3.13 and Theorem 8.3.12** (Example 8.3.6, read from the page image: v_n = a^{n²} b^n, y_m = v_m v_{m+1} ⋯). The printed matching pairs (a^{n²−n} b^n, a^{n²}) at the junctions and (b^{n−1} a^{n²}, b^n a^{n²−1}) inside v_n are internal and have period n² + n, giving order ≥ 2 − 2/(n+1). K6, K6b: at every position of blocks n ≤ m + 7 (m = 1..4, one- and two-sided x_i = y_{\|i\|}) a repetition of that order exists, internal at every position for m = 1, 2; the least internal period at the junction after v_n is exactly n² + n, so the local periods are unbounded although y_m is not eventually periodic.
- **Fibonacci again** (Problem 8.3.3, source-stated as a problem): for every ε, internal central repetitions of order 2 − ε exist at all large positions with bounded local periods. K9 evidence up to j < 20 000: the last position without one is 3, 11, 19 for ε = 1/2, 1/5, 1/10, and the largest internal local period afterwards is 5, 13, 21. Problem 8.3.4 (left repetitions of order φ² − ε at all large points): last exceptions 15, 130, 355 up to 20 000. For order > φ² itself, 164 points ≤ 3000 lack one, the last at 2584 = F_17, consistent with tightness of φ² in Theorem 8.3.18 (f is not eventually periodic).
- **Two-sided words** (Examples 8.3.16, 8.3.16 continued): for every α > 1 there is a non-periodic two-sided word with a central (and a left) repetition of order α at every position, built by alternately extending around the positions 0, −1, 1, −2, 2, …. Not executed.
- **No bound on the period or the preperiod from k or L** (Remarks 8.3.15, 8.3.19). x_n = (aaab)^n a^ω: K5 confirms L_{φ²}(x_n) = 4, shortest preperiod 4n, and k = 14 suffices (the least 1-indexed point is 11 for n ≥ 2, 7 for n = 1).

## Printed defects (computational evidence, each confirmed on the page image)

1. **Remark 8.3.15** (p. 266): y_n = ba^n ba^n ba^n ⋯ is said to have period n; its least period is n + 1 (K4, n = 1..12). The remark's point survives: the period is unbounded while k stays fixed. The least k with an internal central square at every j ≥ k is 1 with 0-indexed cuts (2 with 1-indexed), so "k is 2" holds as an admissible value in either indexing.
2. **abbb⋯ at position 0** (p. 259): "no central repetition of order α for any α > 1" is true only for α ≥ 2 (structure record; K7).
3. **…bbbabbb… at the two cuts beside a** (p. 260): the same, true only for α ≥ 2 (K7).

A frozen check that failed for reasons of my own formulation, not the source: K3b required unbordered factors of *every* length up to 40, which no theorem asserts; a(ab)^ω has none of length 4 (findings.tsv).

## Problem 8.3.1 asks for something impossible (independently proved; checked)

Problem 8.3.1 (p. 271, read on the page image) states that a factor v of a two-sided word with least period P has least period P when |v| ≥ 2P − 1, and then asks for a P-periodic word with a factor of length exactly 2P − 1 whose period is smaller than P. No such word exists. **Proof.** Let v be a factor with period q < P. Since v also has period P and q ≤ P − 1, P + q − gcd(P, q) ≤ 2P − 2; if |v| ≥ 2P − 2, [Fine and Wilf](fine-wilf.md) gives v the period d = gcd(P, q), a proper divisor of P, and since |v| ≥ P, Proposition 8.3.3 (Lemma 8.1.3) makes d a period of x, contradicting minimality. ∎ So the threshold of the first sentence can be lowered to 2P − 2, and the sharp value is **2P − 3**: in (a^{P−1}b)^ℤ the factor a^{P−2} b a^{P−2} has period P − 1 (P ≥ 2). Exhaustive binary check, all primitive u of length 2-10: the longest factor of u^ℤ with period < |u| has length exactly 2|u| − 3, and none of length 2|u| − 1 exists (K11 in lp.out; findings.tsv F10). The intended request was presumably a factor of length 2P − 3 or 2P − 2; which one is `unknown`.

## Other problems (source-stated; not executed)

Problems 8.3.2-8.3.9 (pp. 271-272) ask for: eventual constancy of the gaps between points m(i) with m(i+1) < 2m(i) whose central local period equals the gap (8.3.2); 8.3.3 and 8.3.4 above; two-sided left/right eventual periodicity from L_{φ²} < ∞, with P_1 = L_{φ²}(x) ≥ P_2 (8.3.5); avoidance of 1 + φ powers at the start of some word with the same factors (8.3.6, solved in Holton and Zamboni 2000 per the Notes); square suffixes uu with |u| ≤ 4 at almost all prefixes forcing eventual periodicity, with examples for |u| ≤ 5 (8.3.7, Karhumäki, Lepistö and Plandowski 1998a per the Notes); the threshold for suffix reoccurrence (8.3.8, posed by Shallit and Breibart 1996 and settled by Cassaigne 1997, per the Notes, names as printed); recurrence function R(n)/n < 2 + φ forcing periodicity (8.3.9, a conjecture of Rauzy 1983 per the Notes).
