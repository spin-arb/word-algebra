```toml
id = "ehrenfeucht-silberger-extremal-lengths"
kind = "law"
notation = "w a finite word; τ(w) the length of a longest unbordered factor of w; π(w) the least period; E_k(τ) = max{|w| : w over k letters, τ(w) = τ < π(w)} (0 if no such w); Duval extension uv: u unbordered and every unbordered factor of uv has length ≤ |u|; nontrivial if π(uv) > |u|, maximum if moreover |v| = |u| − 2; W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x"
standing = "source-stated (the Holub-Nowotka bound E_k(τ) ≤ 7(τ − 1)/3, the Duval-extension bound |v| ≤ |u| − 2, and the structure theorem for maximum Duval extensions); computational-evidence (exact E_2(τ) for τ ≤ 25 and E_3(τ) for τ ≤ 17 by exhaustive search; the three seven-block families for n ≤ 40); conjecture (the closed form of E_2(τ) for τ ≥ 12); a located misstatement in two abstracts, refuted by an explicit witness; no second reader"
statement = "(1) E_2(τ) = 0 for τ ≤ 5 and 10, 12, 14, 17, 18, 21, 24, 25, 27, 31, 32, 34, 38, 39, 41, 45, 46, 48, 52, 53 for τ = 6..25; E_3 = E_2 for τ ≤ 17 and every extremal word found is binary. (2) For 12 ≤ τ ≤ 25, E_2(τ) = 7n + 10, 7n + 11, 7n + 13 for τ = 3n + 6, 3n + 7, 3n + 8, attained by W(n,n+1,n+2), W(n,n+1,n+3), W(n,n+2,n+3); conjecturally for all τ ≥ 12. The gap to 7(τ − 1)/3 is then the constant 5/3, 3 or 10/3. (3) The Assous-Pouzet word W(n,n+1,n+2) is the unique extremal word for τ = 3n + 6, n = 0..6. (4) For a maximum Duval extension of u = u'ab^i, 3i ≤ |u| (as in the theorem), not 3i < |u| (as in the abstracts): equality holds for exactly one maximum extension at each checked |u| = 3j."
hypotheses = ["finite words over a finite alphabet; τ counts single letters as unbordered, so τ(w) ≥ 1 for nonempty w", "exactness of the computed E values rests on the source-stated bound |w| ≤ 3τ − 2 (the search cap is 3τ)", "families and closed forms are binary"]
sources = ["hn-es-2009: Š. Holub, D. Nowotka, 'The Ehrenfeucht-Silberger problem', author preprint February 2009, https://oceanrep.geomar.de/id/eprint/20295/1/TheEhrSilProblem.pdf (sha256 1a9525dfa4149733c9f96ea9abd78640280ff2f2fa28ae5d66435f562fce998e), pp. 1-3: main theorem, Assous-Pouzet example, history, τ ≤ π; journal version JCTA 119(3) 668-682 (2012) not seen", "hn-dlt-2008 and hn-dlt-2008-long: Š. Holub, D. Nowotka, 'On the relation between periodicity and unbordered factors of finite words', https://oceanrep.geomar.de/20233/1/HolubNowotka.pdf and https://oceanrep.geomar.de/id/eprint/20531/1/OnTheEhrSilConjecture.pdf: abstract and introduction PDF pp. 1-2, Theorem 2/3 (|v| ≤ |u| − 2), Theorem 3/18 (b^i occurs once), Theorem 4/20 (3i ≤ |u|), PDF p. 10", "context: acow Problem 8.2.13 (Duval's conjecture, acow-ms p. 271) and the cow-8 Notes (1983 printing p. 161) point at this literature; neither is read by this record"]
dependencies = ["library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/laws/cow8-critical-factorization-theorem.md", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/LOG.md", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/es.c", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/duval.c", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/families.py", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/shape.py", "research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/brute.py"]
```

# How long can a word stay locally unstructured? Exact Ehrenfeucht-Silberger lengths

## The question and why it is the CFT's blind spot

Write τ(w) for the length of the longest unbordered factor of w: the longest factor whose autocorrelation is trivial. Always τ(w) ≤ π(w), because an unbordered factor longer than the period would have the period as a border (hn-es-2009 p. 3). The critical factorisation theorem ([critical-factorisation-theorem.md](../constructions/critical-factorisation/critical-factorisation-theorem.md)) says more when w is long relative to its period. At a critical cut the shortest central square has root length π(w), and that root is unbordered ([cow8-critical-factorization-theorem.md](cow8-critical-factorization-theorem.md), clause (2)). When that root occurs as a factor of w, τ(w) = π(w); hn-es-2009 (p. 2) derives from the CFT that |w| > 2π(w) − 2 suffices.

Most words are in the other regime: their period exceeds half their length, and the CFT's square sticks out of the word. That is the regime called *locally unstructured* here. The Ehrenfeucht-Silberger problem asks how long w can be, in terms of τ(w) rather than π(w), while τ(w) < π(w) still holds. Put E_k(τ) for that maximum over k letters. The history, as stated in hn-es-2009 pp. 1-2:

- Ehrenfeucht and Silberger conjectured E(τ) < 2τ.
- Assous and Pouzet refuted this with the family below, which has length 7τ/3 − 4.
- Duval proved E(τ) < 4τ − 6.
- The extended Duval conjecture, proved in 2004, gave E(τ) ≤ 3τ − 2.
- Holub and Nowotka proved E(τ) ≤ 7(τ − 1)/3, which they call asymptotically optimal.

This record computes E exactly for small τ and finds the gap between the bound and the truth.

## (1) Exact values (computational evidence, exhaustive)

| τ | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_2(τ) | 10 | 12 | 14 | 17 | 18 | 21 | 24 | 25 | 27 | 31 | 32 | 34 | 38 | 39 | 41 | 45 | 46 | 48 | 52 | 53 |
| ⌊7(τ − 1)/3⌋ | 11 | 14 | 16 | 18 | 21 | 23 | 25 | 28 | 30 | 32 | 35 | 37 | 39 | 42 | 44 | 46 | 49 | 51 | 53 | 56 |

E_k(τ) = 0 for τ ≤ 5. Over three letters the values and the numbers of extremal words (in first-occurrence normal form) coincide with the binary ones for every τ ≤ 17, so in that range a third letter never helps.

**How it is computed.** The language L_t = {w : τ(w) ≤ t} is factorial, because a factor of a factor is a factor. So a depth-first search that appends letters can prune at the first appended letter that creates an unbordered suffix longer than t. All suffixes are tested at once: a suffix of w is unbordered exactly when the matching prefix of the reversal has failure value 0, so one failure-function pass over the reversal per node is enough. The search runs to length 3t, beyond the source-stated bound 3τ − 2, and records for each τ ≤ t the longest w found with π(w) > τ(w) = τ. The binary run to t = 25 visits 1.7·10⁹ nodes in 501 s, and the ternary run to t = 17 visits 1.1·10⁹ in 370 s. An independent brute force, which computes τ and π from the definitions on every word, agrees exactly on binary words up to length 18 and ternary up to 11 ([LOG](../../research/factorisation-and-periodicity/ehrenfeucht-silberger-extremal/LOG.md), H0).

## (2) The shape of the extremal words, and a constant gap (conjecture beyond τ = 25)

From τ = 9 on, every extremal witness except the one at τ = 11 is a palindrome of seven blocks of one letter, separated by single occurrences of the other:

W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x.

Three arithmetic subfamilies attain the exact values:

| family | |w| | τ | π |
|---|---|---|---|
| W(n, n+1, n+2) (Assous-Pouzet) | 7n + 10 | 3n + 6 | 4n + 7 |
| W(n, n+1, n+3) | 7n + 11 | 3n + 7 | 4n + 8 |
| W(n, n+2, n+3) | 7n + 13 | 3n + 8 | 4n + 9 |

These formulas hold for n = 0..40 in each family (families.py, 0 failures); they are not proved here. Together with the exhaustive table, they give the following.

- **Exact for 12 ≤ τ ≤ 25 (computational evidence).** E_2(τ) = 7n + 10, 7n + 11, 7n + 13 for τ = 3n + 6, 3n + 7, 3n + 8. In terms of τ this is (7τ − 12)/3, (7τ − 16)/3, (7τ − 17)/3.
- **Lower bound for every τ ≤ 128 (computational evidence).** E_2(τ) is at least the family value, since the families exhibit the words.
- **Conjecture: equality for every τ ≥ 12.** The gap to Holub and Nowotka's 7(τ − 1)/3 would then be the constant 5/3, 3 or 10/3 by τ mod 3. Their bound is optimal up to an additive constant, and the constant is now pinned down in the computed range.
- **Exceptions below 12.** At τ = 7, 8 and 11 other shapes beat the families by one. At τ = 6, 7, 8 and 10 the witnesses have the form a^x b a^y bb a^y b a^x, which is a maximum Duval extension. At τ = 11 the witness is a nine-block word.

The Assous-Pouzet word is the unique extremal word for τ = 3n + 6 with n = 0..6: it is optimal outright, not only asymptotically.

**Reading for the residual.** The families give an explicit generator of long words in which no factor carries the period's unbordered root. The CFT's square is cut off at both ends, and every unbordered factor is about 3/4 of the period. Conversely, (1) and the source theorem say that any word whose longest unbordered factor has length τ, and which is longer than about 7τ/3, already has period exactly τ. A long locally unstructured stretch therefore certifies a correspondingly long unbordered factor.

## (3) Duval extensions (source-stated; checked)

A Duval extension uv of an unbordered u has no unbordered factor longer than |u|. If it is nontrivial (π(uv) > |u|), then |v| ≤ |u| − 2 (hn-dlt-2008, Theorem 2/3). Checked: no nontrivial extension exceeds |u| − 2 for binary |u| ≤ 21 or ternary |u| ≤ 13, with v searched to length 2|u|. The bound is attained for every |u| ≥ 6 and for no |u| ≤ 5. The numbers of maximum extensions (normal form) for |u| = 6..21 are 1, 1, 4, 6, 10, 17, 31, 42, 72, 117, 179, 280, 455, 714, 1137, 1800, the same over three letters through |u| = 13. In every maximum extension of u = u'ab^i, the block b^i occurs exactly once in uv (Theorem 3/18).

## (4) A misstatement in the abstracts: 3i ≤ |u|, with equality

The abstracts and introductions of both versions of hn-dlt-2008 say "i < k/3" (respectively "i < |u|/3"). The theorem in the body (Theorem 4 of the long version, Theorem 20 of the journal preprint, PDF p. 10) states 3i ≤ |u|, and its proof starts from the extension abaabb·aaba, for which i = 2 and |u| = 6. The strict form is false. For every |u| = 3j checked (binary |u| ≤ 21, ternary ≤ 12) exactly one maximum extension has 3i = |u|:

u = a b^{j−1} a b^{j−2} a b^j,  v = a b^{j−2} a b^{j−1} a b^{j−2}.

This uv is the Assous-Pouzet word for n = j − 2 with the letters exchanged and its first n letters removed (checked for j = 2..40). The non-strict form has no counterexample in range. Anyone using the consequence "a word containing a maximum Duval extension with |u| = k has length at most 7k/3 − 2" should take the theorem's form, not the abstract's.

## What is not shown

- No proof is given of the τ and π formulas for the seven-block families, or of the closed form for τ > 25.
- No proof of the source theorems is reproduced. Their proofs use the CFT with two lexicographic orders (hn-es-2009 sec. 1 onward), and that is not read here beyond notation.
- Whether E_k = E_2 for all k and τ is unknown beyond ternary τ ≤ 17.
- The acow Problem 8.2.13 statement and the JCTA 2012 journal text are not read. The relation of their numbering to the preprints is unknown.
