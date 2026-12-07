claim: word-structures--appcw6-sections-6-6-to-6-8
by: claude-code
outcome: done
evidence: research/word-structures/appcw6-sections-6-6-to-6-8/LOG.md; research/word-structures/appcw6-sections-6-6-to-6-8/findings.tsv; research/word-structures/appcw6-sections-6-6-to-6-8/runs/; library/laws/appcw6-s6-multiple-patterns.md; library/laws/appcw6-s6-tools-and-dna-applications.md; frontier/surface.tsv

**What was asked:** Preference swarm: take a Lothaire section the regenerated census shows thin, a chapter no live hold covers. appcw ch. 6 secs. 6.6-6.8 (pp. 294-325) had been left as pointers or unread by the first reading.
**What I found:** The two-word covariance (p. 296) is exact (1 230 cases, three chains). Four statements fail. "L_n is invertible" fails for {a, b}. The printed competing-renewal rates Lambda K (p. 302) are right only for single words: the off-diagonal 1 must be a Kronecker delta, and the index p must be l_s - l_r + p. The repaired system is proved and matches the exact stationary rate in 6 720 families, confirmed by an independent brute force. The mixed-clump expectation (6.6.6) fails even for one word; no repair is derived. (6.8.4) prints lambda = sum k nu_k where sum nu_k = 1 is meant. Theorem 6.8.2's count bound holds (118 cases; tight at n = l). Tables 6.1-6.2 are self-consistent, but the text's "191 under M2" for ccat is the M1 value (M2: 168.6).
**What changed:** Two library records (multiple patterns; tools and DNA applications), an investigation log with frozen rules, five scripts and their outputs; surface row appcw-6 from 56% to 90% of pages (70 of 78).
**What's next:** Derive the correct mixed-clump system (brute-force rates already in r2_renewals.py). Check the p. 304 bounds after render-reading M of (6.6.2). Check Corollary 6.6.3 exactly under M0, where the gamma terms vanish. A second reader for the renewal-rate proof and the four errata.
**Caveats:** Finite ranges and small alphabets only; approximation theorems are pointers with constants unchecked; genomic data of sec. 6.7.1 not pinned, so only internal consistency of its numbers is checked. Errata are against the 2004 manuscript.
**Incidents:** none
**Utility:** 3 | brings a 56% chapter to 90% and corrects the multi-word renewal-rate formula with a proof
