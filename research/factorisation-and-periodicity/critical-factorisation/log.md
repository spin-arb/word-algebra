# Investigation log: critical factorisation

Claim `factorisation-and-periodicity--critical-factorisation`, mechanism `acow:ch8:critical-factorisation`. Append-only.

## Frozen before reading (2026-12-05)

**Question.** Give a locally intelligible account of the critical factorisation of a finite word: the central local period at a cut, the Critical Factorisation Theorem (CFT) with its window bound, and a constructive route to a critical cut through the two maximal suffixes for opposite letter orders. Settle which cut the construction yields, and its boundary cases: unary words, length below 2, and period equal to length.

**Hypotheses.** (H1) The manuscript CFT holds as stated: for |w| ≥ 2, every run of max(1, p(w) − 1) consecutive cuts contains one whose local period is p(w). (H2) Take the maximal suffixes of w for an order and for its reverse. The longer of the two prefixes they leave is a critical cut, and it is strictly less than p(w), at least for non-unary words.

**Sources allowed.** Pinned representations only (sources/representations.tsv):
- `acow-ms` (gzip sha256 24d07369…abd8e; PostScript sha256 8b0beed1…20218), chapter 8, manuscript pp. 237–274;
- `appcw-ms` (gzip sha256 a9303114…10825; PostScript sha256 6822f3c0…3a34), section 8.7, manuscript pp. 421–422.

The maximal-suffix construction is attributed in acow's notes (p. 273) to an application paper, Crochemore and Perrin 1991. That paper is not a pinned representation, so its statement is not used as evidence. The construction's correctness is proved here independently and recorded as such.

**Accuracy and proof obligations.**
- Every assertion gets a standing: source-stated with a locator, independently proved, computational evidence, or unknown.
- Proofs are required for general claims. Finite enumeration can refute a claim or corroborate it, never establish it.
- Boundary cases must be checked: length 0 and 1, unary words, p = |w|, and cuts at either end.

**Decision rule for the computation.** The brute force works directly from the definitions. The definitions are corroborated only if the computed tables reproduce Examples 8.2.2 and 8.2.8 and the sharpness family on p. 254 exactly. Any failed assertion in the exhaustive check is a counterexample and gets recorded, never patched away.

**Budget.** One session, about three hours of agent time. Exhaustive enumeration stays under one minute of CPU: binary words up to length 16, ternary up to 10, quaternary up to 8.

## Reading (manuscript locators, acow-ms)

- p. 249: pointed word (w, i) for 1 ≤ i < |w|; a pair (x, y) matches (w, i) by suffix- and prefix-comparability; central repetition of order ρ.
- p. 250: π_ρ(w, i), the least period of a central repetition of order ρ at i; Example 8.2.1; Example 8.2.2 (table of π_2 and π_1.6 for abaababaabaaba).
- p. 251: P_ρ, C_ρ, Z_ρ, S_ρ; a remark that this notion of critical point differs from the literature's; Proposition 8.2.3, all positions are critical once ρ ≥ 2|w|.
- p. 252: Proposition 8.2.4, the root of a minimal central square is unbordered; Theorem 8.2.5 (CFT), proof by induction on P_2(w).
- p. 253: proof concluded; Corollaries 8.2.6 and 8.2.7; Example 8.2.8, order 2 is tight.
- p. 254: sharpness of steps (ii)–(iv) via a^m b a^m b a^m.
- p. 270: Problems 8.2.1–8.2.4, including 8.2.4, other words that make step (iii) tight, with central words (ch. 2) as a hint.
- p. 273: Notes: history (Schützenberger 1976 conjecture; Césari–Vincent 1978; Duval 1979, 1982, 1998); the proof given is from Duval, Mignosi and Restivo 2001; applications cite Crochemore–Perrin 1991.
- appcw-ms p. 421: the local period MLP_w(i) is the root length of the minimal square centred at i. p. 422: Theorem 8.7.1 (CFT); its window clause says "any p(w) consecutive positions".

## Attempt 1: brute-force witness (`witness.py`)

The script is an independent implementation from the definitions. For the "order at least ρ" reading, π_ρ(w, i) is the least q such that w restricted to the cut window [i − h + 1, i + h], h = ⌈ρq/2⌉, has period q. That window criterion is proved in `library/constructions/critical-factorisation/local-period.md`.

Results (`run-16-10.txt`, and the example lines printed by `python3 witness.py`):
- Example 8.2.2: the computed π_2 row equals the book's row, and so does π_1.6 under the "at least" reading. P_2 = p = 8, C_2 = {7}, P_1.6 = 5, C_1.6 = {4, 7}, all as printed.
- Under the literal "ord(z) = ρ" reading, the π_1.6 row is [5,5,5,5,5,5,5,15,15,15,10,5,5], which disagrees with the book's table. Observation: the definition rendered on p. 249 says ord(z) = ρ, yet the table and the monotonicity remark on p. 250 need ord(z) ≥ ρ. Checked against a rendered image of p. 249, not only the text extraction.
- Example 8.2.8, m = 2..8: p = 2m + 1, the only order-2 critical point is m + 1, π at m + 1 is m + 1 for ρ = 2m/(m+1), and m + 1 ∈ C_ρ. All as printed.
- Sharpness (p. 254), m = 1..8: a^m b a^m b a^m has period m + 1 and critical points exactly {m, m+1, 2m+1, 2m+2}, as printed.
- Exhaustive checks found no counterexample:
  - binary n ≤ 16 (131 038 non-unary words);
  - ternary n ≤ 10 (88 542);
  - quaternary n ≤ 8 (87 348).

  Checked properties:
  - P_2 = p, and every local period is at most p.
  - Every run of max(1, p − 1) consecutive cuts meets C_2.
  - Corollary 8.2.6.
  - The maximal-suffix cut, over every order of the letters present, is critical, lies in [1, n − 1] and is < p.
- Tightness of the window: for p ≥ 3, a run of exactly p − 2 non-critical cuts occurs (3 176 binary, 1 452 ternary and 1 224 quaternary words in range). Runs of p − 1 never occur.
- The maximal-suffix cut is the least critical cut Z_2 in only 100 072 of 262 076 binary cases (word × order). Observation: the construction gives *a* critical cut below p, not the least one.

## Attempt 2: proofs

- Independent proof of H2, the maximal-suffix construction. It also gives a non-inductive proof that P_2 = p. See `library/constructions/critical-factorisation/maximal-suffix-cut.md`.
- Independent re-expression of the window clause of the CFT, following the induction structure of acow p. 252 (Duval–Mignosi–Restivo) with the step details made explicit, and Corollary 8.2.6 derived from the window clause. See `critical-factorisation-theorem.md`.

## Discrepancies recorded (observed)

1. Definition of central repetition (acow-ms p. 249): equality versus "at least" in the order. See above.
2. Window clause: acow-ms p. 252 gives max(1, p − 1) consecutive positions among the cuts 1..|w| − 1; appcw-ms p. 422 gives p consecutive positions and does not restrict the cut range. The acow form is the stronger and is the one proved and computationally corroborated here. Unknown: whether appcw's "position" admits the end cuts 0 and |w|. At cut 0 the minimal centred square has root length 1, so including it does not affect existence among interior cuts.
3. Applicability: appcw says "for each word w". For |w| ≤ 1 there is no interior cut, so the statement is vacuous or false depending on the cut range. acow requires |w| ≥ 2.

## Next actions (if value remains)

- Problem 8.2.4 (acow-ms p. 270): search central words for further tight cases of step (iii). The witness's tightness tally is a ready starting point.
- Duval's conjecture (Problem 8.2.13, acow-ms p. 271; the notes on p. 273 call it open). The literature after 2001 is not pinned here and its status is unknown in this repository.
- Left repetitions (§8.2.2, φ² bound, Theorem 8.2.13) and their analogue of the maximal-suffix construction: untouched.
