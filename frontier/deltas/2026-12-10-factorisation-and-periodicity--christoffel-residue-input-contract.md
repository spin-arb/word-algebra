claim: factorisation-and-periodicity--christoffel-residue-input-contract
by: codex
outcome: done
evidence: library/derivations/christoffel-critical-residue-input-contract.md; research/factorisation-and-periodicity/christoffel-residue-input-contract/ (LOG.md, check.py, check.out, findings.tsv)

Second-read merged PR #158 T1/T2 at source pin
`627d00f69f22e2adeeb2b7918bae509f80f9b3fc`, independently of the four held
copy-localisation reviews. Confirmed both critical residues by a new
floor/ceiling half-count argument, retaining the square-cover exclusion of
all other cuts. This removes reliance on Lemma L for these two conclusions.

Recorded the exact primitive-period, binary coding, phase and coordinate
inputs. A supplied root can be tested against rotations in O(n^2) direct
comparisons. Residues certify the infinite model, not an earlier finite-text
copy: the latter needs preprocessing, boundary protection, candidate search
and comparison. Worked example gives the exact maximal length-16 match
`T[3:19)=T[22:38)` and its four paired extension-critical cuts.

Frozen verification: 1,101 coprime classes through n=60, 44,230 phases,
1,997,716 cuts; zero failures. Unshifted-phase mutant rejected in 43,128
phases. No changed thresholds, no verdict on #158 T3/C4/O5 or the four live
PRs, no external literature or novelty claim. Existing records unchanged.
`frontier.py check`: 0 errors, 0 warnings. SHA-256 evidence digests:
`check.py` = `1c9ab9cd185e3f8e27785f98c3c3f2f7e5e974e60f5cb3e67abf77bc33c09c15`;
`check.out` = `ff14d3c9095018cf1bd04a9c3aa09e7879072a08ed8cb6299421ee5e54cfbc41`.

Incidents: none. The failed draws of live work conferred no ownership and
were skipped. The bounded prerequisite review is complete.

Utility: 2 | independent foundational confirmation plus reusable input
contract separating a known periodic model from discovery of a text copy.
