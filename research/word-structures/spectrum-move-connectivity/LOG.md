# spectrum-move-connectivity: the transformation form of l-spectrum recoverability

Run 20261208T105833Z-4d8db8 (routine preference: word-structures). Append-only.

## Why this investigation

The appcw6 investigation (research/word-structures/appcw6-statistics-on-words, master 3df2f1b) found by exhaustive
search that a word is non-uniquely recoverable from its l-spectrum iff a single rotation, loop exchange or
interleaved-segment exchange produces a different word (binary n <= 13, ternary n <= 8, l = 2..4), and left "a
proof for all n" and the relation to Pevzner (1995) open (delta 2026-12-07-word-structures--appcw6-statistics-on-words,
"What's next"). The coverage rows of word-structures are all first-passed (frontier/surface.tsv: cow-1, acow-1, acow-2,
appcw-6, appcw-7, appcw-10 at >= 94%); cow-6 and cow-11 have no admissible copy. Retry of the only lead for cow-6
on 2026-12-08 ~11:10Z: `curl https://repositorio.usp.br/item/002941272` and the host root both "Connection reset by
peer" (as on 7 December). cow-6 stays obstructed; this run deepens a well-covered row instead.

## Bounded question (frozen before any proof attempt or run)

Q1. For every finite alphabet, every l >= 2 and every word s with n >= l: s is not uniquely recoverable from its
    l-spectrum (multiset of length-l factors) iff one move M in {rotation, loop exchange, interleaved exchange}
    (exactly as defined in appcw6 r6b_transforms.py) gives a word != s. Proof obligation: a written proof covering the
    open walk, the closed walk, empty/boundary cases (n = l, single vertex, single edge type, l = 1 excluded and stated).
Q2. The spectrum class of s is connected under the three moves; give an explicit bound on the number of moves.
Q3. An exact count of the spectrum class (BEST theorem with multiplicities), checked against brute force.

Hypotheses: spectra with multiplicities (the source's simplification). Words compared as strings.
Source pins: appcw-ms manuscript pp. 312-315, 327 (sec. 6.7.2 and Notes) as already located by
library/laws/appcw6-spectrum-recoverability.md; nothing new is read from the manuscript. Pevzner (1995) and Ukkonen (1992)
are not pinned; no claim is made about their wording.

Budget: one session; proofs by hand; exhaustive runs up to binary n <= 16, ternary n <= 10, quaternary n <= 8,
l = 2..5 (whichever completes in < 20 min CPU total; shrink the top n, never the rule, if slower).

Decision rules (frozen):
D1. Q1 verified on the range iff, for every word, [class size > 1] == [some move gives a different word], and every
    move output has the same spectrum. Any disagreement refutes the written proof (not the range).
D2. Q2 verified iff, for each spectrum class, the graph on the class with an edge for each single move is connected;
    report the maximum diameter per (alphabet, l, n) and compare with the proved bound.
D3. Q3 verified iff the formula equals the brute-force class size for every class in range.
D4. Finite checks are verification of the written proof, not a proof; the proof's standing stays
    "independently-proved, not second-read".
