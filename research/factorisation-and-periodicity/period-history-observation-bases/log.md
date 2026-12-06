# Period-history observation bases

## Frozen entry, 2026-12-06

Question: characterize exact erasure reconstruction and certify minimal observation
sets for binary words up to alphabet exchange; distinguish a universal fixed
schedule from a certificate for one word and from adaptive sampling under a promise.

Owned mechanism: `periods:observation-erasure-certificates`. This does not implement
the concurrent `periods:partial-history-quotient-constraint-construction` mechanism.

Sources read at `a4029b2c4b0a62d7057599f97b1e07e30e656aa0`:
`library/constructions/binary-period-transitions/binary-period-transitions.md`
(PR #14), `research/factorisation-and-periodicity/period-transition-fibres/README.md`
and `transition.py` (PR #15), plus the local record and programme conventions.
No new assertion is attributed to a monograph; all proofs below are independent.

Budget: at most two hours, one mathematical record, one executable constructor and
one independent checker. Finite tests: all normalized binary words and observation
subsets through n=8; all single-position flips through n=10; promised two-run family
through n=128. Completeness rule: decoder output equals the direct definition,
minimal bases carry one rival per indispensable observation, and universal or
adaptive bounds require explicit witnesses and proofs, not numerical extrapolation.
Boundary cases n=0,1, no observations, malformed observations, and complement
symmetry must be covered. Any stronger adaptive result for unrestricted words
remains unknown unless proved within this budget.

## Completed argument and implementation

The diagonal membership bit pins every observed position. A period-survival
search therefore branches only at erasures, proving the 2^e fibre bound and
an exact O(n^2 2^e) decoder. A shift changes after one bit flip exactly when
all unaffected comparison edges agree and the nonempty neighbor set of the
flipped position has one letter. Greedy deletion plus retained rival words
certifies inclusion-minimal observation bases; `010011` exhibits different
minimal sizes (2 and 3), so minimum cardinality is not claimed.

The two-run pair 0^(k-1)1^(n-k+1), 0^k1^(n-k) differs only at observation k.
It proves that every nontrivial prefix is universally indispensable. Under
the two-run promise, all queries are threshold tests: fixed schedules still
need n-1 observations, while balanced adaptive sampling has the sharp cost
ceil(log2 n). The unrestricted adaptive optimum remains unknown here.

## Validation verdict

PASS: 8,455 distinct exact fibres across every observation subset and normalized
word through n=8; 512 minimal-basis certificates (two deletion orders per word);
9,217 single-flip criteria through n=10; 8,255 adaptive searches through n=128.
The two-run obstruction pairs are checked for every 2<=k<=n<=128. Direct substring
comparison is independent of the transition update used in the constructor.
Empty and singleton words, missing required length period, contradictory
observations, invalid domains and alphabet exchange are also checked.

The initial checker used direct character comparisons and passed; replacing
that equivalent independent oracle by substring comparison reduced test cost.
No frozen range or correctness requirement was weakened. Proofs are independent,
implementation has finite computational evidence, and no second-reader status
is claimed. No operational incident occurred.
