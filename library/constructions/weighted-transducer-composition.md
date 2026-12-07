+++
id = "construction.weighted-transducer-composition"
kind = "construction"
notation = "K = (K, (+), (x), 0, 1): semiring; T = (A, B, Q, I, F, E, lambda, rho): weighted transducer; [[T]](x, y): sum over accepting paths labelled (x, y) of lambda (x) w (x) rho (4.1.1); T1 o T2: composition; eps: empty word; eps1, eps2: fresh symbols"
standing = "source-stated (definitions, composition rule, pseudo-code, filter construction, Proposition 4.2.1 and the non-commutative obstruction, appcw-ms pp. 200-206); computational-evidence (pseudo-code agrees with 4.2.1 on 3000 random cyclic epsilon-free instances; the filter as printed fails on 2043 of 4000 random acyclic epsilon instances, the filter with epsilon self-loops on 0); independently-proved (Proposition 4.2.1 is the Eckmann-Hilton argument and needs neither associativity nor the semiring axioms beyond units)"
statement = "For a commutative semiring K and transducers T1: A* x B* -> K, T2: B* x C* -> K whose sum over the middle word is well defined, [[T1 o T2]](x, y) = sum over z of [[T1]](x, z) (x) [[T2]](z, y). Without epsilons, the product construction on pairs of states (matching an output label of T1 with an input label of T2 and multiplying weights) realises it. With epsilons, the naive product overcounts in non-idempotent semirings; relabelling the epsilon outputs of T1 as eps2 and the epsilon inputs of T2 as eps1, adding an eps:eps1 self-loop at every state of T1 and an eps2:eps self-loop at every state of T2, and composing with the three-state filter of Figure 4.3 realises the composition exactly. The relabelling alone, as printed, does not."
hypotheses = ["K commutative for the transition-by-transition construction (p. 202; Proposition 4.2.1 shows this is forced)", "the infinite sum over z well defined and in K: e.g. K closed (Boolean, tropical) or both transducers acyclic (p. 202)", "regulated transducers (4.1.1); no epsilon cycles suffices (p. 201)", "the self-loop repair is the standard one of the composition-filter literature cited on p. 225; it is not printed in the chapter"]
sources = [
  "appcw; appcw-ms; manuscript pp. 199-200; sec. 4.0; weighted automata and transducers as chapter 1 sec. 1.5 transducers with weights; scope of the chapter",
  "appcw; appcw-ms; manuscript p. 200; sec. 4.0-4.1; Table 4.1 (Boolean, probability, log, tropical semirings); semiring axioms; left semiring",
  "appcw; appcw-ms; manuscript p. 201; sec. 4.1; commutative, left divisible, weakly left divisible, cancellative, zero-sum-free; weighted transducer 8-tuple; paths; regulated; eq. 4.1.1",
  "appcw; appcw-ms; manuscript pp. 201-203; sec. 4.2.1; eq. 4.2.1, rule 4.2.2, Weighted-Composition pseudo-code, quadratic complexity, Figure 4.1",
  "appcw; appcw-ms; manuscript pp. 203-205; sec. 4.2.1; Figure 4.2 (redundant epsilon-paths), the filter construction, Figure 4.3 (filter), intersection and unweighted composition as special cases, non-commutative obstruction",
  "appcw; appcw-ms; manuscript pp. 205-206; sec. 4.2.1; Proposition 4.2.1 with proof, eq. 4.2.3-4.2.4; acyclic non-commutative extension (exponential)",
  "appcw; appcw-ms; manuscript pp. 225-226; Notes; composition attributed to Pereira-Riley 1997 and Mohri-Pereira-Riley 1996; refined filters",
]
dependencies = []
evidence = ["research/transformations-and-realisations/appcw4-weighted-transducers/wfst.py", "research/transformations-and-realisations/appcw4-weighted-transducers/wfst.out", "research/transformations-and-realisations/appcw4-weighted-transducers/LOG.md"]
+++

# Composition of weighted transducers

Printed-edition locators are unknown; page numbers are the manuscript's running heads. Chapter author: M. Mohri.

## Objects (source-stated, pp. 200-201)

A *semiring* has a commutative additive monoid with unit 0, a multiplicative monoid with unit 1, distributivity, and 0 annihilating. Table 4.1 lists Boolean, probability (R+, +, x), log (x (+)log y = -log(e^-x + e^-y), with + as product) and tropical (min, +). The log semiring is the image of the probability semiring under -log; the tropical semiring is its "Viterbi approximation".

A weighted transducer carries, on each transition, an input letter or eps, an output letter or eps, and a weight; initial and final weight functions lambda and rho. The weight of a path is the product of its transition weights in order. The transducer *realises* [[T]](x, y), the sum over accepting paths with input x and output y of lambda(start) (x) w(path) (x) rho(end) (4.1.1); it is *regulated* when every such sum is defined. Weighted automata drop one tape; Pi1, Pi2 are the projections.

## The epsilon-free construction (source-stated pp. 202-203; computational evidence)

States are pairs of states. A transition (q1, a, b, w1, q2) of T1 and a transition (q1', b, c, w2, q2') of T2 with the same middle letter give ((q1, q1'), a, c, w1 (x) w2, (q2, q2')) (rule 4.2.2). The pseudo-code explores reachable pairs from I1 x I2 with an arbitrary queue; initial and final weights are products. Space and time are O(|T1| |T2|) in the worst case, and the construction is lazy-friendly.

*Why it is right (independently proved).* Without epsilons a path of the product with input x and output y is exactly a pair of paths of equal length with a common middle word z, and its weight is the product of the interleaved factors w1 (x) w2 (x) w1' (x) w2' ...; commutativity reorders this to (weight of the T1 path) (x) (weight of the T2 path). Summing over pairs and distributing gives 4.2.1.

Evidence: Figure 4.1(c) is rebuilt exactly from Figures 4.1(a)-(b) (7 states, 8 transitions, final weight .42), and the composite agrees with 4.2.1 on every input of length at most 7; on 3000 random cyclic epsilon-free transducers over the counting semiring (N, +, x), the construction agrees with 4.2.1 on all inputs of length at most 5 (wfst.out, part a).

## Epsilons: why a filter is needed (source-stated p. 204; computational evidence)

If each machine may also move alone on its epsilons (T1 on an eps output, T2 on an eps input), and both may move together on matching epsilons, one pair of original paths is realised by many composite paths: in Figure 4.2, T1 = a:a, b:eps, c:eps, d:d and T2 = a:d, eps:e, d:a, the composite paths from (1,1) to (3,2) are the lattice paths with east, south and diagonal steps in a 2 x 1 grid, a Delannoy number, 5. The naive composite therefore gives weight 5 to (abcd, dea) in the counting semiring, where 4.2.1 gives 1 (wfst.out, part b). The figure draws 4 of these 5 paths (it omits the diagonal c:e from (2,1) to (3,2), which the naive rule also creates); the figure also prints the upper machine's fourth and fifth states as "2" and "3/1" while the composite names them 3 and 4, and annotates d:a/1 with (eps2:eps1) where under Figure 4.3 it matches x:x. These are labelling discrepancies only.

## The filter, repaired (computational evidence; independently argued)

As printed (p. 204), T1~ replaces the eps outputs of T1 by eps2, T2~ replaces the eps inputs of T2 by eps1, and T1~ o F o T2~ = T1 o T2 with F the three-state filter of Figure 4.3: at state 0 it allows x:x, eps2:eps1 (both machines move on epsilon together) and the entries eps1:eps1 (go to 1) and eps2:eps2 (go to 2); state 1 allows eps1:eps1 or x:x back to 0; state 2 allows eps2:eps2 or x:x back to 0; all states final with weight 1.

The filter's eps1:eps1 move needs T1~ to *output* eps1 (T1 standing still) and its eps2:eps2 move needs T2~ to *read* eps2 (T2 standing still); after the printed relabelling neither machine has such a transition, so only simultaneous epsilon moves survive. The smallest failure: T1 a single transition a:eps, T2 the identity on the empty word; 4.2.1 gives [[T1 o T2]](a, eps) = 1, the printed construction gives the empty relation. In Figure 4.2 the printed construction loses the bold path itself, whose second step c:eps is eps2:eps2. On 4000 random acyclic transducers with epsilons (counting semiring) the printed construction differs from 4.2.1 on 2043.

Adding an eps:eps1 self-loop of weight 1 at every state of T1~ and an eps2:eps self-loop at every state of T2~ (the standard construction of the work cited on p. 225) repairs it: 0 disagreements on the same 4000 instances, and weight 1 on Figure 4.2.

*Why the repaired filter is exact (argument written here, not reviewed).* Between two consecutive non-epsilon matches, T1 makes some m >= 0 eps-output moves and T2 some n >= 0 eps-input moves. The composite epsilon moves are: X (T1 alone, eps2:eps2), Y (T2 alone, eps1:eps1), D (both, eps2:eps1). The filter accepts a word over {X, Y, D} iff it never has Y after X, X after Y, or D after X or Y; that is, iff it is D^k X^(m-k) or D^k Y^(n-k) with k = min(m, n) and the other exponent 0. For each (m, n) exactly one word survives. Hence each pair of original paths with a common middle word yields exactly one composite path, with weight the product of its weights (filter and self-loop weights are 1), and commutativity plus distributivity give 4.2.1. Figure 4.2's bold path is D X.

## Proposition 4.2.1 is Eckmann-Hilton (source-stated pp. 205-206; independently proved)

If composition multiplied matched weights with a second unital operation x (unit e) instead of (x), path matching forces the interchange law (x x u) (x) (y x v) = (x (x) y) x (u (x) v) for all x, y, u, v (4.2.4). The source then shows e = 1, x = (x) and (x) commutative. This is the Eckmann-Hilton argument: two unital binary operations satisfying interchange coincide and are commutative and associative; the monoid hypothesis on x and the semiring structure are not used. Check: of all pairs of unital operations on 2- and 3-element sets, exactly 4 and 27 satisfy interchange, all with equal operations and units, all commutative and associative (wfst.out, part c).

## Non-commutative semirings (source-stated p. 204-205, argument only sketched)

For T1, T2 both supported on (a, a)* with weights x and y per letter, the composite would need tau(a^n, a^n) = x^n (x) y^n, in general different from (x (x) y)^n; the source asserts a pumping argument shows tau is then not realisable by any weighted transducer, without giving it (unknown here). For acyclic T1, T2 the source composes whole paths instead, terminating but exponential.

## Special cases (source-stated p. 204)

Intersection (Hadamard product) of weighted automata is composition with equal input and output labels; unweighted transducer composition is composition with weights forgotten. Composition uses only (x), so compositions in the log and tropical semirings coincide (p. 221, footnote 8).
