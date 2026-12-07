+++
id = "construction.occurrence-language-decomposition"
kind = "construction"
notation = "w: pattern of length m over A; S = {w_{k+1..m} : k in P(w)}: autocorrelation set, P(w) = {k in 1..m : w_1..k = w_{m-k+1..m}} (k = m always); T_r: texts with exactly r occurrences of w (overlaps counted); R: texts whose only occurrence is at the right end; U = {u : w u in T_1}; M = {v : w v in T_2 and w v ends with w}"
standing = "source-stated (Theorems 7.2.3, 7.2.5; relations for reduced sets on p. 351; (7.4.5); (7.3.30)); computational-evidence (every relation below checked as an equality of word multisets for all binary words of length <= 10 and eight patterns)"
statement = "Occurrences of a pattern in a text factor uniquely as first-occurrence prefix, a sequence of minimal gaps between consecutive occurrences, and an occurrence-free tail: T_r = R M^(r-1) U (r >= 1). The three languages are tied to the autocorrelation set S by M* = A* w + S, U A = M + U - {eps}, w(M - eps) + R = A R + {w}, and T_0 w = R S. The same skeleton, with matrices of languages, describes reduced sets of patterns; a product of free blocks and bounded gaps describes subsequence (hidden-pattern) occurrences; a sequence of runs describes (l,k)-constrained words."
hypotheses = ["occurrences are occurrences of a factor at a position; overlapping occurrences are counted separately (appcw-ms p. 330)", "the relations are between languages (sets of words), and hold with multiplicity as formal sums: every word on one side arises exactly once on the other", "for the set version, all patterns have the same length m and none is a factor of another (reduced set)"]
sources = [
  "appcw; appcw-ms; manuscript pp. 336-338; ch. 7, sec. 7.2.1; autocorrelation set (7.2.4), languages T_r, R, U, M (7.2.6), Example 7.2.2, Theorem 7.2.3 ((7.2.7)-(7.2.9); (7.2.9) left as Exercise 7.2.1), Example 7.2.4, Theorem 7.2.5 ((7.2.10)-(7.2.12)) with proof",
  "appcw; appcw-ms; manuscript pp. 350-351; ch. 7, sec. 7.3.1; languages M_ij, R_i, U_i for a reduced set, correlation sets S_{w,u}, and the four set relations displayed before Theorem 7.3.2",
  "appcw; appcw-ms; manuscript pp. 355-357; ch. 7, sec. 7.3.2; de Bruijn automaton with occurrence counter phi(b,a) (7.3.10), Figure 7.2, Example 7.3.4",
  "appcw; appcw-ms; manuscript pp. 366-368; ch. 7, sec. 7.4; hidden pattern (W,D), blocks and aggregates, Example 7.4.1, occurrence language (7.4.5)",
  "appcw; appcw-ms; manuscript pp. 364-365; ch. 7, sec. 7.3.3; (l,k) sequences, decomposition (7.3.30)",
]
dependencies = ["library/structures/period-set/period-set.md (P(w) here is the set of border lengths k, equivalently the periods m - k of w)", "library/laws/pattern-occurrence-generating-functions.md (translation into generating functions)", "library/laws/reduced-pattern-set-occurrences.md", "library/laws/subsequence-occurrence-moments.md"]
evidence = ["research/equations-and-constraints/appcw7-correlation-generating-functions/LOG.md", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.py", "research/equations-and-constraints/appcw7-correlation-generating-functions/check.out"]
+++

# Occurrence languages: first occurrence, minimal gaps, tail

Locators are `appcw-ms` manuscript pages (sources/representations.tsv, gzip sha256 `a9303114…0f10825`); printed-edition locators are unknown. Statements are paraphrased in the notation of the header.

## The objects

Fix a pattern w = w_1⋯w_m over a finite alphabet A. An *occurrence* is a position i with w ending at i; overlapping occurrences count separately (abab occurs twice in abababb). The **autocorrelation set** S is the set of words x such that w x has w as a suffix with |x| < m, i.e. x = w_{k+1..m} for each border length k ∈ P(w). Always ε ∈ S (k = m). Equivalently, |x| ranges over the periods of w, so S is determined by the period set of w (library/structures/period-set/period-set.md); the probability-weighted version of S is the autocorrelation polynomial of library/laws/pattern-occurrence-generating-functions.md.

Four languages carry the decomposition (p. 337):

- T_r: texts with exactly r occurrences of w;
- R: texts with exactly one occurrence, at the right end ("first occurrence" prefixes);
- U: words u such that w u has only the leading occurrence ("tails");
- M: words v such that w v has exactly two occurrences, at both ends ("minimal gaps"). M contains short words exactly when w overlaps itself: v ∈ M with |v| < m iff v ∈ S ∖ {ε} and no other occurrence intervenes.

## Relations (source-stated, Theorems 7.2.3 and 7.2.5)

1. **Occurrence factorisation** (7.2.7): T_r = R · M^{r−1} · U for r ≥ 1, hence T_{≥1} = R · M* · U (7.2.8). Cut a text after its first occurrence, after each next occurrence, and keep the rest. The factorisation is unique because each cut point is the end of the next occurrence.
2. **No-occurrence words** (7.2.9): T_0 · w = R · S. Appending w to an occurrence-free text creates a first occurrence that ends inside the appended copy at a border.
3. **Gaps against all continuations** (7.2.10): M* = A*·w + S. A word of M* is a concatenation of minimal gaps after a leading w. Either it is long enough to end in a full copy of w, or it is a short overlap continuation, an element of S.
4. **Extending a tail by one letter** (7.2.11): U·A = M + U − {ε}. Adding a letter to a tail either keeps it a tail or creates the second occurrence, at the right end.
5. **Prefixing a first occurrence by one letter** (7.2.12): read as formal sums, w(M − ε) + R = A·R + {w}. A letter in front of a first-occurrence word either keeps it in R or creates an earlier occurrence, which must be at the left end.

As formal sums, each relation is an equality of multisets of words. `check.py` verifies all five that way for every binary word of length ≤ 10 and the patterns a, aa, ab, abb, aba, abab, aabaa, ababa (computational evidence, not proof). Relation 5 is printed as w(M − ε) = A·R − R. By definition ε ∉ M, because w alone has one occurrence. Read as a set difference, the printed form holds: every r ∈ R other than w is a·r′ with r′ ∈ R, and w ∉ A·R. Read as a formal sum, it needs the extra w. That is how the source translates it on p. 340 ("w·M − w"), so the generating functions are unaffected.

## Transports of the same skeleton

- **Reduced sets of patterns** (p. 351). For W = {w_1, …, w_K}, all of length m and none a factor of another, the languages become indexed: R_i (first occurrence is w_i), M_ij (gap from an occurrence of w_i to the next, of w_j), U_i, and the correlation sets S_ij = {u-suffixes completing an overlap of w_i followed by w_j}. The source's set relations are T_r = Σ_ij R_i M_ij^{r−1} U_j (read as a product of language matrices), ∪_k M^k_ij = A*·w_j + S_ij − ε, U_i·A = ∪_j M_ij + U_i − ε, A·R_j − (R_j − w_j) = ∪_i w_i M_ij, and T_0·w_j = R_j + Σ_i R_i(S_ij − ε). Consequences are in library/laws/reduced-pattern-set-occurrences.md.
- **Arbitrary finite pattern sets, by automaton** (pp. 355-357). This construction gives up the languages and scans the text with the de Bruijn automaton on A^M, M = max|w| − 1. Reading a after state b moves to the last M letters of b·a. The transition carries the weight P(a)·u^{φ(b,a)}, where φ(b,a) = N(W, ba) − N(W, b) is the number of occurrences ending at the new letter. The weighted path sum is the occurrence generating function. **Correction (computational evidence; the definition is unambiguous):** for W = {ab, aab, aba}, rule (7.3.10) gives the exponents φ(aa,b) = 2, φ(ab,a) = 1 and φ(ba,b) = 1. Example 7.3.4 (p. 356) prints u, u² and no u at these three entries. The cycle weights 0,3,2,0,0,1 on p. 358 are those of the printed matrix. The definition gives 0,0,1,2,2,3. The conclusion ψ_W = 1 holds either way (check.py).
- **Hidden (subsequence) patterns** (7.4.5). For W = w_1⋯w_m with gap bounds d_j (d_j = ∞ allowed), the language of occurrences, as (position tuple, text) pairs, is A* × {w_1} × A^{<d_1} × {w_2} × ⋯ × {w_m} × A*. The infinite gaps split W into b blocks, which separate the free variables from the bounded ones. The same block structure drives the variance (library/laws/subsequence-occurrence-moments.md).
- **Run-constrained words** (7.3.30). Binary words whose 0-runs, including the first and last, all have length in [l,k] factor uniquely as D·(1·D)*, where D is the set of admissible runs. check.py confirms the resulting generating function for (l,k) ∈ {(1,3),(0,2),(2,4),(1,1)} and lengths ≤ 12. **Observation (reading of the source):** (7.3.1) on p. 350 defines W_0 as the runs of zeros of length between l and k, and calls a text avoiding W_0 an (l,k) sequence. (7.3.30) instead counts words all of whose runs have length in [l,k], the usual (d,k) run-length constraint. Taken literally, the two descriptions define different sets. The enumeration and the capacity on p. 365 belong to the second.

## Boundary cases

- m = 1: S = {ε}, M = (A ∖ {w})*·w, U = (A ∖ {w})*, R = (A ∖ {w})*·w. The factorisation is the geometric decomposition of the text at the letter w.
- Unbordered w (P(w) = {m}): S = {ε}, and M has no word shorter than m.
- Fully overlapping w = a^m: S = {ε, a, …, a^{m−1}}, the maximal case.
