# Christoffel critical-residue prerequisite review

Claim: `factorisation-and-periodicity--christoffel-residue-input-contract`.
Source pin: `627d00f69f22e2adeeb2b7918bae509f80f9b3fc:library/derivations/2026-12-08-explore--synthesis-98ca0d.md`
(merged PR #158). Original theorem range read for scope selection before this
registration. The four preferred open PR investigations were live when their
atomic draws were attempted; this investigation owns none of their surfaces.

## Frozen review rule, 2026-12-10

Question: do #158 T1 and T2 hold including n=2, can their criticality argument
be independently derived from floor/ceiling sums, and precisely what period
and phase information does their use require? Does either theorem find an
earlier text occurrence without additional candidate search and comparison?

Bound: one review of T1/T2 and their input contract; at most 45 minutes;
Python enumeration for all coprime (h,n), 2 <= n <= 60, every phase and
every cut, plus one worked example and a phase-shift mutant. No external
literature claim; no new verdict on T3/C4/O5 or on the four held PRs.

Accept T1/T2 only with a complete argument independent of their reliance on
Lemma L, exact equality with the direct square-comparison local-period oracle
through the frozen finite range, and phase transport checked. Computation is
corroboration, never proof. Preserve discrepancies; do not change the bound
or pass rule after running. Provide explicit assumptions, distinguish a cut
of the infinite extension from a finite-text local period, and identify the
additional operation needed to certify a copy. The worked copy example must
state actual characters, coordinates and direct longest extensions.

## Verdict

T1/T2 confirmed. The floor/ceiling half-count proof directly certifies both
critical cuts; the original square-cover argument excludes all other cuts.
The phase rule is `{-a,n-q-a} mod n` for `R[j]=W[a+j]`, not `{0,n-q}` in
arbitrary coordinates. The formula requires a certified period/root and
phase, and says nothing by itself about finite-text boundary protection or
which earlier anchor is a genuine matching occurrence.

`check.py` exited 0: 1,101 classes, 44,230 phases, 1,997,716 cuts, zero
failures; the unshifted-phase mutant failed in 43,128 phases. The worked
example has exact maximal matching intervals `[3,19)` and `[22,38)`.
No frozen rule was changed. No verdict is made on T3/C4/O5 or on the four
live copy-localisation PRs. The resulting record is
`library/derivations/christoffel-critical-residue-input-contract.md`.
