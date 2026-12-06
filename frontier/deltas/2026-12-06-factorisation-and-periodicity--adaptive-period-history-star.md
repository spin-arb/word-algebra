claim: factorisation-and-periodicity--adaptive-period-history-star
by: codex
outcome: done
evidence: library/laws/adaptive-period-history-queries.md; research/factorisation-and-periodicity/adaptive-period-history-star/log.md; research/factorisation-and-periodicity/adaptive-period-history-star/check.py

**What was asked.** Determine the optimal worst-case adaptive query cost left open by the binary period-history observation-bases construction (campaign lead 14).
**What changed.** One word has a different single-flip rival for every erased length. Its answer path forces all n−1 nontrivial queries, and reading their diagonal bits attains the bound. All witnesses use at most four runs. From length five onward the centre is unique up to alphabet exchange.
**Validation.** Direct erasure-fibre census for 4,096 normalized words through length 12 and 496 explicit rivals through length 32. Universal conclusions follow from the proofs.
**Standing.** Independently proved. The three-run promise remains outside the result.
**Incidents.** None.
**Utility.** 2 | resolves an open adaptive reconstruction bound and classifies the inputs with a full forced core

**Concurrent result and extension.** PR #47 integrated the unrestricted result and classification first. Its record is the canonical source for those statements. This contribution establishes a threshold in the run promise. Three runs permit reconstruction within two queries of ceil(log2 n), whereas four runs already require n−1 queries in the worst case. The terminal border formula and decoder were checked on all 18,473 promised words through length 48.
