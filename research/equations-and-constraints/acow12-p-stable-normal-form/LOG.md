# p-stable normal forms (acow ch. 12, sections 12.1.3-12.1.5)

Investigation `equations-and-constraints--acow12-p-stable-normal-form`. Source: acow, representation `acow-ms` (sha256 of the gzip 24d07369…, re-verified on retrieval 2026-12-07; registered in sources/representations.tsv), chapter 12 "Makanin's algorithm", manuscript pp. 345-348 (navigation.tsv: chapter starts at manuscript p. 342, PostScript page 352). Manuscript page numbers only; printed locators unknown. Local working copy made with Ghostscript `ps2pdf` and `pdftotext -layout`; neither the bytes nor the extracted text are committed.

## Source items read (paraphrased, not transcribed)

- p. 345, sec. 12.1.3, Proposition 12.1.2: for nonempty y, z, xy = zx iff x = (rs)^e r, y = sr, z = rs for some r, some nonempty s and e >= 0. Proof referred to Lothaire (1983) sec. 1.3.
- p. 346, Proposition 12.1.3: if p is primitive and p^2 = xpy then exactly one of x, y is empty.
- p. 347, sec. 12.1.4: domino towers of height h >= 2 (words x_1..x_{h-1}, nonempty y_i, z_{i+1} with w = x_i y_i = z_{i+1} x_i and |z_2 ... z_h| <= |w|); exponent of periodicity exp(w) = max{e : w = r p^e s, p nonempty}; Lemma 12.1.4: a tower of height h gives exp(w) >= h - 1 (proof continues on p. 348).
- p. 348, sec. 12.1.5: definition of the p-stable normal form as a shortest sequence (u_0, l_1, u_1, ..., l_k, u_k) with (i) w = u_0 p^{l_1} u_1 ... p^{l_k} u_k, l_i >= 0, (ii) k = 0 iff p^2 is not a factor of w, (iii) for k >= 1: u_0 in A*p minus A*p^2A*, middle u_i in (A*p ∩ pA*) minus A*p^2A*, u_k in pA* minus A*p^2A*. Example 12.1.5 (p = aba). Proposition 12.1.6: uniqueness, proved by induction using minimality of k and Proposition 12.1.3. Existence is not stated as a separate item.
- Context only (not re-proved): sec. 12.2 uses the normal form for the exponent-of-periodicity bound, Theorem 12.2.1 (p. 350 onward).

## Question and frozen rule (written before any code was run)

Question. The source defines the normal form as a *shortest* admissible sequence and proves only uniqueness. Which admissible sequences exist, why is minimality needed, and can the normal form be described constructively?

Call a sequence satisfying (i)-(iii) *admissible* (any k), and *reduced* if u_i != p for every 0 < i < k.

Hypotheses (to be tested, then proved or refuted):
- H1 (existence and uniqueness). Every w has exactly one admissible sequence of minimal k.
- H2 (run construction). The minimal one is given by the maximal p-runs: k is the number of maximal factors occurrences of the form p^e with e >= 2 (maximal: not extendable by p on either side at the same phase), l_i = e_i - 2, and u_i runs from the start of the last p of run i to the end of the first p of run i+1 (u_0 from the start of w, u_k to the end).
- H3 (reduced = minimal). An admissible sequence is minimal iff it is reduced.
- H4 (count). The number of admissible sequences of w is 2^(l_1 + ... + l_k) computed on the normal form (each inner copy of p may or may not be promoted to a separator u = p).
- H5 (towers). w nonempty has a domino tower of height h iff (h - 1) per(w) <= |w|, per = least period; hence Lemma 12.1.4 follows from exp(w) >= floor(|w| / per(w)).
- H6. Example 12.1.5 as printed: p = aba, w = ab(aba)^5 ba(aba)^4 ba has normal form (ababa, 3, ababa, 3, ababa).
- H7. Proposition 12.1.3 holds on the family.

Family, frozen:
- F1: all words over {a, b} of length 0..14, with every primitive p over {a, b} of length 1..4.
- F2: all words over {a, b, c} of length 0..9, with p in {a, ab, aba, abc, aab}.
- Towers (H5): all nonempty words over {a, b} of length 1..12, every h from 2 to |w| + 1, by exhaustive search over choices of borders.
- H7: all primitive p over {a, b} up to length 8 and over {a, b, c} up to length 5.

Decision rules, frozen:
- Admissible sequences are enumerated by brute force directly from (i)-(iii), independently of the run construction: recursive choice of u_0, then alternately l_i and u_i, with the bound sum |u_i| + |p| sum l_i = |w|. Sequences with k = 0 are admissible exactly when p^2 is not a factor.
- A hypothesis fails on the first word in the family where the brute-force output disagrees with it; the counterexample is recorded and the hypothesis is not re-tested with a changed statement under the same name.
- Budget: 10 minutes of CPU in total. A part of the family not completed within it is recorded `unknown`.

## Results (appended after the runs; the frozen rules above are unchanged)

Run: `python3 psnf.py` (9.6 s wall, well inside the 10-minute budget), output `runs/main.txt`. The whole family was completed; nothing is `unknown`.

- H1-H4 pass on all 720,874 binary (word, p) pairs of F1 (22 primitive p of length 1-4, words of length 0-14; the largest k among admissible sequences was 13) and all 147,620 ternary pairs of F2.
- H5 passes on 90,114 (word, h) pairs: the tower criterion (h - 1) per(w) <= |w| matches the brute-force border search exactly, and exp(w) >= h - 1 whenever a tower exists.
- H6 passes: Example 12.1.5 has the printed normal form as its unique shortest admissible sequence. Its maximal runs are (aba)^5 at positions 2 and 16 (the printed (aba)^4 is preceded by "a" + "ba" = aba), and it has 64 = 2^6 admissible sequences.
- H7 passes on 817 primitive words.
- Non-vacuity (`runs/sanity.txt`): p^3 and p^4 have 2 and 4 admissible sequences; abaaba with p = aba has the single sequence (aba, 0, aba).
- Primitivity is needed (`runs/nonprimitive.txt`): with p = aa, w = aaaaa has two shortest admissible sequences.

Proofs of H1-H5 were then written independently of the computation and are in `library/constructions/p-stable-normal-form.md`. They have no second reader.
