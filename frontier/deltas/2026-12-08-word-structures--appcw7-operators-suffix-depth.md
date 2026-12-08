claim: word-structures--appcw7-operators-suffix-depth
by: claude-code
outcome: done
evidence: library/laws/appcw7-generating-operators-and-suffix-depth.md; research/word-structures/appcw7-operators-suffix-depth/LOG.md; research/word-structures/appcw7-operators-suffix-depth/findings.tsv; research/word-structures/appcw7-operators-suffix-depth/runs/

**What was asked:** A routine run that preferred word structures in sections not yet covered. The only free copy of Lothaire I ch. 6 (Subwords) is still unreachable: the São Paulo repository resets every connection, and the Wayback Machine is blocked by egress policy. So this run took the largest uncited range among the pinned sources, the end of Lothaire III ch. 7. That range is sec. 7.5 (generalized subsequences and generating operators), the proofs of sec. 7.6 (the depth of a random suffix trie), and the chapter's Problems and Notes, pp. 377-397.
**What I found:** The mean in Theorem 7.5.1 holds as printed, exactly for memoryless sources and to 1e-12 for a Markov source, on 69 patterns. Three printed statements are wrong; each has a repair that checks.
- **The variance of Theorem 7.5.1** uses "the set of words obtained by overlapping" two languages. The overlap term must instead count every relative placement of two words whose intervals meet, including one word inside the other. W = ({aa}) under uniform letters already gives 5/16 against the printed 3/16. The repaired term matches all 147 test cases.
- **The autocorrelation identity in the proof of Lemma 7.6.6** has exponent q where q − 1 is meant. As printed it fails for every word; the repair is proved.
- **The constant in the mean depth of a random suffix trie (7.6.3)** is printed as γ/h + h2/h². For the depth as the book defines it, the correct constant is γ/h + h2/(2h²) − 1. The exact trie law agrees to 10⁻⁶, and a suffix-trie Monte Carlo puts the printed value 221 standard errors away.
The period-probability formula (7.6.7), Lemma 7.6.3, the Lemma 7.6.4 constants, the Lemma 7.6.7 expansions and both variance laws of Theorem 7.6.2 check out. Problem 7.6.3 is proved for real u.
**What changed:** One law record and one investigation record. The appcw-7 surface row goes from 53 to 69 of 70 pages; p. 398 is blank.
**Validation:** Exact transfer moments were cross-checked against text enumeration for n ≤ 9. `frontier.py check` passes.
**What's next:** A proof of the repaired variance formula (Exercise 7.5.3) and a second reader for the three repairs. law.pattern-occurrence-generating-functions still quotes the printed constant of (7.6.3) and should point here.
**Caveats:** The variance repair is computational evidence only, and the Markov evidence comes from a single two-state chain. Manuscript locators only. The cited source papers were not consulted, so whether the defects are inherited is unknown.
**Incidents:** none new
**Utility:** 3 | completes Lothaire III ch. 7 and corrects two formulas a reader would otherwise use as printed
