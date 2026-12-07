+++
id = "construction.tandem-array-train-tests"
kind = "construction"
notation = "w in A^+; x in A^+ a candidate; d >= 0; d_E: edit distance; a wagon of x is a factor occurrence (i, j), meaning w[i..j-1], with d_E(w[i..j-1], x) <= d; left = i, right = j; q: quorum; [pmin, pmax]: period window"
standing = "source-stated (prefix and consensus models, (P1)-(P3), Satellite's two graph tests, appcw-ms pp. 245-247); independently-proved (the wagon-DAG test, and that G_x decides (P1)+(P3) but not (P2), with a repair); computational-evidence (all words over {a,b} of length <= 9, |x| <= 3, d <= 1, q in {2,3}, four windows)"
statement = "A wagon lies in a train ((P1) at least q wagons, (P2) consecutive start differences in [pmin, pmax]) iff it lies on a path with at least q vertices of the DAG on wagons with u -> v when left(v) - left(u) is in the window. For consensus models ((P3): each wagon starts where the previous ends), the bipartite graph G_x of left and right ends, read with 'path of length 2q' as 2q vertices, decides (P1)+(P3) exactly but ignores (P2), because edit-distance wagons can be shorter or longer than x; shortest failure w = aa, x = aa, d = 1, q = 2, window [2,3]. Keeping only wagon edges of length in the window, except for the last wagon of the chain, repairs it."
hypotheses = ["edit distance with unit costs (the source's choice for tandem arrays, p. 246)", "wagons are occurrences (i, j), not values: two equal factors at different positions are different wagons", "right(u) is the exclusive end, as fixed by the gap edges j -> i iff i = j of G_x (p. 247)", "the consensus test is applied only when |x| is in [pmin, pmax], as on p. 246"]
sources = [
  "appcw; appcw-ms; manuscript p. 245; sec. 5.4.2.1; tandem arrays and repeats; Mitra-count style position lists preferred over a suffix tree",
  "appcw; appcw-ms; manuscript p. 246; sec. 5.4.2.1; prefix model, wagon, train, (P1), (P2), consensus model, (P3), Inference of tandem array problem",
  "appcw; appcw-ms; manuscript pp. 246-247; sec. 5.4.2.2; Satellite: extension in two tasks, wagon DAG, bipartite graph G_x, final nodes, complexity O(n max_period M_E(d,k)), bad wagons",
]
dependencies = ["library/constructions/star-expression-occurrence-extension.md"]
evidence = ["research/transformations-and-realisations/appcw5-network-expressions/satellite.py", "research/transformations-and-realisations/appcw5-network-expressions/satellite.out", "research/transformations-and-realisations/appcw5-network-expressions/satellite_repair.py", "research/transformations-and-realisations/appcw5-network-expressions/satellite_repair.out", "research/transformations-and-realisations/appcw5-network-expressions/LOG.md"]
+++

# Train tests for tandem-array inference

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Definitions (source-stated, pp. 245-246)

A *tandem array* is a run of adjacent approximate copies of one unit. Satellite infers units x by extension, as in [star-expression occurrence extension](star-expression-occurrence-extension.md), but under edit distance, and keeps only wagons that can belong to a train. A *train* of x is a set of wagons u_1, ..., u_p ordered by start with (P1) p >= q and (P2) left(u_{t+1}) - left(u_t) in [pmin, pmax]. A *consensus model* also satisfies (P3) left(u_{t+1}) = right(u_t). The prefix-model test runs at every length, so that hopeless candidates are cut early. The consensus test runs only when |x| is in the window.

## Test 1: wagon DAG (independently proved)

Order wagons by start. The relation u -> v when left(v) - left(u) is in [pmin, pmax] (pmin >= 1) only goes forward, so it is acyclic. A train is exactly a path in it, so a wagon lies in a train iff (longest path ending at it) + (longest path starting at it) - 1 >= q. Both are one sweep in each direction. ∎ Computational check: agrees with exhaustive chain search on all 228928 instances of the family in the hypotheses.

## Test 2: the bipartite graph G_x, and what it misses

G_x has a node for each left end and each right end of a wagon, a *wagon edge* i -> j for each wagon (i, j), and a *gap edge* j -> i when a right end j equals a left end i. An alternating path L -> R -> L -> ... spells consecutive wagons, so a path with 2q vertices (q wagon edges) is exactly a chain of q wagons with (P3). **G_x therefore decides (P1)+(P3)** (independently proved; 0 disagreements with brute force on the consensus instances). Read as 2q *edges*, the test demands q + 1 wagons and disagrees with the definition (24354 instances; shortest w = aa, x = a, d = 0, q = 2).

It does not test (P2). Under (P3) the start difference of consecutive wagons is the length of the earlier wagon, and under edit distance a wagon's length ranges over |x| - d to |x| + d, so it can leave the window even when |x| is in it. Shortest failure: w = aa, x = aa, d = 1, q = 2, window [2, 3]. The wagons a = w[0..0] and a = w[1..1] are each at edit distance 1 from x and adjacent, but their start difference is 1. G_x accepts; the definition rejects. Over the family this happens on 3592 instances. With Hamming distance every wagon has length |x| and the gap disappears, so the omission matters only for the edit-distance setting the source chose.

**Repair (independently proved, computational-evidence).** Use only wagon edges whose length lies in [pmin, pmax], and accept when some chain of q - 1 of them, joined by gap edges, ends at a left end that starts any wagon. The last wagon has no successor, so (P2) does not constrain its length. Agrees with (P1)+(P2)+(P3) by brute force on all 188048 consensus instances.

## Cost and variants (source-stated, pointed at)

The source gives O(n · max_period · M_E(d, k)) for Satellite, Speller's cost times max_period, where M_E(d, k) counts the words within edit distance d of a length-k word. It also describes an extension that tolerates a bounded number of *bad wagons*, units with too many differences. Neither is re-derived here (unknown).
