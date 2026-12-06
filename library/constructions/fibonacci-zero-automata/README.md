# Fibonacci zero automata: second derivation, exact counts, figures, sequentiality and a canonical counterexample

Records from investigation `equations-and-constraints--fibonacci-zero-automata`
(log and reference code: `research/equations-and-constraints/fibonacci-zero-automata/`).
They extend [construction:linear-numeration-zero-automaton](../numeration-zero-automata.md) and
[law:fibonacci-representation-count-series](../../laws/numeration-representation-counts.md) (PR #32).
Those records were written in parallel and independently. Read them first for the carry automaton, the
window theorem, minimality, the normaliser and the count series. This set adds only what they do not
contain.

| record | kind | adds |
|---|---|---|
| [../../laws/fibonacci-zero-automaton-states.md](../../laws/fibonacci-zero-automaton-states.md) | law | signed phi-polynomials = one-sided model set (all reachable states); sharp co-reachability; a second proof of the window and minimality; **exact Beatty-floor formula** for N(c) = 5, 29, 65, ...; error data to c = 1200 and an O(log c) conjecture |
| [normaliser.md](normaliser.md) | construction | ACW Figures 7.3 and 7.4 read from a rendering (Fig. 7.3 = the c = 1 window automaton, edge for edge; Fig. 7.4 has 4 states); minimal pair-DFA normalisers with 4, 19 and 41 states, attaining the series-dimension bound; nu_1 not sequential from either end (proof) |
| [skew-binary-counterexample.md](skew-binary-counterexample.md) | counterexample | the canonical system of beta = 2 (u_n = 2^{n+1} - 1): Z(U,1) = 0* but Z(U,2) not recognisable |

## Second-reader result on PR #32 (this investigation's independent derivation)

- Window theorem (Theorem 1 of #32), minimality (Theorem 2) and the asymptotic (Theorem 3): **agree**,
  proved here by a different route (Theorems 1-3 of the law above).
- State counts d = 1..30: **agree** exactly. This code's direct exact count extends them to c <= 80.
- Trim normaliser sizes 5, 20, 43 (c = 1..3): **agree**.
- Minimal dimension 4 of r_1 on no-11 words: **agrees** (Hankel rank, computed here).
- `verify_all.py` of #32 was rerun at master 88edcfa: all checks pass (24.8 s).
- Corrections: none. #32's open item (e), the figures, is settled in normaliser.md. Its unproved remark
  that the normaliser is not left-sequential is proved there, together with the right-hand case.

## Open threads (unknown, not obligations)

- E(c) = N(c) - (4 phi^3/sqrt5) c^2 = O(log c)? Evidence: -8 < E(c) < 4 for c <= 1200.
- A closed form for the minimal normaliser size (4, 19, 41, ...), and whether it always equals the
  minimal series dimension.
- Rationality of skew-binary normalisation on {0,1,2}.
