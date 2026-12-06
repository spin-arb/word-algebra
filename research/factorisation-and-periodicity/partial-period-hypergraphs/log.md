# Partial period histories through quotient constraints

## Frozen investigation, 2026-12-06

Question: construct the fibre of words of length N whose exact period sets are
prescribed at selected prefix lengths. Give an equality-quotient criterion,
exact counting and reconstruction, and reusable global compatibility obstructions.
Use binary words as the principal case, and identify the alphabet-dependent part.

Source pin: origin/master a4029b2c4b0a62d7057599f97b1e07e30e656aa0.
Read the integrated binary-period-transitions record (PR #14) and
period-transition-fibres/README.md (PR #15). They respectively give mismatch
clauses after merging equality classes, and signed counts over equality partitions
for consecutive observations. No new primary-source transcription or source
coverage assertion is planned; all extensions here require independent proofs.

Budget: at most 90 minutes of mathematical implementation/checking, plus ordinary
integration within the two-hour lease. Exhaustive binary checks through length 7;
ternary and unrestricted-colour checks through length 5; at most 20,000 arbitrary
invalid/valid partial histories in a deterministic bounded supplement. Stop rather
than extrapolate an unchecked computational regularity as a theorem.

Accuracy rule: prove the forward/inverse correspondence between words and quotient
colourings; justify every counting cancellation and reconstruction step; check
empty words, no observations, trivial periods, and unobserved suffixes. Use direct
period scans as the independent oracle. Establish universal claims by argument,
and label finite observations separately. For any proposed counterexample provide
the explicit observation table and independent witness/impossibility evidence.
No claimed smallest obstruction without exhaustive coverage of the stated range.

Declared outputs: this investigation directory and
library/constructions/partial-period-histories/. Existing records stay unchanged.

## Construction and proof outcome

The equality quotient and forbidden comparison bundles give a bijection for
arbitrary selected prefixes and arbitrary alphabet size. The compiled signed
partition count extends the previous transition-fibre count and supports pins,
rank/unrank, binary uniqueness, exact forgetting and deletion-minimal subhistories.
Proofs are in the declared library record; standing is independently proved,
without an independent second-reader receipt.

A direct bounded search over separately realised prefix sets found a globally
incompatible triple at lengths 2, 4, 5 with positive sets {1,2}, {3,4}, {4,5}.
Pair witnesses are 00100, 00010, 01000. Its impossibility over every alphabet has
a short equality-path proof: positions 0,1,3,4 coincide and force forbidden
period 3 at length 5. The record claims deletion-minimality, not absolute
smallest size or length among all obstruction notions.

A separate finite search found that {P2={2}, P4={4}} reconstructs 0111 up to
binary exchange and makes P3={3} redundant, whereas ternary word 0102 shows
that redundancy is alphabet-sensitive. The proof is explicit, and counts
30 versus 24 over three letters independently check the distinction.

The recursive ruler construction gives an infinite family H_k at k selected
prefix lengths of N=2^k-1. Its fibre is exactly R_k with k distinct letters,
so its count is (q)_k and its minimum alphabet size is k. The proof separates
forced ruler equalities, forced distinctness by one-letter period survival,
and the converse exact-period calculation. This is not an enumeration claim
or a claim that the observation family is minimal.

## Executable validation

Independent oracle: direct equality of shifted prefix/suffix slices on words.
The checker does not call the construction to obtain expected period sets.
The final checker covers:

- all 4,599 realised binary partial histories through length 7, with exact fibre
  counts; rank/unrank at every member through length 4 and both extremes above;
- all 369 realised ternary partial histories through length 5 with the same checks;
- all 4,899 syntactically valid histories through length 5, including impossible
  tables, compared to independently enumerated alphabets of sizes 1, 2 and 3;
- 2,000 deterministic arbitrary histories at lengths 6 and 7, including exact
  binary forgetting decisions (seed 20261206);
- pins at the first/last positions, conflicting pins, empty words and empty
  alphabets, no observations, unobserved suffixes, malformed inputs, complete
  binary histories, the two obstruction examples and the redundancy example;
- ruler families k=1 through 5, direct period scans of their class words, counts
  over q=0 through 6, and reconstruction with the minimum alphabet.

The initial isolated-mode check failed because Python -I excludes sibling module
imports; the checker now explicitly loads its own directory before importing
history. No mathematical rule or bound changed. The corrected full run passed;
see check-output.txt. The frozen supplement budget of 20,000 histories is an
upper bound; 2,000 random cases plus complete small domains were sufficient.

Finite checks do not establish the universal proofs and no complexity advantage
is claimed. Compilation remains exponential in the worst case. Greedy deletion
returns inclusion-minimal sets, not minimum-cardinality ones.
