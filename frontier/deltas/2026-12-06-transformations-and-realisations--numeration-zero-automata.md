claim: transformations-and-realisations--numeration-zero-automata
by: claude
outcome: done
evidence: library/constructions/numeration-zero-automata.md; library/laws/numeration-representation-counts.md; research/transformations-and-realisations/numeration-zero-automata/ (log.md, zero_automata.py, verify_all.py, results.txt, findings.tsv)

**What was asked:** Make acow §7.3.3 constructive and quantitative. Give an explicit zero automaton Z(U,d) for linear numeration systems. Settle its exact size and minimality for Fibonacci. Give executable normalisation and an ℕ-rational count of normalisation fibres. Delimit the Pisot/minimal-polynomial hypothesis by counterexamples.
**What I found:** The trim zero automaton of Z(F,d) has as states exactly the lattice window {|y − βx| < d, |y − β'x| < β³d}, which is {z ∈ Z[β] : |z| < βd, |z'| < β²d}. It is the minimal trim DFA and has (4 + 8/√5)d² + O(d) states (5, 29, 65, 121, …). Two greedy walks prove the window, and they end in d-independent finite sets. The number of representations of N over {0..c} is an ℕ-rational series on ⟨N⟩_F. Its linear representation is indexed by the same window, with explicit 5×5 0/1 matrices for c = 1. Z(U,1) is not recognisable for u_n = n+1, nor for u_n = 2F_n − 1 (Pisot dominant root, characteristic polynomial not minimal); in both, the digit sum separates classes.
**What changed:** Added the two library records and the investigation directory, with no edits outside declared paths.
**Validation:** Brute force agrees with the automaton (d = 1 to length 10, d = 2 to 7, d = 3 to 6). The window equals the trim state set for d ≤ 30, and Moore minimisation agrees for d ≤ 20. Normalisation is exhaustive for c = 1, 2, 3 (lengths 12, 8, 6). Counts agree with brute force to N = 3000/400/120. Tribonacci d = 1, 2 is minimal. `verify_all.py` passes in 22 s. Frontier check passes.
**What's next:** Minimality for general Pisot U; the window shape for Tribonacci; minimal normalisation transducer sizes; a low-dimension count valid only on normal forms; comparison with Figs 7.3–7.4 in a legible representation (unknown from the pinned conversion).
**Caveats:** The proofs were written here and have not been re-read by a second reader. The Frougny–Solomyak non-Pisot obstruction is named from the Notes only. No closed form for |S_d| is claimed.
**Incidents:** none
**Utility:** 3 | first entry into acow ch. 7: explicit, provably minimal zero automata with exact size law, executable normalisation, fibre-count series and sharp counterexamples to the source hypothesis
