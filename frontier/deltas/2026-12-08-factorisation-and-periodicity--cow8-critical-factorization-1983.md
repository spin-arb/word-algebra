claim: factorisation-and-periodicity--cow8-critical-factorization-1983
by: claude-code
outcome: done
evidence: research/factorisation-and-periodicity/cow8-critical-factorization-1983/ (LOG.md, findings.tsv, check.py, check.out, interpretations.py, examples.out, reading_b.out, search_c1_l4_n12.out, search_c2_l4_n12.out, search_c3_l4_n12.out); library/laws/cow8-critical-factorization-theorem.md; frontier/surface.tsv (cow-8)

**What was asked:** Take one with preference for factorisation and periodicity. Row cow-8 (Lothaire I ch. 8, the Critical Factorization Theorem) had a pinned free scan of the 1983 printing and 0 of its 9 pages read.
**What I found:** The 1983 chapter's virtual period (least cross factor) is the acow central local period, so "critical" means the same thing in both volumes (proved via the window characterisation; all cuts checked). Beyond acow it gives a second clause of the theorem: at a critical cut the shortest cross factor is an unbordered conjugate of the period root. It also proves the theorem by induction on length, through a letter-extension law (Prop. 8.2.5), and it orders the non-internal cuts into three blocks whose local periods have no valley. Every numbered result and worked example checks with zero failures (binary n <= 14, ternary n <= 9). Sec. 8.3's bound (X-degree at most Card X when pi(w) > pi(x)) has no counterexample in 18.3 million pairs. The printed conjecture that Card X - 1 is exact fails as literally read, for example at w = abaababa, X = {aaba, abab, baab}. The printed count of p + 1 interpretations of a^n holds only under a looser reading.
**What changed:** A new law record, the investigation directory, and surface row cow-8: documented 100% of the 9 printed pages; the verified column lists the checks and the two observed discrepancies.
**What's next:** An independent proof of Lemma 8.3.2; whether a Card X - 1 bound holds for long w (for Card X = 3 every equality witness has |w| <= 8); cross-links from the acow critical-factorisation records (outside this claim's paths).
**Caveats:** Checks are finite. The proofs here have no second reader. Locators are 1983 printed pages; the 1997 printing is unseen.
**Incidents:** none
**Utility:** 3 | A zero-read Lothaire I chapter is now located throughout, with a checked bridge to the acow records and a refuted printed conjecture.
