+++
id = "construction.blossoming-tree-closure"
kind = "construction"
notation = "rooted planar map = connected graph embedded in the plane with an oriented root edge, the infinite face on its right; combinatorially darts with sigma (rotation around vertices) and alpha (edge involution), faces the cycles of sigma.alpha, genus 0 iff V - E + F = 2; planted plane tree = plane tree whose root vertex has degree 1; buds and leaves are two kinds of degree-1 vertices; blossoming tree = planted plane tree whose nodes all have degree 4 and are each adjacent to exactly one bud; border word = the word in {b, l} of buds and leaves met by the contour traversal, the root vertex last; balanced = border word Lukasiewicz for delta(b) = +1, delta(l) = -1; B'_n, B''_n = blossoming trees with n nodes planted on a leaf, on a bud"
standing = "source-stated (Lemmas 9.3.1-9.3.5, 9.3.9, 9.3.10, 9.3.12, 9.3.13, Remark 9.3.6, Theorems 9.3.7, 9.3.15, Corollary 9.3.8, Propositions 9.3.11, 9.3.14, algorithms Closure, RandMap, Opening, EncodeMap; appcw-ms pp. 466-477); computational-evidence (counts by an independent recursion, the printed Closure run on every balanced blossoming tree, injectivity of complete closure, brute-force counts of rooted 4-valent and of rooted planar maps over all permutations, exact uniformity of RandMap, the edge-map bijection, Lemma 9.3.12 both directions, and the breadth-first part of Proposition 9.3.11, to the bounds in maps.out); not executed: the Opening algorithm with its leftmost tie-break and EncodeMap's binary output"
statement = "Blossoming trees with n nodes number 3^n C_n when planted on a leaf and 3^n C(2n, n-1)/(n+2) when planted on a bud; by the k-fold cycle lemma (k = leaves - buds = 2) exactly 2 of the n+2 leaf rerootings of each are balanced, so 2 3^n C_n/(n+2) are balanced. Closure (repeatedly fuse a bud with the next leaf along the contour, i.e. bracket-match b with l) turns a balanced blossoming tree into a 4-valent planar map with two dangling leaves, one being the root; fusing them into the root edge (complete closure) is a bijection onto rooted 4-valent planar maps with n vertices, whose inverse opens the edges of the leftmost breadth-first spanning tree of the dual. The edge-map (medial map) is a bijection from rooted planar maps with n edges to rooted 4-valent maps with n vertices, so both number 2 3^n C_n/(n+2) (Tutte's count). Hence uniform random 4-valent and planar maps in linear time (RandMap), and an optimal code of a planar map with n edges by a word in {a,b}^{2n} and a word in {0,1,2}^n (EncodeMap)."
hypotheses = ["maps are rooted (no automorphisms) and counted up to orientation-preserving homeomorphism, i.e. as combinatorial maps up to relabelling", "the closure needs exactly two more leaves than buds; balancedness is needed for the root to be one of the two remaining leaves", "Theorem 9.3.7 is checked here as a full bijection only for n <= 4 (brute-force count of all rooted 4-valent maps) and as injectivity with formula-sized image for n <= 6", "the leftmost tie-break in Proposition 9.3.11 is not checked; only that the opened spanning tree of the dual is a geodesic tree from a face at the root edge"]
sources = [
  "appcw; appcw-ms; manuscript pp. 466-467; ch. 9, sec. 9.3; planar maps, rooting, darts, triangulations and k-valent maps, Figure 9.15",
  "appcw; appcw-ms; manuscript pp. 467-469; ch. 9, sec. 9.3.1; plane, planted and binary trees, contour traversal, preorder, Dyck code (Lemma 9.3.1), prefix (Lukasiewicz) code (Lemma 9.3.2), optimal coding and the entropy-coder remark, Figures 9.16-9.17",
  "appcw; appcw-ms; manuscript pp. 469-470; ch. 9, sec. 9.3.2; buds, leaves, blossoming trees, Lemma 9.3.3 with proof, border words, conjugate trees, balanced trees, Lemma 9.3.4 with two proofs, Figure 9.18",
  "appcw; appcw-ms; manuscript pp. 471-473; ch. 9, sec. 9.3.3; closure, Lemma 9.3.5, Closure(T), Remark 9.3.6, complete closure, Theorem 9.3.7, RandMap(n) and Corollary 9.3.8, Figure 9.19",
  "appcw; appcw-ms; manuscript pp. 473-476; ch. 9, sec. 9.3.4; duality, Lemma 9.3.9 (proof left to the reader), opening of an edge and of a map, Lemma 9.3.10, distances in the dual, leftmost minimal paths, leftmost breadth-first search tree, Proposition 9.3.11 with proof via Lemmas 9.3.12 and 9.3.13, Opening(M), Figure 9.20",
  "appcw; appcw-ms; manuscript pp. 476-477; ch. 9, sec. 9.3.5; edge-map, Proposition 9.3.14 with proof by face bicolouring, EncodeMap, Theorem 9.3.15, Figure 9.21",
  "appcw; appcw-ms; manuscript p. 478; ch. 9, Problems 9.3.1-9.3.4 (exercise statements; not attempted)",
  "appcw; appcw-ms; manuscript p. 479; ch. 9, Notes; Tutte 1962, Cori 1975, Cori and Vauquelin 1981, Schaeffer 1997 (conjugacy classes of trees, balanced trees and the bijection), Poulalhon and Schaeffer 2003, Lothaire 1997 ch. 11 (Notes read; the works cited there were not consulted)",
]
dependencies = ["library/laws/cycle-lemma.md", "library/constructions/catalan-factorisation.md", "library/constructions/conjugation-and-rejection-samplers.md"]
evidence = ["research/transformations-and-realisations/counting-coding-sampling/maps.py", "research/transformations-and-realisations/counting-coding-sampling/maps.out"]
+++

# Blossoming trees, closure and opening: coding planar maps by words

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages. Every check named here is in `maps.out`.

## Trees as words (sec. 9.3.1)

- *Dyck code (Lemma 9.3.1, p. 468).* Contour a planted plane tree with n+1 edges and write u on the first visit of each non-root edge and d on the second. This is a bijection onto Dyck words of length 2n, so there are C_n such trees.
- *Prefix code (Lemma 9.3.2, p. 468).* Write x_i at the first visit of each non-root vertex of degree i+1. With δ(x_i) = i − 1 the result has the Lukasiewicz property (library/laws/cycle-lemma.md). For binary trees (x_2 = u, x_0 = d) it is a bijection between trees with n nodes and Dd words of length 2n+1.
- *Optimality (p. 469).* log C_n ~ 2n, so both codes are optimal for their own families. The Dyck code of a binary tree has length 4n+2 and is not optimal for binary trees: optimality is relative to the family's entropy. For trees with fixed numbers d_i of nodes of degree i, prefix codes are exactly the Lukasiewicz rearrangements of x_0^ℓ x_1^{d_1} ⋯. By the cycle lemma they are a fraction 1/n of all rearrangements, so an entropy coder of the rearrangement is optimal.

## Blossoming trees and balance (sec. 9.3.2)

A blossoming tree has nodes of degree 4, each carrying exactly one bud. With n nodes it has n buds and n + 2 leaves.

- *Lemma 9.3.3 (p. 469).* Planted on a leaf: remove the buds to get a binary tree, and put the bud back in one of 3 slots per node, giving 3^n C_n. Planted on a bud: double-count trees with a root leaf and a marked bud, n |B'_n| = (n+2) |B''_n|, giving 3^n C(2n, n−1)/(n+2). Check: both counts from a recursion on node slots that does not use the double counting, n <= 12.
- *Balance and Lemma 9.3.4 (p. 470).* Rerooting gives conjugate trees with conjugate border words. Each border word has two more l than b, so by the k-fold cycle lemma (k = 2) exactly two leaf rerootings are balanced. The source's two proofs are double counting and leaves − buds. The number of balanced trees is 2 · 3^n C_n/(n+2). Check: every blossoming tree with n <= 6 has exactly 2 balanced leaf positions, and the balanced counts are 2, 9, 54, 378, 2916, 24057.
- *Lemma 9.3.12 (p. 475).* A tree with n buds, n+2 leaves and n degree-4 nodes is blossoming iff removing any inner edge leaves one more leaf than buds on each side. The source proves it by induction on node insertion. Check, both directions: all 7383 such labelled trees with n <= 4.

## Closure (sec. 9.3.3)

Walk the contour. Whenever a bud is immediately followed by a leaf among the remaining degree-1 vertices, fuse the two into an edge closing a face that contains no degree-1 vertex. Repeat until two leaves remain. In word terms this is bracket matching of b (open) with l (close) along the cyclic border word. The printed Closure does it in one pass with a stack, cycling the contour. *Lemma 9.3.5:* the closure has the same n nodes, now 4-valent, and two leaves on the infinite face. If the tree is balanced, its root is one of them; this is exactly the Lukasiewicz property, since no strict prefix reaches −2. The *complete closure* fuses the two leaves into the root edge.

**Theorem 9.3.7 (p. 472).** Complete closure is a bijection from balanced blossoming trees with n nodes to rooted 4-valent planar maps with n vertices, so these number 2 · 3^n C_n/(n+2). Checks, implementing Closure literally on darts:
- For n <= 6, every balanced tree keeps its root among the two survivors, and the result is a transitive genus-0 4-valent map.
- Complete closure is injective on rooted maps (canonical BFS relabelling) for n <= 6.
- Independently, rooted 4-valent planar maps were counted by enumerating every fixed-point-free involution α against a fixed σ of type 4^n. This gives 2, 9, 54, 378 for n <= 4, both as canonical classes and through #rooted = #α · 4n/(4^n n!).
- So the theorem holds as a full bijection for n <= 4. For n = 5, 6 the image is injective and has the formula's size.

**Corollary 9.3.8, RandMap (p. 473).** Florentine rejection gives a Dd word, PrefixDecode gives a binary tree, AddBud chooses each bud uniformly among 3 slots, then Closure, then a random orientation of the root edge. Check: running over all of B'_n and both orientations, every rooted 4-valent map with n <= 4 vertices is produced exactly n + 2 times, so the output is exactly uniform. RandMap closes trees that need not be balanced. A plausible explanation of the uniformity, not proved here: each class of leaf rerootings has n + 2 members, two of them balanced, and the two orientations recover both.

## Opening, the inverse (sec. 9.3.4)

*Lemma 9.3.9 (p. 473; proof left to the reader).* E1 is a spanning tree of M iff the duals of the remaining edges E2 form a spanning tree of the dual M*. To open an edge e ∈ E2, orient it so that its cycle with E1 is counterclockwise, then cut it into a bud at its origin and a leaf at its end. The root edge gives two leaves. *Lemma 9.3.10:* the complete closure of any such opening is M. *Proposition 9.3.11:* the opening is a blossoming tree iff E2* is the leftmost breadth-first search tree of M* from r*. The proof uses Lemma 9.3.12 and the dual-cycle orientation count of Lemma 9.3.13, together with the bipartiteness of M* (all faces of a 4-valent map have even degree). Opening(M) performs that search and opens the tree's edges, in linear time.

Checks, on the closures of all balanced trees with n <= 5:
- E1 (the inner edges of the tree) spans M, and E2* (fused edges and root) spans M*.
- E2* is a geodesic tree of M* from a face at the root edge. In all 3359 cases this holds from both faces at the root edge.

The leftmost tie-break and the Opening algorithm itself were not implemented. Because closure was shown bijective for n <= 4, opening is its inverse there.

## All planar maps (sec. 9.3.5)

*Proposition 9.3.14 (p. 476).* The edge-map has a vertex for each edge of M and an edge for each corner of M. It is 4-valent, and the construction is a bijection between planar maps with n edges and 4-valent maps with n vertices. The inverse bicolours the faces of the 4-valent map, places a vertex in each black face, and joins two such vertices across each vertex. So planar maps with n edges also number 2 · 3^n C_n/(n+2). Check:
- Rooted planar maps were enumerated over every σ against a fixed α. This gives 2, 9, 54, 378 for n <= 4.
- The edge-map was implemented on darts: dart (d, +) is the corner (d, σd) on d's side; around the new vertex of {d, d'} the rotation is (d', −) → (d, +) → (d, −) → (d', +); and (d, +) is paired with (σd, −).
- The edge-map is injective onto all rooted 4-valent maps, rooting at (root, +), for n <= 4.

*Theorem 9.3.15 (p. 477).* EncodeMap takes the edge-map, opens it, records each node's bud position in {0, 1, 2}, and writes the remaining binary tree's prefix code as a word in {a, b}^{2n}. A prefix code of a binary tree with n nodes has length 2n+1, so the source presumably drops the forced final letter; this is a reading, unknown from the text. The code uses 2n + n log2 3 bits. That exceeds log2 of the number of maps by log2((n+1)(n+2)/2) + log2(4^n/C(2n, n)) = O(log n), hence optimality. Check: the excess is between 0 and 2.5 log2(n+1) + 1 for n ∈ {1, 10, 100, 1000}, i.e. arithmetic only; EncodeMap itself was not run.

## Reach

The pattern is conjugacy class → canonical representative → closure:
- Rerooting a tree conjugates its border word.
- The cycle lemma picks canonical representatives (k of them).
- Bracket matching (closure) turns a tree with surplus leaves into a map.

Counting (Tutte's formula), sampling (RandMap) and coding (EncodeMap) all come from the same bijection. Problems 9.3.2-9.3.4 point to generalisations: even degrees, degree distributions, triangulations with two leaves per node. They were not attempted here.
