+++
id = "structure.tiling-motif-basis"
kind = "structure"
notation = "s in A^n; a pattern is a word over A u {.} beginning and ending with a letter, '.' a don't care; L_x: positions of s where x occurs; quorum q = 2, distance 0; meet(L): s aligned at every position of L, letters kept where all copies agree, '.' elsewhere, trimmed; Merge_k = meet({i, i+k}) over all i, the merge of s with its shift by k"
standing = "source-stated (maximality p. 244; basis, tiling motifs, properties (a)-(d) and the example p. 245; appcw-ms. Definitions 2-5, Lemmas 2-5, Theorem 2 and Corollary 1 of the cited 2003 paper, HAL copy); independently-proved (maximality as the fixed point meet(L_x) = x; the displacement consequence; tiling as a covering test); computational-evidence (every word over {a,b} of length <= 14 and over {a,b,c} of length <= 9: merges maximal, basis inside the merges, size < n, total occurrences < 2n, basis inside the irredundant basis, reversal symmetry, size <= smallest period; 0 exceptions); source defect (p. 245 example)"
statement = "For quorum 2 the maximal motifs of s are exactly the patterns x with meet(L_x) = x. A maximal motif is tiled when its location list is a union of displaced location lists of other maximal motifs. The untiled ones, the tiling motifs, form a basis. It lies among the at most n - 1 merges of s with its own shifts, so it has fewer than n elements, with fewer than 2n occurrences in total. It is the reverse of the basis of the reversed word, is contained in the irredundant basis, and has at most p elements, where p is the smallest period of s. The worked example on p. 245 is wrong as printed. In w = ATATACTATCAT the three motifs it gives as the basis each occur once, so none is a motif. The actual basis is {A....C, ATA...T, TA..AT, TAT..T}, and ATA...T, offered as a motif generated from the basis, is itself in it."
hypotheses = ["quorum 2 and distance 0, as on p. 244; the source and the paper treat higher quorum separately", "don't cares match any letter but not a position outside s", "maximality and tiling as defined in the cited paper; p. 244 gives maximality only informally"]
sources = [
  "appcw; appcw-ms; manuscript p. 244; sec. 5.4.1; motifs in A(A u .)*A, maximality (informal), exponential number of maximal motifs",
  "appcw; appcw-ms; manuscript p. 245; sec. 5.4.1; basis; tiling motifs; properties (a) subset of earlier bases, (b) fewer than n motifs with at most 2n occurrences, (c) reversal symmetry, (d) O(n^2 log n log Card(A)) time; example w = ATATACTATCAT",
  "appcw; appcw-ms; manuscript p. 250; notes; tiling motifs attributed to Pisanti, Crochemore, Grossi and Sagot 2003; bases of Parida et al. 2000, 2001",
  "Pisanti, Crochemore, Grossi, Sagot, A basis of tiling motifs for generating repeated patterns and its complexity for higher quorum, MFCS 2003; free copy https://hal.science/hal-00620116v1/file/tiling.pdf (sha256 9f06b26026624191288fb4ec5b6573be924136a0f02ea6d69caef7218bfc0f62); Definitions 1-5 pp. 4-7, Theorem 1 p. 5, Lemmas 2-5, Theorem 2 and Corollary 1 pp. 7-8 of that file",
]
dependencies = []
evidence = ["research/transformations-and-realisations/appcw5-motif-bases-and-smile/tiling.py", "research/transformations-and-realisations/appcw5-motif-bases-and-smile/tiling.out", "research/transformations-and-realisations/appcw5-motif-bases-and-smile/LOG.md"]
+++

# The basis of tiling motifs

Printed-edition locators are unknown. Page numbers are the manuscript's running heads. The chapter's tiling motifs are defined only informally, so the definitions here are those of the paper the chapter cites, pinned above.

## Motifs, maximality, merges

A *pattern* begins and ends with a letter and may contain don't cares '.'. It is a *motif* when it occurs at least q = 2 times. The number of motifs, and even of maximal ones, can be exponential in n (p. 244). The paper's example is A^k T A^k, whose motifs A{A,.}^{k-2}A with exactly two don't cares are all maximal.

**Maximality as a fixed point (independently proved).** A motif x is maximal (Definition 2 of the paper: no more specific motif has the same location list up to displacement) iff x = meet(L_x) with no offset. The meet of L_x is at least as specific as x and occurs exactly at L_x. Conversely, any motif in which x occurs with the same displaced list is bounded by that meet. The argument is in the LOG (M1). This gives a finite enumeration: every maximal motif is the meet of its own location list.

*Merges.* Merge_k is the meet of s with its shift by k (Definition 5). Each merge that exists is maximal (Lemma 2).

## Tiling and the basis

A maximal x is *tiled* when L_x is the union of displaced lists L_y + d of maximal motifs y different from x (Definition 4). Then x occurs at offset d in each such y (independently proved, LOG M2), so tiling expresses x as a common sub-motif of overlapping occurrences of more specific motifs. Equivalently (LOG M3), x is tiled iff the lists L_y + d contained in L_x cover it. The *irredundant* basis is the same definition with all displacements 0. The *tiling basis* B is the set of maximal motifs that are not tiled.

| claim | source | evidence here |
|---|---|---|
| B is contained in the merges, so it has at most n - 1 elements | p. 245 (b); paper Theorem 2 | 0 exceptions over all words over {a,b} of length <= 14 and {a,b,c} of length <= 9 (62289 words) |
| total occurrences of B fewer than 2n | p. 245 (b) "at most 2n"; paper Lemma 5 gives < 2n for a superset of B | 0 exceptions; largest total at n = 14 is 21 (binary) |
| B equals the reverse of the basis of the reversed word | p. 245 (c); paper p. 6 | 0 exceptions |
| B is contained in the earlier (irredundant) basis | p. 245 (a); paper p. 3 | 0 exceptions |
| B has at most p elements, p the smallest period | paper Corollary 1 | 0 exceptions |
| B computable in O(n^2 log n log Card A) | p. 245 (d); paper Steps 1-4 | not re-derived (unknown) |

The largest bases met are 10 motifs for binary words of length 14 and 6 for ternary words of length 9. The largest number of maximal motifs is 97 (binary, n = 14). The code reproduces every worked example of the paper: FABCXFADCYZEADCEADC has basis {ADC, EADC, FA.C}, A.C is irredundant but tiled, ATATATATA has the single tiling motif ATATATA against four irredundant ones, and in COMMITTEE M..T.E is maximal while T.E is not.

## The example on p. 245 is wrong as printed

p. 245 gives the basis of w = ATATACTATCAT as x1 = ATA...TAT, x2 = ATAT..T and x3 = TATA..AT. It says ATA...T comes from overlapping the occurrences of x1 and x2 at position 0. In the printed word x1 and x2 occur only at 0 and x3 only at 1, so none of them is a motif for quorum 2. The meet of x1 and x2 aligned at 0 is indeed ATA...T. But the actual basis is {A....C, ATA...T, TA..AT, TAT..T}, with lists {0,4}, {0,2}, {3,6}, {1,6}, so ATA...T is a basis element, not a generated motif. No word obtained from the printed one by one substitution, insertion or deletion over {A,C,G,T} has all three printed motifs repeated. No word of length 12 or 13 over {A,C,T} has them as its basis. The intended word is unknown. The example has no counterpart in the 2003 paper, and the 2005 journal version was not available freely.
