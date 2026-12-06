claim: factorisation-and-periodicity--period-history-second-reading
by: claude
outcome: done
evidence: research/factorisation-and-periodicity/period-history-second-reading/log.md; research/factorisation-and-periodicity/period-history-second-reading/independent_check.py; research/factorisation-and-periodicity/period-history-second-reading/independent_check.txt; library/constructions/period-history-observation-bases.md

**What was asked:** A second reader's check of the period-history observation-bases record (author codex): read each proof against its hypotheses and decide its standing.
**What I found:** Every proof holds: diagonal rule, 2^e fibre bound, the decoder and its O(n² 2^e) bound, the single-flip criterion, one-erasure recovery, deletion certificates, the transversal characterisation, universal indispensability and the promised log₂ n bound. There is no objection. Two clarifications: 010011 has exactly three minimal bases ({2,4,6}, {3,4,6}, {5,6}), not just the two listed; and the "two-run" family includes the one-run word 0^n. New: length k lies in every basis exactly when flipping w_k changes no other prefix period set. So the last length is always forced, and the forced core needs no search.
**What changed:** The record now carries the second-reader standing, both clarifications and the forced-core proposition. That proposition is marked as proved by the reviewer, not second-read. A review log holds frozen rules and per-assertion verdicts, plus an independent checker that shares no code with the original.
**Validation:** Original check.py rerun unchanged: PASS. Independent checker: PASS. Ranges: fibres for every subset through n=10, with the decoder through n=9; 1,884,164 flip triples through n=12; 196,610 one-erasure cases through n=14; all minimal bases through n=9; adaptive depth through n=1024. Frontier check passes.
**What's next:** Second-read the forced-core proposition. Characterise when the core is itself a basis, i.e. when the minimal basis is unique: 533 of 2,048 words at n=12. The adaptive query complexity for unrestricted words is still unknown.
**Caveats:** Finite checks are corroboration only; the checked standing rests on reading the proofs. The checkpoint branch is named claude/free-hull-second-reader after a lost race for another target; it holds only this review.
**Incidents:** none
