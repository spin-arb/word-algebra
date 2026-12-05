# Investigation log: fine-wilf-extremal

Append-only. Claim: `factorisation-and-periodicity--fine-wilf-extremal`. Mechanisms `cow:ch1:fine-wilf`, `acow:ch2:central-words`.

## Entry 1 (2026-12-05): frozen question, rules and budget

**Question.** For two periods p, q of a finite word with d = gcd(p, q): (a) give an independent proof of the Fine–Wilf bound p + q − d; (b) count exactly, for every length n, the words over a k-letter alphabet having both periods; (c) characterise every extremal word (length p + q − d − 1, periods p and q, not period d), reducing the general case to the coprime one; (d) give mutually inverse constructions between the coprime data and the binary extremal (central) words, checked against the sources' own counts.

**Hypotheses going in (to be proved or refuted, not assumed).** H1: the graph on positions joined at distances p and q is a forest up to length p + q − d and has exactly d components from that length on. H2: extremal words in the gcd-d case are exactly d − 1 constant residue-class columns interleaved with one non-constant coprime extremal column, the short column. H3: h ↦ z_{h,m} and w ↦ (|w|₁ + 1, |w| + 2) are mutually inverse between units h mod m and central words of length m − 2 over {0, 1}.

**Sources, all pinned in `sources/representations.tsv` and re-verified by SHA-256 before reading:** `cow-ch1-ms` (sha256 8b0490eb…), `acow-ms` (gzip sha256 24d07369…). Converted locally with Ghostscript 9/10 `ps2pdf` and `pdftotext -layout`; the conversions are working copies, not committed.

**Accuracy and completeness rule (frozen).** Every assertion in a library record carries one standing: `source-stated` (with registry ID, representation ID, manuscript page and the item number as printed in the manuscript), `independently-proved` (with the argument written in the record), `computational-evidence` (with the exact range and the script here) or `conjecture`. A finite enumeration never upgrades a general statement to proved. Each proved statement is also checked exhaustively on the frozen range below; a single mismatch refutes the stated form and is recorded, not repaired silently. Empty word, n < max(p, q), p = q and p = 1 boundary cases are stated explicitly.

**Frozen computational range.** Component counts: all 1 ≤ p, q ≤ 24, 0 ≤ n ≤ p + q + 2. Brute-force word counts: alphabets k = 2, 3, all p, q ≤ 7 and n ≤ 11 with k^n ≤ 200 000. Central-word bijection: all 2 ≤ m ≤ 60. Extremal gcd-case characterisation: brute force over k = 2, 3 for all p, q ≤ 8 with d > 1 and k^n ≤ 200 000.

**Budget.** One session, at most about three hours of work and no paid compute; stop earlier on a refutation that changes the question.

**Located source content (reading notes in my own words).**
- cow-ch1-ms p. 9, Proposition 1.3.5: two powers of words of lengths n and m agreeing on a common left factor of length n + m − gcd(n, m) are powers of one word. Its proof treats the coprime case by a residue-chase and passes to blocks of length d for the general case. Credited in the text to Fine and Wilf (1965).
- acow-ms p. 61, paragraph before Theorem 2.2.11: the period form of the Fine–Wilf theorem and the question of describing words of length k + ℓ − 2 with coprime periods k, ℓ.
- acow-ms pp. 61–62, Theorem 2.2.11: a word is central iff it has coprime periods k, ℓ with length k + ℓ − 2; for non-unary central w = p10q (p, q palindromes) the pair is {|p| + 2, |q| + 2} and unique. The proof notes such words use at most two letters.
- acow-ms p. 60, Corollary 2.2.9: central words are 0*, 1* and palindromes in P10P; the factorisation is unique.
- acow-ms p. 62, definition of z_{h,m} (a_n = ⌊(n+1)h/m⌋ − ⌊nh/m⌋, 1 ≤ n ≤ m − 2) and Proposition 2.2.12 (z_{h,m} is central with periods k, m − k where kh ≡ 1 mod m). Example 2.2.14: z_{5,18} with periods 7 and 11.
- acow-ms p. 63, Corollary 2.2.16: 2φ(m) standard words of length m and φ(m + 2) central words of length m.

Manuscript pages are those printed in the manuscript's running heads, not printed-edition pages (unknown).

## Entry 2 (2026-12-05): results against the frozen rule

**Range widening, recorded before running it.** The brute-force H2 range reached only 4 (k, p, q) cases. I added an exact check that enumerates words with both periods as colourings of the components of G(n; p, q) and covers k = 2, 3 and p < q ≤ 16 with gcd > 1 (44 cases). The original brute-force check is kept unchanged.

**Verdicts (`python3 check.py`, all 15 lines PASS, about 5 s).**
- H1 is proved (library/laws/fine-wilf.md). The argument: σ(i) = i + p mod q is one cycle, so G(p + q − 1) is connected, and its p + q − 2 edges make it a tree. The component count c(n; p, q) = n − max(0, n − p) − max(0, n − q) for coprime p, q and n ≤ p + q − 1 follows. The general case is a sum over residue columns mod d. The exact count of doubly periodic words is k^c. The computation agrees on the whole frozen range.
- H2 is proved. Extremal words for gcd d with p′, q′ ≥ 2 have d − 1 constant long columns and a non-unary short column with periods p′, q′. There are k^d(k − 1) of them, and none when one period divides the other. The computation agrees.
- H3 is proved via the rotation description a_n = [nh mod m ≥ m − h]. That description gives periods, palindromicity, height h − 1, the injectivity and count φ(m) of z, hence the bijection with inverse w ↦ |w|₁ + 1. It also shows that z_{h,m} *is* the 2-colouring of G(m − 2; h⁻¹, m − h⁻¹). The computation agrees.

**Not attempted or unknown.** The equivalence of the period characterisation with the standard-pair definition is taken from acow (Theorem 2.2.11) and not re-proved. Three or more periods and the Christoffel-path / Euclid interpretation of the tree are not attempted. No printed-edition locator is established.

**Next lever (for anyone).** Derive the P10P factorisation of Corollary 2.2.9 from the rotation window. Make the period-graph tree explicit as the Christoffel lattice path, so that the Euclidean algorithm on (p, q) contracts it. Extend the component-count method to three periods, where the graph has cycles below its threshold.

## Entry 3 (2026-12-05): the P10P split, from conjecture to proof

I had drafted an open conjecture that the rotation locates Corollary 2.2.9's split, so I tested it. The first guess, |p| + 2 = m − h⁻¹, failed on all 11756 non-unary words with 4 ≤ m < 200. The reverse, |p| + 2 = h⁻¹ mod m, held on all of them, with a unique split each time. It is now proved in library/constructions/central-words.md: the two reflections fixing p and q both act on residues as r ↦ 1 − h − r, and the four residues where the window indicator could flip lie outside the index ranges. The check was added to check.py, and all 16 lines pass. The failed first guess is recorded here and not elsewhere: it was a wrong orientation, not a method.
