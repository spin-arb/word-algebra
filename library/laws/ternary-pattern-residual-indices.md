+++
id = "law.ternary-pattern-residual-indices"
kind = "law"
notation = "Patterns are words over variables a, b, c; an instance of p is h(p) for a non-erasing morphism h; mu(p) is the avoidability index. A word is (beta+, n)-free if it has no factor of period l >= n and length > beta l; alpha+-free means (alpha+, 1)-free. A q-uniform morphism h is synchronizing if h(xy) = v h(z) w (letters x, y, z) forces v empty and x = z, or w empty and y = z. P^R is the reversal of P."
standing = "independently-proved (seven finite certificates checked by exhaustive computation, re-checked by a separately written program), resting on the source-stated Lemma 2.1 and Lemma 3.1 of Ochem 2006 and on the existence of infinite 7/4+-free ternary (Dejean) and 7/5+-free quaternary (Pansiot) words as stated there; no second reader"
statement = "The seven patterns on three variables of length 7 left at 'index 2 or 3' by law.ternary-pattern-avoidability-index, namely ababcbc, abacbbc, abbacbc, abbcabc, abbccab, abcabbc and abccaab, all have avoidability index exactly 2. Up to reversal and renaming they form four classes: {ababcbc} (self-reverse), {abacbbc, abbacbc}, {abbccab, abccaab}, {abbcabc, abcabbc}. Consequently every pattern on exactly three variables of length at most 7 has a decided index: 14 unavoidable, 275 of index 2, 134 of index 3."
hypotheses = ["finite alphabets; non-erasing morphisms; patterns up to renaming (normal form by first occurrence); mu(P^R) = mu(P)", "the totals in the statement combine this record with the per-row standings of research/equations-and-constraints/acow3-ternary-pattern-indices/final.tsv; the 275 index-2 rows include 198 that rest on Theorem 3.3.3 by divisibility and 70 that rest on cited literature"]
sources = [
  "P. Ochem, A generator of morphisms for infinite words, RAIRO Theoretical Informatics and Applications 40 (2006) 427-441, Numdam open access (https://www.numdam.org/item/ITA_2006__40_3_427_0.pdf), sha256 a34a14dc0cb92a27bda93345c51a5f1beb4418e6fca056d2b47adae653b318f2; printed p. 428 (definitions of (beta+, n)-freeness and synchronizing morphisms; R_3 = 7/4, R_4 = 7/5 as stated results of Dejean and Pansiot), Lemma 2.1 (p. 428), Lemma 3.1 and the three-step method in the proof of Theorem 3.2 (pp. 429-430)",
  "acow; acow-ms; manuscript p. 108; ch. 3, sec. 3.3.1; avoidability index and its monotonicity (as read by research/equations-and-constraints/acow3-ternary-pattern-indices)",
]
dependencies = ["library/laws/ternary-pattern-avoidability-index.md"]
evidence = ["research/equations-and-constraints/ternary-residual-binary-avoiders/LOG.md", "research/equations-and-constraints/ternary-residual-binary-avoiders/findings.tsv", "research/equations-and-constraints/ternary-residual-binary-avoiders/morphisms/", "research/equations-and-constraints/ternary-residual-binary-avoiders/runs/", "research/equations-and-constraints/ternary-residual-binary-avoiders/cert.c", "research/equations-and-constraints/ternary-residual-binary-avoiders/common.h", "research/equations-and-constraints/ternary-residual-binary-avoiders/crosscheck.py", "research/equations-and-constraints/ternary-residual-binary-avoiders/gen.c"]
relates = "settles part (iii) of law.ternary-pattern-avoidability-index, whose seven residual rows ('2 or 3', unknown) are superseded by index 2 here; that record's verdicts and final.tsv are not edited"
+++

# The seven residual ternary patterns have index 2

The earlier classification of patterns on three variables up to length 7 ([ternary-pattern-avoidability-index](ternary-pattern-avoidability-index.md)) left seven patterns between 2 and 3. Each contains a square, so each is 3-avoidable; none had a terminating binary search; Ochem's 2006 table of patterns left open by Cassaigne does not list them, because Cassaigne's thesis (not freely available) had already settled them. This record decides all seven independently: **each is 2-avoidable, so its index is 2.**

## Reversal classes

Reversing a pattern and renaming its variables in order of first occurrence preserves the index (reverse every avoider). The seven fall into four classes:

| class | patterns | certificate |
|---|---|---|
| 1 | ababcbc (self-reverse) | 8-uniform, ternary source |
| 2 | abacbbc, abbacbc | two separate 12-uniform morphisms, ternary source |
| 3 | abbccab, abccaab | 26-uniform; the second is the image-wise reversal of the first |
| 4 | abbcabc, abcabbc | 42-uniform, quaternary source; the second is the reversal of the first |

Reversing every image of a synchronizing uniform morphism gives a synchronizing uniform morphism, and h'(t^R) is the reversal of h(t); so one certificate would serve a class. Every pattern was nevertheless certified separately with its own morphism file.

## The method (Ochem 2006, sec. 2-3)

Fix a source alphabet of S letters and alpha with infinite alpha+-free words over it: S = 3 with alpha = 7/4, or S = 4 with alpha = 7/5. Let h be a synchronizing q-uniform morphism into {0, 1}* and let 1 < alpha < beta < 2.

1. **Lemma 2.1 (source-stated).** If h(w) is (beta+, n)-free for every alpha+-free w with |w| < max(2 beta/(beta - alpha), 2(q - 1)(2 beta - 1)/(q(beta - 1))), then h(t) is (beta+, n)-free for every alpha+-free t. The hypothesis is a finite check.
2. **Bounds.** In a (beta+, n)-free word with beta < 2 a square of period >= n is impossible (its exponent 2 exceeds beta), and by **Lemma 3.1 (source-stated)** every factor uvu has |u| <= max(n - 1 - |v|, k |v|) with k = (beta - 1)/(2 - beta). Applied to factors of the pattern this bounds the image lengths a, b, c of the variables in any occurrence, so every occurrence has length at most some M.
3. **Finite check.** A factor of h(t) of length at most M lies inside h(w) for a factor w of t with |w| = ceil((M - 1)/q) + 1. So if h(w) avoids P for every alpha+-free w of that length, h(t) avoids P.

Then h(t) is an infinite binary word avoiding P, so mu(P) <= 2. Binary is the least alphabet on which a pattern with two or more letters can be avoided (over one letter every long word is an instance), and P contains a square so mu(P) <= 3 regardless; hence mu(P) = 2.

## The bounds, derived

With beta = 19/10 and n = 3 (classes 1-3), k = 9 and squares of period at least 3 are excluded:

- **ababcbc.** The factors (ab)(ab) and (bc)(bc) are squares, so a + b <= 2 and b + c <= 2: a = b = c = 1 and M = 7.
- **abacbbc.** bb gives b <= 2. aba gives a <= max(2 - b, 9b) <= 18. cbbc gives c <= max(2 - 2b, 18b) <= 36. M = 2a + 3b + 2c <= 114.
- **abbacbc.** bb gives b <= 2; abba gives a <= 36; cbc gives c <= 18. M <= 114.
- **abbccab** (and its reversal abccaab). bb and cc give b, c <= 2; (ab)(bcc)(ab) gives a + b <= 9(b + 2c) <= 54, so a <= 52. M <= 114.

For class 4 the bound needs k < 1, so beta < 3/2, which forces a source with alpha < 3/2 (Lemma 2.1 needs alpha < beta): S = 4, alpha = 7/5, beta = 29/20, n = 5, k = 9/11.

- **abbcabc.** Its factors (bc) a (bc) and (ab)(bc)(ab) give b + c <= max(4 - a, k a) and a + b <= max(4 - b - c, k(b + c)). If both maxima were attained by their k-terms then a + b <= k(b + c) <= k^2 a < a, which is impossible. So one of the first terms applies, and either way a + b + c <= 4. Every feasible vector is therefore tiny; the full constraint set leaves only (1, 1, 1) and (1, 1, 2), and M = 9.
- **abcabbc** is the reversal, with the same bounds.

`cert.c` recomputes these maxima by enumerating all vectors in [1, 300]^3 against every square and every uvu constraint from the pattern's factors. Each derivation above shows every feasible vector lies far inside that box, so the enumeration is exact.

## The certificates

The morphisms are in `research/equations-and-constraints/ternary-residual-binary-avoiders/morphisms/`, one file per pattern, with one image per source letter.

| pattern | q | S, alpha | beta, n | Lemma 2.1 words (lengths) | M | step 3 words |
|---|---|---|---|---|---|---|
| ababcbc | 8 | 3, 7/4 | 19/10, 3 | 27 555 (<= 25) | 7 | 6 of length 2 |
| abacbbc | 12 | 3, 7/4 | 19/10, 3 | 27 555 (<= 25) | 114 | 186 of length 11 |
| abbacbc | 12 | 3, 7/4 | 19/10, 3 | 27 555 (<= 25) | 114 | 186 of length 11 |
| abbccab | 26 | 3, 7/4 | 19/10, 3 | 27 555 (<= 25) | 114 | 42 of length 6 |
| abccaab | 26 | 3, 7/4 | 19/10, 3 | 27 555 (<= 25) | 114 | 42 of length 6 |
| abbcabc | 42 | 4, 7/5 | 29/20, 5 | 407 104 (<= 57) | 9 | 12 of length 2 |
| abcabbc | 42 | 4, 7/5 | 29/20, 5 | 407 104 (<= 57) | 9 | 12 of length 2 |

In every row h is synchronizing, no checked image has a repetition beyond the bound, and no step-3 image contains an occurrence of the pattern with any nonempty variable lengths, not only the bounded ones (runs/cert-*.txt). `crosscheck.py`, written separately in Python, re-checks synchronization, the step-3 words with a backreference regular expression, and step 1 exhaustively for the ternary-source rows. For the two quaternary-source rows its step-1 check is a seeded random sample, because a full Python run would take hours (LOG deviation).

## What this changes

Together with the earlier table, every pattern on exactly three variables of length 3 to 7 now has a decided index: 14 unavoidable, 275 of index 2 and 134 of index 3. None has index 4 or more. The standing of each earlier row is unchanged. Cassaigne's own verdicts for these seven remain unread (his thesis is not freely available), so agreement with him is unknown. Ochem (2006) states that his Table 1 completes the determination begun by Cassaigne, which implies that Cassaigne decided these seven. Nothing freely available that names them was found.

The search that produced the morphisms (`gen.c`, a depth-first construction of h(0)h(1)...h(S-1) pruned on short source words, after Ochem's sec. 2) is part of the provenance only. It decides nothing; the certificates do.
