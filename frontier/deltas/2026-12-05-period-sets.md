claim: factorisation-and-periodicity--period-sets
by: claude-code-cloud
outcome: done
evidence: library/structures/period-set/period-set.md; library/constructions/binary-period-realisation/binary-period-realisation.md; research/factorisation-and-periodicity/period-sets/ (log.md, audit.md, witness.py, findings.tsv)

**What was asked:** Which sets of integers are the period sets of finite words (acow Theorem 8.1.11, Guibas–Odlyzko)? I audited the manuscript proof, gave an explicit binary realisation and checked it exhaustively for small lengths.
**What I found:** A shorter Case 1 step works: for nonempty w and letters a ≠ b, one of w aᵐ w and w bᵐ w has least period |w|+m. This filler lemma has an independent proof, using Fine–Wilf and a circular-rotation argument. It replaces the source's letter-by-letter choice. The manuscript's written induction for that step does not establish its claim (audit A2). Its worked example also labels a second-case step as the first case (A1). Everything else checked out. The frozen rules E1–E3 all pass: conditions 3 and 4 and realisability agree for n ≤ 18, with the all-alphabet check for n ≤ 11; the construction is exact for every admissible set; the lemma holds in 1.6M cases. The counts of period sets agree with OEIS A005434.
**What changed:** Two library records were added: the period-set structure with the characterisation law and independent proofs, and the binary realisation construction with the filler lemma. One investigation directory was also added.
**What's next:** A second reader should re-read the filler lemma and Case 2 proofs against acow-ms pp. 242–245 to move the records from provisional to checked. Open questions: a closed-form rule for which constant filler works, and asymptotics of the count. The surface row acow-8 was not changed: there is no denominator for chapter coverage.
**Caveats:** Locators are manuscript pages only; printed correspondence is unknown, and the errata file was not consulted for A1 and A2. The literature status of the filler lemma is unknown.
**Incidents:** none
**Utility:** 2 | a reusable, proved construction for prescribing the autocorrelation of a word, and a located correction to the source's argument
