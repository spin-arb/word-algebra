claim: equations-and-constraints--fibonacci-zero-automata
by: claude
outcome: done
evidence: library/laws/fibonacci-zero-automaton-states.md; library/constructions/fibonacci-zero-automata/; research/equations-and-constraints/fibonacci-zero-automata/fibzero.py; research/equations-and-constraints/fibonacci-zero-automata/run-full.txt

**What was asked:** Make ACW's finite-state Fibonacci normalisation (Thm 7.3.9, Prop 7.3.11) explicit: exact zero-automaton states, minimality, counts, the normaliser, sequentiality, and whether the minimal-polynomial hypothesis is needed.
**What I found:** The trim states of Z(F,c) are exactly the lattice window |phi x - y| < c, |y - phi' x| < c phi^3 (reachability via the identity "signed phi-polynomials = one-sided model set", co-reachability via a sharp boundary), and with a sink they form the minimal DFA; N(c) has an exact Beatty-floor formula (5, 29, 65, 121, ...). The explicit normaliser has 4 states on {0,1} (as Fig. 7.4) and 19 for addition; fibre counts form an N-rational series (minimal dimension 4 for {0,1}); normalisation is neither left- nor right-sequential. Skew binary (canonical system of beta = 2) has Z(U,1) = 0* but Z(U,2) not recognisable.
**What changed:** First numeration-system records: one law, three construction/counterexample records, exact reference code with 10 checks.
**Validation:** Searched automaton = window and Moore-minimal for c <= 25; language = brute force (c=1 len 13, c=2 len 8, c=3 len 6); count formula = direct exact count c <= 80; normalisers = brute force (K=1 len 14, K=2 len 9, K=3 len 7); Figure 7.3 matched edge for edge. Frontier check passes.
**What's next:** Prove E(c) = O(log c); windows for other quadratic Pisot units and tribonacci; rationality of skew-binary addition.
**Caveats:** Proofs are independently derived without a second reader. Figure 7.4 compared by state count only. Literature on representation counts cited as leads, not consulted.
**Incidents:** none
**Utility:** 3 | opens ACW ch. 7 with exact, executable finite-state constructions, a sharp window theorem and a hypothesis-necessity counterexample
