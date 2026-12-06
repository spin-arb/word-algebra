# Binary one-letter period transition fibres

## Frozen question and checks

Question: for prescribed exact positive period sets at lengths `n` and `n+1`, count the binary words realising that transition, including under pins on their letters. Use the count to reconstruct every word in rank order and identify where support-only tests fail. Here `n >= 0` and a nonempty word includes its own length as a period. The output is a word of length `n+1`, with its last letter the appended letter.

Dependency pins at `16cb8a27bc07c46e80545fc7da26bbe0eb17ed27`: `library/structures/period-set/period-set.md`, `library/constructions/binary-period-realisation/binary-period-realisation.md`, and `research/factorisation-and-periodicity/period-sets/witness.py`. This investigation concerns an independent construction. No additional source range is commissioned.

Budget: one signed-equivalence-partition counting construction and one independent direct-comparison checker. Stop after proving the necessary and sufficient rule and rank/unrank inverses, producing explicit witnesses and obstructions, and applying these checks:

- Verify counts for all pairs of candidate subsets including mandatory trivial periods through `n = 6`, and all pairs of independently realised endpoint sets through `n = 10`. Check both appended letters and their sum.
- Check all words in all nonempty fibres through `n = 10` against lexicographic generation, rank and unrank. On the same fibres compare arbitrary pin queries of size at most two through `n = 6`. Include the empty prefix, mandatory periods, incompatible endpoint sets and invalid domain input.
- Retain `ab` and `ba` extended by `a` as a hand-checkable non-determinism example. Search through `n = 6` for individually realisable, containment-compatible endpoints obstructed even after the retained and dropped classes have consistent literal pins. If one occurs, give a direct argument for it. Finite results stay separate from general proofs.
- Additional diagnostic fixed before the exhaustive run: through `n = 6`, check whether a relaxed fibre can be nonempty, have no single forbidden old period common to all its words, and still have no exact word. Report the first such transition if found. This tests whether considering each old nonperiod independently is sufficient.

## Second bounded diagnostic

After the frozen range found one forced-period obstruction and no collective obstruction, extend only the collective diagnostic to `7 <= n <= 14`. Group directly enumerated words by which prescribed positions match the appended letter, then take the intersection of their extra old periods. Stop on the first impossible transition with empty intersection, or after the bound. This adds no general completeness claim about simpler tests.

## Verdicts

- Independently proved: the signed partition count is necessary and sufficient, and prefix block counts give inverse rank and unrank operations. The unrestricted-alphabet criterion identifies a witness by assigning a distinct letter to each required-equality class. Arguments and the empty case are in [README.md](README.md).
- Computational evidence: `python3 check.py` passed for 4,006 candidate or individually realised endpoint pairs, 4,094 binary extended words and 4,090 extra pin queries, at the frozen bounds. The rank check included the inverse for every word in each tested fibre and every member of each queried pinned fibre.
- Counterexample with direct proof: `{2,3}` can transition to `{4}` over three letters but cannot do so in binary, even though both endpoints are individually binary realisable and the retained and dropped pins are consistent. The first relaxed example from the scan is this same pair.
- The collective-obstruction search found no example through `n = 14`. For the second range the checker fixes the appended letter to `a`, since complementing all letters preserves all periods and swaps the appended letters. The search leaves the sufficiency of testing each old nonperiod individually open.
