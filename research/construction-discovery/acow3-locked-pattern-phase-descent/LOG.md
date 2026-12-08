# acow3-locked-pattern-phase-descent

Investigation `construction-discovery--acow3-locked-pattern-phase-descent`, mechanism `acow3-problem-3.2.2-locked-patterns-w1`. Master pin at claim: 6319de43c41ce5f794590aa230dd97a1928ed490. Draws on `library/constructions/acow3-universal-pattern-avoider.md` and `research/construction-discovery/acow3-universal-avoider-morphisms/` at that pin.

## Question (frozen before any run)

Problem 3.2.2 (acow-ms p. 116) asks to show that every locked pattern (AG(p) connected) is 4-avoidable, with the hint that w(1) avoids locked patterns, to be shown by modifying Lemma 3.2.7 (pp. 106-107). The earlier census found no locked pattern encountered by w(1) on prefixes, with 13 four-variable cells undecided. Questions:

- Q1. Does w(1) avoid every locked pattern? Give a complete proof or an exact counterexample.
- Q2. Which property of w(1) carries the proof, and to which other words does it transport?
- Q3. Sharpness: the alphabet size 4, and whether the property extends from locked patterns to non-locked ones.
- Q4. Settle the 13 undecided cells of the earlier census.

## Source pins

- acow-ms (sources/representations.tsv row acow-ms): livre.ps.gz sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e, re-fetched 2026-12-08 and matched; livre.ps sha256 8b0beed1c00ddd2aaa8185bc9c24a72fe2eb392013615fae4f5ecc4833c20218 matched. Local working copy converted with ps2pdf and pdftotext in /tmp only; nothing committed. Pages read: 102-103 (AG(p), free sets, reduction), 106-108 (phi_k, w(k), Lemmas 3.2.6-3.2.8), 116 (Problems 3.2.1-3.2.3).
- Literature named only by bibliographic metadata unless stated otherwise.

## Hypotheses (frozen)

- H1. Parity lock: in any encounter h(p) of a locked pattern p in w(1), every |h(x)| is even.
- H2. Two-phase coding: w(1) = phi(w(1)) and w(1) = a_0 psi(w(1)) for injective letter-to-block maps phi, psi of length 2.
- H3. H1 and H2 give an infinite descent, so w(1) avoids all locked patterns.

## Decision rules (frozen)

- A theorem is recorded as independently-proved only with a complete written argument in the law record; finite computation is verification, never proof.
- Check every identity used by the proof (H2, the letter-parity rule) on the prefix of length 2^16 of w(1), and on every transported example on a prefix of length at least 2^14.
- Exact counterexample rule: an encounter claimed anywhere must be exhibited with h and position and re-verified.
- Q4: the 13 cells are settled only if each is checked to be locked by an exact AG computation; then the theorem decides them.
- Sharpness of 4 is claimed only from a cited published result or an exhaustive search that terminates; a search stopped by a cap is `unknown`.
- Budget: 60 CPU-minutes total; any single search capped at 10 minutes.

## Runs and results (appended below; the rules above are not edited)

### Reading (2026-12-08)

The local working copy of pp. 102-103, 106-108 and 116-118 was read. The page with Problem 3.3.4 (PDF page 127, running head 117) was rendered to an image, because the text extraction drops the Greek letters. The pattern there is αβζ1βγζ2γαζ3βαζ4αγ, renamed here abwbcxcaybazac. Literature: Ochem and Pierron, arXiv:2502.20774v2, sec. 2, was read (it describes the Baker-McNulty-Taylor word b4). The Wikipedia page "Unavoidable pattern" was read as a secondary pointer only. Baker, McNulty and Taylor 1989 itself was not read.

### Q1-Q3: proof

The parity-lock idea came before any run. H1 and H3 are proved, generalised to the phase-descent theorem for any d >= 2 under (A) and (B), in `library/laws/acow3-locked-patterns-phase-descent.md`. H2 is proved there too. The proof replaces the hint's decisive words with the phase-1 coding psi_1(c) = b_{i(c)} a_{1-t(c)}.

### Runs

- `check.py` -> `runs/check.out`:
  - C1: on 2^16 letters, the parity tag, w = phi(w) and w = a0 psi(w) hold, and phi and psi are injective.
  - C2: w(1) = b4 after renaming, on 2^16 letters.
  - C3: all 13 unknown cells are locked by the exact AG computation. The AG computation agrees with the census column on all 974 k = 1 rows. None of the 753 locked rows is encountered.
  - C5: abwbcxcaybazac (Problem 3.3.4) and abwbaxbcyaczca (the Wikipedia form) are both locked. abcdadcb and abcbabc are not locked. Their encounters are re-verified.
- `transport.py` -> `runs/transport.out`:
  - T(2, id), T(2, swap), T(3, id) and T(3, 3-cycle) satisfy (A) and (B) on 2^14 letters.
  - Among 184 patterns (82 locked), the encounters found on a 300-letter prefix with images of length at most 4 are all non-locked. This is a sanity check, not proof.
  - At d = 2, beta = swap has the same length-16 factor set as w(1) after renaming (ad hoc check, logged here). It is not a new subshift.
- `classify2.py` -> `runs/classify2.out`: 48 pairs of morphism and start letter satisfy (A) and (B) at d = 2 over 4 letters, on 2^12 letters. They form one class up to renaming, by length-16 factor sets.
- CPU: under 1 minute in total. The budget was respected.

### Verdicts

- **Q1 (proved):** yes. w(1) avoids every locked pattern.
- **Q2 (proved):** the carrying property is (A) and (B), the phase-descent theorem. It transports to any d and to tagged Toeplitz words.
- **Q3:**
  - The bound 4 is attained (Problem 3.3.4, source-stated).
  - At d = 2 the mechanism needs at least 4 letters (proved).
  - Within the mechanism, the four-letter case is unique up to renaming (computational evidence, length-16 factor sets).
  - For non-locked patterns, the descent gives an invariant: a minimal occurrence labels at least two components differently (proved). The class of non-locked patterns that w(1) avoids remains open.
- **Q4 (settled by Q1):** the 13 cells are avoided.

No second reader.

### Addendum after rebase onto master 9ad520f2

C7 was added to `check.py` (rerun; C1-C5 output unchanged): all 18 index-4 patterns of `library/laws/four-variable-pattern-avoidability-index.md` are locked.
