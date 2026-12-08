# Synthesis pass 98ca0d: critical residues of Christoffel and episturmian roots

Investigation `explore--synthesis-98ca0d`, mechanism `synthesis:christoffel-critical-residues`, entered alongside a hold on the recurring `synthesise` claim. Routine: swarm run 20261208T133013Z-98ca0d, "take one with preference for synthesise". Base: origin/master 940bb3e.

## Read

Deltas after 89a9938 (the last synthesis, #151): #149 binary-interior-tightness, #152 sp-maximiser-classification, #153 episturmian-bwt-run-count-closure, #154 fibonacci-shift-forced-phrases, #156 acow3-k-chop-avoidability. Records: library/laws/binary-interior-tight-critical-gaps.md (Lemmas O, T, L; Theorem 3), library/laws/episturmian-bwt-run-count.md and -closure.md, library/laws/strong-periodicity-maximisers.md, library/laws/acow3-chop-avoidability.md, library/laws/sturmian-copy-factorisations.md (headers and statements), and library/derivations/2026-12-08-explore--synthesis-ab2bff.md (standard pairs, #131).

## Exploration before freezing (recorded, not evidence)

Scratch scripts outside the repository, run before this log was frozen:

- Perfect clustering (BWT with k runs) for every order implied exactly k critical residues in the ranges tried, but only a handful of ternary and quaternary necklaces qualify, so this was dropped.
- Clustering for a single order does not imply exactly k critical residues (ternary abac: 4 residues).
- No functional relation between the BWT run count and the number of critical residues over binary necklaces of length <= 14.
- Every binary Christoffel class of length < 60 (1 085 classes) had exactly 2 critical residues; the standard episturmian roots over 3 and 4 letters never had exactly k.

These suggested the question below.

## Question (frozen 2026-12-08 ~13:55Z)

#149 Lemma L says the periodic extension W = r^Z of a primitive root r has a critical cut before the least conjugate for each order of the letters, so at least |alph r| critical residues. When is this bound attained? Hypotheses:

- H1 (to prove). Let w be the lower Christoffel word with n = |w| >= 2 and h = |w|_b, gcd(h, n) = 1, read as the rotation coding W[j] = b iff (j h mod n) >= n - h. Let q in [1, n-1] with q h = 1 mod n. Then every cut i of W other than 0 and n - q (mod n) is the centre of a square of half-length q or n - q, so W has exactly the two critical residues 0 and n - q.
- H2. q and n - q are periods of the central word u = w[1..n-1) (n >= 3), and min(q, n - q) is its least period.
- H3. The conjugate of w starting at the cut n - q is the upper Christoffel word b u a; splitting w at n - q gives two lower Christoffel words (the standard factorisation).
- H4 (corollary via #149 Lemma T). In a finite binary word whose root is a Christoffel conjugate, the critical points between the first and last critical points are exactly the points in the two residues; interior gaps are q - 1 and n - q - 1 non-critical points. A gap of n - 2 occurs iff q or n - q is 1, i.e. h = +-1 mod n, the root c^{n-1} d of #149 Theorem 3.
- O5 (observation only). Standard episturmian roots sigma_delta(z) over >= 3 letters have more than |alph| critical residues; binary roots that are not Christoffel can still have exactly 2.

## Frozen rules

- A relation is recorded only with a written argument; standing is one of proved here / computational evidence / observation. Novelty is not claimed: Christoffel words and their standard factorisation are classical; the critical-factorisation link has not been searched for in the literature.
- Oracles are brute force from definitions in check.py: local period at a cut of the bi-infinite W computed on a window of several periods; Christoffel words built as rotation codings; "lower Christoffel" tested by that construction, not by any library code.
- Checks (frozen before they run). K1: H1 for every coprime (h, n), 2 <= n <= 300, including the explicit square of half-length q or n - q at every other cut. K2: H2 for 3 <= n <= 300. K3: H3 for 3 <= n <= 300. K4: H4 on every binary word of length 4..18 whose least period p >= 2 has a root conjugate to a Christoffel word, using critical points of the finite word (letters outside w free) as in #149. K5: O5 counts, ternary |delta| <= 8, quaternary |delta| <= 6, materialised length <= 4000; binary necklaces of length <= 16 tabulated by number of critical residues. Pass criterion for K1-K4: zero failures. Failures are kept and reported.
- Mutants: m1 use q + 1 in K1's square lemma; m2 K3 split at q instead of n - q (must fail unless symmetric); m3 K4 with residues shifted by one. Each must produce failures.
- Budget: about 90 minutes. No web search planned.

## Results (appended after the frozen run, 2026-12-08 ~14:20Z)

Base correction: the hold commit moved origin/master to c0c494a before this log was frozen; the records read are unchanged between 940bb3e and c0c494a.

- **K1 passed:** 27 397 Christoffel classes, 2 <= n <= 300: critical residues exactly {0, n - q}, and every other cut is the centre of a square of half-length q or n - q. 0 failures. The written proof is in the derivation record (part 1): two rotation identities, theta_{j+q} = theta_j + 1 and theta_{j+n-q} = theta_j - 1.
- **K2 failed as frozen on 596 of 27 396 cases: a rule defect.** All 596 have q in {1, n - 1}, where n - q or q exceeds |u| = n - 2 and is a period vacuously; `periods()` lists only periods up to |u|. With such periods counted, 27 396 / 27 396 pass (diag.out). H2 is also source-stated (acow Prop. 2.2.12, as recorded in library/constructions/central-words.md) and is re-proved in part 1.
- **K3 failed as frozen on all 27 396 cases: half of H3 is false.** The conjugate at the cut n - q is b u a in every case (diag.out), but the split of w at n - q is never two lower Christoffel words. The split at q is (27 396 / 27 396). So the standard factorisation sits at the mirror cut q, not at the critical cut. The false half is kept as a refuted hypothesis.
- **K4:** the gated clause (interior critical points are exactly the two residues) passed on all 3 650 binary words of length 4..18 with a Christoffel-conjugate root. The frozen code also compared the presence of a gap p - 2 with min(q, n - q) = 1 without restricting to p >= 3; its 30 failures are all p = 2 (roots ab, ba), outside the hypothesis of #149 (diag.out). Rule defect, kept.
- **K5 (observation):** standard episturmian roots with exactly 3 or 4 letters: 0 of 26 484 (k = 3) and 0 of 10 224 (k = 4) attain |alph| critical residues; all exceed it. Binary: Christoffel classes are a minority of the classes with exactly 2 critical residues (e.g. n = 16: 8 of 155).
- **Mutants:** m1 caught (K1: 5 285 336 failures); m3 caught (K4: 1 770 against 30). m2 is uninformative because K3 already failed everywhere at baseline.
- **K6 (added after the frozen run, not frozen in advance):** check2.py. While writing part 1, the same identities gave a proof of the order rule left open by synthesis ab2bff (Corollary C: |x| = h^-1 mod m). Checked on 48 676 standard pairs with |x| + |y| <= 400 and 47 880 central words with m <= 400: 0 failures.
