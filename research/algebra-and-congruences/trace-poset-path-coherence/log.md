# Trace occurrence posets and swap-path coherence

Claim: `algebra-and-congruences--trace-poset-path-coherence`.
Mechanism: `trace:occurrence-poset-and-swap-path-coherence`.

## Frozen scope and rule (2026-12-06, before implementation or measurements)

Question: for a finite alphabet with a symmetric irreflexive independence
relation, construct the occurrence poset, canonical word and reversible swap
paths. Prove which cancellation, square and hexagon relations identify all
paths with equal endpoints. Separate this from ordinary confluence of
alphabet-oriented swaps, semantic equality, and higher-dimensional coherence.

Pins: base `df39ac1a877cd2e870253b4a07203eedd16c7003`;
`library/laws/knuth-equivalence-cross-section.md`,
`library/laws/conjugacy-equation.md`, and
`research/transformations-and-realisations/biword-commutation-algorithm/README.md`
at that pin. These existing investigations are contextual comparisons, not
sources of the new proofs. No external source assertion or corpus coverage is
claimed. This is an independent reconstruction of standard trace mathematics;
novelty and a primary-source theorem locator are unknown. Premises read:
`docs/REMIT.md`, `library/README.md`, `sources/registry.tsv`,
`frontier/CAPABILITIES.md`, and the programme's stop test.

Budget: one contribution, at most 2 hours wall time, 10 CPU minutes per run.
Frozen verification range: all eight symmetric irreflexive independence graphs
on three letters, all words of length at most five; all independent four-letter
permutations for square/hexagon witnesses. Check occurrence-poset linear
extensions against independent BFS of swap classes, canonical forms, every
local peak, and executable contraction of spanning-tree fundamental loops.
Include empty words, repeated letters, empty and complete independence.
Any computational mismatch refutes the implementation or proposition as
written and is preserved before correction. Universal claims require written
proofs; finite enumeration alone remains computational evidence. Complete when
the proof record, reference operations, separating witnesses and reproducible
outputs are integrated, or an exact scoped obstruction is preserved.

## Attempt 1: design

A target linear extension ranks occurrences, so an adjacent inversion is always
an incomparable pair. Its two overlapping descending swaps force three pairwise
incomparable occurrences, giving a hexagon; disjoint descents give a square.
This promises a convergent target-dependent orientation even when alphabet-only
orientation has two normal words. The executable coherence certificate will
contract loops at the canonical extension by replacing maximal-height peaks
with the lower side of a square or hexagon, or deleting a backtrack. Each edit
is checked independently, and decreases the multiset of inversion heights.

## Attempt 1 result (2026-12-06)

Passed the complete frozen range: 2,912 word inputs, 1,477 distinct classes
including the four-letter permutation class, 16,040 canonical product splits,
288 descending local peaks and 1,740 loop certificates. Replay used 4,971
cancellations, 343 squares and 76 hexagons. Both an alphabet-oriented
nonconfluence witness and failure of braid under identity-totalised guards
were checked, together with four- and six-cycle nontrivial transport examples.
The first run had no mismatch. Added the dependent-pair projection invariant
check on the same frozen inputs; it also passed, with 2,912 signatures checked.
A truncated loop certificate is rejected. See `results.txt` for exact output.

The general proof is in `library/laws/trace-swap-path-coherence.md`: occurrence
poset equivalence, target-rank termination/confluence, a local-peak lemma and a
well-founded constructive loop contraction. New reusable consequences are the
exact semantic-transport criterion and the separation of object normal forms
from path coherence. No stronger coherence of diagrams is asserted. The
reference code is intentionally finite and exact; it claims no efficient bound
for the size of homotopy certificates. Independent review remains unknown.
