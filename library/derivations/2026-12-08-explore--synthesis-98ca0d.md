```toml
id = "synthesis-2026-12-08-christoffel-critical-residues"
kind = "derivation"
notation = "n >= 2, h a unit mod n with 1 <= h <= n - 1, theta_j = j h mod n; W the bi-infinite word with W[j] = 1 iff theta_j >= n - h (0 otherwise); w = W[0..n) the lower Christoffel word 0 z 1 with central word z = z_{h,n} = W[1..n-1); q = h^-1 mod n in [1, n - 1]; cut i is the cut before W[i]; a residue i mod n is critical when the central local period of W at cut i is n (library/laws/binary-interior-tight-critical-gaps.md); a standard pair is an element of the closure of (0, 1) under Gamma(s, t) = (s, st), Delta(s, t) = (ts, t)"
standing = "T1, T2, T3 and C4: proved here (written proofs below, no second reader). C4 also uses Lemma T of library/laws/binary-interior-tight-critical-gaps.md (independently proved there, no second reader). The periods q and n - q of z are source-stated (acow Prop. 2.2.12, as recorded in library/constructions/central-words.md) and re-proved here. The standard factorisation at the cut q and O5 are computational evidence only. Novelty is not claimed: Christoffel words, their standard factorisation and critical factorisations are classical; no literature search was made for the link between them."
statement = "T1: W has exactly two critical residues, 0 and n - q; every other cut is the centre of a square of half-length q or n - q. T2: the conjugate of w that starts at the cut n - q is the upper Christoffel word 1 z 0. T3 (order rule): every standard pair (x, y) other than (0, 1) satisfies xy = z01 and yx = z10 with z = xy ^ yx; hence, when |x|, |y| >= 2, |x| = h^-1 mod m with h = |z|_1 + 1 and m = |x| + |y|. This proves the order rule that synthesis ab2bff (Corollary C) left as computational evidence. C4: in a finite word whose least period p has a Christoffel-conjugate root, the critical points between the first and last critical points are exactly the points in the two residues of T1, so the interior gaps have q - 1 and n - q - 1 non-critical points; a gap of p - 2 occurs iff h = 1 or n - 1, matching Theorem 3 of binary-interior-tight-critical-gaps. O5 (observation): standard episturmian roots with 3 or 4 letters never attain the bound of one critical residue per letter in the range checked."
hypotheses = ["two letters 0 < 1; Christoffel words as rotation codings with gcd(h, n) = 1", "T1-T2: n >= 2; T3: standard pairs over {0, 1} built from (0, 1); the order clause needs |x|, |y| >= 2 (the case of a letter is Corollary C of synthesis ab2bff)", "C4: p >= 3 and at least two critical points, as in binary-interior-tight-critical-gaps; boundary runs are not described", "O5: standard episturmian words sigma_delta(z) as in library/laws/episturmian-bwt-run-count.md, |delta| <= 8 (3 letters) and <= 6 (4 letters), length <= 4000"]
sources = [
  "acow; acow-ms; manuscript pp. 60-63; ch. 2, sec. 2.2.1; standard pairs, central words, Theorem 2.2.11, Proposition 2.2.12; as recorded in library/constructions/central-words.md and library/constructions/standard-sturmian-words.md",
  "acow; acow-ms; manuscript pp. 249-253; ch. 8, local periods and critical points; as recorded in library/laws/binary-interior-tight-critical-gaps.md",
  "Synthesis evidence: research/explore/synthesis-98ca0d/ (LOG.md, check.py, check2.py, diag.py and their .out files, mutants.out, findings.tsv)"
]
dependencies = ["library/laws/binary-interior-tight-critical-gaps.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/constructions/central-words.md", "library/constructions/standard-sturmian-words.md", "library/derivations/2026-12-08-explore--synthesis-ab2bff.md", "library/laws/episturmian-bwt-run-count.md"]
```

# Where a Christoffel word can be cut: its two critical factorisations and the order of its standard pair

## Why these records meet

Three records from 8 December look at a two-letter periodic word from different sides.

- [binary-interior-tight-critical-gaps](../laws/binary-interior-tight-critical-gaps.md) (#149) shows that inside a finite word only the bi-infinite periodic extension W = r^Z matters. Its Lemma L gives W one critical cut for each letter, before the least conjugate under each order of the alphabet.
- [Synthesis ab2bff](2026-12-08-explore--synthesis-ab2bff.md) (#131) reads a standard pair off its central word z as the two prefixes of z whose lengths are the periods of z. It could not prove which prefix comes first. It checked that the first has length h^-1 mod m, with h = |z|_1 + 1.
- [central-words](../constructions/central-words.md) writes z_{h,m} as a coding of the rotation by h on Z/m.

All three are statements about the same object, the rotation coding W. Two identities about the rotation settle the open order rule and decide when Lemma L's bound is exact.

## The two identities

Let theta_j = j h mod n. W[j] = 1 exactly when theta_j lies in the window B = [n − h, n − 1]. Since q h ≡ 1, shifting the index by q moves the rotation point up by one, and shifting by n − q moves it down by one:

> (+) theta_{j+q} = theta_j + 1,  (−) theta_{j+n−q} = theta_j − 1  (mod n).

Moving a point up by one changes its letter only from n − h − 1 (0 to 1) and from n − 1 (1 to 0). Moving it down by one changes its letter only from n − h and from 0. In index terms, using theta_{−q} = n − 1 and theta_{−1} = n − h:

> W[j + q] ≠ W[j] iff j ≡ −q or −q − 1;  W[j + n − q] ≠ W[j] iff j ≡ 0 or −1  (mod n).

Everything below is read off these two lines.

## 1. Critical cuts of a Christoffel periodic word (T1, T2)

**Theorem T1.** W has exactly two critical residues, 0 and n − q. Every other cut is the centre of a square of half-length q or n − q.

*Proof.* A square of half-length q centred at cut i means W[j + q] = W[j] for the q indices j = i − q, …, i − 1. By (+) this fails exactly when that window contains −q or −q − 1, that is, when i lies in the arc [−q, 0] of q + 1 residues. A square of half-length n − q centred at cut i fails exactly when the window i − (n − q), …, i − 1 contains 0 or −1, that is, when i lies in the arc [0, n − q] of n − q + 1 residues. The two arcs have n + 2 residues between them and together cover Z/n. They meet only at their two common endpoints, 0 and n − q, which are distinct because q ≢ 0. Every other cut therefore carries a square shorter than the period, and its local period is at most max(q, n − q) < n. By Lemma L of #149, W has at least two critical residues, one per letter. So 0 and n − q are both critical. ∎

**T2.** The conjugate that starts at the cut n − q is 1 z 0, the upper Christoffel word. *Proof.* By (−), W[n − q + j] differs from W[j] = w[j] only at j ≡ 0 and j ≡ −1. There w[0] = 0 becomes 1, and w[n − 1] = 1 becomes 0. ∎

So the two critical factorisations of the periodic word are the cut before the lower Christoffel word 0 z 1 and the cut before the upper one 1 z 0. They are the least conjugates under the two orders, exactly the cuts that Lemma L produces. Lemma L is sharp on every Christoffel class. The local periods of all other cuts are q and n − q (or smaller), which are the two periods of the central word.

**What the critical cut is not (refuted hypothesis).** The frozen hypothesis H3 also said that cutting w at n − q gives its standard factorisation into two Christoffel words. That is false in all 27 396 cases checked with n ≤ 300. The standard factorisation sits at the mirror cut q in every case checked (computational evidence only).

**The periods of z (re-proved).** z = W[1..n − 1) has periods q and n − q. For period q we need W[j + q] = W[j] for 1 ≤ j ≤ n − 2 − q, and by (+) the only failures are at j ≡ n − q − 1 and n − q, outside that range. For period n − q the range is 1 ≤ j ≤ q − 2, and the failures j ≡ 0 and −1 lie outside it. This is acow Prop. 2.2.12 as recorded in central-words. When q or n − q is 1 the other period is longer than z and holds vacuously.

## 2. The order of a standard pair (T3)

**Lemma.** Every standard pair (x, y) satisfies xy = z01 and yx = z10 for one word z.

*Proof.* (0, 1) has z empty. If xy = z01 and yx = z10, then Γ(x, y) = (x, xy) gives x·xy = (xz)01 and xy·x = x·yx = (xz)10. Δ(x, y) = (yx, y) gives yx·y = y·xy = (yz)01 and y·yx = (yz)10. ∎

In particular z = xy ∧ yx, the central word of Corollary C of ab2bff, and x y ends in 01 while y x ends in 10. When |x|, |y| ≥ 2, Corollary C gives x = z[:|x|] and y = z[:|y|] with {|x|, |y|} = {q, m − q}, where m = |x| + |y| and z = z_{h,m}, h = |z|_1 + 1 (central-words).

**Theorem T3.** |x| = q = h^-1 mod m.

*Proof.* Compute both orders from the identities with n = m. The word z[:q] z[:m − q] has W[1..q] followed by W[1..m − q]. Its letter at position q + t is W[t], where W[1..m] would have W[q + t]. By (+) these differ only at t ≡ −q and −q − 1, that is, at the last two positions t = m − q − 1 and m − q. W[1..m] = z W[m − 1] W[m] = z 1 0, so the concatenation is z01. The word z[:m − q] z[:q] has letter W[t] where W[1..m] has W[m − q + t], for 1 ≤ t ≤ q. By (−) these differ only at t ≡ 0 or −1, and neither occurs because q ≤ m − 2. So it is z10. By the Lemma, xy ends in 01, so |x| = q. ∎

This turns the "which order" paragraph of ab2bff from computational evidence into a theorem. It also answers the open item recorded there from central-words, deriving the standard pair from the rotation window, now including its order. The same shift by q that makes the cut n − q critical in T1 makes z[:q] the first word of the standard pair.

## 3. Back in a finite word (C4)

Let a finite word have least period p = n ≥ 3, with root conjugate to the Christoffel word w, and at least two critical points. By Lemma T of #149, the critical points between the first and the last are exactly the points whose residue is critical in W. By T1 (shifted by the conjugation) these are two residues at cyclic distance q and n − q apart. So consecutive interior critical points are separated alternately by q − 1 and n − q − 1 non-critical points. The largest interior gap is max(q, n − q) − 1. It equals p − 2 exactly when q or n − q is 1, that is, when h ≡ ±1 and the root is a conjugate of 0^{n−1}1 or 1^{n−1}0. This is the Christoffel case of Theorem 3 of #149. That theorem shows that every interior-tight word has such a root, so all of them are Christoffel. C4 adds the full gap pattern for every other Christoffel root.

## 4. Beyond two letters (O5, observation)

Lemma L's bound of one critical residue per letter is attained by every Christoffel class. Attaining it does not characterise them: for example 0011 has exactly two critical residues and is not balanced, and at length 16 only 8 of the 155 binary classes with exactly two critical residues are Christoffel. Standard episturmian words are the usual many-letter Sturmian analogue, and for their BWT, perfect clustering does generalise (the shell law of episturmian-bwt-run-count). They never attain the bound here. None of the 26 484 standard episturmian roots with exactly 3 letters (|delta| ≤ 8) or the 10 224 with exactly 4 letters (|delta| ≤ 6) has only |alph| critical residues. The shortest ternary one, 0102 (delta = 01, seed 2), has all 4 cuts critical. So T1 is specifically binary. No proof of O5 is offered.

## Checks (research/explore/synthesis-98ca0d)

The rules and checks K1-K5 were frozen in LOG.md before they ran. **K1** (T1) passed on all 27 397 classes with 2 ≤ n ≤ 300, including the explicit square at every other cut. **K2** (periods of z) failed as frozen on 596 cases. In all of them q ∈ {1, n − 1}, where one period exceeds |z| and the checker did not list it. This is a rule defect, kept: counted correctly, all 27 396 pass. **K3** failed as frozen on all 27 396 cases. The conjugate at n − q is 1 z 0 in every case, but the standard factorisation is at q, not n − q, so that half of H3 is refuted. **K4** (C4) passed its gated clause on all 3 650 binary words of length 4..18 with Christoffel-conjugate roots. 30 failures of a side comparison are all at p = 2, outside the hypothesis, also kept as a rule defect. **K5** is the O5 data. Mutant m1 (q + 1) and m3 (shifted residues) were caught. m2 was uninformative, since K3 already failed. **K6** (check2.py) was written after the frozen run, when the proof of T3 appeared, and is labelled as such. It checks the Lemma, the identity z = z_{h,m} and the order on 48 676 standard pairs with |x| + |y| ≤ 400, and the two concatenations on 47 880 central words with m ≤ 400. It found 0 failures.

## Not done

- A proof that the standard factorisation of w is at the cut q (checked to n ≤ 300).
- A proof of O5, or the exact number of critical residues of a standard episturmian root. For the smallest case, 0102, every cut is critical, but no general count is conjectured.
- The extremal number of critical residues of a binary class of length n, which is 8 at n = 16 (one class).
- No second reader; no literature search on critical factorisations of Christoffel words.
