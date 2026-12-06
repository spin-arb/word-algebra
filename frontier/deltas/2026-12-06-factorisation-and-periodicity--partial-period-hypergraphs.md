claim: factorisation-and-periodicity--partial-period-hypergraphs
by: codex
outcome: done
evidence: library/constructions/partial-period-histories/partial-period-histories.md; research/factorisation-and-periodicity/partial-period-hypergraphs/{log.md,history.py,check.py,check-output.txt,findings.tsv}

Extended the integrated period-transition constructions to exact period sets at
selected, possibly nonconsecutive prefixes. Forced equality classes plus bundles
of possible mismatches give a word-colouring bijection. A signed partition
polynomial counts every alphabet size, with pins, construction and rank/unrank.
Count equality decides exact forgetting; greedy deletion returns inclusion-minimal
observation sets or incompatible subhistories. Binary count two characterises
reconstruction up to alphabet exchange for nonempty words.

The explicit triple P2={1,2}, P4={3,4}, P5={4,5} is pairwise binary compatible
but globally impossible over any alphabet. Sparse ruler histories at k selected
prefixes of length 2^k-1 have precisely the distinct-letter ruler words as their
fibre and count (q)_k, proving unbounded minimum alphabet demand. The binary
history P2={2}, P4={4} reconstructs abbb while forgetting length 3; ternary abac
shows that the same forgetting is not valid over larger alphabets.

Validation: direct scans checked 4,599 realised binary histories through length 7,
369 ternary histories through length 5, every one of 4,899 syntactically valid
histories through length 5, and 2,000 seeded arbitrary larger histories; pins,
ranking, boundaries and ruler families k<=5 passed. Universal assertions have
independent proofs; no independent second-reader receipt is claimed. Compilation
can be exponential and inclusion-minimal does not mean minimum cardinality.
