# Prefix thresholds for return boundaries

## Frozen entry, 6 December 2026

For any finite word P, seek a length-and-start certificate for each prefix's first internal repeat. Test whether the running longest proper border of prefixes yields exactly the return-boundary link H and the outgoing return shared by two rotations. Include overlapping occurrences, a missing return, a single letter, the empty word, and a borderless final prefix after a prior repeat. Distinguish claims made by Lothaire from our deductions.

Budget: one hour, one library record and one standalone checker. Inspect the registered source copies `acow-ms`, `appcw-ms` and `cow-ch1-ms` only at matches relevant to borders, first returns or derivated sequences. Report confirmed item-level locators, and explicitly scope any unknown. Directly compare the border algorithm with a separate occurrence oracle on all binary words through length 10 and ternary words through length 7, and the rotation interpretation for every primitive binary word through length 8. General statements require proofs. Source pins are those in `sources/representations.tsv` at a42465b23380ff37c78b80634dc62f80ab0897be. Campaign definition from `lmmx/mibz2` at ee1c8875379c7429a69cdbd2eb4474914e88ea0d, journal `return-boundaries-and-the-implicit-context-family.md`, section “The theorem”.
