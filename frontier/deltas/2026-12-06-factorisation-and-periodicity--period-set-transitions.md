claim: factorisation-and-periodicity--period-set-transitions
by: codex
outcome: done
evidence: library/constructions/binary-period-transitions/binary-period-transitions.md; research/factorisation-and-periodicity/period-set-transitions/

**Question.** Which pairs of exact period sets admit a one-letter transition over a binary alphabet?

**Result.** The two tail steps of the single-set realisation generate the classes of positions forced equal by the old periods. Appending pins selected classes to the appended letter or its binary complement. Each omitted old period requires a mismatch. Binary assignments that pass these conditions give all witnesses, and failed branches give a cover by explicit obstructions. Two separately realisable nested pairs show the need for both kinds of constraints.

**Evidence.** A general proof accompanies the generator. A separate direct scan checked 4,816 endpoint pairs, obstruction coverage for 4,453 impossible pairs, and 726 fixed-letter queries. The investigation log records the repaired short-overlap step. The implementation gives a finite search, with no claim of polynomial-time decision.
