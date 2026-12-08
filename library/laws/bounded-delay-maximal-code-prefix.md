# Schützenberger's theorem: a finite maximal code of bounded deciphering delay is prefix

```toml
id = "law:bounded-delay-maximal-code-prefix"
kind = "law"
notation = "X ⊆ A⁺; maximal: not strictly contained in a code over the same alphabet A; complete: every word of A* is a factor of X* (X*wA* ∩ X* ≠ ∅ for all w, acow (6.4.1)); ω-code as in law:omega-code-reversal; X̃ the reversal"
standing = "mixed: Theorem 6.4.1, its proof and Examples 6.4.2-6.4.4 source-stated (acow sec. 6.4, pp. 194-197); the reversal, bifix and three-element corollaries independently-proved (short arguments below); exhaustive computational-evidence over small complete codes, zero failures; no second reader"
statement = "If X ⊆ A⁺ is a finite maximal code and an ω-code, then X is a prefix code. Equivalently, the deciphering delay of a finite maximal code is either 0 or unbounded. Consequences: a finite maximal code is a ζ-code iff it is a bifix code; a three-element finite maximal code is a prefix or a suffix code."
hypotheses = ["X finite (Example 6.4.3: the infinite maximal code ab* is an ω-code and not prefix)", "X maximal (Example 6.4.4: {a, aba} is a non-maximal code, with X and X̃ ω-codes and neither prefix)"]
sources = [
  "acow / acow-ms (gzip sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), ch. 6, sec. 6.4, definition of maximal code (pp. 194-195), Theorem 6.4.1 and Examples 6.4.2-6.4.4 (p. 195), proof of Theorem 6.4.1 with (6.4.1)-(6.4.3) and Figures 6.19-6.21 (pp. 195-197)",
  "acow / acow-ms, ch. 6, Proposition 6.1.9 (finite ω-codes are the finite codes of bounded deciphering delay), p. 177",
  "acow / acow-ms, ch. 6, Problems 6.4.1 (a rational code is maximal iff complete) and 6.4.2 (Néraud 1990b: maximal elementary sets), p. 200, statements only",
  "acow / acow-ms, ch. 6, Notes, p. 201: Theorem 6.4.1 due to Schützenberger 1966, answering a conjecture of Gilbert and Moore 1959; the proof given follows Bruyère 1992; maximal ⇔ complete for rational codes from Schützenberger 1956 and Berstel and Perrin 1985; bibliographic pointers only",
  "Printed (2002) page numbers unknown throughout"
]
dependencies = ["law:omega-code-reversal (library/laws/omega-code-reversal.md): Corollary 6.3.14 for the three-element corollary", "acow Prop. 6.1.9 (p. 177)"]
evidence = ["research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/LOG.md", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/schutz.py", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s4-schutzenberger.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s4-schutzenberger-ab5.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s4-schutzenberger-abc3.txt", "research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/runs/s1-examples.txt"]
```

## Statement and reading (source-stated, p. 195)

A finite maximal code X shows one of two extremes: either X is not an ω-code, or X is a prefix code. Finite ω-codes are exactly the finite codes of bounded deciphering delay (Prop. 6.1.9). So the theorem says that **a finite maximal code decodes with delay 0 or with no bound at all**. Intermediate delays occur only in codes that are not maximal, or not finite.

- **Example 6.4.2.** {a, ab, bb} is maximal. Every word lies in X* ∪ bX*, so adding any w ∉ X makes aw ambiguous. It is not prefix, hence not an ω-code. Its reversal {a, ba, bb} is prefix.
- **Example 6.4.3** (finiteness is needed). ab* is a maximal ω-code that is not prefix.
- **Example 6.4.4** (maximality is needed). {a, aba} is a code that is not maximal, since bb can be added. Both it and its reversal are ω-codes, and neither is prefix.

## Proof (source, pp. 195-197), in outline

1. **Maximal ⇒ complete.** Suppose some w has X*wA* ∩ X* = ∅ (6.4.2). Replace w by an unbordered word with the same property, w a b^{|w|} where a = First(w) and b ≠ a. Then X ∪ {w} is not a code, so it has a double factorisation. Both factorisations must use w. Because w is unbordered and cannot sit inside X* with X* following, their first occurrences of w coincide. Cancelling them leaves a double X-factorisation, contradicting that X is a code.
2. **Complete ω-code ⇒ prefix.** If X is not prefix, its delay d satisfies 0 < d < ∞. Take t ∈ Pref(X*) of maximal length with xtA* ∩ yX* ≠ ∅ for some x ≠ y in X (6.4.3). Such a t exists because the delay is finite and X is finite. Let a be the first letter of a continuation u, and let z be a longest word of X. Completeness puts zta inside some y₁⋯y_m. Maximality of t forces the factorisations to align up to z and then y_{n+1} = z. This shows that ta also satisfies (6.4.3), contradicting the maximality of |t|.

## Corollaries (independently-proved)

- **Reversal.** Reversal is a bijection on the subsets of A⁺ that maps codes to codes and preserves inclusion. So X is a maximal code iff X̃ is. Applying the theorem to X̃: a finite maximal code whose reversal is an ω-code is a suffix code.
- **ζ-codes.** A finite maximal code is a ζ-code iff it is bifix. (⇒) Apply the theorem to X and to X̃. (⇐) A prefix code has delay 0 and so is an ω-code, and the same holds for the reversal of a suffix code.
- **Three words.** A three-element finite maximal code is prefix or suffix. By acow Corollary 6.3.14 (law:omega-code-reversal), X or X̃ is an ω-code, and the previous two items finish the argument.

## Computational evidence (exhaustive, zero failures)

`schutz.py` enumerates every code over the alphabet with all word lengths ≤ ℓ whose Kraft sum Σ k^{-|x|} equals 1. It backtracks in length order and prunes by code-ness and McMillan's inequality. Each set found is tested for completeness by a subset construction on the factor automaton of X*. Kraft sum 1 and completeness agreed on every set; the Kraft criterion is standard theory of codes outside the pinned source, used only as a cross-check.

| alphabet, ℓ | complete codes | prefix | non-prefix (all non-ω, as the theorem requires) | neither prefix nor suffix |
|---|---|---|---|---|
| {a,b}, 4 | 1 384 | 676 | 708 | 38 (cardinalities 5, 7, 9, 11) |
| {a,b,c}, 2 | 14 | 8 | 6 | 0 |
| {a,b,c}, 3 | 1 467 | 729 | 738 | 12 (cardinalities 9, 13) |
| {a,b}, 5 | see `runs/s4-schutzenberger-ab5.txt` | | | |

In every domain: no complete ω-code that is not prefix (Theorem 6.4.1); "X̃ is an ω-code iff X is suffix" and "ζ-code iff bifix" hold on every set; every three-element complete code is prefix or suffix. The unbordered-extension step of part 1 holds for every binary w of length ≤ 10 and ternary w of length ≤ 6.

The first maximal binary codes with **both** directions of unbounded delay (neither prefix nor suffix) in search order are {a, ab, bba, bbab, bbbb} and {a, ba, abb, babb, bbbb}. No such code with 3 or 4 elements exists within ℓ ≤ 4. For three elements this is forced by the corollary; for four elements it is observed only.

## Located only

Problem 6.4.1 (a rational code is maximal iff complete) is used above only as the source's own statement; its proof is not reproduced. Problem 6.4.2 (an elementary set is maximal elementary iff Card X = Card A) is located only.
