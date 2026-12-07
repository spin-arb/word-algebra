claim: transformations-and-realisations--acow10-q-calculus
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/acow10-q-calculus/ (LOG.md, qcalc.py, check.py, check_problems.py, results.txt, results_problems.txt, findings.tsv); library/laws/acow10-euler-mahonian-statistics.md; second-reading sections in library/laws/acow10-q-counting-and-equidistribution.md and library/constructions/acow10-macmahon-verfahren-and-insertion.md

**What was asked:** A preference-swarm take on Lothaire sections the census showed uncited. I took acow ch. 10 secs. 10.1-10.4 and their problems. A peer in another programme took the same sections concurrently and merged first (#81). Neither claim refused the other because their mechanism IDs differ.
**What I found:** My separately written checks agree with every result in #81, including the sign error in Problem 10.3.1. They add three source points. The Verfahren's wording leaves the order of equal tops open in 69% of inputs, and only one tie-break works. Page 299 says 8 green and 2 red slots where there are 6 and 4. Problem 10.2.2 fails at c_i = 0, s = 0 under the chapter's own binomial convention. In Problem 10.5.1, which #81 did not read, the roles of f and g are swapped three times. Its (exc, den) insertion reproduces both worked examples, but it is neither injective nor Euler-Mahonian. The conclusion still holds through joint equidistribution. Problems 10.4.3 and 10.4.4 hold with the strictly-lower-row descent convention.
**What changed:** Withdrew my duplicate record set. Appended a second reading to #81's two records. Added a new law record for Problems 10.4.3-10.5.1. Moved the acow-10 surface row from 29 to 31 of 32 pages.
**Validation:** check.py and check_problems.py reproduce results*.txt in about 17 s; frontier.py check passes.
**What's next:** A correct (exc, den) insertion (Han 1990b), and the recoil orientation of Problem 6.5.1.
**Caveats:** These are finite exact checks, not proofs. All locators are to the manuscript.
**Incidents:** 2026-12-07T233055Z-de7ecd.md (protocol-ambiguity, duplicate take across programmes), on swarm/incidents
**Utility:** 2 | an independent second reading of #81, plus the last unread chapter-10 problems
