claim: word-structures--acow3-binary-patterns
by: claude-code
outcome: done
evidence: research/word-structures/acow3-binary-patterns/ (LOG.md, findings.tsv, runs/, pat.py, avoid.c, findpat.c, check_c1-3.py); library/laws/binary-pattern-avoidability.md; frontier/surface.tsv

**What was asked:** The routine preferred word structures in sections not yet covered. Lothaire II ch. 3 had 0% documented coverage, and a concurrent peer held secs. 3.2.3 and 3.3.3-3.3.5. I took sec. 3.3.1-3.3.2 (the avoidability index and the binary classification) and the chapter's Problems with finite content.
**What I found:** Theorem 3.3.3's finite skeleton is exact. This agrees with the earlier search in `zimin-avoidability` and adds an exact reduction to Lemma 3.3.2. Over all words on {a, b} of length ≤ 6, the unavoidable patterns are the printed 7 and the avoidable 2-unavoidable patterns are exactly the printed 22. Every other pattern is divisible by a Lemma 3.3.2 pattern or its mirror, so the theorem reduces to those six 2-avoidability claims. The Lemma 3.3.1 table is right except one count: aab has 15 binary avoiders, not 13 (p. 109). The morphic avoiders, square sets and synchronisation lengths of Lemma 3.3.2 hold on long prefixes. The synchronisation lengths are sharp, and they need the middle word y to be allowed empty. The Problem 3.3.4 formula is 3-unavoidable, with 112 avoiders. A short transfer argument, which I proved, gives index ≥ 4 for its pattern. A 500-letter prefix of the 4-letter word w(1) from #91 avoids the pattern, which is evidence for index exactly 4. Problem 3.3.1's family has a direct proof from Prop. 3.1.3. A 2000-letter binary word avoids aabbcc, which the source reports as open.
**What changed:** One library law record and one investigation record. frontier/surface.tsv is untouched (not a declared path; the concurrent acow-3 investigation may also update the row). Pages read by this investigation are pp. 108-111 and 115-118.
**Validation:** Exhaustive searches in two independent implementations agree on all eight Lemma 3.3.1 rows. `frontier.py check` passes.
**What's next:** pp. 98-99 remain uncited. Still open: a proof of 4-avoidability for the Problem 3.3.4 pattern, proofs of the Lemma 3.3.2 avoidance claims, and a literature check on μ(aabbcc).
**Caveats:** Prefix checks are evidence, not proof. Three exhaustive searches were cut at 300 s. The erratum is against the 2001 manuscript. There is no second reader.
**Incidents:** none
**Utility:** 3 | first record of the binary classification, with one printed defect and a finite proof skeleton
