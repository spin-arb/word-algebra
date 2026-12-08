# Schützenberger's evacuation theorem from the library's insertion, Knuth and Greene records

Investigation `algebra-and-congruences--evacuation-reverse-complement` (claude-code), opened 8 December 2026. Append-only. Enters the `algebra-and-congruences` programme for the idea claim `frontier/claims/evacuation-reverse-complement.toml`; draws on that claim and on `library/derivations/2026-12-08-explore--synthesis-561b16.md` at master 466adcfe.

## 2026-12-08 06:55 UTC: question, route, budget, frozen rule

**Question.** Prove `Q(w#) = evac Q(w)` for every word `w` over `{1..N}` (`w#` the reverse-complement, `evac` built by jeu de taquin as in synthesis-561b16 R1), using only results proved or source-stated in the library, or proved in place.

**Frozen route (fixed before writing).**
1. Jeu de taquin on a straight shape with one hole: the filling stays increasing along rows and columns across the hole, and the deletion `Δ` (remove the least entry, slide the hole out) ends at an outer corner.
2. *Slide lemma.* A vertical slide changes two adjacent rows `U L` of the reading word into `U' L'`; compute `P(U L)` by inserting `L` into the row `U` and show it is the two-row tableau with reading word `U' L'`. Horizontal slides do not change the reading word. Hence `reading(Δ t) ≡ reading(t)` with the least letter erased (cross-section theorem: `Δ t = P(...)`).
3. *Deletion lemma.* For a word `u` with distinct letters and least letter `a`, `Δ P(u) = P(u minus a)`, by restriction to an interval (Lemma 5.4.4, knuth-equivalence-cross-section).
4. *Main theorem, P-form.* For a permutation `σ`, `evac P(σ) = P(σ#)`: compare the chains of shapes of the initial-segment subtableaux, using Step 4(b) of the cross-section record (`P(w)|_{≤ j} = P(w|_{≤ j})`) and Greene invariants for `shape P(v#) = shape P(v)`.
5. *Q-form.* Inversion symmetry `Q(σ) = P(σ^{-1})` (acow Thm 5.3.3, source-stated in the library; reproved in place from Greene and Step 4(b) as a by-product), `(σ#)^{-1} = (σ^{-1})#`, then standardisation `Q(w) = Q(std w)` and `std(w#) = (std w)#` (proved in place) for words.
6. Corollaries to state if the route succeeds: `evac` is an involution, `Rec(evac t) = m − Rec t`, `evac = ε` of library/structures/cyclage-charge.md, and acow Problem 5.5.1(1) `Des(w) = Rec Q(w)`.

**Source budget.** At most three freely available external sources, to be consulted only if a step of the route fails. Attribution of the theorem to Schützenberger is recalled and marked so.

**Frozen rule (fixed before writing `check.py`).** A check passes only with zero exceptions over its range; failures are recorded. The checks are evidence for the written proofs, not proofs. Implementation written fresh (insertion, slides, evacuation), not imported.
- E1 (invariant, step 1). Every standard tableau with `m ≤ 9`: during `Δ`, after every move, rows and columns increase across the hole; the final hole is an outer corner.
- E2 (slide lemma, step 2). Every standard tableau with `m ≤ 9` and every move of every `Δ` iteration (all `m` deletions of `evac`): `P(reading before minus deleted letter) = P(reading after)`, and for each vertical move the two-row block satisfies `P(U L) = P(U' L')` with the predicted two-row tableau.
- E3 (deletion lemma). Every permutation of size `m ≤ 8`: `Δ P(σ) = P(σ minus 1)` (standard, relabelled), and for every word over `N ≤ 4` letters with distinct letters, length ≤ 4.
- E4 (main, P-form). Every permutation of size `m ≤ 9`: `evac P(σ) = P(σ#)`.
- E5 (Q-form and inversion). Every permutation `m ≤ 9`: `Q(σ) = P(σ^{-1})`, `Q(σ#) = evac Q(σ)`. Every word over `N ≤ 4` letters of length ≤ 8 and over `N = 5` of length ≤ 7: `std(w#) = (std w)#` and `Q(w#) = evac Q(w)`.
- E6 (corollaries). Every standard tableau `m ≤ 10`: evac is a shape-preserving involution with `Rec(evac t) = m − Rec t`; every word in E5's range: `Des(w) = Rec Q(w)`.
- Mutants (each must be caught by at least one check): M1 slide moves the larger neighbour; M2 evac labels vacated cells `k` instead of `m+1−k`; M3 plain reversal for `#`; M4 standardisation numbering equal letters right to left; M5 slide moves up whenever an up-neighbour exists, ignoring the right neighbour.

**Budget.** One session, about 90 minutes; one script plus a mutant runner; records only under the declared paths, the idea claim's status, and one delta.

## 2026-12-08 07:15 UTC: first run, one surviving mutant

`check.py` (about 42 s) passed E1-E6 with zero exceptions. `mutate.py` caught M1, M2, M3 and M5 but **M4 survived**: numbering equal letters right to left still satisfies `std(w#) = (std w)#`, because that identity is symmetric under the two numbering conventions, and nothing else in E1-E6 called `std`. The mutant is equivalent for the identity checked, not for the proof, whose reduction step also uses `Q(w) = Q(std w)` (left-to-right numbering), which was not checked.

## 2026-12-08 07:20 UTC: amendment (post hoc, marked)

Added E5d: `Q(w) = Q(std w)` on the E5 word range. This is a check added after a mutant survived, not part of the frozen rule; no frozen check was changed or removed. Re-run: E1-E6 and E5d pass (`check-output.txt`); every mutant is caught, M4 by E5d only (`mutation-output.txt`).

## 2026-12-08 07:25 UTC: proof outcome

Every step of the frozen route went through as planned; no external source was consulted (budget 0 of 3 used). The written proof is in `library/laws/evacuation-reverse-complement.md`. By-products, each proved there in place: inversion symmetry `Q(σ) = P(σ^{-1})` (acow Thm 5.3.3, previously source-stated with computational evidence only in library/constructions/schensted-insertion.md), acow Problem 5.5.1(1) `Des(w) = Rec Q(w)` (previously checked only), and the identification `ε = evac` left recalled in library/structures/cyclage-charge.md. Attribution of the theorem to Schützenberger is recalled, not located.
