# Investigation log: bijective-bwt-lyndon-composition

Claim `transformations-and-realisations--bijective-bwt-lyndon-composition`, mechanism `bijective-bwt-gil-scott`, run 20261208T101643Z-049552 (launch preference: the Burrows-Wheeler transform and related bijections). Append-only.

## 2026-12-08 — question, pins, budget, rules

**Why this.** Coverage: every unobstructed row of frontier/surface.tsv in this programme has had a first pass (cow-4 is obstructed, no free copy), so deepening is admissible. `frontier.py evidence` for "bijective", "Burrows", "Gessel-Reutenauer", "Lyndon factorisation" found no record of the bijective BWT. The trilogy contains all of its parts but never assembles them: appcw Problem 1.8.3 (manuscript pp. 94-95) asks to show the BWT T is a bijection, which is false (already recorded: research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv row 8, T(ab) = T(ba)); appcw sec. 1.2.5 (pp. 13-15) gives Lyndon factorisation in linear time; acow secs. 11.5-11.6 (pp. 331-336) give the Gessel normalisation and Theorem 11.6.1, already identified with the eBWT FL-map in library/constructions/gessel-normalisation.md (G4).

**Question.** Construct the bijective BWT (Gil-Scott) from those parts, with inverse; relate it exactly to T of Problem 1.8.3 and to the Gessel normalisation; and establish what can be proved about BBWT as a permutation of A^n: extremal-letter peeling, first letter, fixed points, orbits, symmetries.

**Source pins.** `appcw` / `appcw-ms` (mainappcow.ps.gz sha256 a9303114c7ce5dd810d7d0af8c039856d4ba6ed63d037e1e629f57b010f10825, re-downloaded and hash-matched 2026-12-08); `acow` / `acow-ms` (livre.ps.gz sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-downloaded and hash-matched 2026-12-08). Text extracted locally with Ghostscript `txtwrite`; not committed. Manuscript page numbers only; printed locators unknown. Pages read: appcw pp. 13-15 (PS ordinals 25-27), 94-96 (106-108; Problem 1.8.3 and the Notes' remark naming it the Burrows-Wheeler transformation, p. 99 = ordinal 111); acow p. 333 (ordinal 343, order (11.5.1), Lemma 11.5.4, Prop. 11.5.5). External, not part of the trilogy and not checked here beyond their definitions: J. Y. Gil and D. A. Scott, A bijective string sorting transform (2012, arXiv:1201.3077); M. Kufleitner, On bijective variants of the Burrows-Wheeler transform (arXiv:0908.0239); E. Biagi, D. Cenzato, Zs. Lipták, G. Romana, On the number of equal-letter runs of the bijective Burrows-Wheeler transform, Theor. Comput. Sci. 1027 (2025) 115004; S. Mantaci, A. Restivo, G. Rosone, F. Russo, M. Sciortino, On fixed points of the Burrows-Wheeler transform, Fundam. Inform. (2017).

**Budget.** One session, about three hours of agent time; scripts under a minute each.

**Accuracy rule (frozen).** Paraphrase only. Each assertion carries one standing: source-stated (page), independently-proved (argument written in the library record), computational-evidence (committed script and output), or unknown. A finite check never upgrades a general statement. Literature status of anything not found in a source is `unknown`.

**Check ranges (frozen before the committed runs).** All words over q letters of length n for (q, n) in {(2, <= 14), (3, <= 9), (4, <= 7)} for the general laws; one-/two-occurrence binary families to n = 59/60; fixed-point families to m = 79; census binary n <= 16, ternary n <= 9. Honest note: exploratory runs in a scratch directory (binary n <= 16, ternary n <= 9) preceded this freeze and suggested C3, C5, C9 and C10; the committed scripts re-run everything from scratch.

## 2026-12-08 — runs

- `python3 check.py > check.out` (16 s): C0-C11, 0 failures over 84,136 words for the general laws.
- `python3 census.py > census.out` (5 s): fixed-point counts, orbit lengths, BBWT(w) = rev(w) counts, symmetry failures with smallest witnesses, run-count comparisons.

## Results (see findings.tsv; proofs in the library records)

1. BBWT = eBWT of the Lyndon factors; inverse by cycles of the standard permutation. Bijection A^n -> A^n preserving Parikh vectors; Lyndon type of w = cycle type of std(BBWT w).
2. std(BBWT w) = r o sigma(w) o r, sigma the Gessel normalisation (acow 11.5), r(i) = n+1-i. So BBWT is Gessel's bijection of acow Theorem 11.6.1 recoded as a word; Theorem 11.6.1 proves BBWT bijective.
3. Problem 1.8.3 repaired: T(w) = BBWT(min conjugate of w) for every nonempty w (imprimitive included). T factors as conjugacy-class canonisation followed by the bijection.
4. Peeling: BBWT(u a^k) = a^k BBWT(u) (a least letter, u not ending in a); BBWT(z^k u) = BBWT(u) z^k (z greatest letter, u not starting with z). First-letter law: BBWT(w) starts with the last letter of w.
5. Binary closed forms: BBWT(a^i b a^j) = a^j b a^i; BBWT(a^i b a^j b a^k) = a^k b a^g b a^f with (g, f) = (i-j-1, 2j+1) if i > j, (j-i, 2i) if i <= j; dual for two a's.
6. Fixed points: every fixed point has w_1 = w_n; binary fixed points with one minority letter are exactly a^i b a^i; with two, exactly b a^m b and a^{2t+1} b a^t b a^{2t+1} (and duals). Three minority letters: b a^m b a^{2m} b appears (n <= 35), other sporadic ones; no classification.
7. No symmetry: BBWT and its inverse commute (or anti-commute) with none of reversal, complement, reverse-complement; smallest witnesses n = 4-6.
8. Census: fixed points binary n = 1..16: 2,2,4,4,6,6,6,6,12,10,13,7,9,19,16,10; longest orbit grows to 2,966 (binary n = 15). Max ratio r(BBWT w)/r(BBWT rev w) reaches 4 at n = 13 (babaababaabaa), consistent with (not a check of) the external Theta(log n) family.

## Open (handoff, not claimed)

- Classify binary fixed points with three or more minority letters; is the end-run equality (C11) true in general? (a-side proved; b-side observed n <= 16.)
- Orbit structure of BBWT on a Parikh class: growth of the longest orbit; does the order of the permutation have structure?
- Last letter of BBWT(w): is there a law dual to C8?
