+++
id = "law.star-and-clique-models"
kind = "law"
notation = "A: alphabet; w_1..w_N input words; F_k(w): factors of length k; d_H: Hamming distance; star solution at distance d: x in A^k with d-occurrences meeting quorum q; G_t: N-partite graph on F_k(w_1) u ... u F_k(w_N) with an edge between factors of distinct words at d_H <= t; a (d,q)-clique in the source is a q-clique of G_{2d}"
standing = "source-stated (models and both worked examples, appcw-ms pp. 231-233); independently-proved (star-to-clique inclusion by the triangle inequality; failure of the converse); computational-evidence (both worked examples recomputed at every explicit distance; the inclusion checked on 11694 star expressions); one printed assertion (p. 231) is false under the stated definitions"
statement = "For each star solution x at distance d, any choice of one d-occurrence from each of q distinct words forms a q-clique of G_{2d}: star solutions embed in clique solutions at twice the distance. The converse fails: the clique {ACAC, AGAG, ATAT} of G_2 has no common centre in A^4 within distance 1 (centres first appear at distance 2). Star solutions are not Steiner strings of their occurrence sets (source example, p. 231), but the printed remark that AAAA is not itself a solution there is false: AAAA has 5 one-occurrences in AAAAAACAC, so it meets the quorum 4."
hypotheses = ["Hamming distance; expressions in A^k (no letter-sets)", "the clique graph joins factors of distinct words only (common-to-a-set problem); for the repeated-in-a-word problem read 'distinct positions'", "d_H is a metric on A^k (used for the triangle inequality)"]
sources = [
  "appcw; appcw-ms; manuscript p. 230; sec. 5.1.1; Closest substring problem",
  "appcw; appcw-ms; manuscript p. 231; sec. 5.1.1; Steiner strings and the example ACAA, AAAC in AAAAAACAC with d = 1, q = 4; Substring parsimony problem; uniform property",
  "appcw; appcw-ms; manuscript p. 232; sec. 5.1.1-5.1.2; Weeder prefix constraint; clique model, N-partite graph with threshold 2d, (d,q)-clique, clique problem, footnote on the 2d threshold",
  "appcw; appcw-ms; manuscript pp. 232-233; sec. 5.1.2; Poivre's letter relation R and its extension R_k",
  "appcw; appcw-ms; manuscript p. 233; sec. 5.1.2; example {ACAC, AGAG, ATAT} and {.., TCTG}",
  "appcw; appcw-ms; manuscript pp. 239-240; sec. 5.2.2; Winnower spurious edges and Mitra-graph edge condition (sketched; the source omits details)",
]
dependencies = ["library/constructions/star-expression-occurrence-extension.md"]
evidence = ["research/transformations-and-realisations/appcw5-network-expressions/netexpr.py", "research/transformations-and-realisations/appcw5-network-expressions/netexpr.out", "research/transformations-and-realisations/appcw5-network-expressions/LOG.md"]
+++

# Star model and clique model

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Two models (source-stated)

*Star model* (pp. 228-231): an expression is one centre x; its occurrences are factors within distance d of x, so the occurrences form a star around x. *Clique model* (p. 232): an expression is a set of q factors from distinct words, pairwise within distance 2d; there is no centre. The source explains the factor 2 as the price of dropping the centre (footnote, p. 232). Poivre replaces the distance test by a letter relation R extended positionwise to words of equal length (pp. 232-233); R need not be transitive.

## Law: star solutions are clique solutions at twice the distance (independently proved)

If x is a star solution at distance d with d-occurrences u_j in q distinct words, then d_H(u_i, u_j) <= d_H(u_i, x) + d_H(x, u_j) <= 2d, so {u_j} is a q-clique of G_{2d}. ∎ Computational check: for every word over {a,b} of length 4..8, k = 3, d <= 2, all 11694 expressions' occurrence sets are pairwise within 2d.

The threshold 2d cannot be lowered to 2d - 1: for d = 1, x = aa has the occurrences ab and ba (in w = abba, positions 0 and 2), each at distance 1 from x and at distance 2 = 2d from each other. ∎

## The converse fails (independently proved, with the source's example)

Take {ACAC, AGAG, ATAT}. Pairwise distances are all 2, so they form a 3-clique of G_2 (clique parameter d = 1). A centre Y in A^4 within distance 1 of all three would need, at the two varying positions 1 and 3, Y[1] or Y[3] equal to C, to G and to T, which two letters cannot do. So there is no star solution at distance 1 with quorum 3; at distance 2 there are 16 centres (computed). The source makes the same point (p. 233) but writes the star distance as d/2 in one sentence and d in the next; reading the clique at threshold 2 and the star at distances 0, 1, 2 explicitly gives the computed table:

| star distance | centres within it of all three | with TCTG added, q = 3 |
|---|---|---|
| 0 | 0 | — |
| 1 | 0 | 0 solutions |
| 2 | 16 | 26 solutions; every AbAc with b != c has 3 or 4 occurrences; ACAG has 4 |

The source's second claim, that every AbAc (b != c) is a star solution with three occurrences and ACAG one with four, holds at star distance 2 (its "d/2 = 1" with d = 2 must then be read as star distance 2). At distance 1 there are no solutions at all. Some AbAc other than ACAG also reach 4 occurrences at distance 2 (the computed counts are {3, 4}).

## Star solutions and Steiner strings (source-stated, with a correction)

A *Steiner string* of x_1, ..., x_N of equal length minimises the sum of Hamming distances to them. The source shows (p. 231) that a star solution need not be a Steiner string of its occurrence set: in w = AAAAAACAC with k = 4, d = 1, q = 4, ACAA has occurrences at 0, 1, 2, 5 and AAAC at 0, 1, 2, 3, 5 (both confirmed), and the unique Steiner string of each occurrence set is AAAA (confirmed over {A, C}; total 2 and 3 against 4 for the solutions themselves).

The printed remark that AAAA *is not* itself a solution is false under the stated definitions: AAAA is within distance 1 of the factors at positions 0, 1, 2, 3, 4, so it has 5 occurrences and meets q = 4. The complete solution set is {AAAA, AAAC, AACA, ACAA}. The counterexample to "solutions are Steiner strings" stands; only the side remark fails. The rendered manuscript page was re-read; whether the 2005 printing differs is unknown.

## Pointers (source-stated, not re-derived)

- *Closest substring* (p. 230) is the star problem with q = N and output one centre; the source cites an NP-completeness proof (p. 249).
- *Uniform property* and the Weeder prefix constraint (pp. 231-232) restrict how the d mismatches may be distributed along an occurrence.
- Winnower (pp. 238-239) deletes edges of G_{2d} lying in too few extendable c-cliques, using that an edge of an N-clique lies in at least C(N-2, c-2) of them; Mitra-graph (pp. 239-240) uses the stronger, candidate-dependent edge condition d_H(x, p_i) <= d, d_H(x, p_j) <= d, d_H(x, p_i) + d_H(x, p_j) + d_H(s_i, s_j) <= 2d for a prefix x of the candidate. The source omits implementation details for both, and they are not recorded further here.
