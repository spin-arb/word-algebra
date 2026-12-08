# Lothaire II Problem 4.5.3: weakly permutable but not permutable

Investigation `algebra-and-congruences--acow4-weakly-permutable` (claude-code, session cbc88bbd7000), opened 8 December 2026, run 20261208T105833Z-4d8db8. Append-only.

Draws on (owns nothing there): research/algebra-and-congruences/acow4-semigroup-finiteness and library/laws/semigroup-finiteness-conditions.md at 3df2f1b. That investigation left Problem 4.5.3 unattempted, and its record lists the counterexample as `unknown`.

## Source pin

- acow / acow-ms: `livre.ps.gz`, sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e` (matches sources/representations.tsv), fetched over plain HTTP on 8 December 2026 into a scratch directory outside the repository. PostScript pages 141-153 (manuscript pp. 131-143, offset 10) converted locally with Ghostscript `pdfwrite` and `pdftotext -layout`. Nothing from the source is committed.
- Read: the permutation-property definitions and Theorems 4.5.4-4.5.5 (pp. 133-134), Problem 4.5.3 (p. 141) and the Notes on sec. 4.5 (pp. 142-143). Manuscript pages only; printed locators unknown.

## Bounded question

Problem 4.5.3 defines S to be *weakly n-permutable* when every n-tuple s_1, …, s_n has two distinct permutations σ ≠ τ with s_σ(1)⋯s_σ(n) = s_τ(1)⋯s_τ(n), and *weakly permutable* when this holds for some n > 1. Permutable implies weakly permutable (take τ = id). The problem asks to show that the converse fails. Question: give explicit semigroups that are weakly permutable and not permutable, with proofs of both halves, and say what the examples show about the hypotheses of Theorem 4.5.4.

## Frozen rule (set before the first computation)

- **Obligations.** Each example needs (a) a proof, valid for every n, that it is not n-permutable, by an explicit n-tuple; (b) a proof that it is weakly n-permutable for one fixed n; (c) the least such n where it can be settled. A finite check alone does not establish (a) or (b); it is reported as computational evidence for the proofs.
- **Checks (check.py, fixed before running).** B1-B3 for the Brandt semigroup, C1-C4 for the bicyclic monoid, M1-M2 mutation checks that must detect a deliberately broken component. Every check must PASS; a FAIL is recorded, not hidden.
- **Budget.** This lease (4 h), one law record (library/laws/weak-permutability-separation.md), one script and its output, a pointer correction in library/laws/semigroup-finiteness-conditions.md.

## Attempts

1. **Finite semigroups are excluded.** Any tuple with a repeated element is permutable, so every finite S is (|S|+1)-permutable. A separating example must be infinite (already noted at 3df2f1b).
2. **Brandt semigroup of matrix units.** B_ω = {e_ij : i, j ∈ ℕ} ∪ {0}, e_ij e_jk = e_ik and every other product 0. It is periodic (each e_ij has square e_ij or 0) and not finitely generated. Proofs in the record. Not 2-permutable (it is non-commutative), weakly 3-permutable, and the chain e_01, e_12, …, e_{n−1,n} is not permutable for any n. The proof of weak 3-permutability splits the six orderings of x, y, z into the two cyclic classes; two cyclically adjacent orderings being nonzero forces the third, and both classes fully nonzero forces x = y = z.
3. **Can it be finitely generated?** Theorem 4.5.4 rules out a finitely generated *periodic* permutable infinite semigroup, but says nothing about weak permutability. Rather than settle that, the next test was a finitely generated non-periodic candidate. The bicyclic monoid was tried first because the earlier investigation already uses it. A first window search (exponents ≤ 5) found an all-distinct triple but no all-distinct 4-set, which suggested weak 4-permutability.
4. **Bicyclic monoid proof.** Write c^a b^b as a walk that goes down a and then up b. The product of a tuple is then determined by the total net rise D and the lowest point M of the concatenated walk: the product is c^{−M} b^{D−M} (check C1). The least M over all orderings is attained by placing the elements of negative net (other than a chosen e) first, then e, and the rest in any order. Every such ordering attains the least value, and with n ≥ 4 one of the two free blocks has two elements. So two distinct orderings have equal products: weakly n-permutable for every n ≥ 4. The staircase c^k b^{k+1}, k = 0, …, n−1, is non-permutable: only the identity ordering keeps the walk at height ≥ 0.
5. **Check bug, fixed before any verdict.** The first run of C3b compared the proof's value against the *smallest* −M over orderings instead of the largest, and failed on a 5-tuple. The proof's orderings did agree; the comparison was wrong. Corrected to the maximum and re-run; the first M1 mutation (a rectangular-band product) did not perturb B3 and was replaced by an identity-admitting permutability test, which B3 detects. Output frozen in check-output.txt.

## Verdict

Both examples are proved (independently-proved, no second reader). check-output.txt: all PASS. B_ω is periodic and not finitely generated; the bicyclic monoid is finitely generated (two generators) and not periodic. So each hypothesis of Theorem 4.5.4 is separately consistent with weakly-permutable-but-not-permutable. Least weak-permutability indices: 3 for B_ω, 4 for the bicyclic monoid.

## Open (not attempted)

Whether a finitely generated *periodic* semigroup can be weakly permutable and infinite. The source's Notes cite De Luca and Varricchio 1990 for an extension of Theorem 4.5.4 to ω-permutability; that paper was not consulted, and its bearing on weak permutability is `unknown` here. π(B_k) for finite Brandt semigroups: π(B_1) = 2 and π(B_2) = 4 by exhaustion; π(B_3) > 5 (INFO lines), exact value not computed.
