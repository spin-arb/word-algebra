# Fibonacci zero automata and normalisation

Records from investigation `equations-and-constraints--fibonacci-zero-automata`
(log and reference code: `research/equations-and-constraints/fibonacci-zero-automata/`).
First records of ACW chapter 7 (numeration systems) in this library.

| record | kind | what it gives |
|---|---|---|
| [../../laws/fibonacci-zero-automaton-states.md](../../laws/fibonacci-zero-automaton-states.md) | law | state map f -> (U(f), U(f0)); trim states of Z(F,c) = lattice window \|phi x - y\| < c, \|y - phi' x\| < c phi^3; minimality; exact Beatty-floor formula for N(c) = 5, 29, 65, 121, ... |
| [normaliser.md](normaliser.md) | construction | explicit letter-to-letter normaliser (zero automaton x no-11 automaton); 4 states for {0,1} (as in ACW Fig. 7.4), 19 for addition; fibre counts as an N-rational series (R_1 minimal dimension 4); normalisation is neither left- nor right-sequential |
| [skew-binary-counterexample.md](skew-binary-counterexample.md) | counterexample | canonical system of beta = 2 (u_n = 2^{n+1} - 1): Z(U,1) = 0* but Z(U,2) not recognisable — the minimal-polynomial hypothesis of ACW Thm 7.3.9 / Prop. 7.3.11 is needed even for canonical systems |

## How to use locally

- *Decide whether a signed-digit word has value 0*: run the two-integer state (x, y) -> (y + a, x + y + 2a);
  reject as soon as the window fails; accept iff x = 0 at the end.
- *Normalise a sum of Fibonacci representations*: pad on the left, run the product transducer of
  normaliser.md (non-deterministic, unambiguous; outputs only the normal form).
- *Count representations*: multiply the 0/1 transition-count matrices along the normal form.

## Open threads (unknown, not obligations)

- E(c) = N(c) - (4 phi^3/sqrt5) c^2 = O(log c)? (evidence: -8 < E(c) < 4 for c <= 1200)
- Exact windows for other quadratic Pisot units, and the tribonacci system (fractal windows).
- Rationality of skew-binary normalisation on {0,1,2}.
