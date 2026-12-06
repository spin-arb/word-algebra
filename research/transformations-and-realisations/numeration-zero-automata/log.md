# Investigation log: zero automata, normalisation and representation counts in linear numeration systems

Claim `transformations-and-realisations--numeration-zero-automata`, mechanism
`acow:ch7:linear-numeration-zero-automaton-and-normalisation`. Append-only.

## Source pins

Registry `acow`; representation `acow-ms` (gzip sha256 `24d07369…abd8e`, decompressed
`livre.ps` sha256 `8b0beed1…20218`, both re-verified locally on 2026-12-06 against
`sources/representations.tsv`). Chapter 7 starts at manuscript page 203 (`sources/navigation.tsv`).
Read range: manuscript pp. 203–205 (§7.1.1, Lemma 7.1.1, Props 7.1.3–7.1.6), pp. 219–226
(§7.3: Examples 7.3.1–7.3.2, Lemma 7.3.3, Props 7.3.4–7.3.7, Thm 7.3.8, §7.3.3: Thm 7.3.9,
Props 7.3.10–7.3.11 with proof, Cor 7.3.12, Figs 7.3–7.4), p. 233 (Problem 7.3.1) and the
chapter Notes p. 235–236 (Frougny 1992; Frougny–Solomyak 1996; Bruyère–Hansel 1997 named only).
Printed-edition page numbers: unknown. Working copy produced locally with Ghostscript `ps2pdf`
and `pdftotext`; neither is committed. Figures 7.3 and 7.4 are garbled in the text conversion:
their state counts and labels are **unknown** from this representation and are not used.

## What the source establishes (and what it leaves open)

- Prop 7.3.11 proves that Z(U, d) = {words over {-d..d} of U-value 0} is recognisable when the
  characteristic polynomial of U is the minimal polynomial of a Pisot number, by bounding the
  values U(f0^n), 0 ≤ n < m, over prefixes f of Z. The proof is non-constructive in the sense that
  it gives no state set, no size and no minimality statement.
- Prop 7.3.10 gets normalisation as a projection of a rational relation; Thm 7.3.9 and Cor 7.3.12
  give normalisation and addition by finite transducers. No explicit transducer size is stated.
- The Notes state (without proof here) that for a Perron non-Pisot dominant root normalisation is
  not computable by a finite transducer on every alphabet.

## Frozen question, rule and budget (2026-12-06, before any computation)

Question: make §7.3.3 constructive and quantitative.

1. (Construction) An explicit carry-state automaton C(U, d) for Z(U, d) for any linear U with
   integer recurrence of order m and arbitrary integer initial values: states = vectors
   (U(f), U(f0), …, U(f0^{m-1})), start 0, transition by companion-matrix action, accept iff first
   coordinate 0; trimmed to accessible ∩ co-accessible states. Correctness to be **proved** for all U
   (Z(U,d) = language of the infinite carry automaton) and finiteness proved under the Pisot/minimal
   polynomial hypothesis with explicit, computable bounds (not just existence).
2. (Minimality) Decide, with proof, whether trimmed C(F, d) is the minimal DFA of Z(F, d) for the
   Fibonacci system F (u0 = 1, u1 = 2). Counterexample if not.
3. (Size) Exact state counts |C(F, d)| for d = 1..D (D ≥ 30 if affordable). A closed form counts
   only if proved; otherwise it is recorded as a conjecture with the data range.
4. (Normalisation) An executable normalisation on {0..c}* in the Fibonacci system built by the
   product of C(F, c) with the automaton of L(F), with inverse (evaluation) check: the output is in
   L(F) and has the same value; letter-to-letter after left padding by explicit length bound.
5. (Fibres / series) A linear representation (N-matrix weighted automaton) counting, for each N,
   the number of words over {0..c} (with no leading zero, or of fixed padded length — stated) of
   value N, as an N-rational function of the normal representation ⟨N⟩_F; explicit matrices for c = 1.
6. (Counterexamples) A proof that Z(U, 1) is not recognisable for at least one linear U failing
   the hypothesis (target: u_n = n + 1, characteristic polynomial (X-1)^2), and computational
   evidence (not proof) on a Pisot root with non-minimal characteristic polynomial.

Accuracy rule: every automaton/transducer claim is checked against brute force enumeration over
all words up to a stated length (at least 10 for d = 1, at least 7 for d = 2, at least 6 for d = 3);
any single mismatch refutes the construction. Every universal statement needs a written proof;
finite checks are recorded as computational evidence only. Empty word and the empty-value
convention (⟨0⟩ = ε; Z contains ε and 0^k) are checked explicitly.

Budget: this session, at most ~4 hours of compute+writing, standard-library Python only.
Stop when 1–6 are settled or scoped as obstructions/conjectures.

## Attempt 1 (2026-12-06): carry automaton, window, minimality, normaliser, counts, counterexamples

Method: `zero_automata.py` (reference constructions), `verify_all.py` (all checks; recorded run
in `results.txt`, 21.7 s, all pass). Outcome against the frozen items:

1. Carry construction: done for any linear U (Lemma 0, trivial proof); finiteness made explicit
   for F by Theorem 1 and for Pisot/minimal U by the computable pruning bound in
   `generic_prune_factory` (safe-pruning argument in its docstring; general finiteness remains the
   source's Prop 7.3.11). Brute force agreement: d = 1 to length 10, d = 2 to 7, d = 3 to 6.
2. Minimality for F: **proved** (Theorem 2); Moore check for d ≤ 20 agrees.
3. Size: exact counts d = 1..30; asymptotic (4β³/√5)d² + O(d) **proved** from the window; no closed
   form claimed (Beatty-type sum).
   Discovery path: the window shape was found empirically (state sets for d ≤ 30 equal the lattice
   points of the guessed parallelogram), then proved by the two greedy walks; the finite lemmas
   E_acc = {(0,0), ±(2,3)} and E_co = {(0,0), (0,±1)} are d-independent.
4. Normalisation: product transducer correct for c = 1, 2, 3 on all inputs to lengths 12, 8, 6;
   trim product sizes recorded; minimal transducer size not determined.
5. Fibre counts: linear representation proved; brute-force agreement; exact minimal dimensions
   computed (5, 16, 29; restricted to no-11 words 4, 19, 41).
6. Counterexamples: u_n = n+1 and u_n = 2F_n − 1 both **proved** non-recognisable (the second keeps
   a Pisot dominant root but a non-minimal characteristic polynomial). Tribonacci d = 1, 2
   recorded as computational evidence for the general minimality conjecture.

Not done / next levers: (a) minimality for general Pisot U (needs infinitely many accepted lengths
from every useful state); (b) window description for Tribonacci (the contracting window is a
Rauzy-type set, likely not a polygon); (c) minimal normalisation transducer sizes; (d) low-dimension
representation of r_c valid only on normal forms; (e) compare with the source's Figs 7.3–7.4 from a
representation where they are legible.
