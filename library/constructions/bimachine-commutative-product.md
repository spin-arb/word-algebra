+++
id = "construction.bimachine-commutative-product"
kind = "construction"
notation = "Bimachine (→Q, →q_0, →δ; ←Q, ←q_0, ←δ; γ) over A, B: two deterministic (possibly partial) automata over A and a partial map γ : →Q x A x ←Q -> B*; for u = u_1...u_n, →q_i = →δ(→q_0, u_1...u_i), ←q_i = state of the right automaton after reading u_n...u_{i+1}; output γ(→q_{i-1}, u_i, ←q_i) at position i; 'applies at i' iff that value is undefined or differs from u_i"
standing = "source-stated (definition, semantics, characterisation, product, its algebraic laws, the readable-rule conventions and the three-intersection test: appcw-ms pp. 181-184); independently-proved (product laws; exactness of the three-intersection test; its reduction to suffix comparability; correctness of the Cartesian-product compilation); computational-evidence (1770 random rule pairs over {a,b,c}, all inputs of length <= 7: test agrees with brute-force conflict search in 1770; 1583 defined products equal position-wise 'whichever applies', commutative, identity neutral; 2900 pairwise-defined triples associative; 40 compiled bimachines unambiguous with matching output)"
statement = "Two bimachines over the same alphabets that never apply at the same position of the same input combine into one bimachine (their commutative product): run both pairs of context automata in parallel (product automata) and at each position emit the output of whichever applies, or copy the letter if neither does. The product is commutative and associative with the identity bimachine as neutral element, and a finite family has a product iff every pair does. For rules in the chapter's readable form (contexts A*L and A*R, applied letter set I, table depending only on whether both context states are terminal), two rules conflict iff A*L_1 ∩ A*L_2, A*R_1 ∩ A*R_2 and I_1 ∩ I_2 are all non-empty, and A*L_1 ∩ A*L_2 is non-empty iff some word of L_1 is a suffix of some word of L_2 or conversely. A bimachine compiles to an unambiguous input-synchronous transducer on pairs of states, whose input-output swap gives morphological analysis from a generation description."
hypotheses = ["'applies' requires comparing γ's output with the input letter, so A is read as a subset of B* (the source assumes a nonempty common subset, p. 182)", "conflict = some input and position where both bimachines apply (the source's 'never apply to the same symbol in the same input sequence', p. 183)", "readable rules: the right context language is given mirrored (as the source does) and recognised right to left; L, R non-empty finite or regular", "contexts of a position are independent: any left context and any right context can be joined around any letter (true because the contexts are the full prefix and suffix)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 181-182; sec. 3.1.8; bimachine as left context, right context and mapping table; Fig. 3.21 (ic.A#ly.ADV -> -ally); default symbol @ and default mapping @ : @; formal definition and semantics; partial searches give undefined output",
  "appcw; appcw-ms; manuscript p. 182; sec. 3.1.8; a transduction is realised by a bimachine iff it is regular and a function",
  "appcw; appcw-ms; manuscript pp. 182-183; sec. 3.1.8; 'applies' / 'does not apply'; commutative product built with automaton intersection; commutative, associative, neutral identity; a finite product is defined iff all pairwise products are",
  "appcw; appcw-ms; manuscript p. 183; sec. 3.1.8; conventions for manually constructed rules (terminal states, applied set I, contexts A*L and A*R with R mirrored); Fig. 3.22 (image, not extracted)",
  "appcw; appcw-ms; manuscript pp. 183-184; sec. 3.1.8; product of two rules defined iff the three intersections are not simultaneously non-empty; automatic test and conflict report; no priorities",
  "appcw; appcw-ms; manuscript p. 184; sec. 3.1.8; variation by composition with finite substitutions (three auxiliary symbols for a two-variant preterite); generation as the natural direction; analysis by compiling to a transducer on the Cartesian product of states and swapping input and output",
  "appcw; appcw-ms; manuscript p. 197; Notes; bimachines from Schutzenberger 1961, the morphological adaptation from Laporte 1997 (provenance only)",
]
dependencies = ["library/structures/sequential-transducer-hierarchy.md"]
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.py", "research/transformations-and-realisations/appcw3-symbolic-language-processing/slp.out"]
+++

# Bimachines and their commutative product

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Bimachine semantics (source-stated, pp. 181-182)

The left automaton reads u left to right, the right automaton reads u right to left; at position i the output is γ(→q_{i-1}, u_i, ←q_i), where →q_{i-1} has seen the prefix u_1...u_{i-1} and ←q_i the suffix u_{i+1}...u_n (reversed). The output for u is the concatenation; if either run blocks or some γ value is undefined, u has no output. The realised transductions are exactly the regular functions (source-stated, recalled).

## Commutative product

**Construction (source-stated, p. 183).** For bimachines β_1, β_2 with no conflict, take the product left automaton (→q^1, →q^2) and product right automaton, and set γ((p_1,p_2), a, (r_1,r_2)) = γ_j(p_j, a, r_j) if β_j applies there, and a if neither applies.

**Laws (independently proved).** By construction, the output at each position depends only on which factor applies there, and at most one does; so the product's output on u is the position-wise output of the applying factor. This description is symmetric in the factors (commutativity) and, for three pairwise non-conflicting factors, gives the same position-wise rule however the factors are grouped (associativity); the identity bimachine never applies, so it is neutral. Non-conflict of a family is a pairwise condition by definition, hence 'a finite product is defined iff every pairwise product is'. ∎ (slp.out, section c: 1583 defined pairs, 2900 triples, no exception.)

One subtlety: 'applies' includes γ undefined. A position where β_1 is undefined and β_2 rewrites is a conflict; where β_1 is undefined and β_2 copies, the product is undefined there. This matches the source's definition and keeps the product's domain the intersection of domains.

## The three-intersection test is exact (independently proved)

For readable rules, β_j applies at i iff u_1...u_{i-1} ∈ A*L_j, u_{i+1}...u_n read backwards ∈ A*R_j, and u_i ∈ I_j. If x ∈ A*L_1 ∩ A*L_2, y ∈ A*R_1 ∩ A*R_2 and a ∈ I_1 ∩ I_2, then on x a mirror(y) both rules apply at |x| + 1; conversely a conflict exhibits such x, y, a. So the source's sufficient-looking criterion (p. 183-184) is also necessary. ∎

**Suffix reduction (independently proved).** w ∈ A*L_1 ∩ A*L_2 iff w ends with some l_1 ∈ L_1 and some l_2 ∈ L_2; two suffixes of one word are suffix-comparable; conversely if l_1 is a suffix of l_2 then l_2 lies in both. So A*L_1 ∩ A*L_2 ≠ ∅ iff some l_1 and l_2 are suffix-comparable; for finite L this is a direct string test. ∎ Brute force agreed with this test on all 1770 random pairs; shortest conflict found: left contexts {c} and {c}, right contexts {a} and {a, b} (mirrored), I = {b} for both, on input cba.

## Compilation to a transducer (independently proved; computational evidence)

States are pairs (p, r) of a left state and a guessed right state at the current boundary. Edge (p, r') --a : γ(p, a, r)--> (→δ(p, a), r) whenever ←δ(r, a) = r'. Initial states: (→q_0, r) for all r; final: (p, ←q_0). Because the right automaton is deterministic, the guess at each boundary is forced by the suffix, so every input has at most one successful path, with the bimachine's output. ∎ Checked on 40 bimachines (20 rules and 20 products), all inputs of length ≤ 7. Swapping input and output of this transducer gives analysis from a generation description (source-stated, p. 184); the swapped transducer is in general ambiguous.

## Boundaries

- A bimachine is functional, so free variants (two spellings of one form) need composition with a finite substitution between two bimachines (source-stated, p. 184): the first marks the site, the substitution branches the mark, the second spells each branch.
- The product does not compose the rules: both read the same *input* contexts. Rewriting rules whose contexts must see each other's *output* need composition (cascades) instead (library/laws/aligned-intersection-and-cascades.md).
