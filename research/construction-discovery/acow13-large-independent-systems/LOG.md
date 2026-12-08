# acow ch. 13, secs. 13.3-13.4: constructions of large independent systems

Investigation `construction-discovery--acow13-large-independent-systems` (claimed 2026-12-08T01:24Z, session c0907965e78d). Append-only: the frozen rules below are not edited after measurement; deviations and results are appended. Draws on library/laws/ehrenfeucht-compactness.md at 12a1ced (provenance only).

## Source pins

- `acow-ms` (sources/representations.tsv): `livre.ps.gz` sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e`, re-fetched 2026-12-08 over plain HTTP, digest matched; `livre.ps` sha256 `8b0beed1…20218` matched. Manuscript pp. 391-416 = PostScript pages 401-426 (navigation.tsv `acow-13`). Text via Ghostscript 10 `pdfwrite` + `pdftotext -layout` (the letter `c` and ligatures drop out); formulas of pp. 401-404 read from 130 dpi renders of PostScript pages 411-414. Working copies not committed. Manuscript page numbers only; printed 2002 locators unknown. No source text is transcribed; statements are paraphrased with locators.
- Literature pointers used only to position the open question (not as sources of records): arXiv 1506.02913 (maximal chains; states the free-monoid IS(n) = Omega(n^4) lower bound from a 10m-variable, m^4-equation construction and a reuse improvement to about n^4/1536), arXiv 1401.7498 (Saarela, polynomial method, upper bounds), arXiv 1805.09535 (Nowotka-Saarela, three unknowns, at most 17). Their content is not checked here; standing pointer-only.

## Question and frozen rules (written 2026-12-08T01:40Z, before any computation)

Question. Which explicit constructions generate large independent systems (acow 13.3-13.4, Problems 13.2.5, 13.3.2, 13.3.3), and can the ones the source leaves "analogous" or as exercises be made explicit and exactly witnessed?

Items and rules:
- (A) Example 13.3.2 / (13.3.1) and Thm 13.3.3(ii) / (13.3.2), p. 400-401: verify, for n <= 5, that each witness solves every equation but its own and fails its own (exact word equality). Note on the earlier record: library/laws/ehrenfeucht-compactness.md called the extraction of (13.3.1) ambiguous; the render of p. 401 is decisive and is compared with that record's reading.
- (B) Example 13.3.4 / (13.3.3), p. 402: same, n <= 4, in the free monoid.
- (C) Thm 13.3.5(ii), p. 403, proof "analogous" only: build an explicit n^4 system over 10n unknowns with explicit witnesses and a rank-2 solution over a binary alphabet; verify n <= 3 exhaustively over equations; give a proof valid for all n.
- (D) Problem 13.3.2 (superadditivity) and its consequence: a written proof; the alphabet hypothesis made explicit (over a binary alphabet combinatorial rank is <= 2, so the inequality needs alphabets large enough).
- (E) Thm 13.3.6, p. 403 (free group, Albert-Lawrence): verify by free reduction for n <= 8 that the printed solution with parameter j kills w_i (i != j) and not w_j.
- (F) Problem 13.3.3 (roots of unity): an explicit one-variable independent system of any size N, with a proof and an exact check for N <= 8.
- (G) Example 13.4.1 (Fin(A*), the "exercise"), p. 404: compute exactly, for n <= 6, the set of i >= 1 with sigma_n(x y^i x) = sigma_n(x z^i x) by a subset construction over run-length vectors (no sampling), and test the printed witness (b a^n)^n b. Rule: report the exact threshold; the printed bound "i < n-1" is confirmed if equality holds for all i < n-1 and fails at n+1.
- (H) Example 13.4.3, p. 405: verify the separating morphism for max j = m <= 6, k <= 6.
- (S) Construction discovery, bounded: the selection mechanism behind 13.3.2/13.3.4 is a commutation y U = U y where U is a layered product of selected words. Define the selection depth of a layered family (w_{l,i}) (layers l = 1..L, index positions i = 1..d): every proper subset M of positions gives a product in r^* (r primitive, fixed) and the full set does not. Depth d = 3, L = 3 is Example 13.3.4. Search question: does a binary family of depth d = 4 exist with L <= 4 and every word of length <= 3 (symmetric case w_{l,i} = w_l) and, separately, a general (non-symmetric) family with L <= 3, d = 4, word lengths <= 2? Budget: at most 30 CPU-minutes in total. If one exists it gives an explicit n^4 free-monoid system with a solution of rank N-1 (D_1(N) = Omega(N^4), improving Thm 13.3.5(i)), which must then be verified exactly for n <= 2 before any claim. If none is found within the bound, record the negative search range only (not a proof of impossibility) and any proved obstruction separately.
- Standing: finite checks are computational evidence, not proof; written arguments are independently-proved, unreviewed by a second reader.

## Results (appended 2026-12-08T02:20Z)

- check.py -> check.out (under 1 s): items A, B, C, E, F, G, H all pass on the frozen ranges, no witness failure. (G) equality holds exactly for i <= n, n = 1..6; the printed witness (b a^n)^n b is a non-member at i = n+1 for every n checked, and a proof is written in the construction record.
- Rendering p. 401 resolves the (13.3.1) reading (see findings.tsv observation).
- (S) search.py -> search.out: symmetric d = 3 families exist first at L = 3 (16 binary with |w| <= 3, including (ab, a, ba)); no depth 4 or 5 symmetric family for L <= 4, |w| <= 3; no general (non-symmetric) depth-3 or depth-4 family in L = 2 |w| <= 2 or L = 3 |w| <= 1. search_sym.py / search_h3.py extend the symmetric case (ranges in the outputs) and test conjecture H3; no counterexample. Total CPU about 20 s, within the 30-minute budget. Deviation: none from the frozen ranges; the extra symmetric ranges are additions, not substitutions.
- (D) superadditivity proof written in the bounds record; the alphabet hypothesis is made explicit there.
- Not done: Problem 13.2.5 (HD0L), proof that w_j != 1 in Thm 13.3.6 for all n, a proof of the Example 13.4.1 equality range for all n, H3 itself.
