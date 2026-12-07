+++
id = "construction.appcw6-clumps-and-principal-periods"
kind = "construction"
notation = "P(w): periods of w (1 <= p < |w|); p0(w) = min P(w); P'(w): principal periods, the p in P(w) that are not a multiple k*p0 with k >= 2; w^(p): prefix of length p (a root when p in P(w)); w^(p)w: two occurrences p apart; C_k(w): words made of exactly k consecutive overlapping occurrences of w; Q(z) = 1 + sum_{p in P(w)} [mu(w)/mu(w^(l-p))] z^p (autocorrelation polynomial, l = |w|); A(w) = sum_{p in P'(w)} mu(w^(p)w)/mu(w) (overlap probability); G(w), D(w): length l-1 words that may precede / follow a clump"
standing = "source-stated (appcw ch. 6, sec. 6.2 and (6.4.8), (6.4.14)); independently-proved (C_k recursion and disjointness, below); computational-evidence (exhaustive word-level checks and exact rational probability checks, research/word-structures/appcw6-statistics-on-words/runs/r1.txt)"
statement = "Occurrences of a word w in a text split into clumps (maximal chains of overlapping occurrences). An occurrence at i is not the first of its clump iff it is the right end of a factor w^(p)w at i-p for some principal period p, and at most one principal p can apply; hence clump-start indicator = occurrence indicator minus the sum over p in P'(w) of the indicators of w^(p)w at i-p (6.2.6). C_{k+1}(w) = {w^(p)c : p in P'(w), c in C_k(w)}, the map from principal shift sequences to words being injective, so |C_k(w)| = |P'(w)|^{k-1}. In a stationary first-order chain the probabilities factor: sum_{c in C_k} mu(c) = A(w)^{k-1} mu(w), the clump-start probability is (1-A(w)) mu(w) (6.2.7), and the k-clump-start probability is (1-A(w))^2 A(w)^{k-1} mu(w) (6.2.10)."
hypotheses = ["finite alphabet; w nonempty", "probability statements: (X_i) stationary Markov of order 1 (M0 included) with all needed stationary probabilities positive; the source states them for the bi-infinite sequence", "the word-level identity (6.2.6) holds pointwise in any text, with 'previous occurrence' read inside the same text (checked in that finite form)"]
sources = [
  "appcw; appcw-ms; manuscript p. 260; ch. 6, sec. 6.2; periods, principal periods, clumps, k-clumps, C_k(w), roots and principal roots, prefix/suffix notation (6.2.1); examples gtgtgtg, aacaa, tgaacaaacaacaatagaacaaaa",
  "appcw; appcw-ms; manuscript p. 261; ch. 6, sec. 6.2; autocorrelation polynomial (6.2.2), renewals, indicators (6.2.3)-(6.2.5), occurrence probability mu_m(w) (6.2.4)",
  "appcw; appcw-ms; manuscript pp. 262-263; ch. 6, sec. 6.2; (6.2.6) with its disjointness argument, (6.2.7), (6.2.8), (6.2.9), (6.2.10), end-effect remarks",
  "appcw; appcw-ms; manuscript p. 264; ch. 6, sec. 6.2; renewal indicator (6.2.11) and renewal count",
  "appcw; appcw-ms; manuscript pp. 280, 284; ch. 6, sec. 6.4.4-6.4.5; G(w) (6.4.8), (6.4.9), D(w), (6.4.14)",
]
dependencies = ["library/laws/fine-wilf.md", "library/laws/conjugacy-equation.md"]
evidence = ["research/word-structures/appcw6-statistics-on-words/LOG.md", "research/word-structures/appcw6-statistics-on-words/r1_clumps.py", "research/word-structures/appcw6-statistics-on-words/words.py", "research/word-structures/appcw6-statistics-on-words/chains.py", "research/word-structures/appcw6-statistics-on-words/runs/r1.txt"]
+++

# Clumps, principal periods and the clump decomposition of occurrences

Printed-edition locators are unknown; pages are `appcw-ms` manuscript pages. The chapter (by Reinert, Schbath and Waterman per the author page, sources/representations.tsv `berstel-appcw-page`) uses these notions throughout; this record states them once.

## Objects

For w = w_1 ⋯ w_l, a **period** is p ∈ {1,…,l−1} with w_i = w_{i+p} for all valid i; P(w) is the set of periods, p0 the least. A period is **principal** if it is not a strict multiple of p0 (p0 itself is principal). Examples (p. 260): P(gtgtgtg) = {2,4,6}, P′ = {2}; P(aacaa) = P′(aacaa) = {3,4}.

An occurrence of w is fixed by its start position (some subsections of the source use end positions; the record says which when it matters). A **clump** is a maximal chain of occurrences in which each overlaps the next; a **k-clump** has exactly k occurrences. Clumps never overlap. **Renewals** are the occurrences kept by a left-to-right greedy scan that keeps an occurrence iff it does not overlap the last kept one. In tgaacaaacaacaatagaacaaaa the occurrences of aacaa start at 3, 7, 10, 18; the clumps are a 3-clump at 3 and a 1-clump at 18; the renewals are 3, 10, 18 (p. 260-261). (In this example a renewal at 10 sits inside the clump started at 3, so renewal and clump counts differ.)

C_k(w) is the set of words that begin and end with w and whose occurrences of w form a single k-clump; C_1 = {w} and C_2(aacaa) = {aacaacaa, aacaaacaa}.

## The disjointness lemma and the clump-start identity

**Lemma (p. 262, argument paraphrased).** If p < q are principal periods, w^(p)w and w^(q)w cannot end at the same position. If they did, w^(p0) would be a product xy = yx of two nonempty words, so x and y would be powers of a common word, and w would have a period strictly smaller than p0 dividing p0 — contradicting minimality, or making q a multiple of p0. The source phrases it with the minimal root; the needed fact is the commutation lemma (library/laws/conjugacy-equation.md treats the companion equation xz = zy).

**Why principal periods suffice.** If an occurrence at i overlaps an earlier one at i−q with q a non-principal period, q = k p0, then (by periodicity of the union with period p0) there is also an occurrence at i−p0. So "overlapped from the left" is equivalent to "w^(p)w ends at i+l−1 for some p ∈ P′(w)", and by the lemma at most one such p exists. This gives the source's (6.2.6): Ỹ_i = Y_i − Σ_{p∈P′} Y_{i−p}(w^(p)w).

**C_k recursion.** C_{k+1} = {w^(p)c : p ∈ P′(w), c ∈ C_k(w)} (p. 263). Prepending a principal root adds exactly one occurrence and creates no others; distinct principal shift sequences give distinct words (the lemma applied to the leftmost two occurrences), hence |C_k| = |P′(w)|^{k−1}. Shifts by non-principal periods are excluded because they create intermediate occurrences (w = aaa, shift 2: aaaaa has three occurrences).

**Checks (computational evidence, runs/r1.txt).** All binary words of length ≤ 9 and ternary words of length ≤ 6 (2 114 words): the lemma, the recursion for k ≤ 4 (against a definition-based enumeration for |w| ≤ 7), occurrence counts and injectivity. The pointwise identity (6.2.6) on every text of length ≤ 12 (binary) / ≤ 8 (ternary) for every word of length ≤ 6 / ≤ 4. No failure.

## Probabilities (stationary first-order chain)

Write μ(u) for the stationary probability that u starts at a given position, μ(u) = μ(u_1) π(u_1,u_2) ⋯ π(u_{|u|−1},u_{|u|}) (the source's (6.2.4) for order m).

- Q(z) = 1 + Σ_{p∈P(w)} [μ(w)/μ(w^(l−p))] z^p; the coefficient is the probability of extending an occurrence by p letters to the next overlapping one (p. 261).
- A(w) = Σ_{p∈P′(w)} μ(w^(p)w)/μ(w) (6.2.8): the probability that an occurrence is overlapped from the left.
- Clump start: μ̃(w) = (1 − A(w)) μ(w) (6.2.7).
- Because μ(w^(p)c)/μ(c) = μ(w^(p)w)/μ(w) for c beginning with w (the prefix's transitions and its entry into w_1 do not depend on c beyond w_1), Σ_{c∈C_k} μ(c) = A^{k−1} μ(w), and the k-clump probability, after inclusion–exclusion over a principal root on the left and a suffix w_(q), q ∈ P′(w), on the right (6.2.9), is μ̃_k(w) = (1 − A)^2 A^{k−1} μ(w) (6.2.10). Consequently Σ_k μ̃_k = μ̃ and Σ_k k μ̃_k = μ (6.4.12)-(6.4.13): clump sizes are geometric with parameter A(w), which is why the compound Poisson limit of the count is Pólya–Aeppli (library/laws/appcw6-occurrence-statistics.md).

Checked exactly (rational arithmetic) in four fixed chains (binary and ternary M0, binary and ternary M1, `chains.py`) for every word of length ≤ 4 (binary) / ≤ 3 (ternary) and k ≤ 3: 728 cases, all equal (runs/r1.txt). The k-clump probability was computed from the definition in a window with free margins on both sides, independently of the formula.

## Related constructions

- G(w) (6.4.8): the length-(l−1) words g such that gw has no occurrence of w ending inside gw before the last; a clump of w starts at i iff some gw starts at i−l+1 (6.4.9). D(w) is the mirror set on the right, and the k-clump indicator is a sum over g ∈ G(w), c ∈ C_k(w), d ∈ D(w) (6.4.14). These turn clump indicators into ordinary occurrence indicators of a finite family, the device used in the Chen–Stein bounds.
- For two words, P(w^1, w^2) (p. 295) records the shifts p < |w^1| at which w^2 can start inside w^1 consistently: the source's example P(aaagaagaa, aagaatca) = {4,7,8}, P(aagaatca, aaagaagaa) = {7}. The definition is asymmetric. Its multi-pattern clump theory (sec. 6.6) is recorded only as a pointer here.
- Periods also appear in library/laws/fine-wilf.md (interaction of two periods) and in the period-history records of factorisation-and-periodicity; this record adds the *principal* subset and the clump decomposition, which do not appear there.
