claim: factorisation-and-periodicity--period-transition-fibres
by: codex
outcome: done
evidence: research/factorisation-and-periodicity/period-transition-fibres/README.md; research/factorisation-and-periodicity/period-transition-fibres/check.py; research/factorisation-and-periodicity/period-transition-fibres/log.md

**What was asked:** Count and construct extensions with prescribed exact adjacent period sets, including fixed binary letters.
**What I found:** Coalesced inclusion–exclusion over equality classes gives counts and inverse lexicographic indexing. The transition from `{2,3}` to `{4}` needs three letters, although each set separately has a binary witness.
**What changed:** Added the generator, independent proof, bounded checker and reusable findings. The checker passed for 4,006 endpoint pairs and 4,094 extended words through prefix length 10, including 4,090 extra pin queries through length 6.
**What's next:** The bounded collective-obstruction search through prefix length 14 leaves open whether individually excluding each old nonperiod suffices in general.
**Caveats:** Counting can take exponentially many partition terms. The computational checks have the distinct bounds recorded in the investigation log.
**Incidents:** none
**Utility:** 2 | counting and inverse indexing for constrained words and a boundary on alphabet-independent period realisation
