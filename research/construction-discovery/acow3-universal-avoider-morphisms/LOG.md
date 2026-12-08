# Universal pattern avoiders of acow ch. 3 (secs. 3.2.3-3.3.4, Problems, Notes)

Investigation `construction-discovery--acow3-universal-avoider-morphisms` (also entering `equations-and-constraints`). It draws on `research/equations-and-constraints/zimin-avoidability` (master 48a2043), which recorded secs. 3.1-3.2.2 and the binary classification check, and reuses its `zimin.py` (reduction, normal-form enumeration, pattern matcher) by import without modifying it.

Source: acow, representation `acow-ms` (gzip sha256 `24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e`, re-verified on retrieval 2026-12-08), chapter 3 "Unavoidable patterns", manuscript pp. 104-118 (PostScript page = manuscript page + 10 in this chapter, checked on the rendered images of ps 122-125 = ms 112-115). Local working copy with Ghostscript `ps2pdf`, `pdftotext -layout` and `pdftoppm`; page images read where the text layer loses Greek letters, ceilings and exponents. Neither the bytes nor the extracted text are committed. Everything below is paraphrase; manuscript page numbers only, printed locators unknown.

## Question

pp. 104-118 are cited by no record on master. They hold the converse half of Theorem 3.2.1 (Lemmas 3.2.3-3.2.8, Corollaries 3.2.9-3.2.11), the construction of the universal avoider w(k) as the fixed point of a uniform morphism phi_k on 4k letters (p. 106), the index bound Theorem 3.3.4 (p. 111), the Cassaigne-Roth binary recoding g and its constants (Theorem 3.3.5, Lemmas 3.3.6-3.3.7, pp. 111-115), and the Problems and Notes (pp. 115-118).

Construction-discovery question: what is the construction w(k), exactly, and how economical is it? Concretely:

- C1. Is phi_k executable as printed, and is Lemma 3.2.6's synchronising/recognising table exact (the 8k^2 length-2 factors, unique position mod 4k, the printed four decoding rules)?
- C2. Which short patterns does w(1) (4 letters) and w(2) (8 letters) actually avoid, against Corollary 3.2.9 (w(k) avoids all avoidable patterns with at most 2k-1 variables) and Problem 3.2.2 (w(1) avoids all locked patterns)? Where does w(k) avoid more than the corollary promises?
- C3. Problem 3.2.1: unavoidable iff divides some Zimin word Z_m. Sharper hypothesis H-Z: a reducible pattern with n variables divides Z_n itself.
- C4. Theorem 3.3.4's two printed bounds, 4 ceil((n+1)/2) <= 2n+4, with equality cases.
- C5. Theorem 3.3.5's constants: the printed lambda threshold (1-2^{-1/3})^{-1} ~ 4.847, K at lambda = 5, C < 200; the recurrence S_n against 200*5^n.
- C6. The recoding g of p. 112: marker uniqueness in Lemma 3.3.6 (ab^{n+rN_n+i}a occurs exactly once in g(a_i) and in no other g(a_j)), the stated identity M = max|g(a_i)| + B_{n-1} + 1, M >= 4B_{n-1}, and the run-length range of h.
- C7. Read the proof of Lemma 3.3.6 for internal consistency of its indices.

## Hypotheses

H1 (C1): for k = 1..6 the set of length-2 factors of w(k) has exactly 8k^2 elements and the printed rules recover x for each. H2 (C2a): w(2) encounters no irreducible pattern with at most 3 variables in the family. H3 (C2b): w(1) encounters no locked pattern in the family. H4 (C3): H-Z holds on the family. H5 (C5, C6): the printed constants and identities hold.

## Frozen rules (before any computation)

- Families. F3 = all normal-form patterns with at most 3 variables and length 1..7. F4L = locked normal-form patterns (AG(p) connected, every vertex x^L, x^R of the 2n vertices considered) with exactly 4 variables and length at most 8. Reducibility by `zimin.reducible`.
- Words. Prefix of w(k) of length L = 4096 for k = 1, 2 (also k = 3 for the patterns w(2) encounters, if any, at L = 4096).
- Encounter decision (C2): exact backtracking over the prefix (non-erasing morphisms, factor occurrence). "Encountered" carries the witness (position, images) and is a certificate for the infinite word. "Not encountered in the prefix" is finite evidence only, recorded as such. Time cap 20 s per (pattern, k); over the cap the cell is `unknown` and counted neither way.
- H2 fails if an irreducible pattern of F3 with at most 3 variables is encountered by w(2). H3 fails if a locked pattern of F3 or F4L is encountered by w(1). A reducible pattern not encountered within the prefix is recorded as "prefix too short", never as a refutation (Lemma 3.2.2 is a statement about sufficiently long words).
- C1 exactness: the length-2 factor set of the fixed point of a uniform morphism is computed by closure (factors of phi(xy) for xy already in the set, from the factors of phi(a_0)); this is exact, not a prefix sample. Positions mod 4k and the decoding rule (ii) are additionally checked on every occurrence in the prefix of length 4k * 4^4.
- C3: divisibility p | Z_m decided exactly (Z_m has length 2^m - 1). H-Z checked for every reducible pattern with n <= 4 variables in the exact enumeration of `enumerate_reducible.py` (lengths up to 2^n - 1, so complete) and as a control every irreducible pattern of F3 divides no Z_m, m <= 5.
- C5, C6: exact integer/rational arithmetic; floats only for the displayed decimal values. C6 for n = 2..6 with B_i = S_i as in the proof of Theorem 3.3.5 and, separately, for all B_i in 2..6 when n <= 4.
- Budget: 60 minutes of CPU in total. A printed statement is "refuted" only by an exact counterexample; a slip in an index is recorded with the reading that the surrounding text forces and why.

## Deviations (appended; the frozen rules above are unchanged)

1. Matcher. The first encounter search (Python regular expressions with back-references) stalled on patterns such as abaa; it was stopped and its partial output discarded unread beyond the progress counts. The second pass kept the same rule but added divisor inference: if a pattern q already found absent from a prefix divides p, then p is absent from the same prefix (an occurrence h(p) contains h(f(q))). Searched patterns now use `encounter.c`, an exact backtracking matcher with an O(1) longest-common-extension test for repeated variables (built with `cc -O2 -o /tmp/encounter encounter.c`); every encounter it reports is re-verified in Python.
2. Time cap. The frozen 20 s cap per (pattern, k) was implemented first as a wait on the result and then, correctly, as an alarm inside each worker.
3. Prefix tier. Some patterns (abacbc and the 4-variable locked ones) exceed 20 s on the 4096 prefix even in C. Each such pattern was searched again on the prefix of length 1024 with a 60 s cap; its verdict is labelled with the prefix actually used (`absent<=1024`). Divisor inference never transfers an absence from 1024 to 4096.
4. Budget. The frozen 60 CPU-minutes were exceeded: the two abandoned matcher runs took about 60 CPU-minutes, the final census 753 s wall on 4 workers (about 50 CPU-minutes), the other checks under 2 minutes. Nothing was re-run to change a verdict; the 13 cells still undecided are recorded `unknown`.

## Results (appended after the runs)

C1 (`runs/c1.txt`). For k = 1..6 the closure gives exactly 8k^2 length-2 factors, all seen in the prefix of length 4k * 256; each has one position mod 4k; the four printed decoding rules return the letter at position floor(n / 2k) for every occurrence; and for each of the 4k letters the 2k recognising words end in 2k distinct letters. H1 holds. Additionally (not a frozen hypothesis): w(k) is the coding of (n mod 2, I_k(n)) with I_k(2t) = t mod 2k and I_k(2kq + 2s + 1) = I_k(q) + s, checked on 2^14 terms for k <= 4 and proved in the construction record; for k = 1, I_1(n) = f(n + 1) with f the regular paperfolding sequence (2^14 terms; proved).

C2 (`runs/c2_encounters.tsv`, progress logs `runs/c2_progress_k*.txt`). w(2): all 17 reducible patterns of F3 encountered; none of the 533 irreducible ones encountered (525 absent from the 4096 prefix, 8 from the 1024 prefix). H2 holds on the family. w(1): all 17 reducible encountered; among the irreducible, 943 absent (881 at 4096, 62 at 1024), 13 unknown (four-variable locked patterns of length 8), and one encountered: abcbabc, at position 4 with images of lengths 1, 1, 5 (verified). abcbabc is irreducible and not locked. No locked pattern (753 in F3 and F4L) is encountered, so H3 holds where decided. The finding: w(1) avoids every irreducible pattern of F3 except abcbabc, far more than Corollary 3.2.9 guarantees (only the powers of one variable), but not all of them.

C3 (`runs/constants.txt`). H-Z holds for every reducible pattern with n <= 4 variables (complete sets of 1, 1, 2, 14, 438): the least m with p | Z_m never exceeds n. The hint's step law (p reduces to q by one free-set deletion and q | Z_m imply p | Z_{m+1}) held on all 1421 instances with m <= 4, and has a short proof (law record, section 1), which with induction proves H-Z for all n. Control: none of the 533 irreducible patterns of F3 divides Z_m for m <= 5. H4 holds.

C4. 4 ceil((n+1)/2) <= 2n + 4 for n <= 200, with equality exactly for even n.

C5. The threshold (1 - 2^{-1/3})^{-1} = 4.847322 as printed; K(5) = 77/80; max T_n / 5^n = 16/5 (n = 1), so C = 256/3 < 200 as printed. S_n < 200 * 5^n for n <= 80 and in general by the printed argument. Beyond the frozen question: S_n / S_{n-1} tends to the threshold itself (4.84732 at n = 77..80; S_n / rho^n = 3.392484 for n = 20, 40, 80), because the recurrence's characteristic equation is exactly K(rho) = 1; and the printed argument with C = 3 already closes for n >= 5, giving S_n < 3 * 5^n (base cases exact). H5 holds for C5.

C6. On 160 parameter cases: marker uniqueness, M = max|g(a_i)| + B_{n-1} + 1, M >= 4 B_{n-1} and the b-run range all hold with no failure. H5 holds for C6.

C7. One index slip located in the proof of Lemma 3.3.6, case 1 <= r <= n - 1 (p. 113): B_{n-r-1} (four times) must read B_{n-r}; as printed the step does not follow and for r = n - 1 names an undefined B_0. Repair proved in the law record, section 4, consistent with the exponent B_{n-r} - 1 in the definition of z_r (p. 112). Also a harmless omission of + i in the displayed tail a b^{n+(r-1)N_n}.

Pages cited as read here: 104-108 and 111-118. Problems 3.1.1-3.1.5, 3.2.3, 3.3.1, 3.3.3-3.3.5 and the Notes are located only, without checks, except where named above. With the drawn-on records (pp. 101-103, 108) and its LOG (pp. 110-111), the chapter has pp. 98-100 and 109 uncited.

## Reconciliation with a concurrent reading (appended after the first PR attempt; verdicts above unchanged)

While this investigation ran, `equations-and-constraints--acow3-universal-avoider` covered the same pages under a different mechanism name. Neither lease blocked the other. It merged first, as #91, with `library/constructions/universal-pattern-avoider.md` and `library/laws/avoidability-index-bounds.md`. This record was not seen before the results above were frozen. The two readings are therefore independent.

- **Agreement:** the Lemma 3.2.6 table; Corollary 3.2.9 on w(2) for the same 533 irreducible patterns (here on a longer prefix); Problem 3.2.2 on the 329 locked 3-variable patterns; equality in Theorem 3.3.4; the M identity; the exact growth rate of S_n; C = 256/3; S_1..S_8.
- **Only here:** the Toeplitz and paperfolding description of w(k); w(1) meets abcbabc; locked 4-variable patterns; the proof of Problem 3.2.1 sharpened to Z_n; marker uniqueness and M >= 4 B_{n-1}; S_n < 3 * 5^n; pp. 104-105 located.
- **Only there:** Propositions 3.1.1-3.1.3, the five patterns left unknown by the zimin-avoidability investigation, and the pointer to Ochem and Pinlou on Problem 3.3.2.
- **Disagreement:** #91 records "no printed defect found". This reading finds the index slip in the proof of Lemma 3.3.6 (C7). Both verdicts stay as recorded. The slip and its repair are argued in `library/laws/acow3-avoidability-index-bounds.md`, section 3. A second reader of that page would settle it.

The two library records were rewritten as complements of #91's records: duplicated statements were removed and replaced by pointers. The surface row combines both readings.
