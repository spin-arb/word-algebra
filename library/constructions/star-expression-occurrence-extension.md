+++
id = "construction.star-expression-occurrence-extension"
kind = "construction"
notation = "A: finite alphabet; w in A^+ of length n; positions 0..n-1; d_H: Hamming distance; for x in A^m, O_i(x) = {p : p + m <= n and d_H(w[p..p+m-1], x) = i}; O(x) = O_0(x) u ... u O_d(x); q: quorum; k: target length"
standing = "source-stated (models, problem statement, recursion and pseudo-code: appcw-ms pp. 228-230, 235-237); independently-proved (the extension identity, quorum monotonicity and correctness of the repaired recursion, below); computational-evidence (the repaired recursion agrees with brute force on 233388 single-word and 3473907 set instances; the printed line 8 and the printed occ_x disagree with brute force, shortest witnesses below)"
statement = "Star-model inference (all x in A^k with at least q positions of Hamming distance at most d) is a depth-first search over A^{<=k} that carries the distance-layered occurrence sets O_0(x),...,O_d(x). Extending x by a letter a maps O_i(xa) = {p in O_i(x) : w[p+|x|] = a} u {p in O_{i-1}(x) : p+|x| < n and w[p+|x|] != a}. Because O(xa) is a subset of O(x) (same start positions), a candidate below quorum can be pruned with its whole subtree. As printed, line 8 of Speller adds O_{i-1}(x) minus its a-followed part, which also admits occurrences of x that end at the end of w; and occ_x is printed as the union over i = 1..d, which drops exact occurrences. Both need the repairs stated here."
hypotheses = ["Hamming distance only (the source defers edit distance to an open problem, p. 247)", "expressions in A^+ (the recursion extends verbatim to a family S of letter-sets by replacing 'w[p+|x|] = a' with 'w[p+|x|] in S', p. 236)", "occurrences counted by start position in one word (repeated-in-a-word problem), or by word index (common-to-a-set problem, quorum l'(x))", "d <= k; d is fixed"]
sources = [
  "appcw; appcw-ms; manuscript pp. 227-228; ch. 5, sec. 5.0; network expressions, union restricted to letters",
  "appcw; appcw-ms; manuscript pp. 228-230; sec. 5.1.1; star expression in P(A)^+, d-occurrence, quorum, Expression inference problem for a star expression (repeated in a word; common to a set of words)",
  "appcw; appcw-ms; manuscript p. 234; sec. 5.2.1.1; suffix tree and generalised suffix tree properties",
  "appcw; appcw-ms; manuscript pp. 235-236; sec. 5.2.1.2; Speller: occ(x,i), occ_x, l(x), extension argument, InitializeSpeller and Speller pseudo-code, time O(n V_H(d,k)), V_H(d,k) <= k^d Card(A)^d, linear space",
  "appcw; appcw-ms; manuscript pp. 236-237; sec. 5.2.1.2; set-of-words variant with bit arrays and l'(x); time O(n N^2 V_H(d,k)), space O(n N^2 k)",
  "appcw; appcw-ms; manuscript p. 237; sec. 5.2.1.3; Mitra-count as the same recursion on positions without an index",
]
dependencies = ["library/laws/star-and-clique-models.md"]
evidence = ["research/transformations-and-realisations/appcw5-network-expressions/LOG.md", "research/transformations-and-realisations/appcw5-network-expressions/netexpr.py", "research/transformations-and-realisations/appcw5-network-expressions/netexpr.out"]
+++

# Star-expression inference by occurrence extension

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## The problem (source-stated, pp. 228-230)

A *network expression* is a regular expression without Kleene star; in ch. 5 the union may only join letters. A *star expression* is a word X = e_1 ... e_m over P(A), the non-empty subsets of A; it denotes the finite set of words a_1 ... a_m with a_i in e_i. The full set A is the *don't care*. A *d-occurrence* of X in w is a factor v of w with d_H(u, v) <= d for some u in X. Given w, a quorum q and d, the *repeated* problem asks for every X with at least q d-occurrences in w; given w_1, ..., w_N, the *common* problem asks for every X with a d-occurrence in at least q of the words. Occurrences are counted by position: the source's l(x) sums suffix-tree leaf counts, that is, start positions.

## The construction

Fix k. Search x over A^{<=k} in lexicographic order from the empty word, carrying the layers O_0(x), ..., O_d(x) defined in the notation. Initially O_0(empty) = {0, ..., n-1} and O_i(empty) is empty for i >= 1 (source, p. 236). At x:

1. if |O(x)| < q, stop (prune the subtree);
2. if |x| = k, output x with O(x);
3. otherwise, for each a in A, compute the layers of xa by the extension identity and recurse.

**Extension identity (independently proved).** For p with p + |x| < n, d_H(w[p..p+|x|], xa) = d_H(w[p..p+|x|-1], x) + [w[p+|x|] != a]. Hence p lies in O_i(xa) iff either p in O_i(x) and w[p+|x|] = a, or p in O_{i-1}(x) and w[p+|x|] != a, in both cases with p + |x| < n. A start p with p + |x| = n has no occurrence of a word of length |x| + 1 and lies in no layer of xa. ∎

**Quorum monotonicity (independently proved).** By the identity, O(xa) is contained in O(x) as a set of start positions, so |O(xa)| <= |O(x)|, and in the common-to-a-set problem the set of words containing a d-occurrence can only shrink. Pruning at step 1 therefore never loses a solution: every extension of a pruned candidate is below quorum. ∎ (Computational check: 948699 pairs (x, xa) over {a,b,c}, |w| <= 7, d <= 2, no violation.)

**Correctness.** By induction on |x|, the layers carried at x are exactly O_0(x), ..., O_d(x); by monotonicity every x of length k with |O(x)| >= q is reached, and step 2 outputs exactly those. ∎

**Set-of-words variant.** Carry pairs (j, p) instead of positions, apply the identity inside w_j, and count distinct j for the quorum; this is the source's l'(x), computed there as the OR of per-node bit arrays of a generalised suffix tree (pp. 236-237).

## Two repairs to the printed text

The rendered manuscript pages were re-read before recording these.

1. **Line 8 of Speller (p. 236).** As printed, the mismatch contribution to occ(xa, i) is occ(x, i-1) minus occ(x, i-1)_a, the occurrences *not followed by a*. That set also contains an occurrence of x that is a suffix of w, followed by nothing, and adds it as a false occurrence of xa. The repaired term is the set of occurrences followed by a letter other than a, as in the identity above. On a suffix tree the same distinction is between children labelled b != a and the end-of-word terminator. Computational evidence: the literal line 8 returns a different solution set on 41794 of 233388 instances; the shortest is w = aa, k = 2, d = 1, q = 2, where it reports aa with two occurrences although w has a single factor of length 2.
2. **Definition of occ_x (p. 235).** The union is printed from i = 1 to d, which omits the exact occurrences occ(x, 0); InitializeSpeller and the surrounding prose both require i = 0. Taken literally it changes the output on 181868 of 233388 instances (shortest: w = a, k = 1, d = 0, q = 1, where a is missed). This is a typographical slip, not a different method.

With both repairs, the recursion agrees with brute-force enumeration from the definitions on every instance checked: all words over {a,b} of length <= 10 and over {a,b,c} of length <= 7, k <= 4, d <= min(2, k), q <= 4 (233388 instances); and for the set variant all pairs and triples of words from {a,b}^{2..5} and {a,b,c}^{2..3}, k <= 3, d <= 2 (3473907 instances). This is computational evidence for the repaired construction, whose correctness is proved above.

## Cost (source-stated, with one check)

The source gives time O(n V_H(d, k)) and linear space for one word, where V_H(d, k) is the number of words of length k within Hamming distance d of a fixed one, with V_H(d, k) <= k^d Card(A)^d; and O(n N^2 V_H(d,k)) time, O(n N^2 k) space for N words of length n. Exactly, V_H(d, k) = sum_{i<=d} C(k, i)(Card(A) - 1)^i, which respects the bound for Card(A) <= 4, k <= 6, d <= 3 (checked). When d = 0 the search visits only factors of w and is linear, as the source notes. Mitra-count (p. 237) runs the same recursion on raw positions: it saves building the index and keeps occurrences in position order (which the tandem-array algorithm needs, p. 245), at the price of handling repeated factors once per copy. The complexity proofs themselves are not re-derived here (unknown beyond the source's statement).

## Transport

- Replacing letters a by sets S in a family of allowed letter-sets gives the P(A)^+ version (p. 236): the identity holds with [w[p+|x|] notin S].
- Length intervals (k_min, k_max): output at step 2 whenever k_min <= |x| <= k_max and continue while |x| < k_max (p. 236); monotonicity still justifies pruning.
- The identity is the Hamming special case of a column-by-column update; for edit distance it fails (an occurrence of xa need not extend an occurrence of x of the same start and length plus one), which is why the source lists edit distance as open (p. 247).
