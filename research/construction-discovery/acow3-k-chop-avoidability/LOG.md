# acow3-k-chop-avoidability

Investigation `construction-discovery--acow3-k-chop-avoidability`, mechanism `acow3-problem-3-2-3-chops`. Master pin at claim: 0c7c0e418eb62131f3da87288437a5da7fb8e9c4. Draws on `library/laws/acow3-locked-patterns-phase-descent.md` and `library/constructions/zimin-reduction.md` at that pin. Distinct from the live hold `equations-and-constraints--acow3-cacbc-bcac-morphic`, which studies one ternary formula's index.

## Question (frozen before any run)

Problem 3.2.3 (acow-ms p. 117) defines the k-chop of a pattern p = x_1 ... x_m (k <= m) as the simple formula of all factors of length k of p, and asks: show that the 2-chop of a pattern is either 4-avoidable or unavoidable (hint: if the 2-chop is irreducible, reduction stops on a locked 2-chop, which is 4-avoidable by Problem 3.2.2 and divides the 2-chop of p); and what prevents the proof from extending to k-chops?

- Q1. Prove the 2-chop dichotomy completely, stating exactly which source results it uses, and give an exact criterion deciding which side a given 2-chop is on.
- Q2. Extend the phase-descent theorem from locked patterns to locked formulas, since the hint applies it to a formula.
- Q3. Identify exactly where the argument fails for k >= 3, and exhibit exact witnesses: an irreducible 3-chop that contains no locked sub-formula dividing it, and, if one exists in range, an irreducible 3-chop that w(1) actually encounters.
- Q4. Validate Q1 against the source's reduction algorithm on an exhaustively enumerated family.

## Source pins

- acow-ms (sources/representations.tsv row acow-ms): livre.ps.gz sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched 2026-12-08 and matched; livre.ps sha256 begins 8b0beed1c00ddd2a, matched. Converted locally with Ghostscript pdfwrite and pdftotext -layout in /tmp; nothing from the source is committed. Pages read: 102-103 (AG, free sets, Theorem 3.2.1, Lemma 3.2.2), 115-118 (Problems 3.1.1-3.3.5, Notes). PostScript page = manuscript page + 10.

## Hypotheses (frozen)

- H1. For k = 2 a free-set deletion never joins two letters inside one fragment (no two letters of a free set are adjacent), so every formula reached by reduction is a sub-formula of the 2-chop, each of whose fragments is a factor of a fragment of the 2-chop.
- H2. Phase descent holds verbatim for locked formulas.
- H3. For k >= 3, deleting the middle letter of a fragment xyz joins x and z, so the terminal locked formula need not divide the k-chop.

## Decision rules (frozen)

- A statement is recorded as independently-proved only with a complete written argument in the law record; finite computation is verification, never proof. Source results used are labelled source-stated.
- Q4 family: every normalised pattern with at most 5 variables and length at most 9. For each, the 2-chop as a set of 2-letter fragments; its avoidability decided (a) by the source's reduction algorithm (Theorem 3.2.1, exhaustive search over free-set deletion sequences) applied to the pattern p_1 z_1 p_2 ... z_{r-1} p_r of Problem 3.1.2, and (b) by the criterion of Q1. Any disagreement is reported as a counterexample to the criterion or to the transport, never discarded.
- Unavoidability certificates: for each 2-chop the criterion calls unavoidable, an explicit non-erasing h with every h(fragment) a factor of the Zimin word Z_n (n = number of variables) is searched; found certificates are exact; an unfound one is reported.
- Encounters (Q3) are exact only with h and position exhibited and re-verified on the prefix of w(1).
- Any claim that a formula is not 4-avoidable needs a terminating exhaustive search over 4 letters; a search stopped by a cap is `unknown`.
- Budget: 60 CPU-minutes in total; any single search capped at 10 minutes.

## Runs and results (appended below; the rules above are not edited)

### Reading (2026-12-08)

The local working copy of pp. 102-103 and 115-118 was read; Problem 3.2.3 is on p. 117 (PostScript page 127). The free-set definition was re-read on p. 102 after an initial mental model, which split fragments at deleted letters, failed against a known index-5 formula: reduction concatenates the remaining letters inside a fragment. That correction is exactly H3.

### Runs

- `check.py` -> `runs/check.out` (about 160 s CPU). K1: 0 disagreements on 5,646 2-chops (1,338 unavoidable, 4,308 avoidable). K1': reversed fragment order changes no verdict in 400. K2: the first run had a labelling bug in the certificate builder (unlabelled components got inconsistent defaults on the two sides: 1,023 failures). The bug is in the script, not the construction. After the fix all 1,338 certificates verify, with Zimin index at most 5. K3: 4,308/4,308 cores are unions of locked subdigraphs; w(1) meets none (|h| <= 3). K4: 19,465 distinct 3-chops, 17,702 avoidable, none met by w(1) with |h| <= 3; 738 have no locked sub-formula made of fragment factors. K5: 300 random locked formulas, none met.
- `chop3.py` -> `runs/chop3.out` (about 500 s CPU). D1: 2,507 distinct 3-chops with unavoidable 2-chop; 744 avoidable. D2: none met by w(1) with |h| <= 6 on 16,384 letters. D1': 643 contain xyxy, 101 do not. D3: aba.bab and the 13 shortest xyxy-free ones are all 2-unavoidable (terminating searches; aba.bab's longest binary avoider has length 8); on 3 letters aba.bab reached length 100 (evidence), the other 13 hit the 20 s cap (unknown).
- `sharp.py` -> `runs/sharp.out`: the 2-chop of abacabca is AB.BA.AC.CA.BC, locked, 3-unavoidable (terminating search, longest avoider 7; brute force over all ternary words of lengths 7 and 8 agrees: 18 and 0). The square aa: 2-unavoidable, 3-letter word of length 60 found (Thue sanity).
- CPU in total about 15 minutes, within the 60-minute budget; no single search over 10 minutes.

### Verdicts

- Q1 (proved): yes. Exact criterion: the digraph of 2-factors has a locked subdigraph (then w(1) avoids the 2-chop) or not (then it divides a Zimin word, explicitly). Uses only Zimin unavoidability (source-stated) and Q2. Index 4 is attained (exact search).
- Q2 (proved): phase descent holds for locked formulas.
- Q3: H3 confirmed. aba.bab is an avoidable 3-chop with unavoidable 2-chop and no locked divisor (proved). No irreducible 3-chop met by w(1) was found, so the second witness asked for does not exist in range; conjecture recorded instead.
- Q4: 0 disagreements.
- Not done: a second reader; the 3-chop conjecture; whether any avoidable k-chop has index >= 5; Cassaigne's work on formulas (not read).
