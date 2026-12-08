# Successor note to synthesis-561b16 R1: the recalled evacuation theorem is proved

```toml
id = "synthesis-561b16-r1-successor"
kind = "derivation"
notation = "as in library/derivations/2026-12-08-explore--synthesis-561b16.md and library/laws/evacuation-reverse-complement.md"
standing = "independently-proved: every step of R1 now rests on proofs in the library; this note changes the standing of R1 and of four statements in other records, which are not edited here"
statement = "R1 of synthesis-561b16 is proved without recalled premises: Q(w#) = evac Q(w) (Theorem B) and Des(w) = Rec Q(w) (Corollary C4) are proved in library/laws/evacuation-reverse-complement.md."
hypotheses = ["as in R1"]
sources = ["library/laws/evacuation-reverse-complement.md (proofs and their acow locators)", "research/algebra-and-congruences/evacuation-reverse-complement/ (checks E1-E6, mutants M1-M5)"]
dependencies = ["library/derivations/2026-12-08-explore--synthesis-561b16.md", "library/laws/evacuation-reverse-complement.md"]
```

The synthesis record ([synthesis-561b16](2026-12-08-explore--synthesis-561b16.md)) is a frozen derivation and is not edited. Its R1 reduced the maj/comaj equidistribution of acow Problem 5.5.1(4) to two inputs: Problem 5.5.1(1), checked only, and Schützenberger's `Q(w#) = evac Q(w)`, recalled. Both are now proved in [evacuation-reverse-complement](../laws/evacuation-reverse-complement.md), from the cross-section theorem, interval restriction, Greene invariants and insertion, with a two-row computation that shows each jeu de taquin slide preserves the Knuth class.

**Standing changes, read with the records named** (each record keeps its own text; this note supersedes the parts listed):

| record | statement | was | now |
|---|---|---|---|
| [synthesis-561b16](2026-12-08-explore--synthesis-561b16.md) R1 | `Q(w#) = evac Q(w)`; "What is not shown", first item | recalled; checked on 87 380 words | proved (Theorem B) |
| [cyclage-charge](../structures/cyclage-charge.md), standard tableaux | `ε = evac`, i.e. `P(w#) = evac P(w)` for permutations | recalled; check K9, `m ≤ 8` | proved (Theorem A, Corollary C3) |
| [coplactic-operations](../operators/coplactic-operations.md), Problem 5.5.1 | (1) `Des(w) = Rec Q(w)`, and (2a) given (1) | (1) checked (S15); (2a) conditional | (1) proved (Corollary C4); (2a) unconditional |
| [schensted-insertion](../constructions/schensted-insertion.md), symmetry; [robinson-schensted](robinson-schensted/robinson-schensted.md) item 3 | `Q(σ) = P(σ^{-1})` (acow Thm 5.3.3) | source-stated; computational evidence only | proved in place (Lemma J4) |

The equidistribution itself was already proved without evacuation in [cyclage-charge](../structures/cyclage-charge.md); R1 now gives a second proof, through evacuation, and the two involutions are the same map (Corollary C3).
