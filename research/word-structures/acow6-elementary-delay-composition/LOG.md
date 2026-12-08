# acow ch. 6, unsolved Problems: elementary sets, decoding delay and prefix-suffix composed codes

Investigation `word-structures--acow6-elementary-delay-composition`, mechanism `acow6-problems-elementary-delay-prefix-suffix`. Draws on (provenance only, read-only imports): `research/factorisation-and-periodicity/acow6-omega-codes-schutzenberger/codes.py` (code and ω-code tests, two methods) at origin/master 0f0d423a.

## Source pin

acow, representation `acow-ms` (livre.ps.gz, sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched from the registered URL and hash-matched 2026-12-08). Converted locally with Ghostscript `ps2pdf` and `pdftotext -layout`; neither the bytes nor the extracted text are committed. Chapter 6, manuscript pp. 176-183 (secs. 6.1.2, 6.2.3-6.2.4: decoding delay, Prop. 6.1.9, elementary sets, Cor. 6.2.7, Example 6.2.8, composition, Prop. 6.2.10-6.2.11, (6.2.1)-(6.2.2)), Problems pp. 197-200, Notes pp. 200-201. PostScript page = manuscript page + 10. Manuscript page numbers only; printed (2002) locators unknown. Everything recorded is paraphrase.

## Why this range

On master at 0f0d423a every page of acow ch. 6 is cited, but the Problems 6.1.2-6.1.5, 6.2.3, 6.2.6-6.2.11, 6.3.1, 6.3.3, 6.3.4, 6.3.6 and 6.4.2 are pointers only or absent from every record (search of `library/` and `research/` for each number, 2026-12-08). The Problems 6.2.6-6.2.11 and 6.4.2 form one theory (elementary sets, decoding delay, composition, prefix-suffix composed codes) that no record develops.

## Bounded question (frozen before any computation)

Which of Problems 6.1.2, 6.1.3(b), 6.1.4, 6.2.6, 6.2.7, 6.2.8, 6.2.9, 6.2.10, 6.2.11 and 6.4.2 hold as printed; with what proofs, exact finite checks, witnesses or repairs. Out of scope (left as pointers, recorded as such): 6.1.5, 6.2.3, 6.3.1 (two-sided infinite words), 6.3.3, 6.3.4, 6.3.6.

**Accuracy rule.** Every assertion carries one of: source-stated (page), independently-proved (argument in the record), computational-evidence (script, run, finite domain), conjecture, unknown. A finite check never upgrades a general statement beyond computational-evidence.

**Definitions used (as printed, p. 177, 182, 199).**
- Decoding delay of a code X: least d ≥ 0 with: x, x' ∈ X, y_1..y_d ∈ X, z ∈ X*, x y_1…y_d a prefix of x'z ⇒ x = x'. Unbounded if no such d.
- X finite is simplifiable if X ⊆ Y* with Card Y ≤ Card X − 1, elementary otherwise. Combinatorial rank r(X) = min{Card Y : X ⊆ Y*}; elementary ⇔ r(X) = Card X.
- Composition X = Y ∘ Z (p. 182): Z ⊆ B⁺, Alph(Z) = B, φ: B → Y a bijection, X = φ(Z).
- Prefix-suffix composed (p. 199): X = X_1 ∘ … ∘ X_k with every X_i a prefix or a suffix code.

**Decision procedures (frozen).**
- *Delay, method D1 (graph):* states are the words r by which the lower factorisation x'z is ahead of the upper one x y_1…y_k after the lower side has been extended minimally past the end of the upper; an upper word y either is consumed inside r or overshoots it, after which lower words are added until the lower side is ahead again (nondeterministic). Delay = 0 if no start x ≠ x' with one a prefix of the other's extension; otherwise 1 + the longest number of upper words y reachable, infinite if a cycle is reachable. *Method D2 (brute force):* enumerate all x ≠ x', y_1..y_d and test "x y_1…y_d ∈ Pref(x'X*)" by a direct prefix-closure search; the least d with no witness, for d up to D1's value + 1. D1 and D2 must agree on every set where D2 is run.
- *Code / ω-code:* imported `codes.is_code`, `codes.is_omega_code` (two methods asserted equal inside). Cross-check: D1 finite ⇔ ω-code for finite codes (Prop. 6.1.9).
- *Rank r(X):* exhaustive search for the least k such that X ⊆ Y* for some Y of k factors of words of X (every Y may be shrunk to the factors actually used, so this is complete); search over choices of a factorisation of each x into factors, with the set of distinct pieces of size k.
- *Prefix-suffix composed:* minimal number m(X) of nontrivial factors (a factor equal to its own alphabet, letters only, is trivial). m(letters) = 0; m(X) = 1 if X is a prefix or suffix code and not letters; otherwise m(X) = 1 + min m(Y) over decompositions X = Y ∘ Z with Z a prefix or suffix code, Y a code, Alph_Y(X) = Y, Y ≠ X, and Lg(Y) < Lg(X) (strict decrease makes the recursion finite; Lg(Y) = Lg(X) with Alph_Y(X) = Y forces Y = X). Y is found by enumerating factorisations of each x into factors. ∞ if none.
- *Maximal finite code:* completeness cross-checked against Kraft equality Σ 2^{-|x|} = 1 (the latter as in the s4 cross-check of the omega-codes investigation; standard theory outside the pinned source, used only as a filter, every reported maximal code also confirmed complete by the imported `codes.is_complete` if present, else by a factor-automaton check written here).

**Domains and budget (frozen caps).** Binary and ternary alphabets; sets of 2-4 words; binary total length Lg ≤ 14 for Card 2-3 and ≤ 12 for Card 4, ternary Lg ≤ 9; maximal-code search with added words of length ≤ 8. At most 3 h wall time; a run longer than 20 min is cut, the domain reduced and the reduction recorded.

## Attempts

(appended below)

### 2026-12-08, attempt 1 (about 02:20-03:40Z, interrupted once by a usage limit and resumed)

- `lib.py` implements the frozen procedures. Code and ω-code come from the imported `codes.py`, unchanged.
- S1 (`sweep.py S1`): D1 = D2 on every code with bounded delay, and D1 finite ⇔ ω-code (Prop. 6.1.9). The domains were binary Card 2 Lg ≤ 14, Card 3 Lg ≤ 12, Card 4 Lg ≤ 10, and ternary Card 3 Lg ≤ 8. 0 failures.
- S0 (`examples.py`): Example 6.1.8 for d ≤ 6, Examples 6.1.2 and 6.2.8, the sharp composition example, the ternary extremals for L6, and the L2 families. 0 failures.
- S2 and S4: the Problem 6.2.8 bound and two-element codes. 0 failures, and the bound is attained at every Lg. The binary Card 3 and 4 S2 sweeps are vacuous because no such set is elementary (L8); this was noticed from their empty tables, not frozen in advance.
- S3 (`compose_delay.py 7 6`): Problem 6.2.9. 0 failures.
- S5: m(X) on the frozen domains, then extended within the caps to binary Card 3 Lg ≤ 13 and Card 4 Lg ≤ 12 (137.9 s and 2.5 s). 0 failures.
- S6 (`max_elementary.py`): Problem 6.4.2. An extension was always found. The proof route changed from letter erasure, which was observed but unproved, to the density argument now in the record.
- S7 (`maximal_completion.py`): the first run (W = 8, 30 tries, seed 1) and the recorded runs (W = 6, 7, 8, 400 tries, seed 7) found completions only at W = 8, all of the same 11-word code.
- S8 (`tight4.py`): searched for a 4-word code with m = 5. The first two runs (`runs/S8-18-1.txt`, `runs/S8-20-1-1.txt`) produced nothing. Their pools held no prefix code increasing the cardinality, because such a code needs Lg ≥ card + 2. The defect was found, an EXTRA argument was added, and the run was repeated with EXTRA = 2 and Lg ≤ 22. That run was cut at the frozen 20-minute cap after 50 778 samples (727 distinct codes) with best m = 3. The tightness of 2n − 3 for n ≥ 4 is unknown here.
- Out of scope, as frozen: 6.1.5, 6.2.3, 6.3.1, 6.3.3, 6.3.4, 6.3.6. They remain pointers.
