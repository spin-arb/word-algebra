# Investigation log: three-period Fine–Wilf

Claim: factorisation-and-periodicity--three-period-fine-wilf (mechanism `acow:ch8:three-periods`). Append-only.

## Source pins

- `acow-ms` (sources/representations.tsv): `livre.ps.gz` sha256 `24d07369…d8e`, decompressed `livre.ps` sha256 `8b0beed1…218`, both re-verified 2026-12-05 on download. Rendered with Ghostscript; manuscript page = PostScript page − 10 in chapter 8 (navigation.tsv row `acow-8`: ms 237 = ps 247; confirmed visually on ps 249 = ms 239 and ps 279 = ms 269).
- Range read: §8.1.1–8.1.2 (Lemmas 8.1.1–8.1.3, Thm 8.1.4, Rem 8.1.5, definitions of O, R, S, m, M, h, Ex 8.1.6) ms pp. 238–240; f, Thm 8.1.7, Rem 8.1.8 and its proof ms p. 241; Rem 8.1.9, Ex 8.1.10 ms p. 242; Problems 8.1.1–8.1.4 ms p. 269, 8.1.8 ms p. 270; Notes ms p. 272 (Thm 8.1.7 attributed to Castelli et al. 1999, which also solves Probl 8.1.8; extension to more periods attributed to Justin 2000). Printed-edition page and numbering correspondence: unknown.
- Only the manuscript is consulted; Castelli et al. 1999 and Justin 2000 are not read (standing of anything attributed to them: unknown beyond the Notes' attribution).

## Source content (paraphrase, located)

- Ordered triple p = (p1 ≤ p2 ≤ p3) of non-negative integers; O sorts; R(p) = (p1, p2−p1, p3−p1) if p1 ≠ 0, (0, p2, p3−p2) if p1 = 0; S = O∘R; p^(k+1) = S(p^(k)); |p| = sum; m(p) = min{k : p1^(k) = 0}; h(p) = |p^(m(p))| (ms p. 240).
- f(p) = ½[p1+p2+p3 − 2 gcd(p) + h(p)] (ms p. 241).
- Thm 8.1.7: w with periods p1 ≤ p2 ≤ p3 and |w| ≥ f(p) has period gcd(p). Proof by induction on n = p1(p1+p2+p3): w = uv, |u| = p1; Lemma 8.1.1 gives v periods p2−p1, p3−p1; f(p) − p1 = f(p1, p2−p1, p3−p1); induction; then Lemma 8.1.3 (w period q, factor v with |v| ≥ q and period r | q ⇒ w period r) lifts gcd to w.
- Ex 8.1.10: abacabaabacaba, length 14, periods 7, 11, 13, f(7,11,13) = 15.
- Probl 8.1.8 (**): good triple: h = gcd = 1. "Prove that there exists a word w of length ½(p1+p2+p3−3) = f−1 over an alphabet of 3 letters that has period p1, p2 and p3." As printed it does not say "and not period 1"; the intended (tightness) reading is assumed below and the literal reading is trivial (a^n).

## Frozen decision rules (set before any measured comparison)

Definitions for computation: positions 0..n−1, edges i ~ i+p for each positive p in the triple with i+p < n; w has all three periods iff constant on components. Classes lie inside residues mod d = gcd, so some word with the periods lacks period d iff #components > min(n, d). Two conventions: *strict* (each period ≤ |w|, Probl 8.1.1's "period p ≤ n") and *vacuous* (a period ≥ |w| holds vacuously). N(p) = largest failing n (0 if none), searched over 1 ≤ n ≤ p1+p2+p3+2.

- R1 (theorem): all ordered triples 0 ≤ p1 ≤ p2 ≤ p3 ≤ B, p2 ≥ 1, B = 40. Check 2f integer-even; N_strict ≤ f−1 and N_vacuous ≤ f−1. Any violation is a counterexample to Thm 8.1.7 as transcribed (then re-read the definition of h before asserting).
- R2 (tightness): list triples with N_strict = f−1. Every good triple with p1 ≥ 1 must be tight for Probl 8.1.8's intended reading; any exception is reported as a counterexample. Characterise the tight set empirically only as conjecture.
- R3 (proof audit): the step "By Lemma 8.1.3" needs |v| ≥ p1, i.e. |w| ≥ 2p1. Record every triple (p1 ≥ 1, in range) with f(p) < 2p1, and supply a proof that closes the gap (computation alone does not count as proof).
- R4 (Ex 8.1.10, Probl 8.1.8): verify the example mechanically; for each good triple ≤ B report the component count at length f−1 and produce an explicit witness word.
- Budget: B = 40 exhaustive; this session's wall clock (≈2 h custody bound); no external literature beyond the pinned manuscript.

## Results (2026-12-05, after the rules above were frozen)

Reproduce: `python3 three_periods.py 40 > table-B40.tsv` (12 300 triples, ≈16 s); `python3 inverse_construction.py 40 > inverse-B40.tsv`.

- R1: 0 violations. For every ordered triple with entries ≤ 40, 2f is even and the largest failing length is ≤ f − 1 under both the source (strict) and the weak-period convention. The two conventions give different thresholds for 3 405 triples.
- R3: f < 2p1 (with p1 ≥ 1) exactly for the 40 triples (a, a, a); everywhere else f ≥ 2p1. Also f ≥ p3 whenever p2 ≥ 1, with no exception in range. Proofs of both (including the repair of the Lemma 8.1.3 step) are in library/laws/fine-wilf-three-periods.md, assertions 3–4. The gap is real in the source proof but harmless: it only arises when the conclusion is the hypothesis.
- R2: 483 good triples with p1 ≥ 1. The 39 with p1 = 1 are (1, k, k) and are never tight (period 1 is present). Of the 443 with p1 ≥ 2 (all with p1 < p2 < p3), the 218 with p3 ≤ p1 + p2 − 3 are tight in the source sense. The 225 with p3 = p1 + p2 − 1 have f = p3, so no word of length f − 1 has period p3 in the source sense (ms p. 238 requires p ≤ |w|). **Problem 8.1.8 as printed fails for them; smallest (2, 3, 4).** All 443 are tight with weak periods. No good triple has p3 = p1 + p2 − 2 or p3 ≥ p1 + p2 (proved: parity and f ≥ p3).
- R4: Example 8.1.10 verified: abacabaabacaba has length 14, periods 7, 11, 13 and lacks period 1; f(7, 11, 13) = 15 and h = gcd = 1, as stated. The inverse construction (the induction of Thm 8.1.7 run backwards, starting from the empty word at (1, 1, 1)) produced it exactly, via aba (2,3,4) and abacaba (4,6,7). For all 443 good triples with p1 ≥ 2 it gives a word of length f − 1 with weak periods p1, p2, p3 and without period 1 (0 failures). It uses 3 letters with 3 coincidence classes in the 218 non-degenerate cases, so the word is unique up to renaming among 3-letter words in that range. In the 225 degenerate cases it uses 2 letters with 2 classes.
- Not done (scoped out by budget): weak-convention proof of Thm 8.1.7, a formula for the threshold of non-good triples, a proof that the class count is always 3, more than three periods (Justin 2000), and reading Castelli et al. 1999.
