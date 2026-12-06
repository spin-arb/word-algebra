# Investigation: the free hull, made constructive

Claim: `equations-and-constraints--defect-theorem-free-hull` (mechanism `cow:ch1:defect-theorem-free-hull`).
Draws on: `library/laws/conjugacy-equation.md` (two-element case). Append-only log.

## Frozen before work (2026-12-06)

**Question.** Both founding statements of the defect theorem define the free hull of a finite set
X ⊆ A⁺ non-constructively, as the intersection of all free submonoids containing X (cow manuscript
p. 6, before Theorem 1.2.5; acow manuscript §6.2.1). Can the hull be computed by an explicit,
certificate-producing procedure; what normal form does it give X; how does it move along
morphisms; and how sharp is the dependency-graph bound of acow Proposition 6.2.3?

**Sources.**
- `cow-ch1-ms` (sources/representations.tsv), SHA-256 8b0490eb…4cb076, re-verified on retrieval
  2026-12-06. Strings extracted locally from the PostScript (no Ghostscript available); not committed.
  Used: manuscript pp. 4–7 (Prop 1.2.1, Example 1.2.2, Prop 1.2.3 stability, Cor 1.2.4, free hull
  definition, Theorem 1.2.5 and proof, Cor 1.2.6), p. 14 (Problems 1.2.2, 1.2.4), p. 16 notes.
- `acow-ms`, gzip SHA-256 24d07369…abd8e, re-verified 2026-12-06, same extraction. Used: §6.2
  (manuscript pp. 179–183: Theorem 6.2.1, Prop 6.2.2 First_Y(X) = Y, dependency graph G_X and
  Prop 6.2.3, Example 6.1.1 continued, §6.2.4 composition of codes, Prop 6.2.10, Prop 6.2.11) and
  the opening of §6.3 (read only to check that no hull algorithm is given there; none seen in the
  pages read). Printed-page correspondence: unknown.

**Already in the sources (not claimed here).** Defect bound; First_Y(X) = Y; the bound
Card Y ≤ c(X) ≤ Card X − 1 via G_X; X = Y ∘ Z when Alph_Y(X) = Y (Prop 6.2.11); inverse images of
free submonoids are free (cow Problem 1.2.4, posed as an exercise).

**Hypotheses (written before the first run of check.py).**
- H1 *Flattening.* Repeatedly replacing y' = yw (y, y' ∈ Y, w ≠ 1, wY* ∩ Y* ≠ ∅) by w terminates
  after at most Lg(X) − Card Alph(X) steps in a code Y with Y* = free hull of X, independent of
  choices; every step is justified by stability (cow Prop 1.2.3) and carries a finite relation as
  certificate.
- H2 *Decision with witness.* X is a code iff no such (y, y', w) exists; wY* ∩ Y* ≠ ∅ is decidable by
  a finite search over suffixes, which returns an explicit relation.
- H3 *Hull factorisation.* Every finite X ⊆ A⁺ factors as X = Y ∘ Z with Y a code and Z ⊆ B⁺
  hull-full (free hull of Z is B*), uniquely up to renaming of B; conversely Y ∘ Z with Y a code and
  Z hull-full always has hull base Y. A hull-full code is an alphabet.
- H4 *Transport.* For every morphism θ: H(θX) = H(θ(H(X))); for injective θ: H(θX) = θ(H(X)); a
  non-injective counterexample to the second.
- H5 *Sharpness of 6.2.3.* There exist X with Card Y < c(X). Open whether c(G_Y) is monotone along
  flattening (test, then prove or refute).
- H6 *Rank r(X) = Card(base of hull).* Subadditive on unions; neither monotone nor submodular
  (expect counterexamples).

**Accuracy and proof obligations.** Every general claim gets a written proof; exhaustive checks
corroborate only. The algorithm's output is compared against a brute-force hull computed
independently (smallest code-generated submonoid found by search over candidate codes made of
factors of X), so the check does not reuse the algorithm's own logic.

**Budget.** One session (≤ 2 h). Exhaustive: all sets of 1–3 nonempty words of length ≤ 4 over
{a, b}; 4-word sets of length ≤ 3 over {a, b}; 2 000 random sets over {a, b, c}; 300 random
morphisms. No further source search.

## Log
- 2026-12-06. Read cow-ch1-ms pp. 4–7, 14, 16 and acow-ms §6.2 (pp. 179–183) and the opening of
  §6.3. acow Prop 6.2.3 already contains the dependency-graph bound, and Prop 6.2.11 the
  composition form X = Y ∘ Z. Neither is claimed here. H5's question narrowed to sharpness and
  behaviour along flattening.
- hull.py / check.py, first run: crashed in the H3-converse sampler (sample larger than
  population for a one-letter B). Script defect only; fixed by capping the sample size. No
  hypothesis changed.
- Second run: H1–H5 pass on the full frozen range. H5: 148 strict sets, minimal {a, ab, ba, bb};
  c(G) never increased along a step. That was then proved (library law, "Monotonicity along
  flattening"). Strict sets appear only from Card 4; proved for Card ≤ 3 (r = 1 iff c = 1).
- Added H7 (conjugacy hull), drawing on library/laws/conjugacy-equation.md. Its frozen expectation
  for the commuting case, "primitive root of x", **failed** (24 failures, e.g. u = v = aa, where
  the hull of {aaaa, aa} is {aa}). The corrected statement, base t^gcd(i,j), was proved and then
  checked. The original expectation and its failure are kept here.
- H6: the frozen random range (3 000 pairs of ≤ 3 words of length ≤ 3) found no submodularity
  failure. The explicit witness I = {aa, ab, ba, bb}, X₁ = I + a, X₂ = I + b was constructed by
  hand and added as a check. The random range was too small to see it.
- Recorded run (`python3 -I check.py`, standard library only, ~10 s): `ALL CHECKS PASS`; output in
  results.txt.
- Results: library/constructions/free-hull.md and library/laws/defect-theorem-graph-bound.md.
  Every general claim has a written proof.

## Not done, possible next steps

- ω-free and ζ-free hulls (acow §6.2.2, §6.3) are not computed. A flattening variant would need
  infinite-word completions, i.e. Büchi-style reachability over the same suffix states.
- Complexity: the step bound is linear in Lg(X), but each step reruns a search over pairs.
  Incremental reuse of the search states and a worst-case family are open.
- Whether c(G_{Y_k}) can stay strictly above r until the last step, and how many steps, is unknown.
- Hull factorisation for the free group (Nielsen reduction is the group analogue of flattening):
  not attempted.
