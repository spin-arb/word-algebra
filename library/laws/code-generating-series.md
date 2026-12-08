+++
id = "law.code-generating-series"
kind = "law"
notation = "X ⊂ A*; u_n = Card(X ∩ Aⁿ); f_X(z) = Σ u_n zⁿ; ρ_X the radius of convergence of f_X (ρ_X ≥ 1/Card A); F(X) the set of factors of words of X; + denotes unambiguous union, products are unambiguous when each element factors once"
standing = "source-stated (sec. 1.4: Props. 1.4.1, 1.4.3, 1.4.7, Lemmas 1.4.4, 1.4.5, Examples 1.4.2, 1.4.6, 1.4.8; Problem 1.2.2); independently-proved (repaired inequality in Prop. 1.4.7; Problem 1.2.2 reduced to the growth of the avoiders of one word); located defects (the inequality b_n ≤ a_n + ... + a_{n+k+ℓ} printed in the proof of Prop. 1.4.7 is false, conclusion intact; the hint of Problem 1.2.2 claims a strict inequality that fails; summation index in Example 1.4.8); computational-evidence (C12 of the investigation)"
statement = "Unambiguous operations act on generating series as ring operations: f_{X+Y} = f_X + f_Y, f_{XY} = f_X f_Y, and for a code f_{X*} = 1/(1 − f_X). Since every recognisable set is unambiguously rational, its generating function is rational. For a code X with f_X(α) = 1 at some 0 < α < ρ_X, ρ_{X*} = α; this holds for every nonempty rational X ⊂ A⁺ (f_X takes every positive value below ρ_X), and can fail for non-rational codes (D_a, the first-return code of balanced words, has f(ρ) = 1/2). A rational set and its set of factors have the same radius of convergence; for non-rational sets the factor set can be exponentially larger. A set missing any factor has ρ_X > 1/Card A."
hypotheses = ["A finite", "Prop. 1.4.1 and Lemma 1.4.4 need X to be a code (X ⊂ A⁺)", "Lemma 1.4.5 needs X ⊂ A⁺ nonempty and rational; in its inductive proof, ρ_{XY} = min(ρ_X, ρ_Y) needs X, Y nonempty", "Prop. 1.4.7 needs X rational (Example 1.4.8)"]
sources = [
  "acow; acow-ms; manuscript pp. 20-22; ch. 1, sec. 1.4; generating series, Proposition 1.4.1, Example 1.4.2, ρ_X ≥ 1/Card(A), Proposition 1.4.3, Lemma 1.4.4, Lemma 1.4.5, Example 1.4.6 (balanced words, D, D_a), Proposition 1.4.7, Example 1.4.8",
  "acow; acow-ms; manuscript p. 35; Problems, Section 1.2; Problem 1.2.2 with its hint",
]
dependencies = ["library/laws/acow1-recognisability-and-syntactic-monoid.md (Prop. 1.3.5: recognisable ⇒ unambiguously rational)", "library/laws/sofic-subshift-entropy.md (Theorem 1.5.14 uses Lemmas 1.4.4-1.4.5 to compute entropy)", "library/laws/pattern-occurrence-generating-functions.md (generating functions of pattern languages in Lothaire III)"]
evidence = ["research/algebra-and-congruences/acow1-monoids-automata-series/log.md", "research/algebra-and-congruences/acow1-monoids-automata-series/check.py", "research/algebra-and-congruences/acow1-monoids-automata-series/check-output.txt", "research/algebra-and-congruences/acow1-monoids-automata-series/items.tsv"]
+++

# Generating series of codes and rational sets (Lothaire II, sec. 1.4)

Manuscript pages of `acow-ms`; printed locators unknown. C12 refers to the investigation's `check.py`.

## The dictionary (pp. 20-21)

Counting words by length is a morphism from unambiguous rational expressions to power series: disjoint unions add, unambiguous products multiply, and the star of a code X becomes 1/(1 − f_X) because X* is the disjoint sum of the Xⁿ and f_{Xⁿ} = (f_X)ⁿ (Prop. 1.4.1). With Prop. 1.3.5 this proves that every recognisable set has a rational generating function (Prop. 1.4.3). *Checked:* Prop. 1.4.1 on 300 random finite codes (Sardinas–Patterson) to length 12; and, from the other side, the elimination formula of Prop. 1.3.5 evaluated as series reproduces the exact length counts of 300 random DFAs (C7, C12). Example 1.4.2: X = {b, ab} is a prefix code (the first returns of the golden-mean automaton, Fig. 1.3), f_{X*} = 1/(1 − z − z²) and Card(X* ∩ Aⁿ) = F_{n+1}; checked to n = 30.

## Radius of convergence of a star (pp. 21-22)

- *Lemma 1.4.4 (source-stated, proof given).* If X ⊂ A⁺ is a code and f_X(α) = 1 for some 0 < α < ρ_X, then ρ_{X*} = α and f_{X*} is unbounded on ]0, α[.
- *Lemma 1.4.5 (source-stated).* For nonempty rational X ⊂ A⁺, f_X is unbounded on ]0, ρ_X[, so f_X attains every positive value there. The proof inducts on an unambiguous rational expression. *Hypothesis gap:* the step "ρ_{XY} = min(ρ_X, ρ_Y)" fails when a factor is empty (∅·Y = ∅ has radius ∞), and the induction hypothesis fails for the subexpression {ε} (f = 1 is bounded). Both are harmless: an expression for a nonempty set can be pruned of ∅, and multiplying or adding {ε} to an unbounded series keeps it unbounded. The conclusion stands.
- *Example 1.4.6 (checked).* The balanced words over {a, b} form D*, D a prefix code, with f_{D*} = Σ C(2n, n) z^{2n} = (1 − 4z²)^{−1/2}, using C(−1/2, n) = C(2n, n)/(−4)ⁿ (exact to n = 40). Hence f_D = 1 − (1 − 4z²)^{1/2}: D has 2·Cat(n − 1) words of length 2n (enumerated to length 18). X = D_a, the words of D beginning with a, has f_X = (1 − √(1 − 4z²))/2, so ρ_X = 1/2 and f_X(1/2) = 1/2: f_X never reaches 1, so Lemma 1.4.4 cannot apply. The coefficient of z^{2n} in f_X is Cat(n − 1) (checked to length 18): the words of D_a are a·(Dyck word)·b, the same Catalan structure as the Dyck language whose syntactic monoid is the infinite bicyclic monoid (library/laws/acow1-recognisability-and-syntactic-monoid.md). By Lemma 1.4.5, the failure f_X(ρ_X) < 1 itself shows that D_a is not rational.

## Factors of a rational set (Prop. 1.4.7, p. 22)

*Statement (source-stated, conclusion confirmed):* for rational X, ρ_X = ρ_{F(X)}. The proof fixes a trim automaton, words u_q (initial state to q) and v_p (p to a terminal state), and observes F(X) ⊂ ∪_{p,q} u_q^{-1}Xv_p^{-1}.

**Located defect in the printed inequality.** The proof then states b_n ≤ a_n + a_{n+1} + ⋯ + a_{n+k+ℓ} (a_n, b_n the counts of X and F(X), k and ℓ the maximal lengths of the u_q and v_p). This is false. *Smallest witness:* X = {ab}, b₁ = 2 (a and b) while a₁ + ⋯ + a₅ = 1. An infinite witness: X = (ab)* with its 2-state automaton (k = ℓ = 1) has b₁ = 2 > a₁ + a₂ + a₃ = 1, and the inequality fails at every odd n ≤ 9 (C12; both computations re-read against the 100 dpi render of p. 22). The union over pairs (p, q) can map several factors to the same length of X, so each pair needs its own term. *Repair (independently proved):* the map w ↦ u_q w v_p is injective for fixed (p, q), so

b_n ≤ Σ_{p,q ∈ Q} a_{n + |u_q| + |v_p|} ≤ Card(Q)² · max_{0 ≤ j ≤ k+ℓ} a_{n+j}.

The polynomial factor Card(Q)² does not change radii of convergence, so the conclusion ρ_X = ρ_{F(X)} follows as intended. *Checked:* the repaired inequality on 134 random trim DFAs for n ≤ 9 (C12).

*Example 1.4.8 (checked).* X = {aⁿbw : |w| = n} is a prefix code with F(X) = A*, so ρ_{F(X)} = 1/2 < ρ_X = √2/2: rationality is needed. *Index slip:* the printed sum runs over n ≥ 1, but its closed form z/(1 − 2z²) is Σ_{n ≥ 0} 2ⁿz^{2n+1}, and n = 0 (the word b) is in X; checked counts 2ⁿ at length 2n + 1 from n = 0.

## Missing one factor lowers the growth (Problem 1.2.2, p. 35)

*Statement:* if F(X) ≠ A* (A with k letters) then ρ_X > 1/k. *Reduction, independently stated:* if w ∉ F(X), then X is contained in the set of words avoiding w, so ρ_X is at least the inverse of the growth rate of that set. The growth rate is the spectral radius of the automaton of proper prefixes of w (Knuth–Morris–Pratt transitions, the transition that completes w deleted). *Computed:* that spectral radius is < k for every w checked; its largest value is 1.9659 for k = 2, |w| ≤ 5 and 2.9196 for k = 3, |w| ≤ 3 (C12). This is evidence for the problem's claim in that range, not a proof. A proof for all w follows the source's hint (split by length mod |w|).

*Located defect in the hint.* For w a letter the hint concludes ρ_X > 1/(k − 1) from X ⊂ (A − w)*. The strict inequality fails for X = (A − w)* itself, whose coefficients are (k − 1)ⁿ, so ρ_X = 1/(k − 1) exactly; the correct conclusion is ρ_X ≥ 1/(k − 1) (and the case k = 1 needs separate mention). The problem's conclusion is unaffected because 1/(k − 1) > 1/k.
