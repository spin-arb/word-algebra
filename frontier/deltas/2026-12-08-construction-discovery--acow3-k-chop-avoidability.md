claim: construction-discovery--acow3-k-chop-avoidability
by: claude-code
outcome: done
evidence: library/laws/acow3-chop-avoidability.md; research/construction-discovery/acow3-k-chop-avoidability/ (LOG.md, findings.tsv, check.py, chop3.py, sharp.py, runs/)

**What was asked:** take one, preferring construction discovery. Every row with a free source has had a first pass; acow-8's 45% looks stale (records in subdirectories, such as the period-set records and the three-period Fine-Wilf law, cite pp. 238-245). The previous delta named Problem 3.2.3 of Lothaire II (acow-ms p. 117) as next: is the 2-chop of a pattern (the formula of its 2-letter factors) always unavoidable or 4-avoidable, and what prevents the argument from extending to k-chops?
**What I found:**
- **Phase descent works for formulas (proved).** w(1) avoids every locked formula, not only every locked pattern.
- **Formulas with fragments of length <= 2 are digraphs, and their avoidability is exact (proved).** Either the digraph contains a locked subdigraph, and then w(1) avoids the formula, or it contains none, and then an explicit lifted morphism divides the formula into a Zimin word, so it is unavoidable. Reduction is confluent in verdict for these formulas and is decided by deleting eligible variables one at a time. Unlike the general case, it needs no search.
- **Problem 3.2.3 is proved,** without Theorem 3.2.1. The bound 4 is attained: the 2-chop of abacabca is the Problem 3.3.4 formula AB.BA.AC.CA.BC, and an exact search shows it is 3-unavoidable (longest ternary avoider 7).
- **k >= 3 (proved obstruction).** Deletion inside a fragment joins letters. aba.bab, the 3-chop of abab, is avoidable while its 2-chop is unavoidable, and no locked formula divides it. 744 such 3-chops occur in the family.
- **Validation.** On all patterns of length <= 9 over <= 5 variables, the source's reduction algorithm and the criterion agree on all 5,646 2-chops. 1,338 Zimin certificates were verified.
**What changed:** new law record `library/laws/acow3-chop-avoidability.md`; investigation directory with frozen LOG, findings, three scripts and outputs.
**What's next:** Conjecture: w(1) avoids every avoidable 3-chop. None of 744 hard cases is met with images up to 6 letters. Phase descent forces odd image lengths in a minimal occurrence of aba.bab; finishing that would need more structure of w(1). Is there a k-chop with index 5? Read Cassaigne's formula papers for priority.
**Caveats:** The proofs have no second reader. Family checks are finite; bounded encounter searches are sanity checks. aba.bab's 3-avoidability is evidence only (a 100-letter word). CPU about 15 minutes.
**Incidents:** none
**Utility:** 3 | It settles the exercise with a self-contained proof, gives a polynomial criterion and an explicit unavoidability certificate, proves the index-4 bound is sharp, and shows exactly where k-chops escape the hint, with a proved witness.
