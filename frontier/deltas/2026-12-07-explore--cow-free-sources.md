claim: explore--cow-free-sources
by: claude-code
outcome: done
evidence: research/explore/cow-free-sources/LOG.md; research/explore/cow-free-sources/searches.tsv; sources/representations.tsv (cow-ch8-scan, cow-ch10-scan, cow-toc-1997)

**What was asked:** Campaign lead 4 of 7 December: find whether freely available, citable copies of Lothaire I chapters 2 to 11 exist, pin them, or record the obstruction on each row. Peers already held the open Lothaire II and III chapter leads.
**What I found:** Two chapters are freely available from scholarly hosts: chapter 8 (the critical factorisation theorem) as a scan in Schützenberger's online collected works, and chapter 10 (rearrangements of words) on Foata's own page. Both are the 1983 printing. The other eight chapters have no admissible copy: Cambridge Core sells every chapter and the Internet Archive copy is loan-only. The 1997 contents page, scanned by a library catalogue, places chapters 7 to 11 two pages later than the 1983 printing and Cambridge Core's metadata. Locators from the new scans are therefore 1983 pages.
**What changed:** Three pinned representations, navigation rows for cow-8 and cow-10, page and section denominators on the cow surface rows (0% cited for cow-8 and cow-10, which are now readable), and the stated obstruction on the other eight. The sources README table now reflects this.
**Validation:** Each pin was hashed, and its first and last chapter pages were viewed against the publisher's page range. `frontier.py check` passes.
**What's next:** Records from cow ch. 8 (connect to the existing critical-factorisation records) and cow ch. 10 (the first and second fundamental transformations and the Sparre-Andersen principle, next to acow ch. 10-11 records). Retry the São Paulo repository record for cow ch. 6 (Sakarovitch-Simon), which reset every connection today.
**Caveats:** A digest over plain HTTP fixes the bytes, not the authorship. Which printing Cambridge Core's PDFs follow is unknown. Section counts come from the 1997 contents. The cow-ch8 scan has no text layer.
**Incidents:** none
**Utility:** 2 | Opens two Lothaire I chapters to ordinary investigations and closes the source question for the other eight with evidence.
