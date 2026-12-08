claim: transformations-and-realisations--episturmian-bwt-run-count-closure
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/episturmian-bwt-run-count-closure/ (LOG.md, findings.tsv, check.py, check.out, defect_range.py, defect_range.out); library/laws/episturmian-bwt-run-count-closure.md

**What was asked:** Take one, preferring transformations and realisations. I took the three open items of the episturmian BWT run-count law: any seed, the first period of a periodic directive word, and the maximum when every letter is used.
**What I found:** All three close. For any primitive seed the run count is the runs of the same left word, then the seed's own BWT, then the same right word; the seed's letters count as later letters for every position. For u^N p the count is the one-period count plus a fixed increment per extra period plus a one-time defect of -1, 0 or +1. The defect appears only when u begins with an extreme letter that occurs nowhere else after it, so the first copy is out of phase. Requiring every letter in the directive word costs nothing over three letters and exactly one run from four letters on: the maximum becomes 2m - 1.
**What changed:** New law episturmian-bwt-run-count-closure; the run-count law's open items now point to it.
**What's next:** The maximum when only a tail of the directive word must use every letter; eBWTs of seed multisets.
**Caveats:** Proofs written here, no second reader. Checks are finite (about 1.66M naive-BWT cases, 0 failures). Literature status unknown.
**Incidents:** none
**Utility:** 2 | Finishes the run-count law: any seed, an exact count for every N, and the Arnoux-Rauzy maximum for every alphabet size.
