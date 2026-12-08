# Open proofs left by the 2026-12-08 periodicity records: two-element ambiguity and the Fibonacci recurrence function

Investigation `factorisation-and-periodicity--open-proofs-amb-and-recurrence`, mechanisms `proof-acow-problem-6-3-5` and `proof-fibonacci-recurrence-closed-form`. Draws on (provenance only) `research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger` and `research/factorisation-and-periodicity/acow8-chapter-problems` at b1dc934.

## Source pin

acow, representation `acow-ms` (livre.ps.gz, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched from the registered URL and re-verified 2026-12-08). Ghostscript was not available in this container, so the text was read from the PostScript string operands of the relevant `%%Page` sections (dvips output; ligatures appear as octal escapes, spaces are dropped). Neither bytes nor extracted text are committed. Manuscript page numbers only (PostScript page = ms page + 10 for chs. 2, 6, 8, checked on the `%%Page` labels). Everything recorded is paraphrase.

Pages read: ms p. 186 (definition of Amb_X), p. 182 (Corollary 6.2.6), p. 200 (Problem 6.3.5), pp. 41-42 (Example 2.1.1: the Fibonacci word is Sturmian, the morphism 0 -> 01, 1 -> 0), p. 55-56 (Proposition 2.1.23 and Example 2.1.24: every prefix of f is left special and F(f) = F(0f) = F(1f)), p. 272 (Problem 8.3.9 and the definition of the recurrence function R(n)).

## Bounded questions (frozen before writing any proof or check)

Q1. Problem 6.3.5 (ms p. 200): for a two-element code X = {x, y}, Amb_X = Pref(xX^ω) ∩ Pref(yX^ω) equals Pref(xy ∧ yx). Deliverable: a complete written proof, and an independent executable check (not reusing codes.py of the acow6 investigation) of the stronger lemma the proof uses.

Q2. For the Fibonacci word f (fixed point of a -> ab, b -> a), R(n) = n + G_{i+2} - 1 for G_i <= n < G_{i+1}, with G_0 = 1, G_1 = 2, G_{i+1} = G_i + G_{i-1}. Deliverable: a complete written proof whose every lemma has its own executable check on a long prefix, and an independent brute-force recomputation of R(n).

**Accuracy rule.** Every assertion carries source-stated (with ms page), independently-proved (argument in the record), computational-evidence (script, run and finite domain), or unknown. A finite check never upgrades a general statement. Facts imported from acow ch. 2 are source-stated dependencies, not re-proved.

**Completeness rule.** Each question ends with either a proof whose lemmas all have a zero-failure check, or a located gap stated as unknown.

**Budget.** 3 h wall time, 20 min CPU per run; binary pairs with |x| + |y| <= 16 and ternary <= 10 for Q1; Fibonacci prefix of length <= 2 000 000 and n <= 1000 for Q2. A run longer than the cap is cut and its domain reduced, with the reduction recorded.

## Attempts

(appended below)

### 2026-12-08, attempt 1 (about 03:45-03:56Z)

- Source pages listed above read from the PostScript string operands. Problem 6.3.5 reads: for a two-element code X = {x, y}, Amb_X = Pref(xy ∧ yx). Problem 8.3.9 defines R(n) as the least integer with every factor of that length containing all factors of length n. Corollary 6.2.6 (p. 182) already states that every two-element code is an ω-code, via the ω-free hull.
- Q1. Proof by induction on |x| + |y| of the stronger lemma: every word of xX^ω begins with z c and every word of yX^ω with z d, c ≠ d, z = xy ∧ yx. The cases are "x not a prefix of y", where z = x ∧ y, and "y = x y'", which reduces to (x, y'). Problem 6.3.5 and a combinatorial proof of Cor. 6.2.6 follow. Taking s = x^ω, t = y^ω gives z = x^ω ∧ y^ω, so Fine–Wilf bounds |z| ≤ |x| + |y| − gcd − 1. Check `amb2.py` → `amb2.out`: zero failures on 917 037 binary pairs (|x| + |y| ≤ 16) and 376 149 ternary pairs (≤ 10); the gcd bound is attained. A first run at caps 14/9 took 4 s and its output was replaced by the full frozen-cap run (19 s); only the full run is kept.
- Q2. Proof designed before checking: (i) R(n) = n − 1 + max gap of a length-n factor (general, uniformly recurrent); (ii) gap(w) = gap of the prefix ending at w's first occurrence (uses left special = prefix, acow ch. 2); (iii) prefix occurrences are φ^k-block starts (synchronisation by induction, via the near-commutation f_k f_{k−1} ~ f_{k−1} f_k); (iv) the singular words w_k = λ_{k−1} p_{G_k−1} give the lower bound on the first-appearance function A, and f_k f_k being a prefix gives the upper bound. Check `fibrec.py 400000 200` → `fibrec_small.out`: every lemma separately, zero failures, 3 min 20 s CPU.
- Verdict: both questions are closed by written proofs whose lemmas all have zero-failure checks (completeness rule met). Standing: independently-proved, no second reader. Records: library/laws/two-element-code-ambiguity.md, library/laws/fibonacci-recurrence-function.md.
- Not done (unknown): Morse–Hedlund 1940 and Wen–Wen 1994 were not read, so their statements are pointers. No second reader.
- Correction before integration: library/laws/acow6-elementary-sets-and-decoding-delay.md (merged in #115, inside this branch's base) already proves directly, as its L3, that two-element codes are ω-codes, by the same induction. The Q1 record now cites L3 and claims only the sharpening (exact divergence letter, Amb_X). It also separates the letter-level decision point from the word-counted deciphering delay of L7. The proof of Problem 6.3.5 itself was not previously recorded.
