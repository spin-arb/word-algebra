```toml
id = "binary-interior-tight-critical-gaps"
kind = "law"
notation = "w = w[0..n), p = p(w) its least period, r = w[0..p) its root, W = r^Z; point i (1 ≤ i ≤ n − 1) cuts w[0..i) | w[i..n); ρ(w, i) the central local period with letters outside w free; i critical if ρ(w, i) = p; w interior-tight if p ≥ 3 and two consecutive critical points are p − 1 apart (p − 2 non-critical points between them)"
standing = "independently-proved here (Lemmas O, T, L, R, Theorems 1 and 3, Corollaries 2, 4, 5; written proofs, no second reader); computational-evidence (checks C1-C6, zero failures); the definitions are source-stated (acow-ms pp. 249-253, as recorded in the dependencies)"
statement = "(1) Between its first and last critical points, the critical points of w are exactly the points whose residue mod p is critical in W. (2) For every order of the letters, the cut before the least conjugate of r is critical in W, so W has at least as many critical residues as r has letters. (3) Interior-tight words use exactly two letters. (4) A binary word with p ≥ 3 is interior-tight iff it has two critical points p − 1 apart iff some letter d occurs exactly once in r and at least twice in w; the gaps are then exactly (j + kp + 1, j + (k + 1)p), j the position of d in r, and there are |w|_d − 1 of them. (5) There are 2(⌊n²/4⌋ − 3) interior-tight binary words of length n ≥ 4."
hypotheses = ["finite words over a finite alphabet; points 1 ≤ i ≤ n − 1", "interior-tight requires p ≥ 3 (for p ≤ 2 there is no non-empty run of length p − 2)", "clause (1) covers only points between two critical points; boundary runs are not described"]
sources = ["acow; acow-ms; manuscript pp. 249-253 (central repetitions, ρ_α, critical points, Theorem 8.2.5 (iii)), p. 254 (a^m b a^m b a^m), p. 270 (Problem 8.2.4); not re-read here, used as recorded in the dependencies; printed-edition locators unknown"]
dependencies = ["library/laws/acow8-remaining-problems.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "research/factorisation-and-periodicity/binary-interior-tightness/LOG.md", "research/factorisation-and-periodicity/binary-interior-tightness/check.py"]
```

# Gaps of p − 2 between critical points: only two letters, only one isolated letter

Theorem 8.2.5 (iii) of Lothaire II says every p − 1 consecutive points of a word contain a critical one, and Problem 8.2.4 asks for words showing this is tight. The [acow8-remaining-problems record](acow8-remaining-problems.md) found that the literal question is answered trivially by runs at the ends of a word, while the printed example a^m b a^m b a^m attains the bound *between* two critical points. From exhaustive data it conjectured which binary words do that, and observed none over three letters. This record proves the conjecture, counts the words, and shows that over three or more letters there are none at any length.

## The idea: the interior of a word sees only its periodic extension

A word with period p sits inside the bi-infinite periodic word W = r^Z. Truncation can only lower a local period, by letting a short square hang off an end. Such an overhanging square, though, remains admissible at every point further towards that end (**Lemma O**). So if a point lies between two critical points, an overhang would spoil one of them. Between its first and last critical points the word's critical points are exactly the critical residues of W (**Lemma T**).

W has many critical residues. For any order of the alphabet, the cut before the least conjugate of r is critical, because a short square there would produce a smaller infinite suffix (**Lemma L**). The least conjugate starts with the least letter, so each letter of r yields a different critical residue.

An interior gap of p − 2 non-critical points covers every residue except two adjacent ones. So W has exactly two critical residues, adjacent ones, and r has at most two letters (**Theorem 1, Corollary 2**). Over two letters c, d the two critical cuts sit on either side of one d flanked by c-runs of lengths L and R. If d occurred twice per period, the square d c^L or c^R d would be shorter than p/2 on one side (**Lemma R**). So d is isolated: r is a conjugate of c^{p−1} d (**Theorem 3**).

## What is proved

- **Transfer (any alphabet).** Clause (1). As a by-product, the part of Theorem 8.2.5 (iii) concerning runs between critical points follows again: each such run is shorter than the largest gap between critical residues of W, which is at most p − 1 (Corollary 5).
- **Three or more letters.** No interior-tight word exists. Example abca has critical points {1, 2, 3}: points 1 and 3 are p − 1 apart, but the third letter's critical residue falls between them.
- **Binary characterisation.** Clause (4). The printed a^m b a^m b a^m is the case r = a^m b, |w|_b = 2, with its one gap (m + 1, 2m + 1). abba is the smallest instance (r = abb, d = a, gap (1, 3)).
- **Count.** Clause (5). A word is determined by d, p ≥ 3 and the position j of d in r subject to j + p ≤ n − 1, and summing min(p, n − p) over p gives the formula. Up to renaming, the counts for n = 4, 5, … are 1, 3, 6, 9, 13, 17, 22, …, ⌊n²/4⌋ − 3, matching the exhaustive counts recorded earlier for n ≤ 18.

Full proofs are in the [LOG](../../research/factorisation-and-periodicity/binary-interior-tightness/LOG.md).

## Confirmation

[check.py](../../research/factorisation-and-periodicity/binary-interior-tightness/check.py) is independent of the earlier investigation's code. Its rules were frozen before it was written. Every lemma was checked from the definitions with zero failures: Lemma O and Lemma T on all words over 2, 3 and 4 letters of lengths up to 16, 10 and 8 (564 764 overhang instances, 1 452 833 transfer points); Lemma L on every primitive root over 2, 3 and 4 letters of lengths up to 14, 9 and 7, and every order; Theorem 3 with its gap list on every binary word of length 3..20; Corollary 2 on all ternary words of length ≤ 13 and quaternary ≤ 9; the count for n = 4..20. The count formula was compared with earlier counts already seen before its check ran, and the LOG records that order.

## What this supersedes, and what is not shown

- The "conjecture" standing of the interior-tightness characterisation in [acow8-remaining-problems](acow8-remaining-problems.md) and its "false over three letters" remark are superseded by clauses (3) and (4). That record's text is not edited here.
- Runs at the ends of a word (before the first or after the last critical point) are not characterised.
- No second reader. No external source is read; the least-conjugate device is classical in critical-factorisation proofs but is not attributed here because no such source was read.
