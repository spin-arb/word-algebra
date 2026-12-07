claim: transformations-and-realisations--appcw2-index-operations
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/appcw2-index-operations/ (LOG.md, findings.tsv, ops.py, check*.py, runs/)

**What was asked:** A preference-swarm take with preference for thin Lothaire III chapters. The census showed appcw ch. 2 at 3 of 8 sections cited, and the earlier ch. 2 investigation left sections 2.6 (index operations) and Problem 2.7.3 as unclaimed next steps.
**What I found:** Every numbered statement of sections 2.6-2.7 holds against a brute-force oracle. That covers the position, last-position, count and factor-count tables on both A(y) and A_C(y), the transducer of positions, the longest-repeat and marker rules, and ForbiddenWords; Figures 2.21 and 2.22 are reproduced. New results: listing k occurrences on A_C(y) explores at most 2k - 2 edges (proved, and attained), while A(y) can spend |y| - 1 edges on one occurrence. I solved Problems 2.7.3 and 2.7.4. Any factorial language equals the set of words avoiding its minimal forbidden words, so the failure-completed trie of I(y) accepts exactly Fact(y). On every word checked it is also the minimal factor automaton F(y), which I could not prove. The source's definition of "marker" literally admits non-factors, and that reading changes the answer.
**What changed:** library/operators/suffix-index-operations.md, library/constructions/avoidance-automaton-from-forbidden-words.md, and an investigation record with frozen hypotheses, an implementation, five checks and their outputs.
**Validation:** All words up to renaming over 1-4 letters to lengths 30, 16, 10 and 8 (about 80 000 words, every factor queried), plus 4525 finite sets I. A mutation test shows the checks catch a wrong transducer output, a weakened fork test and a weakened ForbiddenWords test. No failure.
**What's next:** Prove (or locate) the minimality of the trie-of-I(y) automaton. Problems 2.7.1-2.7.2 and section 2.8.2 (conjugate search) have no executable checks yet.
**Caveats:** Finite ranges only. Manuscript pages, not printed ones. surface.tsv was not updated.
**Incidents:** none
**Utility:** 3 | closes the operational half of appcw ch. 2 with checked records and two solved problems
