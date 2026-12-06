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
