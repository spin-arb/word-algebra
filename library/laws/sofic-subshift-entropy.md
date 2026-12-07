+++
id = "law.sofic-subshift-entropy"
kind = "law"
notation = "A finite; S a subshift of A^Z (closed and shift-invariant); F(S) its factors; S_X the two-sided words avoiding X; X(S) the minimal forbidden words; rho_L the radius of convergence of the generating series f_L(z) = sum_n Card(L cap A^n) z^n; h(S) = -log rho_{F(S)}; r_x(n) the recurrence index of x"
standing = "source-stated (Props. 1.5.1, 1.5.6, 1.5.8, Theorems 1.5.9, 1.5.11, 1.5.14, Prop. 1.5.12, Examples 1.5.2-1.5.16); located defect (the sets P and Q in Example 1.5.16, conclusion unaffected); computational-evidence (minimal forbidden words of the printed examples to length 12; entropy examples; Theorem 1.5.14 on random automata; Thue-Morse recurrence index on a finite prefix)"
statement = "A subset of A^Z is a subshift iff it is S_X for some X; it is of finite type iff X(S) is finite and sofic iff X(S) is rational, iff S is the set of labels of bi-infinite paths of a finite automaton, iff F(S) is rational. A sofic subshift is irreducible iff some strongly connected automaton recognises it. A one-sided word is uniformly recurrent iff the subshift it generates is minimal, and every nonempty subshift contains one. If X is a rational prefix code with F(S) = F(X*), then h(S) = -log r with f_X(r) = 1; for an unambiguous automaton recognising S this equals the log of the spectral radius of its letter-count matrix."
hypotheses = ["A finite (sec. 1.5 convention, p. 23); an infinite alphabet is allowed only for inverse images under literal morphisms (p. 23)", "Theorem 1.5.14: S sofic and X a rational code for S (a prefix code with F(S) = F(X*))", "Thms. 1.5.9, 1.5.11 and Prop. 1.5.12 are stated for one-sided words (p. 26)"]
sources = [
  "acow; acow-ms; manuscript pp. 23-26; ch. 1, sec. 1.5.1; Proposition 1.5.1, Examples 1.5.2-1.5.5, 1.5.7, Proposition 1.5.6, Proposition 1.5.8, Figures 1.10-1.11, closure of sofic systems under literal morphisms and their inverses (p. 25)",
  "acow; acow-ms; manuscript pp. 26-28; ch. 1, sec. 1.5.2; recurrence, uniform recurrence, Theorem 1.5.9, Example 1.5.10 (Morse minimal set), recurrence index, Theorem 1.5.11, Proposition 1.5.12",
  "acow; acow-ms; manuscript pp. 28-29; ch. 1, sec. 1.5.3; entropy, coded systems, Example 1.5.13, Theorem 1.5.14, spectral radius remark, Examples 1.5.15-1.5.16",
  "acow; acow-ms; manuscript p. 37; problems numbered 1.4.1, 1.4.2 under the heading Section 1.4 (they concern sec. 1.5.2): Martin 1971 primitive-morphism fixed points are uniformly recurrent; uniform recurrence via infinite factor sets",
  "acow; acow-ms; manuscript p. 38; Notes: Lind and Marcus 1995, the survey of Beal and Perrin 1997; Theorems 1.5.9 and 1.5.12 attributed to Morse and Hedlund 1938",
]
dependencies = ["library/constructions/unavoidable-set-deciders.md"]
evidence = ["research/word-structures/acow1-finite-infinite-words/LOG.md", "research/word-structures/acow1-finite-infinite-words/dynamics.py", "research/word-structures/acow1-finite-infinite-words/dynamics.out"]
+++

# Subshifts, sofic systems and entropy

Manuscript pages of `acow-ms`; printed locators unknown. Unavoidable sets are the case S_X = ∅ of this record; see `library/constructions/unavoidable-set-deciders.md`.

## Subshifts and their presentations (sec. 1.5.1, pp. 23-26)

- *Prop. 1.5.1.* S ⊂ A^Z is of the form S_X iff it is closed and shift-invariant. A subshift is determined by F(S), and S = S_{X(S)} where X(S) is the set of minimal (for the factor order) words not in F(S).
- *Finite type and sofic.* S is of finite type iff X(S) is finite, and sofic iff X(S) is rational. *Prop. 1.5.6:* S is sofic iff it is the set of labels of bi-infinite paths of a finite automaton, iff F(S) is rational. Sofic systems are closed under images and inverse images by literal morphisms (p. 25). Every sofic system is the literal image of the edge shift of its automaton (Example 1.5.3: edge shifts are of finite type).
- *Prop. 1.5.8.* A sofic subshift is irreducible (for u, v ∈ F(S) some uwv ∈ F(S)) iff a strongly connected automaton recognises it. The construction takes a terminal strongly connected component of a trim deterministic automaton for F(S).
- *Printed examples, checked (verified to length 12, `dynamics.out`).* Golden mean (Ex. 1.5.2, Fig. 1.3): X(S) = {aa}. At most one b (Ex. 1.5.4, Fig. 1.10): X(S) = ba*b, sofic, not of finite type, not irreducible. Even shift (Ex. 1.5.5, Fig. 1.11): X(S) = ba(aa)*b, sofic, not of finite type, irreducible.

## Recurrence and minimality (sec. 1.5.2, pp. 26-28)

S(x), for one-sided x, is the smallest subshift containing x. x is recurrent iff S(x) is irreducible. *Theorem 1.5.9 (Morse–Hedlund):* x is uniformly recurrent iff S(x) is minimal. *Theorem 1.5.11:* every nonempty subshift contains a uniformly recurrent word. The proof nests the subshifts of words with a minimal number of factors of each length. *Prop. 1.5.12:* for any infinite L over a finite alphabet, some uniformly recurrent x has F(x) ⊂ F(L) (König). The recurrence index r_x(n) is the least m such that every factor of length n occurs in every factor of length m; it is finite for all n iff x is uniformly recurrent.

*Example 1.5.10, checked.* Thue–Morse t has no 000 or 111 (verified on a 32768-letter prefix), so it is uniformly recurrent. Recurrence index computed on a 4096-letter prefix (computational evidence; a window occurring only later could raise a value): r_t(n) = 3, 9, 11, 21, 22, 41, 42, 43, 44, 81, 82, 83 for n = 1, …, 12. Uniform recurrence is also what `library/laws/sesquipower-unavoidability.md` (Prop. 4.3.3) feeds into its bound D(n).

## Entropy (sec. 1.5.3, pp. 28-29)

h(S) = −log ρ_{F(S)} lies in [0, log k] and is monotone. S is *coded* by a prefix code X when F(S) = F(X*). Every sofic system is coded by the first returns to a state of a deterministic strongly connected automaton. The converse fails: Example 1.5.13, X = {aⁿbⁿ}.

- *Theorem 1.5.14.* For S sofic and X a rational code for S, h(S) = −log r, where f_X(r) = 1. The proof uses ρ_{X*} = ρ_{F(X*)} (Prop. 1.4.7, rational sets) and ρ_{X*} = r (Prop. 1.4.4). Equivalently, 1/r is the spectral radius of the letter-count matrix of any unambiguous automaton recognising S, because s_n ≤ ‖Mⁿ‖ ≤ c·s_n. *Checked:* on 1545 random deterministic strongly connected automata over {a, b} with at most 5 states, taking the first-return code to each state in turn, |−log r − log ρ(M)| ≤ 1.0e−12.
- *Example 1.5.15 (even shift), checked.* X = {aa, b}, f_X = z + z², r = 1/τ, h = log τ. For n = 1, …, 20 the factor counts are s_n = 2, 4, 7, 12, 20, …, 28656, which equals F_{n+3} − 1 in the observed range. They satisfy s_n ≤ ‖Mⁿ‖ ≤ 2 s_n for M = (1 1; 1 0), and s_20/s_19 = 1.61807.
- *Example 1.5.16 (located defect, conclusion unaffected).* X = {aⁿbⁿ : n ≥ 1}, S coded by X. The text writes F(X*) = Q X* P with P (resp. Q) the proper left (right) factors of X, and states P = a⁺X ∪ ε and Q = Xb⁺ ∪ ε. These two descriptions miss the pure powers: the proper left factors are {aⁿbᵐ : 0 ≤ m < n} ∪ {ε}, which contains a, aa, …, none of them in a⁺X. With the printed P and Q, Q X* P disagrees with F(X*) on 439 words of length ≤ 10, shortest a, b, aa, ba. With the true P and Q the identity holds on every word of length ≤ 10. The radii are unchanged (ρ of a⁺ is 1), so ρ_{F(X*)} = ρ_{X*}, f_X(z) = z²/(1 − z²), r = √2/2 and h(S) = log √2 stand. The factor counts of X*, 1, 2, 4, 8, 14, 24, 39, 62, 96, 146, 219 for n = 0, …, 10, have s_n/s_{n−2} falling towards 2 (2.28 at n = 10), as h = ½ log 2 requires.

## Problem numbering

In the manuscript the problems on sec. 1.5 appear under the heading "Section 1.4" (1.4.1-1.4.3), and those on sec. 1.6 under "Section 1.5" (1.5.1-1.5.6). The text itself cites "Problem 1.5.3" for two-sided derivations (p. 33). Records here use the manuscript's numbers.
