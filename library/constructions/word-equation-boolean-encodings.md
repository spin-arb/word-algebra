+++
id = "construction.word-equation-boolean-encodings"
kind = "construction"
notation = "A: alphabet of constants; Omega: variables, disjoint from A; a solution of L = R (L, R in (A ∪ Omega)*) is a morphism phi: (A ∪ Omega)* -> A* fixing every letter of A with phi(L) = phi(R); non-singular when phi(x) != eps for every variable x; ||E|| the denotational length (sum of |L_i R_i|)"
standing = "source-stated (Propositions 12.1.7-12.1.11); independently-proved (the proofs below of 12.1.7, 12.1.8 and 12.1.9, which the source states or leaves to the reader, the periodicity lemma behind 12.1.10 via Fine and Wilf, and the decoding argument of 12.1.11 written as a factorisation in a free submonoid); computational-evidence (each reduction compared with its source system on every assignment inside stated bounds, 0 disagreements; the separator hypothesis a != b of 12.1.8 shown necessary by a two-equation collision)"
statement = "Over an alphabet with two distinct constants a, b, every positive Boolean combination of word equations, and every negation L != R, reduces to a single word equation with extra existential unknowns, preserving the solution set on the original variables: an inequality becomes a positive existential disjunction (12.1.7); a finite conjunction becomes one equation with no new unknowns (12.1.8); a disjunction of two equations becomes one equation with two new unknowns (12.1.10); and one equation over any finite constant set reduces to one over {a, b} preserving non-singular solvability (12.1.11). Conversely one equation splits into a system of equations of shape yz = w over fresh unknowns, in canonical bijection of solutions (12.1.9)."
hypotheses = [
  "12.1.8 and 12.1.10 need two distinct constants a != b in A; with one separator letter 12.1.8 fails (example below); for |A| = 1 neither construction is available as stated",
  "12.1.7 introduces three fresh variables x, y, z and is a finite formula because A is finite",
  "12.1.9 needs 1 <= g < d (both sides nonempty)",
  "12.1.11: the target alphabet B = {a, b} is fresh; the equivalence is with NON-SINGULAR solvability of the original equation, while the encoded equation may be solved singularly",
  "solutions fix constants and are morphisms of free monoids; no rational constraints are carried by these encodings (constraints, section 12.1.8 of the source, are a separate layer)",
]
sources = [
  "acow; acow-ms; manuscript p. 344; ch. 12, sec. 12.1.1; word equation, system, solution, non-singular; Example 12.1.1",
  "acow; acow-ms; manuscript p. 349; ch. 12, sec. 12.1.6; Proposition 12.1.7 (inequality), Proposition 12.1.8 (system as one equation), Proposition 12.1.9 (splitting, proof left to the reader)",
  "acow; acow-ms; manuscript p. 350; ch. 12, sec. 12.1.6; Proposition 12.1.10 (disjunction), attributed by the source to Karhumaki, Mignosi and Plandowski (2000); Proposition 12.1.11 (two constants)",
  "acow; acow-ms; manuscript p. 351; ch. 12, sec. 12.1.6; proof of Proposition 12.1.11 (free submonoid and its basis)",
  "acow; acow-ms; manuscript pp. 345-346; ch. 12, sec. 12.1.3; Propositions 12.1.2 (conjugacy) and 12.1.3 (a primitive word is not an inner factor of its square), proofs referred to Lothaire 1983 sec. 1.3",
]
dependencies = ["library/laws/single-variable-word-equations.md"]
evidence = ["research/equations-and-constraints/acow12-equation-encodings/LOG.md", "research/equations-and-constraints/acow12-equation-encodings/encodings.py", "research/equations-and-constraints/acow12-equation-encodings/runs/main.txt"]
+++

# Boolean encodings of word equations

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers in chapter 12 (Makanin's algorithm) of `acow`.

These reductions are what turn Makanin's decidability of one equation into decidability of the existential theory of free monoids: eliminate negations (12.1.7), put the positive formula in disjunctive normal form, and fold each conjunction into one equation (12.1.8). Proposition 12.1.10 shows that disjunction can also be folded, at the cost of two unknowns. Each step below is a construction on syntax with a statement about solution sets; "equivalent" means the solutions restricted to the original variables coincide, the new unknowns being existentially quantified.

Throughout, write φ for a solution and U_i = φ(L_i), V_i = φ(R_i).

## 1. An inequality is a positive existential formula (Proposition 12.1.7, p. 349)

**Construction.** L ≠ R is equivalent to: there exist x, y, z with either L = R a x or R = L a x for some letter a, or L = x a y and R = x b z for some distinct letters a ≠ b.

**Proof (written here).** Two words differ exactly when one is a proper prefix of the other (the first family, with a the next letter and x the rest) or they have a longest common prefix x followed by distinct letters (the second family). Each disjunct visibly forces U ≠ V. ∎

The formula has |A| + |A|(|A| − 1) disjuncts; it uses no separator letters and holds for every nonempty A.

## 2. A finite system is one equation (Proposition 12.1.8, p. 349)

**Construction.** For a ≠ b, the system {L_1 = R_1, …, L_k = R_k} has the same solutions as

  L_1 a ⋯ L_k a L_1 b ⋯ L_k b = R_1 a ⋯ R_k a R_1 b ⋯ R_k b.

**Proof (written here; the source gives only the key observation that ua ≤ va and ub ≤ vb with a ≠ b force u = v).** A solution of the system obviously solves the equation. Conversely suppose U_1 a ⋯ U_k a U_1 b ⋯ U_k b = V_1 a ⋯ V_k a V_1 b ⋯ V_k b. Comparing lengths, Σ|U_i| = Σ|V_i|, so the two halves have equal length and match separately: U_1 a ⋯ U_k a = V_1 a ⋯ V_k a and U_1 b ⋯ U_k b = V_1 b ⋯ V_k b. If |U_1| < |V_1| the letter at position |U_1| of V_1 would be a by the first half and b by the second; symmetrically for |V_1| < |U_1|. So |U_1| = |V_1|, hence U_1 = V_1; cancel and induct on k. ∎

**The separator hypothesis is necessary.** With a single separator (a used twice) the system {x = ε, y = a} and the assignment x ↦ a, y ↦ ε give xayaxaya ↦ aaaaaa = aaaaaa while the system fails. On random two- and three-equation systems the one-letter variant disagreed with the system on 112 of 67500 assignments; the two-letter construction on none (runs/main.txt, rule R2).

## 3. Splitting an equation into short equations (Proposition 12.1.9, p. 349)

**Construction.** For x_1 ⋯ x_g = x_{g+1} ⋯ x_d with 1 ≤ g < d and each x_i a constant or variable, introduce fresh y_1, …, y_d and the system x_1 = y_1, y_{i−1} x_i = y_i (1 < i ≤ g), x_{g+1} = y_{g+1}, y_{i−1} x_i = y_i (g + 1 < i ≤ d), and y_g = y_d.

**Proof (written here; the source leaves it to the reader).** The chain equations force y_i = φ(x_1 ⋯ x_i) for i ≤ g and y_i = φ(x_{g+1} ⋯ x_i) for i > g, by induction along each chain. So every solution φ of the original extends uniquely (forced values), and the last equation y_g = y_d holds exactly when φ solves the original. The bijection is restriction to the original variables. ∎ The first equation of each chain has shape x = y rather than xy = z; it can be written y = x·ε or absorbed by renaming.

## 4. A disjunction is one equation with two extra unknowns (Proposition 12.1.10, p. 350)

**Normalisation.** L_1 = R_1 ∨ L_2 = R_2 is equivalent to L_1R_2 = R_1R_2 ∨ R_1L_2 = R_1R_2 (cancel on the right, respectively left), so one may assume a common right side R.

**Construction.** Let P = L_1 L_2 R a L_1 L_2 R b and let x, y be fresh. Then L_1 = R ∨ L_2 = R is equivalent to

  ∃x ∃y : P² L_1 P² L_2 P² = x P² R P² y.

**Periodicity lemma (independently proved here).** For every word U and letters a ≠ b, the word W = U a U b has no period q with 1 ≤ q ≤ |U| + 1. *Proof.* Suppose it had. The prefix UaU of length 2|U| + 1 has the periods q and |U| + 1, and q + (|U| + 1) − gcd(q, |U| + 1) ≤ 2|U| + 1, so by the theorem of Fine and Wilf it has period g = gcd(q, |U| + 1). The last letter b of W sits at position 2|U| + 1; its period-q predecessor 2|U| + 1 − q ≥ |U| lies in UaU and is congruent to |U| modulo g (both q and |U| + 1 are multiples of g), so it carries the same letter as position |U|, namely a. Hence b = a, a contradiction. ∎ This is the content of the source's claim that a primitive Q with P a prefix of a power of Q has |Q| > |P|/2; it applies verbatim to φ(P) = U a U b with U = φ(L_1L_2R), which is what the argument needs, rather than to P as a word over A ∪ Ω.

**Consequence.** If |W| ≤ |P|/2 then the only occurrences of φ(P)² in φ(P)² W φ(P)² are as prefix and as suffix (the source derives this from the lemma with Propositions 12.1.2 and 12.1.3).

**Proof of the equivalence (source argument, completed).** If φ(L_1) = φ(R) take x = ε, y = L_2P²; if φ(L_2) = φ(R) take x = P²L_1, y = ε. Conversely, |φ(L_i)| and |φ(R)| are below |φ(P)|/2. Every occurrence of φ(P)² in the left side lies inside φ(P²L_1P²) or inside φ(P²L_2P²), so by the consequence it starts at one of the three marked positions. The right side's first P² cannot start at the third (the right side would be longer than the left). If it starts at the first, the second P² of the right side starts at offset 2|P| + |R| < 4|P|, so it is the left side's second, giving |R| = |L_1| and φ(R) = φ(L_1). If it starts at the second, the right side's second P² is the left side's third, giving φ(R) = φ(L_2). ∎

Executable witness: for 300 random triples over {a, b} with two variables and every assignment of length ≤ 3 (67500 assignments, the disjunction true on 9640), "the disjunction holds" agreed with "φ(P²RP²) is a factor of φ(P²L_1P²L_2P²)" in every case; and U a U b had no period ≤ |U| + 1 for all U over {a, b} up to length 12 and over {a, b, c} up to length 7 (rule R4).

## 5. Two constants suffice (Proposition 12.1.11, pp. 350-351)

**Construction.** For A = {a_1, …, a_k} and fresh B = {a, b}, the injective morphism ψ(a_i) = a b^i a, ψ(x) = a x a turns L = R into ψ(L) = ψ(R), of size polynomial in |LR|. Then ψ(L) = ψ(R) is solvable (possibly singularly) iff L = R has a non-singular solution.

**Forward.** From a non-singular φ, the word ψ(φ(x)) begins and ends with a; strip those two letters to get σ(x). Then σ solves ψ(L) = ψ(R).

**Decoding (the source's argument, written as a factorisation).** M = {ε} ∪ (aB* ∩ B*a) is a free submonoid of B* with basis Δ = {a} ∪ (aB*a without any factor aa): a word of M factors uniquely by cutting at every occurrence of aa between its two letters, since any product of two atoms creates exactly such an aa at the junction and no atom other than a contains aa. Given any solution σ of ψ(L) = ψ(R), set Φ(a_i) = a b^i a and Φ(x) = a σ(x) a. Then Φ(L) = σ(ψ(L)) = σ(ψ(R)) = Φ(R), and every Φ-image lies in M, each Φ(x) a nonempty Δ-word (σ(x) = ε gives the two atoms a·a). By freeness the two sides are equal as Δ-words. Now choose any morphism β: Δ* → A* with β(a b^i a) = a_i for i ≤ k and β(t) a nonempty word for every other atom t (the atom a, a b^i a with i > k, and atoms with several b-blocks). Then φ = β ∘ Φ fixes constants, has every φ(x) nonempty, and φ(L) = φ(R). ∎ The source restricts to k > 2; the construction works for every k ≥ 1, and over k ≤ 2 it is still needed because L = R itself may have only singular solutions (for instance x a_1 = a_1).

Executable witness: on 60 random equations over three constants, 1526 non-singular solutions encoded correctly; 3973 solutions of encoded equations, found exhaustively up to image length 7 (one variable) or 5 (two variables), all decoded to non-singular solutions, and 3933 of them contained foreign atoms, so the arbitrary-β branch was exercised (rule R5).

## Not established here

Makanin's theorem itself (decidability of one equation with rational constraints) and the complexity of these translations inside it are source-stated and not re-proved. The source's NP-hardness remark for quadratic equations (manuscript p. 345) is not checked.
