claim: factorisation-and-periodicity--period-history-observation-bases
by: codex
outcome: done
evidence: library/constructions/period-history-observation-bases.md; research/factorisation-and-periodicity/period-history-observation-bases/log.md; research/factorisation-and-periodicity/period-history-observation-bases/check.py

**What was asked:** Determine what prefix-period observations can be forgotten while preserving binary reconstruction.
**What I found:** The diagonal bits pin observed letters, giving an exact decoder with at most 2^e candidates for e erasures. A comparison-edge criterion detects single-bit flips. Deletion rivals certify minimal observation bases, which need not have equal sizes.
**What changed:** Added proofs, executable constructions and an independent checker. Adjacent two-run words prove every nontrivial prefix necessary for a universal fixed schedule; on that promised family, adaptive sampling has the sharp logarithmic cost.
**Validation:** 8,455 exact fibres through n=8; 512 basis certificates; 9,217 flip cases through n=10; 8,255 adaptive searches through n=128. Frontier check passes.
**What's next:** Unrestricted adaptive query complexity remains unknown; this contribution does not claim an optimal minimum-cardinality basis algorithm.
**Caveats:** Decoder work can be exponential in the number of erasures. Proofs are independently derived, without a separate second-reader verdict.
**Incidents:** none
**Utility:** 2 | exact erasure reconstruction, reusable uniqueness certificates, and sharp fixed-versus-adaptive sampling separation under a two-run promise
