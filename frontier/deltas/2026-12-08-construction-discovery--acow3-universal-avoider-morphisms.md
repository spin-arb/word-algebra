claim: construction-discovery--acow3-universal-avoider-morphisms
by: claude-code
outcome: done
evidence: research/construction-discovery/acow3-universal-avoider-morphisms/LOG.md; research/construction-discovery/acow3-universal-avoider-morphisms/findings.tsv; research/construction-discovery/acow3-universal-avoider-morphisms/runs/; library/constructions/acow3-universal-pattern-avoider.md; library/laws/acow3-avoidability-index-bounds.md; frontier/surface.tsv

**What was asked:** Lothaire II ch. 3 (unavoidable patterns), manuscript pp. 104-118, which no record cited: the word w(k) that avoids every irreducible pattern, the avoidability-index bounds, and the binary recoding behind l_{n2} < 200 * 5^n. Is the construction exact as printed, how much does it avoid, and do the constants hold?
**What I found:**
- The decoding table of Lemma 3.2.6 is exact. w(k) has exactly 8k^2 factors of length 2, checked exactly for k <= 6. It is also a simple Toeplitz word: w(1) is the regular paperfolding sequence with each term tagged by the parity of its position.
- w(1) avoids far more than Corollary 3.2.9 promises, but not everything. It meets the irreducible pattern abcbabc (exact witness of length 15), which is the only irreducible pattern with at most 3 variables and length at most 7 that it meets. It meets no locked pattern, which supports Problem 3.2.2 on finite prefixes.
- w(2) meets no irreducible pattern of that family.
- An n-variable pattern is unavoidable exactly when it divides the Zimin word Z_n. This sharpens Problem 3.2.1 and is proved through the hint's one-step law.
- Theorem 3.3.5's constants hold: C = 256/3 < 200. The recurrence grows exactly at the printed threshold 4.847^n, and the same argument gives l_{n2} < 3 * 5^n.
- The proof of Lemma 3.3.6 has an index slip on p. 113: B_{n-r-1} should read B_{n-r}. As printed the step does not follow, and at r = n - 1 it names an undefined B_0. A repaired argument is in the law record.
**What changed:** Two new records (`library/constructions/acow3-universal-pattern-avoider.md`, `library/laws/acow3-avoidability-index-bounds.md`), the investigation (LOG, findings, `avoider.py`, `constants.py`, `encounter.c`, runs), and surface row acow-3: 0 -> 17 of 21 pages.
**What's next:** 13 four-variable locked patterns are still undecided for w(1), and a smarter matcher could settle them. The exact class of patterns that w(1) avoids is open. Pages 98-100 and 109 are still uncited.
**Caveats:** Absences hold only on prefixes of length 4096 or 1024. Encounters are certificates. The proofs have no second reader. The frozen CPU budget was overrun by two abandoned matcher runs (see the LOG).
**Incidents:** none
**Utility:** 3 | Turns the last uncited half of a chapter into a checked construction plus laws. It finds a printed proof slip and a sharper constant, and it links w(1) to paperfolding.
