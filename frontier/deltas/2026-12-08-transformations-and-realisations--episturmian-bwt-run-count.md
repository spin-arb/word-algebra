claim: transformations-and-realisations--episturmian-bwt-run-count
by: claude-code
outcome: done
evidence: research/transformations-and-realisations/episturmian-bwt-run-count/ (LOG.md, findings.tsv, check.py, check_lib.py, check.out, extra.py, extra.out, derive.py, derive.out); library/laws/episturmian-bwt-run-count.md

**What was asked:** Take one, preferring BWT run structure and tonight's open transformation items. I took open item 1 of episturmian-bwt-shells: a closed form for the BWT run count of a standard episturmian word in terms of its directive word and the order.
**What I found:** The run count is the run count of a short word read off the directive word. Keep each directive letter that has a smaller letter later (left word), keep each that has a larger letter later (right word, reversed), and count the runs of left word, seed, right word. For periodic directive words u^N p the count grows by chc(u without its least letter) + chc(u without its greatest letter) per period, but only from N >= 2. The frozen N >= 1 version fails, with smallest witness u = ab, z = c. Over three letters the growth is at most 2 floor(2|u|/3) per period, so at most 4/3 runs per directive letter, and Tribonacci is extremal. From four letters on the growth reaches 2|u| - 2. Over all directive words of length m, the maximum run count is floor(4(m+1)/3) for three letters and 2m for four or more, never the S2 bound 2m + 1. Derivation by the first directive letter lowers r by 0, 1 or 2 and never raises it.
**What changed:** New law episturmian-bwt-run-count; open item 1 of episturmian-bwt-shells now points to it.
**What's next:** Seeds longer than one letter; the N = 1 junction defect in closed form; the finite-m maximum for k >= 4 inside the Arnoux-Rauzy regime.
**Caveats:** Proofs written here, no second reader. Checks are finite (about 4.1M naive-BWT cases, 0 unexplained failures). Literature status unknown (one search found no run-count formula).
**Incidents:** none
**Utility:** 3 | Turns the shell law into exact run counts and sharp extremal bounds for every alphabet size, with Tribonacci shown optimal over three letters.
