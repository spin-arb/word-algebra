+++
id = "construction.weighted-determinization"
kind = "construction"
notation = "A = (A, Q, I, F, E, lambda, rho): weighted automaton over a weakly left divisible left semiring K; weighted subset: set of pairs (q, v), v the residual weight at q; x^-1 y: a chosen z with y = x (x) z; tropical: (R u {+inf}, min, +, +inf, 0)"
standing = "source-stated (algorithm, residual invariant, twins property, Theorems 4.2.2 and 4.2.3, appcw-ms pp. 206-208); independently-proved (product-graph characterisation of the twins property for trim unambiguous tropical automata, below); computational-evidence (Figure 4.4 reproduced; on 3232 random trim unambiguous tropical automata, twins and halting within 80 subsets coincide, and every halted output is equivalent to its input on strings of length <= 6)"
statement = "Weighted determinization is the subset construction on weighted subsets: from a subset p' and a letter x, emit one transition of weight w' = sum over (p, v) in p' and transitions p -x/w-> q of v (x) w, to the subset whose residual at q is w'^-1 (sum of v (x) w over transitions reaching q). Each output state reached by a word u is the set of (q, v) with q reachable by u and (best weight to q by u) = (weight of the output path for u) (x) v. When it halts it yields an equivalent deterministic (subsequential) automaton. Over the tropical semiring the twins property suffices for halting (Theorem 4.2.2), and for trim unambiguous automata determinizable, twins and subsequentiable are equivalent (Theorem 4.2.3)."
hypotheses = ["K weakly left divisible left semiring with a consistent choice of x^-1 y (p. 201)", "for every u, the total weight of paths labelled u from I is not 0 (footnote 2, p. 206): automatic for trim machines over the tropical or any zero-sum-free semiring", "Theorems 4.2.2-4.2.3: tropical semiring; 4.2.3 also trim and unambiguous", "twins as defined on p. 208 needs K commutative and cancellative"]
sources = [
  "appcw; appcw-ms; manuscript pp. 206-207; sec. 4.2.2; deterministic/subsequential; Weighted-Determinization pseudo-code; footnotes 1-2; weighted subsets and residual weights; exponential worst case; lazy implementation",
  "appcw; appcw-ms; manuscript pp. 207-208; sec. 4.2.2; non-halting, non-subsequentiable automata; siblings, twins (eq. 4.2.5); Theorems 4.2.2, 4.2.3; acyclic zero-sum-free automata are determinizable; Figure 4.4",
  "appcw; appcw-ms; manuscript p. 226; Notes; algorithm and determinizability from Mohri 1997; twins property from Choffrut; general twins tests attributed to Allauzen-Mohri 2003",
]
dependencies = ["construction.weighted-transducer-composition"]
evidence = ["research/transformations-and-realisations/appcw4-weighted-transducers/wfst.py", "research/transformations-and-realisations/appcw4-weighted-transducers/wfst.out"]
+++

# Weighted determinization and the twins property

Printed-edition locators are unknown; page numbers are the manuscript's running heads.

## Construction (source-stated, pp. 206-207)

The start state is the weighted subset {(i, lambda(i))} with initial weight 1. For a subset p' and each letter x leaving it: the transition weight w' is the (+)-sum of v (x) w over (p, v) in p' and transitions p -x/w-> q; the target subset gives each such q the residual w'^-1 (x) ((+)-sum of v (x) w reaching q). A subset containing a final state is final with weight the sum of v (x) rho(q). New subsets are queued; the queue discipline is irrelevant. The worst case is exponential already without weights, and the construction can be run lazily.

*Invariant (source-stated p. 207).* The output state reached by u is the set of (q, v) with q reachable from I by some path labelled u, and v is the residual: the weight of reaching q by u equals the output path weight times v. Over the tropical semiring this reads: w' is the minimum, residuals are differences to that minimum, so every subset has a residual 0.

## When it halts (source-stated pp. 207-208)

Unlike the unweighted case, it need not halt, and some automata have no equivalent deterministic one at all. *Siblings*: q, q' reachable by a common word and carrying cycles with a common label y. *Twins* (K commutative, cancellative): for every such y, the weight of cycles at q labelled y equals that at q'. Theorem 4.2.2: tropical + twins => determinizable. Theorem 4.2.3: for trim unambiguous tropical automata, determinizable <=> twins <=> subsequentiable. The source gives neither proof (unknown here) and says the efficient twins test cannot be presented in the chapter. Acyclic automata over zero-sum-free semirings have no siblings, hence the twins property, and are determinizable.

## A twins test for trim unambiguous tropical automata (independently proved; not reviewed)

Let G be the self-product graph: vertices the pairs (q, q') reachable from (i, i) by a common word, an edge (p, p') -a-> (q, q') for each pair of transitions with the same letter, labelled with the weight difference w - w'. *Claim*: A has the twins property iff every cycle of G has difference 0, iff inside each strongly connected component of G there is a potential phi with difference = phi(target) - phi(source) on every edge.

*Argument.* In a trim unambiguous automaton there is at most one cycle at q labelled y (two would give two accepting paths with the same label), so the twins condition at a sibling pair (q, q') with cycle label y compares two single cycle weights. Such a pair of cycles is exactly a cycle of G through (q, q') labelled y, and the difference of the two cycle weights is the sum of the edge differences. A weighted digraph has all cycle sums zero inside a component iff a potential exists (fix a root, propagate along a spanning tree, check every edge).

## Evidence (wfst.out, part d)

- Figure 4.4(a) -> (b) is reproduced exactly: subsets {(0,0)}, {(1,0),(2,1)}, {(3,0)}, transitions a/1, b/3 (loop), c/5, d/7, final weight 0.
- Figure 4.4(c) (loops b/3 and b/4 at the two a-successors): unambiguous, not twins; residuals at state 2 grow by 1 per b, and determinization does not halt within 40 subsets.
- 3232 random trim unambiguous automata (at most 4 states, letters {a, b}, weights 0-3): twins and halted within 80 subsets 3228; not twins and not halted 4; no mixed case. Every halted output agreed with its input on all words of length at most 6. The non-twins sample is small (4), and a finite cap cannot show non-halting: this is consistent with Theorem 4.2.3, not a test of it.

## Use downstream (source-stated pp. 222-224)

In the recognition cascade, P o G is not determinizable in general (homophones, and even without them the twins property can fail), so auxiliary end-of-word symbols #0, #1, ... are added before determinizing; see construction.speech-recognition-transducer-cascade.
