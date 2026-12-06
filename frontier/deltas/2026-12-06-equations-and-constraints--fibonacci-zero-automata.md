claim: equations-and-constraints--fibonacci-zero-automata
by: claude
outcome: done
evidence: library/laws/fibonacci-zero-automaton-states.md; library/constructions/fibonacci-zero-automata/; research/equations-and-constraints/fibonacci-zero-automata/fibzero.py; research/equations-and-constraints/fibonacci-zero-automata/run-full.txt

**What was asked:** Make ACW's finite-state Fibonacci normalisation (Thm 7.3.9, Prop 7.3.11) explicit: exact zero-automaton states, counts, normaliser, sequentiality and whether the hypotheses are needed.
**What I found:** PR #32 merged the same window theorem in parallel. My independent derivation agrees with it everywhere: window, minimality, counts c <= 30, normaliser sizes and the series dimension 4. New here: signed phi-polynomials equal the one-sided model set |conj| < c phi^2; an exact Beatty-floor formula for N(c); ACW Figure 7.3 is the c = 1 window automaton edge for edge, and Figure 7.4 has the 4 states of the minimal {0,1} normaliser; minimal normalisers have 4/19/41 states, attaining the series-dimension bound; normalisation is not sequential from either end; skew binary, the canonical system of beta = 2, has Z(U,1) = 0* but Z(U,2) not recognisable.
**What changed:** One law, two construction records and a counterexample record, all citing #32 instead of restating it. Exact reference code with 10 checks.
**Validation:** Second reader of #32 Theorems 1-3: agree, no corrections. Its verify_all.py was rerun at 88edcfa: pass. fibzero.py: window = searched automaton, Moore-minimal for c <= 25; formula = exact count for c <= 80; normalisers = brute force (K=1 len 14, K=2 len 9, K=3 len 7). Frontier check passes.
**What's next:** Prove E(c) = O(log c); find a closed form for the minimal normaliser sizes; decide skew-binary addition rationality; windows for other quadratic units.
**Caveats:** My proofs have no separate second reader. Figure 7.4 was compared by state count only. Literature on representation counts was not consulted.
**Incidents:** parallel duplicate investigation (different programme and mechanism ids, so no refusal); resolved by re-scoping to non-duplicated content plus a second-reader verdict.
**Utility:** 2 | independent confirmation of #32, exact counts, the source figures and sharp sequentiality and counterexample statements for ACW 7.3.3
