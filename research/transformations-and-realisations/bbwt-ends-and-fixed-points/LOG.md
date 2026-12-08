# Investigation log: bbwt-ends-and-fixed-points

Claim `transformations-and-realisations--bbwt-ends-and-fixed-points`, mechanism `bbwt-last-letter-end-runs-fixed-points`, run 20261208T105833Z-4d8db8 (launch preference: transformations and realisations, following #136). Append-only.

## 2026-12-08 — question, pins, budget, rules

**Why this.** #136 (merge 25109efc) recorded the bijective BWT (library/constructions/bijective-bwt.md, library/laws/bijective-bwt-peeling-and-orbits.md) and left three open items in its Open section: a last-letter law dual to P2; the b-side of the end-run equality P6 (observed n <= 16, check.out C11 there); and the binary fixed points with three or more minority letters. `frontier.py evidence` and the brief show no live hold on them.

**Question.** Is there a last-letter law dual to P2? Is the end-run equality of binary fixed points true in general, and does it extend to larger alphabets? Which binary fixed points with exactly three (and four) occurrences of one letter exist?

**Sources.** No new trilogy reading: the objects are those of #136, whose pins stand (appcw manuscript pp. 13-15, 94-95; acow pp. 331-336). Code reused read-only from ../bijective-bwt-lyndon-composition/bbwt.py at 25109efc. External context, not checked beyond its abstract as returned by one web search on 2026-12-08: S. Mantaci, A. Restivo, G. Rosone, F. Russo, M. Sciortino, On fixed points of the Burrows-Wheeler transform, Fundam. Inform. (2017), which gives explicit binary fixed points of the ordinary BWT with at most four b's or four a's. That search found no study of fixed points of the bijective BWT; literature status of everything here is unknown.

**Budget.** One session, about two hours of agent time; each committed script under five minutes.

**Accuracy rule (frozen).** Paraphrase only. Each assertion carries one standing: independently-proved (argument written in the library record), computer-assisted proof (a proved structural theorem plus an exact finite computation whose script and output are committed), computational-evidence, or unknown. A finite check never upgrades a general statement.

**Check ranges (frozen before the committed runs).** General laws: all words over q letters of length n for (q, n) in {(2, <= 14), (3, <= 9), (4, <= 7)} (the #136 ranges). Rank laws: all binary words n <= 14. Cone computation: r = 1..4 b's and r = 1..4 a's, every weak order, 25 random verification points per cone (seed 1, parameters <= 9). Brute-force fixed points with exactly r occurrences of the letter: r = 3, n <= 40; r = 4, n <= 28, both letters. Honest note: exploratory runs in a scratch directory (r = 3 b's to n = 36; r <= 3 cones) preceded this freeze and suggested the families; the committed scripts re-run everything from scratch.

## 2026-12-08 — runs

- `python3 check.py > check.out` (about 20 s): E1-E9, 0 failures apart from the E3x observation, whose single failure is the counterexample E4.
- `python3 families.py > families.out` (under 1 s): exact cone solutions for r = 1..4 on both sides; free parameters enumerated up to 60.

## Results (see findings.tsv; proofs in library/laws/bbwt-ends-and-fixed-points.md)

1. Greatest-letter law Q1: the predecessor of the omega-greatest row cannot be z unless the row is the factor z itself, because z x > x for every x != z^omega. With P1 this gives trail_z(BBWT w) = lead_z(w). Binary corollary: BBWT exchanges first and last letters.
2. The open b-side of P6 is proved; the end-run equality fails for a middle letter (bbabcbbab).
3. Block coding turns binary BBWT into a counting formula in the run lengths (R1, R2). It is affine on weak-order cones, so fixed points with r minority letters are finitely many arithmetic pieces. r = 3 is classified exactly (four families per side), and r = 4 is enumerated (21/22 pieces).

## Open (handoff, not claimed)

- Dimension <= 1 of every piece for all r; growth of the number of nonempty cones.
- The last letter over three or more letters when w starts with a middle letter.
- Comparison with the ordinary-BWT fixed points of Mantaci et al. (2017).
