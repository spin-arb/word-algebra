```toml
id = "cow8-critical-factorization-theorem"
kind = "law"
notation = "w = a_1⋯a_n, n ≥ 1; π(w) the least period; a factorization (w', w'') with w' = a_1⋯a_i, w'' = a_{i+1}⋯a_n, 1 ≤ i ≤ n − 1; C(w', w'') the cross factors; p(w', w'') the virtual period; X a finite set of nonempty words"
standing = "source-stated (cow, 1983 printing, printed pp. 153-161, cow-ch8-scan); the identification of the virtual period with the acow central local period is independently proved below; every numbered result and worked example of secs. 8.1-8.3 is computationally checked on finite ranges (no failure); the printed conjecture on p. 159 is refuted under its literal reading by explicit witnesses; no second reader"
statement = "(1) The 1983 virtual period p(w', w'') equals the central local period π_2(w, i) of acow. (2) Critical Factorization Theorem (Thm 8.2.1): if π(w) = p > 1, every p − 1 consecutive factorizations contain a critical one, and the shortest cross factor of a critical factorization is an unbordered conjugate of the period root (a primary cyclic root). (3) The structure lemmas 8.2.2-8.2.7 locate shortest cross factors as internal or external and show the non-internal factorizations occur in three blocks in a fixed order with no valley in their virtual periods. (4) Theorem 8.3.1: if π(w) > π(x) for every x in X, then w has at most Card X pairwise disjoint X-interpretations."
hypotheses = ["factorizations are proper: both factors nonempty, so n ≥ 2 for (1)-(3)", "Theorem 8.2.1 assumes p > 1 (for p = 1 every factorization is critical)", "Theorem 8.3.1 assumes |x| ≤ |w| for every x in X (p. 159) and the period inequality; X need not be a code"]
sources = ["cow, representation cow-ch8-scan (sha256 7245b0c6…a9fb1f), 1983 Addison-Wesley printing, ch. 8 'The Critical Factorization Theorem' (chapter by M.-P. Schützenberger), printed pp. 153-161: sec. 8.1 p. 153 (definitions, Prop. 8.1.1), p. 154 (Thm 8.1.2); sec. 8.2 pp. 154-159 (cross factors, virtual period, Thm 8.2.1, Props 8.2.2, 8.2.3, Lemma 8.2.4, Prop. 8.2.5, Cor. 8.2.6, proof of 8.2.1, Prop. 8.2.7); sec. 8.3 pp. 159-161 (X-interpretations, Thm 8.3.1, Lemma 8.3.2); Notes p. 161. 1997-printing locators unknown."]
dependencies = ["library/constructions/critical-factorisation/local-period.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/constructions/critical-factorisation/maximal-suffix-cut.md", "library/laws/fine-wilf.md", "research/factorisation-and-periodicity/cow8-critical-factorization-1983/check.py", "research/factorisation-and-periodicity/cow8-critical-factorization-1983/interpretations.py", "research/factorisation-and-periodicity/cow8-critical-factorization-1983/LOG.md"]
```

# The Critical Factorization Theorem in Lothaire I (1983), with its structure lemmas and the X-degree bound

This record is the first reading of the freely available scan of chapter 8 of the 1983 printing of *Combinatorics on Words*. The acow chapter on periodicity ([critical-factorisation-theorem.md](../constructions/critical-factorisation/critical-factorisation-theorem.md)) states the same theorem in terms of central repetitions and proves it by induction on the maximal local period. The 1983 chapter uses a different vocabulary (cross factors, internal and external sides), proves the theorem by induction on the length of the word, and in doing so isolates several structural facts the acow record does not state. It also contains an application to factorizations over a finite set of words (sec. 8.3) that is not in the acow chapter. Every check named here is in [check.out](../../research/factorisation-and-periodicity/cow8-critical-factorization-1983/check.out) or the K7 output files; finite agreement is evidence, not proof.

## Vocabulary of the 1983 printing (p. 153-155)

- **Period, cyclic roots (p. 153).** The period π(w) is defined as the least length of a word v such that w is a factor of some power of v; the words of that length with this property are the *cyclic roots* of w. They form a conjugacy class of primitive words, and the factors of w of length π(w) are among them. A word is *primary* when it is a cyclic root of itself, which is the same as being unbordered (π(u) = |u|), and *periodic* when n ≥ 2π(w). Proposition 8.1.1 gives the border form π(w) = n − |longest proper border| and the usual a_i = a_{i+p} form. Checked: the cyclic-root definition, by enumerating every candidate v, agrees with the least period on binary words up to length 10 and ternary up to 6. The border form agrees on binary words up to 14 and ternary up to 9. The worked example aaabaa (period 4; cyclic roots aaab, aaba, abaa, baaa; only aaab and baaa primary) reproduces.
- **Cross factors and virtual period (p. 154).** For a factorization (w', w''), a *cross factor* is a nonempty u that is suffix-comparable with w' and prefix-comparable with w''. The *virtual period* p(w', w'') is the least length of a cross factor, and the factorization is *critical* when this equals π(w). A cross factor u is *left internal* when u is a suffix of w' (|u| ≤ |w'|) and *left external* otherwise. Right internal and right external are defined the same way using w''.
- **Worked examples (pp. 154-155).** For a^n b^m every factorization has virtual period 1 except (a^n, b^m), which has n + m. For aacabaca (period 7) the seven virtual periods are 1, 7, 7, 7, 4, 4, 2. The shortest cross factor at i = 5 is acab (left internal, right external), and at i = 3 it is abacaac (external on both sides). Both examples reproduce exactly (25 cases of a^n b^m with n, m ≤ 5).

## (1) The virtual period is the central local period (independently proved)

Let u be a word of length q and put the cut after a_i. The constraints that make u a cross factor fix u's letters from both sides. Its last min(q, i) letters must be the end of w', and its first min(q, n − i) letters must be the start of w''. Position k of u (0-based) is read from w at a_{i−q+1+k} on the left and at a_{i+1+k} on the right. The two readings agree wherever both exist exactly when a_j = a_{j+q} for every j with both j and j + q in the window [i − q + 1, i + q] ∩ [1, n]. In other words, the clipped window has period q. By [local-period.md](../constructions/critical-factorisation/local-period.md) the least such q is π_2(w, i), so p(w', w'') = π_2(w, i). A cross factor of minimal length also has no unconstrained letter (Proposition 8.2.3 below), so it is the unique root of the minimal central square. Checked at all 614 656 cuts of binary words of length up to 14 and ternary words up to 9, using the literal cross-factor definition against the acow implementation (`witness.local_period`): no disagreement.

Thus "critical" means the same thing in both volumes. The 1983 text's remark that the virtual period never exceeds π(w) (p. 154) is the bound π_2 ≤ p of the acow record.

## (2) Theorem 8.2.1 and its corollary (p. 155)

**Statement.** Let w have period p > 1. Any p − 1 successive factorizations contain a critical one. The shortest cross factor of a critical factorization is a primary cyclic root of w.

- **Relation to acow.** The window clause is acow's Theorem 8.2.5(b) verbatim in content. The second clause adds something: at a critical cut the minimal central square's root is an unbordered conjugate of the period root. Checked at the 153 314 critical cuts in the exhaustive range, together with the window clause on 134 206 windows.
- **Corollary (p. 155).** Every conjugacy class of primitive words contains a primary (unbordered) word. This follows by applying the theorem to a long enough power, and it is how Lyndon words would also give it (the text points to ch. 5 and Problem 5.1.2 for the special case n ≥ 3p).
- **Sharpness (p. 155).** The witness a^m b a^m (m ≥ 1) has period m + 1 and exactly two critical factorizations, (a^m, b a^m) and (a^m b, a^m). The first p − 2 = m − 1 cuts contain neither. Checked for m = 1..10. This is a shorter sharpness witness than acow's a^m b a^m b a^m, and it also works at m = 1.

**The proof is by induction on |w|, not on the local period.** The step appends one letter b and compares three periods: p = π(w), p̄ = π(a_2⋯a_n b) and p* = π(wb). By symmetry, it reduces to three cases:
- (i) p̄ = p = n < p* = n + 1;
- (ii) p̄ = p = p*;
- (iii) p̄ < p.

The engine is Proposition 8.2.5. Appending a letter keeps a critical factorization critical when the period does not change. When the period does change, a critical factorization stays critical exactly when it was right external, and it then becomes external on both sides. Corollary 8.2.6 supplies the hypothesis needed in case (iii). The text gives a^{p−1} b a^{p−1} as an instance of case (ii), and the check confirms it falls in that case for p = 2..8. This route is constructive in a weak sense: it shows how critical factorizations propagate under right extension, which the acow record does not state. The 1983 text itself warns that the proof is "more or less an existence proof". The non-inductive maximal-suffix construction is in [maximal-suffix-cut.md](../constructions/critical-factorisation/maximal-suffix-cut.md).

## (3) Structure lemmas (pp. 155-159), all checked with zero failures on the exhaustive range

| item | content (paraphrase) | instances checked |
|---|---|---|
| Prop. 8.2.2 | a shortest cross factor is primary (unbordered) | 614 656 cuts |
| Prop. 8.2.3 | the shortest cross factor is unique; if its length is π(w) it is a cyclic root; this happens whenever it is external on both sides | 614 656; 153 604; 135 716 |
| Lemma 8.2.4 | if y is a suffix of w' (or a prefix of w'') with period q, the shortest cross factor u has \|u\| ≤ q or \|y\| < \|u\| | 3 540 832 each side |
| Prop. 8.2.5 | right extension by a letter, as described above | 153 604 + 241 336 + 226 620 |
| Cor. 8.2.6 | if π(a_2⋯a_n b) ≤ π(w), every critical factorization of w stays critical in wb | 280 534 |
| Prop. 8.2.7 | if the shortest cross factor u at (w', x w''') is left internal and right external, then the one at (w'x, w''') is left internal and no longer than u, with equal length only when it is right external and conjugate to u | 47 666 pairs; 3 478 equalities |
| p. 158 remark | the factorizations not internal on both sides occur, left to right, as left external/right internal, then external/external, then left internal/right external, and their virtual periods have no valley (no j < j' < j'' with p_j > p_{j'} < p_{j''}) | 62 284 words |

Proposition 8.2.3's uniqueness explains why the minimal central square in [local-period.md](../constructions/critical-factorisation/local-period.md) is well defined without choices, even when it overhangs both ends. The p. 158 ordering adds a fact not in the acow record: the local-period profile restricted to the non-internal cuts is unimodal in the "no valley" sense. Between the internal-on-both-sides cuts there is no such constraint.

**Fine-Wilf in overlap form (Thm 8.1.2, p. 154; recalled from ch. 1 without proof).** If w = w'uw'', p' = π(w'u), p'' = π(uw''), d = gcd(p', p'') and |u| ≥ p' + p'' − d, then p' = p'' = π(w). This follows from [fine-wilf.md](fine-wilf.md) applied to u, which has both periods. The gcd d is then a period of u of length at most p' ≤ |u|, and it propagates to w'u and uw'' by their periodicity. Minimality then forces p' = d = p''. Checked on 57 706 triples (binary |w| ≤ 12, ternary ≤ 8).

## (4) Section 8.3: X-interpretations and the bound Card X

**Definitions (p. 159), literal reading used for the checks.** X is a finite set of nonempty words with |x| ≤ |w|. An *X-interpretation* of w is a factorization w = x_0 x_1 ⋯ x_r x_{r+1} with r ≥ 0 and x_1, …, x_r in X. Here x_0 is a proper suffix and x_{r+1} a proper prefix of words of X, neither in X itself, and the empty word is allowed. Equivalently, an interpretation is determined by its set of cut positions {|x_0⋯x_i| : 0 ≤ i ≤ r}. Two interpretations are *disjoint* when these sets are disjoint. The *X-degree* of w is the largest number of pairwise disjoint interpretations.

**Theorem 8.3.1.** If π(w) > π(x) for every x in X, the X-degree of w is at most Card X.

**Argument (paraphrased from pp. 160-161).**
- Lemma 8.3.2 says that if a segment v of w is covered twice by the same word x (each covering an occurrence of x, or a proper prefix of x at the right end or a proper suffix at the left end), then every factorization cutting inside v has virtual period at most π(x).
- Take a critical factorization of w at cut i, which exists by Theorem 8.2.1. Every interpretation covers the letter a_i by some word of X. With Card X + 1 pairwise disjoint interpretations, two of them cover a_i with the same word x. The covering occurrences differ because their cut sets are disjoint.
- The lemma then gives π(w) = p(w', w'') ≤ π(x), contradicting the hypothesis.

**Checks.**
- The printed interpretations of w = bababbaba over X = {a, bb, bab} are found, and they are the only two.
- Searched exhaustively: all binary X with Card X ≤ 3 and words of length ≤ 4 (up to swapping a and b), and all binary w with max|x| ≤ |w| ≤ 12 satisfying the hypothesis. That is 18.3 million pairs, with no counterexample to the bound. The X-degree was computed as an exact maximum set packing.

**Remarks of p. 159-160, as computed.**
- *Necessity of the period hypothesis.* For w = a^n and X = {a^p}, the text says w has p + 1 X-interpretations. Under the literal reading (x_0 a proper suffix not in X) there are exactly p, one for each offset 0..p − 1, and all p are pairwise disjoint. So the X-degree is p > 1 = Card X and the hypothesis is necessary either way. The printed count p + 1 is reproduced if x_0 may also be a whole word of X; offsets 0 and p then share every later cut, so the X-degree stays p. This is an observed discrepancy, and the intended reading is unknown.
- *The biprefix family.* Take X = {a^p} ∪ {a^i b a^{σ(i)} : 0 ≤ i < p} for a permutation σ. On every w with at least 2p − 2 a's before each b, the X-degree is exactly p = Card X − 1. This was checked for p = 2 and all 2 permutations, and for p = 3 and all 6, with |w| ≤ 16. It agrees with the text.
- *The conjecture "the exact value is Card X − 1" (p. 159) is false as literally read.* X-degree = Card X occurs under the hypothesis for Card X = 1, 2 and 3. Smallest witnesses: w = aab with X = {aba} (the interpretation a·ab with r = 0). For Card X = 2, w = bbbabbbabbba with X = {babb, bbab}: π(w) = 4 > 3, and the cut sets {2, 6, 10} and {1, 5, 9} are disjoint. For Card X = 3, w = abaababa with X = {aaba, abab, baab}: π(w) = 5 > 3, with cut sets {1, 5}, {2, 6}, {3, 7}. The conjecture still fails when every interpretation must contain a word of X, for Card X = 1 and 2 up to |w| = 12. For Card X = 3 every equality witness has |w| ≤ 8, although the search ran to 12. So a version of the conjecture for long words, or the intended meaning of "exact value", remains open here (unknown). Whether the 1997 printing keeps the conjecture is unknown, because no free copy of it exists ([cow-free-sources](../../research/explore/cow-free-sources/LOG.md)).

## Provenance and what is not here

- **Notes (p. 161).** The theorem and the application in sec. 8.3 are credited to Césari and Vincent (1978). The presentation follows Duval (1979). Further results by Duval relate the period to the maximal length of primary (unbordered) factors, a problem traced to Ehrenfeucht-Silberger and Assous-Pouzet (1979); Duval (1980) is cited as the best result known then. These references are bibliographic provenance only, and none is pinned here.
- **Not covered.** The 1983 chapter has no Problems section. The 1997 printing's text, page numbers and any changes are unknown. No linear-time algorithm is in this chapter. The Lemma 8.3.2 case analysis was read, but this record does not re-prove it independently; its content is corroborated only through the Theorem 8.3.1 search.
