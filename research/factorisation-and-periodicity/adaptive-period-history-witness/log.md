# Adaptive period queries on unrestricted binary words

## Frozen question and decision rule

Can a single normalized length-n binary word force every nontrivial prefix query, despite adaptive selection of its length? The response is the complete set of all positive periods of the prefix, including its length. Reconstruction must be exact up to letter exchange. Budget one candidate-family derivation, one classification attempt and an exhaustive independent direct-period census through n=12, including n=0,1. Accept a general optimum only with explicit rivals, a proof that they agree on every other query and a matching decoder. Accept a classification of hard witnesses only with a necessity and sufficiency proof. Record finite agreement separately. No timing comparison or claim of novelty.

Inputs: repository a42465b23380ff37c78b80634dc62f80ab0897be, `library/constructions/period-history-observation-bases.md` (diagonal decoder, fixed versus adaptive distinction) and `research/factorisation-and-periodicity/period-history-second-reading/log.md` (forced-core criterion and finite tally). Campaign lead 14 in lmmx/mibz2 at ee1c8875379c7429a69cdbd2eb4474914e88ea0d. Original mathematical arguments will be identified as such.

## Result

The word starting with two zeros followed by ones has a rival differing only in the answer at each query length. The border proof and diagonal decoder settle the optimum for every length. Truncation of full-core words, a finite base through length 5 and exclusion of the extension ending in zero prove uniqueness from length 5. The theorem is independently proved, without a second reading. It concerns one fixed origin and unrestricted exact reconstruction in campaign lead 14. Rotation-invariant and promised-family queries have different input models.

The direct checker groups all normalized words by the full answers after omitting one coordinate. From n=0 through 12 it agreed on every full-core word and verified every single-flip rival. Reproduce with `python3 check.py` in this directory; the exact output is in `results.txt`. See `library/laws/adaptive-period-history-witness.md` for the argument.
