+++
id = "structure.appcw8-maximal-repetitions"
kind = "structure"
notation = "w = a_1...a_n; w[i..j] a factor occurrence; p(x) minimal period, e(x) = |x|/p(x) exponent; a repetition is an occurrence with e >= 2; a maximal repetition (run) r = w[i..j] is a repetition that no one-letter extension inside w keeps at the same minimal period; R(w) the set of maximal repetitions; root of r: any factor of length p(r); cyclic roots: roots of length p(r)"
standing = "source-stated (appcw ch. 8, sec. 8.1, pp. 400-402); independently-proved (the uniqueness of the extension and the interval description below); computational-evidence (research/factorisation-and-periodicity/appcw8-periodic-structures/c1.out)"
statement = "Every repetition occurrence extends to exactly one maximal repetition with the same minimal period. Two distinct maximal repetitions with the same minimal period p overlap in fewer than p positions, so for fixed p they are separated runs of the relation w[k] = w[k+p]. A word of length m has minimal period p <= m/2 iff p is least with w[1..m-p] = w[p+1..m], iff p is least such that every length-2p factor is a square. A primitive u is never an internal factor of uu, and conversely."
hypotheses = ["finite words over any alphabet", "positions 1-based; 'contains a position l' means i <= l <= j"]
sources = [
  "appcw; appcw-ms; manuscript p. 400; ch. 8, sec. 8.1; positions, factors and occurrences, period, root, cyclic root (prefix and suffix cyclic roots), exponent, repetition, k-power, primitive, square, primitively-rooted square, the decomposition u^k v",
  "appcw; appcw-ms; manuscript pp. 400-401; ch. 8, sec. 8.1; Proposition 8.1.1 (two characterisations of a repetition of minimal period p <= m/2)",
  "appcw; appcw-ms; manuscript p. 401; ch. 8, sec. 8.1; definition of maximal repetition and the worked example in 1011010110110; extension to a unique maximal repetition; Theorem 8.1.2 (Fine and Wilf, pointer); Lemma 8.1.3; root in a factor, root on the right/left of a position; Corollary 8.1.4",
  "appcw; appcw-ms; manuscript p. 402; ch. 8, sec. 8.1; Proposition 8.1.5 with proof",
  "appcw; appcw-ms; manuscript p. 439; ch. 8, sec. 8.9 Notes (exponent is called order in acow ch. 8; maximal repetitions were called maximal periodicities by Main 1989 and runs by Iliopoulos et al. 1997)",
]
dependencies = ["library/laws/fine-wilf.md", "library/laws/appcw8-repetition-counts.md", "library/constructions/appcw8-longest-extension-frontier.md"]
evidence = ["research/factorisation-and-periodicity/appcw8-periodic-structures/LOG.md", "research/factorisation-and-periodicity/appcw8-periodic-structures/words.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c1_combinatorics.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c1.out"]
+++

# Maximal repetitions (runs)

Manuscript pages of `appcw-ms`; printed (2005) locators unknown.

## Formation (source-stated, p. 400-401)

For a word x write p(x) for its least period and e(x) = |x|/p(x) for its exponent. Any x can be written u^k v with u primitive, |u| = p(x), v a proper prefix of u, and e(x) = k + |v|/|u|. A factor occurrence r = w[i..j] is a **repetition** when e(r) >= 2. It is a **maximal repetition** when it cannot be lengthened by one letter on either side, inside w, without the least period growing. The chapter counts occurrences, so equal words at different places are different maximal repetitions.

Worked example (p. 401): in 1011010110110 the maximal repetitions are 10101 (period 2), the prefixes 10110101101 (period 5) and 101101 (period 3), the suffix 10110110 (period 3) and the three occurrences of 11. Brute force from the definition returns exactly these seven, and nothing else (c1.out, first line).

## Equivalent descriptions

- **Two characterisations (Proposition 8.1.1, source-stated).** A word of length m is a repetition of least period p <= m/2 iff p is the least shift with r[1..m-p] = r[p+1..m] (the Fine–Wilf style "shift" description), iff p is the least length such that every factor of length 2p is a square (the "run of squares" description). The two readings matter later because their Hamming analogues differ: the first gives K-repetitions, the second K-runs ([appcw8-hamming-repetitions-and-runs](appcw8-hamming-repetitions-and-runs.md)). Checked on all 321 940 pairs (r, p) for binary words up to length 14 and ternary up to 9.
- **Interval description (independently proved).** For fixed p, call a maximal interval of indices k on which w[k] = w[k+p] holds a *p-block*; it covers the factor from its first index to its last index plus p. A maximal repetition of least period p is exactly a p-block whose factor has length at least 2p and least period exactly p. Proof: inside a maximal repetition every shift by p agrees, so it lies in one p-block, and maximality forces it to be the whole factor of that block (one more letter on either side breaks the p-shift, and a smaller least period would contradict that p is least for the factor itself). Conversely a p-block factor of length >= 2p with least period p cannot be lengthened at period p, and a lengthening with a smaller least period p' < p would give the shorter factor period p' too. The implementation `maxreps_scan` uses this and agrees with the literal definition on all binary words up to length 12 and ternary up to 8.
- **Unique extension (source-stated, p. 401; follows from the interval description).** A repetition occurrence of least period p lies in exactly one p-block, so it extends to exactly one maximal repetition, of the same least period.

## Laws internal to the structure

- **Separation (Lemma 8.1.3, source-stated; the proof is only sketched as a case analysis).** Two distinct maximal repetitions with the same least period p overlap in fewer than p positions. In the interval description this is immediate: an overlap of p or more consecutive positions, both of period p, glues the two p-blocks into one. No counterexample among all binary words up to 14 and ternary up to 9; the largest overlaps seen are exactly p−1 for p = 1..4.
- **Corollary 8.1.4 (source-stated).** If two maximal repetitions both contain a position l and both have a root to the right of l (overlap the suffix after l in at least their period), they coincide or have different least periods. Consequently, at a fixed position and side, there is at most one maximal repetition per period, which is the counting device behind the frontier algorithm ([appcw8-longest-extension-frontier](../constructions/appcw8-longest-extension-frontier.md)).
- **Primitive words in their squares (Proposition 8.1.5, source-stated, proof on p. 402).** A primitive u occurs in uu only as a prefix and as a suffix. The converse is also true (if u = z^k with k >= 2, u occurs at offset |z|), so this is a characterisation of primitivity; both directions checked for binary words up to 12 and ternary up to 7. The source's proof goes through the commutation u = xy = yx; a second route is via Fine and Wilf ([fine-wilf](../laws/fine-wilf.md)): an occurrence of u at offset d, 0 < d < |u|, makes the prefix of uu of length |u| + d have the two periods d and |u|; that length is at least d + |u| − gcd(d, |u|), so g = gcd(d, |u|) is a period of it, hence of u, and g divides |u| with g < |u|, so u is a proper power (independently proved).
- **Fine and Wilf (Theorem 8.1.2)** is only quoted here; the repository's record is [fine-wilf](../laws/fine-wilf.md).

## Boundary cases

A word with no repetition (square-free words, which exist over three letters, Notes p. 440) has R(w) empty. A letter power a^n is a single maximal repetition of period 1. Maximal repetitions are occurrences; their number and the sum of their exponents are bounded linearly in n ([appcw8-repetition-counts](../laws/appcw8-repetition-counts.md)), which is what makes R(w) a compact encoding of every repetition: each square, cube or integer power occurrence lies in the unique maximal repetition of its least period.
