# Lothaire II chapter 9: centralizers of noncommutative series and polynomials

Claim `algebra-and-congruences--acow9-centralizers` (claude-code), opened 7 December 2026 under the 7 December campaign leads (docs/campaigns/2026-12-07.md, lead 2: the empty chapters of Lothaire II). Append-only.

## Source pin

- acow / acow-ms: `livre.ps.gz`, sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e` (matches sources/representations.tsv), retrieved over plain HTTP into the ignored `sources/cache/` on 7 December 2026.
- Chapter 9 occupies manuscript pp. 275-290 (PostScript page ordinals 285-300, sources/navigation.tsv). Converted locally with Ghostscript to a working PDF and text; neither is committed.
- Every locator below is a manuscript page and the numbered item as printed in the manuscript. Printed-edition pages are unknown and not claimed.

## Frozen reading rule (set before reading, 7 December 2026)

- **Range:** the whole chapter, pp. 275-290, including the appendix §9.7 and the Notes.
- **Completeness:** every numbered theorem, lemma and corollary (9.1.1-9.1.3, 9.2.1-9.2.2, 9.3.1-9.3.2, 9.4.1, 9.5.1-9.5.2, 9.6.1-9.6.3, 9.7.1-9.7.4) and the one worked example (Bergman's three polynomials, §9.6) is listed in `items.tsv` with its page, its hypotheses and where this investigation records it. An item may be recorded as "stated only" with its dependencies; it may not be silently omitted.
- **Accuracy:** statements are re-expressed in my own words and notation; no sentence of the manuscript is transcribed. A hypothesis I cannot locate is `unknown`. A statement whose proof I do not re-derive keeps standing `source-stated`.
- **Budget:** one working session (this lease, ≤ 6 hours), four library records, one executable check file; finite checks bounded by the parameters frozen in `check.py` before the first run.

## Frozen verification rule (set before writing the checks)

Executable checks are computational evidence over the field k = F_P, P = 2^31 − 1 (a field, so every theorem of the chapter applies to it; nothing is claimed over other fields from these runs). A check passes only if every instance in its frozen family passes; any failure is recorded, not discarded. Each check states which statement it exercises and that it is a finite verification, not a proof. Random families use the fixed seed in `check.py`.

Checks planned (V1-V6):

1. **V1 Euclidean division (Thm 9.2.1):** a = w·F(s), b = w·G(s) for random w, s and one-variable polynomials F, G (so a·G(s) = b·F(s), the hypothesis). Run the leader-based division; assert at every step that the leader of b is a prefix of the leader of the current dividend, and finally a = bq + r with deg r < deg b. Plus a hypothesis-necessity example.
2. **V2 ω-mediant lemma (claim in the proof of Thm 9.4.1):** exhaustively over nonempty words u, v on {a, b} up to a frozen length, (uv)^ω lies weakly between u^ω and v^ω, strictly unless u^ω = v^ω.
3. **V3 ω-maximal homomorphism (Thm 9.4.1):** for random finite generating sets Y, the projection f onto the powers of the ω-maximal root is multiplicative on all products of generator monomials up to a frozen length, and nontrivial.
4. **V4 Centralizers (Cor 9.1.3, Lemma 9.5.2, Thm 9.5.1):** for frozen and random p, compute Z_{≤D} = {r : deg r ≤ D, pr = rp} exactly by linear algebra; check commutativity, that the degrees attained form d·ℕ ∩ [0, D], that dim Z_{≤D} = ⌊D/d⌋ + 1 and that the powers of one element of degree d span Z_{≤D}. For a word w = ρ^n, d = |ρ|.
5. **V5 Two-generator freeness (Thm 9.6.1, Cor 9.6.2):** for pairs (P, Q) without constant term, the evaluations of all words in two letters up to a frozen length are linearly independent unless PQ = QP.
6. **V6 Bergman's example and Kolotov's argument (§9.6, Thm 9.6.3):** the relation fg = gh, the division f = g z + xy, and the factorisations used in the anti-ideal step.

## Attempts

(appended below as they happen)

### Attempt 1 (7 December 2026): read, implement, check

- Read pp. 275-290 in full under the frozen rule; all 17 numbered items (9.7.4 with parts a-e) plus the example, the definition and the Notes are inventoried in `items.tsv` with their records.
- Implemented `ncalg.py` (polynomials over F_P; leader division; ω comparison and the ω-maximal root; centralizers up to degree D by exact nullspace) and `check.py` with the V1-V6 families frozen above. The only change after the first draft and before the recorded run replaced the V3b control: the drafted fixed example (root x for Y = {xy + y, x}) turned out to be multiplicative, so the control became a seeded random search over non-maximal roots, reporting how often multiplicativity fails. No check was relaxed.
- Result: all checks pass (results.txt). V3b finds failures for 85 of 355 non-maximal roots, so ω-maximality is doing work.
- Independently proved and recorded: the degree law (from 9.5.1 and top-part multiplicativity) and an elementary words-only proof that the centralizer of a word w is k[ρ(w)]; the ω-mediant formulation of the lemma in 9.4.1; necessity of the common-multiple hypothesis in 9.2.1.
- Proofs of 9.3.1, 9.7.3, 9.7.4 are recorded as outlines with source standing; not re-derived.
- Second reader: none. Printed locators: unknown.
