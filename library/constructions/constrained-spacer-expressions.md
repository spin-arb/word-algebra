+++
id = "construction.constrained-spacer-expressions"
kind = "construction"
notation = "w in A^+; X = X1 [min1,max1] X2 ... [min_{p-1},max_{p-1}] Xp with p >= 2 and each Xi a simple network expression (here: a word of length k, the star-model candidate); distH: Hamming distance; d: per-part distance bound; an occurrence is a tuple of starts (i1, ..., ip) with distH(w[it..it+k-1], Xt) <= d and i_{t+1} - (it + k) in [min_t, max_t]; q: quorum"
standing = "source-stated (definitions of spacer expressions and their occurrences p. 241, Mitra-dyad pp. 241-242, Smile pp. 242-243, meta-differences and interval extension p. 243, Pratt's constraints pp. 243-244, minimal covering set p. 248; appcw-ms); independently-proved (Smile on positions computes exactly the prefix-quorum solutions, and the common-to-a-set reading; the quorum readings it does not compute); computational-evidence (all words over {a,b} of length <= 10, k <= 2, d < k, gaps within [0,3], q <= 3: 181512 instances; pairs of words of length <= 5 for p = 2, 3)"
statement = "Smile's pruning, read on positions (keep X1 if its occurrences start at >= q places; look for X2 only min..max after the end of a kept X1 occurrence; keep X2 if it starts at >= q places there; and so on along chains), outputs exactly the expressions X such that every prefix X1..Xt has occurrences whose last part starts at >= q distinct positions. For a set of input words with the quorum counted in words (p. 230's common-expression problem) this is the natural solution set, and Smile is exact. For a single word the source fixes no quorum count, and Smile's output differs from each natural one: counting distinct whole-occurrence starts (Smile both misses and adds solutions; shortest miss w = aab, X = a[0,1]b, q = 2), distinct occurrence tuples (misses; w = aaa, X = a[0,1]a, q = 3), or distinct starts of the last part (misses; w = abb, X = a[0,1]b, q = 2)."
hypotheses = ["Hamming distance with the same k and d for every part, as assumed for exposition on p. 242", "Smile read on positions (the Mitra-count reading of Speller used in library/constructions/star-expression-occurrence-extension.md); a node-occurrence of the suffix tree at level k stands for the set of starts below it", "the single-word quorum readings are this record's; the source states quorum for words and sets only on p. 230"]
sources = [
  "appcw; appcw-ms; manuscript pp. 240-241; sec. 5.3.1; network expression with spacers, exact and d-approximate occurrence, constrained spacers [min_j, max_j], notations X1[min1,max1]X2... and X1*...*Xp",
  "appcw; appcw-ms; manuscript pp. 241-242; sec. 5.3.2.1; Mitra-dyad (p = 2 only; nodes for factor pairs at gaps min..max, then Mitra-graph)",
  "appcw; appcw-ms; manuscript pp. 242-243; sec. 5.3.2.1; Smile pseudo-code, first and second versions, time and space bounds",
  "appcw; appcw-ms; manuscript p. 243; sec. 5.3.2.2; meta-differences and interval extension of Smile",
  "appcw; appcw-ms; manuscript pp. 243-244; sec. 5.3.2.2; Pratt's spacer constraints",
  "appcw; appcw-ms; manuscript p. 248; sec. 5.5.2; minimal covering set (informal problem)",
]
dependencies = ["library/constructions/star-expression-occurrence-extension.md"]
evidence = ["research/transformations-and-realisations/appcw5-motif-bases-and-smile/spacers.py", "research/transformations-and-realisations/appcw5-motif-bases-and-smile/spacers.out", "research/transformations-and-realisations/appcw5-motif-bases-and-smile/LOG.md"]
+++

# Network expressions with constrained spacers, and what Smile computes

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Definitions (source-stated, pp. 240-241)

A network expression with spacers is a sequence of p >= 2 simple expressions. It occurs exactly in w when w factors as t0 u1 t1 ... up tp with each ui in Xi, and d-approximately when each ui is within distance di of some word of Xi. With *constrained spacers* the gap lengths |tj| must also lie in given intervals [min_j, max_j], written X1[min1,max1]X2...; with unconstrained spacers the source writes X1*...*Xp. The source remarks that negative gaps (overlapping parts) have not been treated in the literature.

## Algorithms as the source describes them (source-stated, pointed at)

- **Mitra-dyad** (pp. 241-242) handles p = 2 only: each length-k factor u spawns one node per gap i in [min, max], standing for u followed by the factor i positions after its end, and Mitra-graph runs on this larger graph (about max - min + 1 times more nodes and its square more edges). No pseudo-code is given.
- **Smile** (pp. 242-243) calls Speller twice. The printed pseudo-code is written for p = 2 although its signature and loop range over p; the source says the extension to p > 2 is straightforward. Version 1 jumps from each node-occurrence of X1 at level k to its descendants min..max levels lower and spells X2 from there. Version 2 passes down to those levels, collects the leaf information, temporarily rebuilds the top k levels as a tree T' of the length-k prefixes starting min..max after an occurrence of X1, runs Speller on T' from the root, and restores T. Stated bounds: O(n + n_{2k+max} V_H^2(d,k)) time and O(n(2k + max)) space for version 1, O(n + min{n_{2k}, n_{2k+max}} V_H^2(d,k) + n_{2k+max} V_H(d,k)) time and O(n(2k+max) + n^k) space for version 2, where n_l is the number of tree nodes at level l. Not re-derived (unknown).
- **Meta-differences** (p. 243): an expression appears if at least p - D of its parts appear in order. As printed the definition lets the gaps be arbitrary (it does not restate the intervals), and with D >= p it accepts every word; whether the intervals are meant to apply is unknown. **Interval extension**: X1[m1 +- e1]X2... with each centre m_i ranging over a window in one run.
- **Pratt** (pp. 243-244) bounds the number of spacer regions, their length, the total number of don't cares and the total length; it works on position queues like Combi or Poivre, not on a suffix tree. The source says the interval version of Smile is comparable to Pratt for spacers.
- **Minimal covering set** (p. 248) is an open problem stated informally. Find a smallest family of r >= 1 expressions, each occurring in some input word, such that every input word is covered and the number of words shared by two expressions stays below a threshold t (t = 0 meaning a partition). No objective beyond minimal r and no distance model is fixed, so nothing is checked here.

## What Smile computes (independently proved)

Read Smile on positions: a node-occurrence of X1 at level k stands for the starts of the suffixes below it, and the descendants min..max levels lower stand for the starts min..max after the end of those occurrences. Define a *chain* for X1..Xt as an occurrence tuple of that prefix. Version 1 then keeps X1 when its occurrences start at >= q places and X2 when the chains for X1X2 end at >= q distinct starts, and so on. By induction on t, the chains it carries for X1..Xt are exactly all occurrence tuples of that prefix: every chain extends a chain of the previous stage, and every occurrence tuple restricts to one. So **Smile outputs exactly {X : for every t, the occurrences of X1..Xt end at >= q distinct starts}** (*prefix quorum*). Exhaustive check: 0 disagreements on 181512 single-word instances (p = 2) and on 2040 instances with p = 3.

**Sets of words.** When the quorum counts input words containing an occurrence, X1..Xt occurs in a word iff it has a chain there, and an occurrence of the whole X restricts to occurrences of every prefix. So the prefix condition is implied by the condition on X itself, and Smile is exact: 0 disagreements on 45384 instances (all pairs of distinct binary words of length <= 5, p = 2 and 3).

**A single word.** Prefix quorum is not one of the natural counts of occurrences of X:

| count of occurrences of X | Smile vs brute force (single word, p = 2) | shortest witness |
|---|---|---|
| distinct starts of the whole occurrence | misses on 20622 instances, adds on 15180 | miss: w = aab, X = a[0,1]b, q = 2 (two starts share the one b); add: w = abaa, X = a[1,2]a, q = 2 (one a followed by two a's) |
| distinct occurrence tuples | misses on 30560, never adds | w = aaa, X = a[0,1]a, q = 3 |
| distinct starts of the last part | misses on 6862, never adds | w = abb, X = a[0,1]b, q = 2 (X1 = a occurs once, so it is pruned) |

Smile's output lies inside the tuple and last-part solution sets, because the last stage's count is at most both. Under the whole-occurrence-start count its pruning of X1 is sound, but its final count is the wrong one. The source says the adaptation to N words is straightforward and states the single-word algorithm without a quorum count. A user of the single-word version therefore gets prefix-quorum semantics.
