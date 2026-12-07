# Prefix thresholds for return boundaries

## Frozen entry, 6 December 2026

For any finite word P, seek a length-and-start certificate for each prefix's first internal repeat. Test whether the running longest proper border of prefixes yields exactly the return-boundary link H and the outgoing return shared by two rotations. Include overlapping occurrences, a missing return, a single letter, the empty word, and a borderless final prefix after a prior repeat. Distinguish claims made by Lothaire from our deductions.

Budget: one hour, one library record and one standalone checker. Inspect the registered source copies `acow-ms`, `appcw-ms` and `cow-ch1-ms` only at matches relevant to borders, first returns or derivated sequences. Report confirmed item-level locators, and explicitly scope any unknown. Directly compare the border algorithm with a separate occurrence oracle on all binary words through length 10 and ternary words through length 7, and the rotation interpretation for every primitive binary word through length 8. General statements require proofs. Source pins are those in `sources/representations.tsv` at a42465b23380ff37c78b80634dc62f80ab0897be. Campaign definition from `lmmx/mibz2` at ee1c8875379c7429a69cdbd2eb4474914e88ea0d, journal `return-boundaries-and-the-implicit-context-family.md`, section “The theorem”.

## First verdict and extension rule

The frozen checks pass on 5,327 finite inputs and 9,516 rotation-pair/context choices. Source inspection located the ordinary border array and deterministic first-return code in the two later manuscripts. The same complete-return argument appears to iterate. Within the original budget, test the stronger identity: the number of equal consecutive return labels for a pair of rotations beginning with w is exactly the number of positive occurrences of w wholly inside their common prefix. Compute this count for every prefix w by propagating endpoint counts on the proper-border tree. Apply the same exhaustive ranges and compare with separately spelled excursions for one full return cycle. Include the case of tied zero heights. No bound or original verdict changes.

## Source observations and final verdict

The SHA-256 digest of each downloaded manuscript matched the frozen registry. Matched sections were inspected at their manuscript page headings. The source record gives locators for the algorithm, automaton first-return code, and the difference between a bibliography citation and a theorem. The direct manuscript locator for H itself is unknown.

The strengthened check also passed for all 5,327 input words and all 9,516 cyclic context choices. The finite oracle scans all allowed starts. The cyclic oracle independently lists consecutive marker positions in each rotation and compares pairs of start-to-start and end-to-end spellings for one full lap. The proofs of the subtree formula, first positive start, and equality for any number of excursions are in the library record. This is a per-common-prefix certificate. No measured performance claim or independent second-reading verdict is made.
