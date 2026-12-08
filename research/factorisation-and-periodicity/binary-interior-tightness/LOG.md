# Investigation log: which words have p − 2 non-critical points between two critical points

Investigation `factorisation-and-periodicity--binary-interior-tightness` (mechanism `acow8-problem-8-2-4-interior-tightness-proof`). Append-only. Opened 2026-12-08 by a scheduled take-one preferring factorisation and periodicity (run 20261208T124645Z-51c970). Draws on research/factorisation-and-periodicity/acow8-remaining-problems at 0c7c0e41 (provenance only; no file of it is changed), whose delta named "a proof of the binary interior-tightness characterisation" as a next step.

## Question (frozen at claim time)

Is conjecture H2 of acow8-remaining-problems true for every length: a binary word w with p = p(w) ≥ 3 has two consecutive critical points at distance p − 1 (an "interior gap" of p − 2 non-critical points) iff some letter occurs exactly once in the root a_1…a_p and at least twice in w? How many such gaps does a word have, and what survives over three or more letters?

## Definitions (as frozen in the draws-on LOG; no source is re-read here)

w = a_1…a_n (here 0-based w[0..n)), points 1 ≤ i ≤ n − 1 (point i cuts w[0..i) | w[i..n)). ρ(w, i) is the least q ≥ 1 such that w[t] = w[t + q] for every t with i − q ≤ t < i, 0 ≤ t and t + q < n (letters outside w are free; acow-ms pp. 249-252 as recorded in library/laws/acow8-chapter-problems.md). By Theorem 8.2.5 the maximum of ρ over the points is p(w); point i is critical if ρ(w, i) = p(w). Interior-tight: p ≥ 3 and two consecutive critical points at distance p − 1. W = r^Z is the bi-infinite word with period r = w[0..p); ρ_W(k) is the least q with W[k − q..k) = W[k..k + q); a residue k mod p is critical in W if ρ_W(k) = p.

## Order of work (honest provenance)

1. Exploratory, before any proof: /tmp scratch check that in binary words of length ≤ 16 every pair of critical points at distance p − 1 (consecutive or not) has w[i..i+p) = c^{p−1}d (455 pairs, no exception); and explore3.py (kept here) found no interior-tight word using three letters among ternary words of length ≤ 12 (output not kept; it printed 0 at every length 3..12). Neither carries a verdict.
2. The proofs below were written by hand.
3. Confirmation rules C1-C5 were frozen next (below), before check.py was written or run.

## Frozen confirmation rules (set before check.py was written)

check.py implements ρ, the least period and the cyclic ρ_W from the definitions above, independently of acow8-remaining-problems/rp.py. Any failure refutes the corresponding proof and stops reporting of that clause.

- C1 (overhang lemma). For every word over 2 letters of length ≤ 16, 3 letters ≤ 10, 4 letters ≤ 8: at every point k with q = ρ(w, k) < p where q > n − k (the minimal square overhangs the right end), ρ(w, k') ≤ q for every point k' > k; mirror statement with q > k and every k' < k.
- C2 (transfer). Same ranges: for every point k with first critical point ≤ k ≤ last critical point, ρ(w, k) = min(ρ_W(k mod p), p) (ρ_W ≤ p always, so this is ρ_W).
- C3 (Lyndon cuts). Every primitive word r of length 2..14 over 2 letters, 2..9 over 3, 2..7 over 4: for every total order of the alphabet, the residue of the cut before the Lyndon conjugate of r is critical in r^Z; hence the number of critical residues is at least the number of distinct letters of r.
- C4 (binary characterisation and count). Every binary word of length 3..20 with p ≥ 3: interior-tight iff some letter d occurs exactly once in w[0..p) and at least twice in w; when it does, the interior gaps of length p − 1 are exactly the pairs (j + kp + 1, j + (k+1)p) with j the position of d in the root and j + (k+1)p ≤ n − 1, so their number is |w|_d − 1. Also: any two critical points at distance p − 1 (not necessarily consecutive) occur only in such words.
- C5 (three or more letters). No word using three or more letters is interior-tight: ternary words of length ≤ 13, quaternary ≤ 9 (all words, not up to renaming).

Budget: 40 CPU minutes on 4 cores; no widened re-run without a new frozen rule.

## Post-hoc rule C6 (added after C1-C5 were frozen, before any full run)

While writing up the proof of C4 the number of interior-tight binary words of length n was derived as 2(⌊n²/4⌋ − 3) for n ≥ 4 (count pairs (p, j) with p ≥ 3, 0 ≤ j ≤ p − 1, j + p + 1 ≤ n, times two labellings), and compared by eye with acow8-remaining-problems/r1b.out (counts up to renaming, n = 4..18: 1, 3, 6, …, 78), which had already been seen. C6: check.py's C4 output must report interior-tight = 2(⌊n²/4⌋ − 3) for every n = 4..20.

## Proof

Notation: w = w[0..n), p = p(w), r = w[0..p) (primitive, since a root r = v^e with e ≥ 2 would give w the period |v| < p), W the bi-infinite word with W[t] = r[t mod p], so w[t] = W[t] for 0 ≤ t < n. "q is admissible at point k of w" means w[t] = w[t + q] for all t in [k − q, k) ∩ [0, n − q); ρ(w, k) is the least admissible q, and ρ(w, k) ≤ p always (p is admissible everywhere). In W, q is admissible at k if W[k − q..k) = W[k..k + q).

**Lemma O (overhang).** If q is admissible at k and q > n − k, then q is admissible at every point k' > k. If q is admissible at k and q > k, then q is admissible at every point k' < k.

Proof. If q > n − k then k > n − q, so the constraint range at k is [max(0, k − q), n − q). For k' > k it is [max(0, k' − q), n − q), a subset. If q > k the constraint range at k is [0, min(k, n − q)); for k' < k (so k' − q < 0) it is [0, min(k', n − q)), a subset. ∎

**Lemma T (transfer).** If i ≤ k ≤ i' with i, i' critical points of w, then ρ(w, k) = ρ_W(k).

Proof. A q admissible in W at k is admissible in w at k (w's constraints are a subset of W's, letters outside w being free), so ρ(w, k) ≤ ρ_W(k) ≤ p. If q = ρ(w, k) < p, then q ≤ n − k: otherwise Lemma O makes q admissible at i' (or k = i'), giving ρ(w, i') < p. Likewise q ≤ k, by i. Then the constraint range is all of [k − q, k), w[k − q..k + q) = W[k − q..k + q), and q is admissible in W: ρ_W(k) ≤ q. ∎

So between its first and last critical points, the critical points of w are exactly the points whose residue mod p is critical in W.

**Lemma L (least conjugates).** Fix any total order on the letters, extended lexicographically to right-infinite words. Let s be such that r_s = W[s..s + p) is the least conjugate of r. Then the residue s is critical in W. Consequently W has at least as many critical residues as r has distinct letters.

Proof. Distinct residues t ≢ s give distinct infinite words W[t..) (r primitive), and W[s..) = r_s^ω is the least of them. If q < p were admissible in W at s, with x = W[s..s + q) = W[s − q..s), then W[s..) = x W[s + q..) and W[s − q..) = x W[s..). Since W[s..) < W[s + q..) (s + q ≢ s), W[s − q..) < W[s..), contradicting minimality. The least conjugate begins with the least letter of r (a conjugate beginning at an occurrence of that letter is smaller than one that does not). Different least letters therefore give residues s with different letters W[s], hence different residues. ∎

**Theorem 1 (any alphabet).** If p ≥ 3 and i < i' = i + p − 1 are consecutive critical points of w, then the critical residues of W are exactly i − 1 and i (mod p).

Proof. i and i' are critical in W (ρ(w, ·) ≤ ρ_W ≤ p), and i' ≡ i − 1. The points i + 1, …, i + p − 2 are non-critical and, by Lemma T, so are their residues, which are all residues other than i − 1 and i. ∎

**Corollary 2.** An interior-tight word uses exactly two letters. No word over three or more distinct letters is interior-tight, at any length. (By Lemma L and Theorem 1, r has at most two letters; p ≥ 3 excludes one.) This settles the "false over three letters (abca)" remark of acow8-remaining-problems: there is nothing to characterise there.

**Lemma R (binary run lemma).** Let W be binary over {c, d} with period p, and let a d at position e have c-runs of lengths L ≥ 1 on its left and R ≥ 1 on its right (so W[e − L − 1] = W[e + R + 1] = d). If L ≤ R then ρ_W(e) ≤ L + 1 (x = d c^L at the cut before the d); if R ≤ L then ρ_W(e + 1) ≤ R + 1 (x = c^R d at the cut after it). If d occurs at least twice per period, L + 1 and R + 1 are two distinct terms of the cyclic sequence of gaps between consecutive d's, which sums to p; so min(L, R) + 1 ≤ p/2 < p and one of the two cuts around this d is not critical.

Proof. Cut e: left ends d c^L, right begins d c^R d; when L ≤ R both have d c^L at the relevant end. Cut e + 1: left ends d c^L d, right begins c^R d; when R ≤ L both have c^R d at the relevant end. ∎

**Theorem 3 (binary characterisation).** Let w be binary with p = p(w) ≥ 3. The following are equivalent:
(a) w is interior-tight (consecutive critical points at distance p − 1);
(b) w has two critical points at distance p − 1;
(c) some letter d occurs exactly once in r and at least twice in w.
When they hold, with j the position of d in r: the critical pairs at distance p − 1, and the interior gaps of p − 2 non-critical points, are exactly (j + kp + 1, j + (k + 1)p) for j + (k + 1)p ≤ n − 1; there are |w|_d − 1 of them.

Proof. (a) ⇒ (b) is immediate.
(b) ⇒ (c). Let i, i + p − 1 be critical. Both are critical in W and i + p − 1 ≡ i − 1. ρ_W ≥ 2 at both forces W[i − 2] ≠ W[i − 1] ≠ W[i], so, binary, W[i − 2] = W[i] = c and W[i − 1] = d with c ≠ d. Lemma R applied to the d at e = i − 1 shows that d cannot occur twice per period, so d occurs exactly once in the length-p window r. In w, d occurs at i − 1 ≥ 0 and i + p − 1 ≤ n − 1: twice. This also shows i − 1 ≡ j, i.e. i = j + kp + 1.
(c) ⇒ (a) and the list. w is the length-n prefix of (c^j d c^{p−1−j})^ω and d occurs at j, j + p, …; |w|_d ≥ 2 means j + p ≤ n − 1. For each k with P = j + (k + 1)p ≤ n − 1 put P' = j + kp + 1. At P (before a d): for 1 ≤ q ≤ p − 1, t = P − q lies in the constraint range (t + q = P < n) and w[P − q] = c ≠ d = w[P], so ρ(w, P) = p. At P' (after the d at P' − 1): t = P' − 1 lies in the range (t + q ≤ P' + p − 2 < n), and w[P' − 1 + q] = c ≠ d, so ρ(w, P') = p. Every point strictly between (there are p − 2 ≥ 1) has c on both sides, so ρ = 1. Hence (P', P) are consecutive critical points at distance p − 1. Conversely every pair from (b) has this form by the previous paragraph, and the number of k is |w|_d − 1. ∎

**Corollary 4 (count).** For n ≥ 4 there are exactly 2(⌊n²/4⌋ − 3) interior-tight binary words of length n.

Proof. By Theorem 3 they are the prefixes of length n of (c^j d c^{p−1−j})^ω with d ∈ {a, b} (c the other letter), p ≥ 3, 0 ≤ j ≤ p − 1, j + p ≤ n − 1. Such a word has least period p (a period q < p would need w[j + q] = d, but j < j + q < j + p ≤ n − 1 and the only d's are p apart), so (d, p, j) is recovered from the word and distinct triples give distinct words. For fixed p the number of j is min(p, n − p); Σ_{p=3}^{n−1} min(p, n − p) = ⌊n²/4⌋ − 1 − 2. ∎

**Corollary 5 (the interior half of Theorem 8.2.5 (iii), reproved).** Between the first and last critical points, a run of consecutive non-critical points is at most (largest cyclic gap between consecutive critical residues of W) − 1, by Lemma T; with at least two critical residues (Lemma L, r having two or more letters when p ≥ 2) this is ≤ p − 2. The boundary runs (before the first and after the last critical point) are not covered by this argument.

Remarks on standing. All five statements are proved here from the definitions; no external source is read. Using lexicographically least conjugates to find critical points is the classical device behind critical-factorisation proofs, but no source for it is read in this investigation, so nothing above is attributed. No second reader.

## Results C1-C6 (2026-12-08)

- C1/C2 (C1C2.out): 564 764 overhang instances and 1 452 833 transfer points over the three ranges; zero failures.
- C3 (C3.out): every (primitive word, order) pair for 2 letters p ≤ 14, 3 letters p ≤ 9, 4 letters p ≤ 7 (largest: 393 120 pairs at 4 letters, p = 7); zero failures, and the critical-residue count is never below the letter count.
- C4 (C4.out): every binary word of length 3..20 with p ≥ 3 agrees with H2; the interior gaps and the distance-(p − 1) pairs are exactly the predicted (j + kp + 1, j + (k + 1)p), |w|_d − 1 of them; no distance-(p − 1) pair outside H2 words. Zero failures.
- C5 (C5.out): no interior-tight word using three or more letters (ternary n ≤ 13, quaternary n ≤ 9).
- C6: the interior-tight count equals 2(⌊n²/4⌋ − 3) for every n = 4..20 (156 at n = 18, which is twice the 78 up-to-renaming count in r1b.out; 194 at n = 20).

Verdict: H2 is a theorem (Theorem 3), with the gap list and count; over three or more letters there are no interior-tight words at all (Corollary 2).

## Remaining

- A second reader for Lemmas O, T, L, R and Theorem 3.
- The boundary analogue: which words attain p − 2 in the run before the first critical point (Z_2 = p − 1, Corollary 8.2.6); Lemma O suggests the overhang squares there are what Lemma T excludes in the interior.
- library/laws/acow8-remaining-problems.md still calls the characterisation a conjecture; that file is outside this claim's paths. The new law record says it supersedes that wording.
