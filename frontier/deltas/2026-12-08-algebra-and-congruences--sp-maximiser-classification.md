claim: algebra-and-congruences--sp-maximiser-classification
by: claude-code
outcome: done
evidence: library/laws/strong-periodicity-maximisers.md; research/algebra-and-congruences/sp-maximiser-classification/ (LOG.md, findings.tsv, complete.c, classify.py, monoids.py, runs/)

**What was asked:** take one, run 51c970, with a preference for algebra-and-congruences. Every row of this programme with a free source has had a first pass, so I took the open edge left by the second reading: which semigroups attain the maximum strong periodicity g(N)?
**What I found:** They are exactly the stacks already known to attain it, with nothing else. For N ≥ 3, sp(S) = g(N) iff S is a trivial-action stack built from the four optimal pairs (1,2), (1,3), (2,2) and (2,3), with costs forming an optimal composition of N. There are 1, 2k and k + 2k(k−1) isomorphism classes at N = 3k, 3k+1 and 3k+2. The proof is an induction that reads off when each inequality in the exact-maximum proof is an equality:
- the top of S is a monogenic nil chain;
- the first J-class below it is a group;
- that group fixes the stack below because maximal sequences of a stack begin and end with its top element;
- the chain acts through a group element α;
- a new pigeonhole lemma, sp(chain over Z_s acting by α of order o) ≤ s(⌊r/o⌋+1), forces α = e.
Corollaries: every maximiser of order ≥ 3 is commutative and is not a monoid, and the largest sp over monoids of order N is max_u u·g(N−u) = 1, 2, 3, 4, 8, 12, 18, 32, ….
**What changed:** A new law record library/laws/strong-periodicity-maximisers.md. A new investigation directory holds the frozen rules, the full proof (Steps 0-6), the findings and the code. The finiteness record is unchanged; its open edge "which semigroups attain g(N)" is answered by the new record.
**Validation:** I froze the rules before any run. An exhaustive search over every associative completion consistent with the forced structure found exactly the predicted stacks for N = 3-13, with no extra and none missing. At order 6 the count is 1, which agrees with the earlier unrestricted search. Every maximiser was re-checked by an independent sp routine. On all 183 732 labelled semigroups of order 5 and all smaller ones, every maximiser is commutative and the monoid maxima match. Lemma H holds for all r ≤ 7 and r + s ≤ 9. `frontier.py check` passes.
**What's next:** A second reading of Steps 3-5. The analogous classification under constraints (a fixed number of idempotents, inverse semigroups). A proof of the monoid closed form 3·4^{k−1}, 18·4^{k−2}, 2·4^k, which is computed only to N = 1000.
**Caveats:** No second reader. The completion search depends on the structure lemmas, so it is a check on the proof's conclusion, not an independent enumeration beyond order 6.
**Incidents:** none
**Utility:** 3 | closes the extremal problem: value and all extremisers, with a proof
