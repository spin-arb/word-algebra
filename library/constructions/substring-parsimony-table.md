+++
id = "construction.substring-parsimony-table"
kind = "construction"
notation = "F: rooted tree with a word w_v at each leaf v; C(v): children of v; k: factor length; tab_v: A^k -> N u {+inf}; d_H: Hamming distance"
standing = "source-stated (problem and table recursion, appcw-ms pp. 231, 237-238; complexities attributed to the literature, p. 249); independently-proved (the table equals the optimal subtree score, below); computational-evidence (agrees with exhaustive minimisation over all labellings on 240 random instances)"
statement = "For the substring parsimony problem, tab_v[x] = 0 if x is a factor of w_v and +inf otherwise at a leaf, and tab_v[x] = sum over children u of min_y (tab_u[y] + d_H(x, y)) at an internal node. Then tab_v[x] is the minimum, over choices of one length-k factor per leaf below v and of words for the internal nodes below v with v labelled x, of the sum of Hamming distances along the edges of the subtree. The root entries at most d are exactly the root labels of solutions of parsimony score at most d."
hypotheses = ["Hamming distance on A^k; all labels have the same length k", "quorum N (every leaf contributes a factor); the 'with losses' variant is only pointed at", "rooted tree; edges scored by d_H of their end labels"]
sources = [
  "appcw; appcw-ms; manuscript p. 231; sec. 5.1.1; Substring parsimony problem (decision version), parsimony score",
  "appcw; appcw-ms; manuscript pp. 237-238; sec. 5.2.1.4; Footprinter table recursion, comparison with Fitch's small parsimony algorithm, substring parsimony with losses",
  "appcw; appcw-ms; manuscript p. 249; Notes; NP-hardness and time O(N k Card(A)^k + n N k) attributed to the literature",
]
dependencies = []
evidence = ["research/transformations-and-realisations/appcw5-network-expressions/netexpr.py", "research/transformations-and-realisations/appcw5-network-expressions/netexpr.out"]
+++

# The substring-parsimony table

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Problem (source-stated, p. 231)

Given words at the leaves of a rooted phylogenetic tree, choose one length-k factor of each leaf word and a word of length k for every internal node, minimising the *parsimony score*, the sum over edges of the Hamming distance between the end labels; the decision version asks for score at most d. The source records it as NP-hard (p. 237, citing the literature on p. 249).

## Construction (source-stated, p. 238)

Fill one table per node over all of A^k, from the leaves up, by the recursion in the statement; output the x with tab_root[x] <= d. Optimal internal labels are recovered by a downward pass that keeps, for each child, the minimising y (the source compares this to Fitch's algorithm).

## Correctness (independently proved)

Induction on the height of v. At a leaf, the only admissible labels are the factors of w_v at cost 0. At an internal node labelled x, the subtrees below distinct children share no edges and no labels, so the optimal score decomposes as a sum over children u of the best value of d_H(x, y) + (optimal score of the subtree of u with u labelled y), minimised over y; by induction that inner score is tab_u[y]. ∎

Computational evidence: on three tree shapes (two leaves; three leaves with one internal node; four leaves balanced), k in {1, 2}, leaf words over {a, b} of length k..5, 40 random instances each, the table at the root equals the exhaustive minimum over all internal labellings and leaf factor choices in every entry (240 instances, 0 disagreements).

## Cost

The table has Card(A)^k entries per node; done naively each internal entry minimises over Card(A)^k words, giving the N k Card(A)^{2k} term the source attributes to the first paper, improved to N k Card(A)^k with an auxiliary per-edge table (p. 249). The improved method is not reconstructed here (unknown). The table is exponential in k even when d = 0, which the source notes makes the method non-optimal there.
