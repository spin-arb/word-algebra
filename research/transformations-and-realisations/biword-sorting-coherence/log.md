# Biword sorting coherence

## Frozen investigation contract (2026-12-06)

Question: for the existing local biword commutations, exactly when can one
replace the prescribed leftmost-descent SORTB by any strict-descent schedule?
Distinguish that property from involutivity and full braid relations.

Source pin: `df39ac1a877cd2e870253b4a07203eedd16c7003`, especially
`library/constructions/biword-commutation-algorithm.md` and its executable
`research/transformations-and-realisations/biword-commutation-algorithm/biword.py`.
These supply definitions, the Q_H and Q_CF rules and the already proved
canonical trace-reversal bijection. This investigation supplies independent
arguments; no new claim of a primary-source theorem or manuscript coverage.

Budget: at most two hours, at most 512 ternary effective rules, all 27 bottom
triples per rule, and bounded length-four normal-form comparisons. No empirical
test is a universal proof. Freeze acceptance as: a necessary-and-sufficient
local criterion with a termination/confluence proof; exact executable operations;
explicit separating witnesses; empty/repeated-letter cases; reproducible output.
Finite classification is accepted only if every bit rule and bottom triple is
visited and rule semantics and bit order are printed. Full braid tests, where
used, enumerate all top and bottom triples on the stated alphabet.

Hypotheses: a totally ordered top alphabet, a bottom alphabet (the same finite
alphabet for enumeration), and a fixed Boolean local rule Q. Equal bottom
letters make keep/swap indistinguishable. Strict descent means h_i>h_(i+1).
No assumption of involutivity is needed for directed sorting confluence.

The planned universal result concerns all finite biwords, not only circuits.
It does not assert that arbitrary reversible paths with the same unlabelled
endpoints are equivalent, nor any higher coherence between proofs of paths.

## Derivation and validation (2026-12-06)

The inversion count gives termination without any invertibility assumption.
Disjoint descents have a square and overlapping descents force three distinct
decreasing top letters. This yields the exact DB criterion, proved by induction
on inversion count in the library record. The same induction constructs actual
chains of sorting paths: connect both paths to the local square/hexagon followed
by a canonical tail. This settles the bounded question more strongly than
endpoint uniqueness alone.

Exploratory enumeration found 44 of 512 effective ternary rules satisfying DB,
and Q_H fails already at `(321,123)`. The initial checker returned on its first
failed triple; this suffices to reject a rule but did not meet the contract's
literal complete traversal condition. Before the accepted run, changed it to
retain the first witness while finishing every triple. The 44 masks and all
initial witnesses were unchanged. `results-initial.txt` preserves that initial
output; `results.txt` is the complete-traversal accepted run. No mathematical
verdict was reversed. The added binary non-involution and whole-column
noncommutation witnesses further separate the laws.

Accepted reproducible command (from repository root):

```
python3 research/transformations-and-realisations/biword-sorting-coherence/check.py
```

Only the Python standard library and the pinned existing `biword.py` are used.
The code independently implements C_i and cross-checks it against the prior
operation on all ternary length-three inputs, at both positions, for CF and H.
It checks involutivity there as well. All 512 rules get 27 DB and 729 full-braid
triple tests. All 44 accepted rules get every sorting path for each ternary
biword through length four: 324,764 rule/state pairs. Constructive path
certificates cover 157 paths and 57 elementary cells, including empty paths.
The asserted involutive identity-on-equal-tops extension is also proved in the
library record; its ternary enumeration is corroboration only.

Additional contextual reads at the same source pin: the existing plactic
structure/cross-section record and conjugacy-equation investigation. These
support the distinction between canonical representatives and path relations;
they are not used to infer new plactic or word-equation coherence claims.

Standing: independent proofs, not independently reviewed proofs. The finite
rule count remains computational evidence. Neither full higher coherence nor
a symbolic classification for larger alphabets was attempted or established.

## Preservation note

The contract above was written in the local working tree before the checker
was written or run; its first Git commit bundled it with the results. Thus
there is no separate pre-data Git attestation of that freeze. The initial
output file was restored exactly from the captured first-run tool output after
the complete-traversal run replaced `results.txt`; it is not a second execution.

## Correction: all circuits versus the Delta image (before integration)

The initial library draft stated, after the `(321,123)` counterexample,
"Consequently arbitrary sorting cannot replace the prescribed trace in the
existing Q_H bijection." This inference was too strong and is withdrawn.
That circuit is not in the image of Delta: Delta(123) has top 123. The witness
refutes all-biword confluence, including all-circuit confluence, but does not
decide arbitrary sorting on the restricted Delta image used by the inverse.
The record now states that limitation beside the corrected assertion.

Within the already frozen ternary length-four bound, all 121 Delta-image
states have a unique Q_H sorted endpoint across all schedules. This is an
observation only, not a general theorem. Added the exact restricted-image
check to `check.py`; `results-addendum.txt` preserves the complete rerun with
this final line. Earlier outputs and their valid verdicts remain unchanged.
The DB theorem, path construction, classification and separating witnesses
are unaffected. No broader search was run.
