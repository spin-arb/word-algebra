# Certified free hulls and the rank chain — investigation log

Claim: `equations-and-constraints--certified-free-hulls` (mechanism `codes:certified-hull-rewriting-and-rank-chain`).
Append-only. Frozen sections are not edited after their freeze line; corrections are appended.

## 0. Frozen before substantive work (2026-12-06)

**Bounded question.** For a finite set X ⊆ A⁺, can the free hull, the ω-free hull, the
ζ-free hull (X and its reversal both ω-codes) and the right-unitary hull be computed by one explicit,
length-decreasing rewriting whose every step carries a checkable certificate, so that the output
is *proved* to be the base of the hull by a checker that does not trust the search? What orders
the ranks r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X) of acow Problem 6.2.5, which strict patterns occur and with
what minimal witnesses, and how do the hulls relate to the existing conjugacy-equation and
Fine–Wilf records?

**Source pins** (bytes verified by sha256 against `sources/representations.tsv` on 2026-12-06;
converted locally with Ghostscript `ps2pdf` + `pdftotext`; no source text committed).
- `cow / cow-ch1-ms` (sha256 8b0490eb…), manuscript pp. 4–7: ch. 1 §1.2, Prop. 1.2.1, Example 1.2.2,
  Prop. 1.2.3 (stability characterisation), Cor. 1.2.4, Theorem 1.2.5 (defect), Cor. 1.2.6;
  p. 8 remark after Prop. 1.3.4 (xz = zy implies x, y, z ∈ {u, v}*).
- `acow / acow-ms` (gzip sha256 24d07369…), chapter 6 "Codes", manuscript pp. 174–186 by the
  manuscript's running heads (chapter starts manuscript p. 173 per `sources/navigation.tsv`):
  §6.1.1 Prop. 6.1.3, 6.1.4, 6.1.6, Cor. 6.1.7; §6.1.2 ω-codes, Prop. 6.1.9–6.1.12; §6.2 Theorem 6.2.1,
  Prop. 6.2.2, 6.2.3, Theorem 6.2.4, Cor. 6.2.5–6.2.7, Example 6.2.8, §6.2.4 composition, Prop. 6.2.10,
  6.2.11; §6.3 Prop. 6.3.1, Theorems 6.3.2, 6.3.4, Examples 6.3.3, 6.3.5; Problems 6.2.1–6.2.5,
  6.2.10, 6.3.2 (problem pages ≈ manuscript pp. 197–200). Printed pages: unknown.

**Hypotheses to test (not assumed).**
- H1 (rewriting). Repeatedly replacing x by w where x = y w is the first divergence of a witnessed
  ambiguity (finite for free; finite or infinite for ω; mirrored as well for ζ; mere prefix
  relation for right-unitary) terminates and outputs exactly the hull base.
- H2 (certificate). The output can be verified by: (i) each step's stability/unitarity premises
  exhibited as explicit factorisations over the previous set, (ii) an independent code / ω-code /
  prefix test of the output, (iii) explicit factorisations of X over the output.
- H3 (rank chain). r ≤ r_u ≤ r_ω ≤ r_f ≤ Card(X), with a proof via nested hulls and
  First-surjectivity; every strict pattern compatible with stated constraints is realised.
- H4 (two words). On {x, y} the rewriting is the subtractive Euclidean algorithm on exponents.

**Decision and accuracy rules.**
- A general statement is `independently-proved` only with a written proof here or in the
  record; finite checks are `computational-evidence` with their exact domain stated.
- Every hull computed by rewriting is cross-checked, on the exhaustive domain D below, against a
  brute-force oracle that does not use rewriting: enumerate candidate bases W ⊆ Fact⁺(X) with
  Card(W) ≤ Card(X), X ⊆ W*, of the required type (code / ω-code / ζ-code / prefix code), and select
  the unique candidate whose monoid is contained in every other candidate's. Any mismatch is a
  recorded failure, not silently fixed.
- Code tests: two implementations (dangling-suffix graph; classical Sardinas–Patterson sets
  U_n) must agree on D. ω-code test (graph: no reachable ε and no reachable cycle) is cross-checked
  against a bounded decoding-delay enumeration.
- Domain D (frozen): alphabet {a, b}; all sets X of 1..4 nonempty words of length ≤ 3 (and a
  second pass with Card ≤ 3, length ≤ 4); three-letter alphabet, Card ≤ 3, length ≤ 2.
- Budget: about 4 hours of agent time; Python standard library only; single-core runs ≤ 15 min each.

**Stop test.** Stop when H1–H4 are each proved, refuted with a counterexample, or recorded as
open with the exact gap; then integrate records and a delta.

--- frozen 2026-12-06 ---

## 1. Attempt 1 — rewriting with certificates (2026-12-06)

Implementation `hulls.py` (standard library). One rewriting step for each hull type:
- free: a shortest finite double factorisation x·v = y·(wv) with x = y w (dangling-suffix graph with
  sides, breadth-first); replace x by w.
- ω: as free while S is not a code; otherwise a lasso in the same graph gives
  x·(stem cyc^ω) = y·(stem′ cyc′^ω); replace x by w.
- ζ: as ω; if S is an ω-code but rev S is not, the mirrored step on rev S, i.e. x = w y.
- ru: any pair x = y w in S; replace x by w.
`check_certificate` re-verifies every step by explicit concatenation over the current set (the
infinite case by equality of ultimately periodic words on max(stem) + lcm(cycle) letters), tests the
output with the classical Sardinas–Patterson sets (codes) and an SP-set ω-test written separately
from the graph code, and factorises X uniquely over the output.

Source examples reproduced: acow Ex. 6.1.1 {a,ab,ba} → {a,b}; Ex. 6.1.2 {a,ab,bb} free hull itself,
ω-hull {a,b}; Ex. 6.3.3 {ab,ababbb,bab} ζ-code, {ab,ababbb,bbbb} ζ- and ω-hull {ab,bb}; Ex. 6.3.5
{a,ab,bbab,bbbb} ζ-hull {a,b}; Ex. 6.2.8 {a,abc,abcbc} is an ω-code (the text layer drops the letter
c in this manuscript conversion; the set was read from the rendered page, manuscript p. 182).

## 2. Frozen-domain verification (`verify_all.py`, output `results.txt`)

6293 sets (D exactly as frozen). ALL CHECKS PASSED: graph vs SP code tests agree; graph vs SP-set
ω-tests agree; delay-2 spot check on non-ω codes; for all four modes certificate valid and equal to
the brute-force oracle; chain r ≤ r_u ≤ r_ω ≤ r_f ≤ Card and r_ζ ≤ r_ω; First_Y(X) = Y for free, ω, ζ,
Last_Y(X) = Y for ζ, Alph_Y(X) = Y for ru; defect inequalities of Thms 6.2.1, 6.2.4, 6.3.2, 6.3.4
(10 cases of 6.3.4 in D) and Prop. 6.2.3; random witness order gives the same free hull (1455 non-codes).
Observed: First_Y(X) ≠ Y for the ru hull in 1211 sets (shortest {a, ab}); Prop. 6.2.3 strict in
148 of 1455 non-codes.

## 3. Rank-chain strictness (`search_chain*.py`, `explore.py`)

- Proved (record): r = 1 forces all ranks 1, so a fully strict chain needs Card(X) ≥ 6.
- `search_chain.py 4`: 276 binary codes of 5 words (length ≤ 4) with (2,3,4,5,5).
- `search_chain6.py`: 448 binary 6-sets (length ≤ 4) with the strict chain (2,3,4,5,6); minimum
  total length 17.
- `search_chain6_exact.py 16`: all 120 039 binary 6-sets of total length ≤ 16 (any word lengths):
  no strict chain. `... 17`: 415 431 sets, exactly 4 strict chains (two letter-swap pairs):
  {a,aa,aba,abb,baba,babb}, {a,aa,aba,abb,bbba,bbbb} and their a↔b images.
- `explore.py` (output `explore.txt`): E1 Prop. 6.2.3 strict, shortest {a,ab,ba,bb} (r_f 2, c 3);
  E2 two powers z^m, z^n: steps = subtractive Euclid steps, hull {z^gcd} (m,n ≤ 12, 3 roots), and every
  non-code pair over {a,b}^{≤4} has hull a common root; E3 510 conjugacy triples
  (uv, vu, (uv)^k u), uv ≠ vu: free hull exactly {u, v}; E4 Problem 6.3.2(b) {a,aa,aaa}; (a) has no
  witness with Card ≤ 4 and length ≤ 3 (needs Card ≥ 4; {a,aa,aaa,aaaa} is a trivial one);
  E4b shortest code with neither X nor X̃ an ω-code: {aa,ab,bb,aab} (Lg 9, ζ-hull {a,b}; Lg 9 is the
  binary minimum since every Card-4 binary set of Lg ≤ 8 has words of length ≤ 4); E5 Problem 6.2.4(c):
  {a,ab} → {a,b}; E6 r_ζ and r_u incomparable: {a,ba,bb} (2 < 3), {a,ab,abb} (3 > 2); E7 additivity
  over disjoint alphabets, 126 unions, 0 failures.

Verdicts: H1 proved (record), H2 proved (record) and exercised on D; H3 proved, with the Card ≥ 6
bound and exact binary minimum 17; H4 proved.
