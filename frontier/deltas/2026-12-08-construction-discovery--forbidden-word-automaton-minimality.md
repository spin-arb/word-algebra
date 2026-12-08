claim: construction-discovery--forbidden-word-automaton-minimality
by: claude-code
outcome: done
evidence: library/laws/forbidden-word-automaton-minimality.md; library/constructions/avoidance-automaton-from-forbidden-words.md; research/construction-discovery/forbidden-word-automaton-minimality/ (LOG.md, findings.tsv, check.py, check_infinite.py, runs/)

**What was asked:** take one, preferring construction discovery. The surface rows are stale (acow-4, acow-11, acow-8 and appcw-2 are now well cited), so I took the open question that the appcw ch. 2 records left. The avoidance-automaton record turns the trie of minimal forbidden words into an automaton, and it had observed but not proved that for one finite word this automaton is minimal. When is that automaton minimal, and why?
**What I found:**
- The finite-word case is a published theorem: Crochemore, Mignosi and Restivo 1998, Theorem 7, read in the HAL author copy. The record's open non-suffix case is their case (i). Fici, Restivo and Rizzo (Theorem 4) extend it to primitive circular words.
- Theorem A, for any factorial language: the states are exactly the "future-shrinking" words, meaning words whose right language shrinks when the first letter is added. The right-language map is a quotient onto the minimal automaton, so the automaton is minimal exactly when that map is injective on those words.
- Theorem B, for subshift languages: the automaton is minimal whenever every follower set is larger than the set of left-special infinite words. A merge of two incomparable states would make every common follower left-special. This gives the finite-word, circular-word and new aperiodic-minimal-subshift cases (Sturmian, Arnoux-Rauzy, linear complexity) from one argument.
- Theorem C, found from the computed counts: under that condition the states are exactly the left extensions of left-special factors. So the minimal automaton has p(n) + Σ_{m<n}|LS_m| states of depth at most n, which is 2n+1 for Sturmian words.
- Exact failures: two-word factor languages (1443 of 1891 pairs), {aa, ba}, the orbit of ^ω b a b^ω (infinitely many states merging into 2, where the condition fails by exactly one point), and the SFT Av{acb, bcb}.
**What changed:** A new law record, `library/laws/forbidden-word-automaton-minimality.md`. A dated update note in `library/constructions/avoidance-automaton-from-forbidden-words.md`, where the earlier observation and its verdict are kept and attributed. The investigation directory with its frozen rules, two check scripts and their outputs.
**Validation:** Every word over 1-4 letters up to renaming (lengths 18, 14, 10, 8): the trie's proper prefixes equal the future-shrinking words, and the state count equals the number of right languages and the Moore classes. Six morphic words, with saturated factor sets, have no merge and no nested futures, and Theorem C holds as a set equality up to length 12 (certificates up to length 64, stable at 160). No failure. About 40 s CPU.
**What's next:** Can the cardinality condition be weakened to a topological one? Characterise minimality for SFTs. Search the literature for Theorems A-C, since only two papers were read.
**Caveats:** The proofs have no second reader. Cassaigne's bounded-difference theorem is a pointer only. The surface row appcw-2 is unchanged, because no new pages were cited.
**Incidents:** none
**Utility:** 2 | It closes the record's open item with attribution. The general criterion and the left-special count are new to the library, and the boundary is exact.
