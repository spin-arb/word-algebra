```toml
id = "synthesis-2026-12-08-bwt-marked-morphism-keys"
kind = "derivation"
notation = "(A, <) a totally ordered alphabet, x in A, B a finite alphabet. phi: B -> A^+ is x-marked if phi(b) = x v_b with v_b in (A minus x)^* and b -> phi(b) injective. lambda(b) = last letter of phi(b). b <_phi c iff phi(b) x <_lex phi(c) x. Interior keys: the nonempty suffixes s of the words v_b; B_s = {b : s is a suffix of v_b}; rho_s(b) = the letter just before s in phi(b). The block key has B_K = B and rho = lambda. Key order: s before t iff s x^omega <_lex t x^omega. pi_C erases the letters outside C. BWT_<(u) the last column of the sorted rotations of a primitive word u; r the number of runs; L = BWT_{<_phi}(w). t the longest common suffix of all v_b; K* = t if t is nonempty, else the block key; (G): rho_{K*} injective on B. N_int the number of interior keys. Delta(w) = r(BWT_< phi w) - r(BWT_< w) when B is a sub-alphabet of A with the induced order."
standing = "T1, T2, T3, T4a, T4d: proved here (no second reader). T4b: proved here from part A of library/laws/bwt-run-sensitivity-k-letters.md (independently proved, no second reader). T4c: conjecture with computational evidence. O1: exhaustive over primitive binary words n <= 12 and proved by T1. Evidence: research/explore/bwt-marked-morphism-keys/ (check.py, k1.out, k3post.out, k5.out, k6.out, k7.out, mutants.out). One frozen check (K3ii, a sharper clustering bound) failed; it is kept and reported, and the bound stated here is the post-freeze repair."
statement = "For an x-marked phi and primitive w over B: (T1) BWT_<(phi w) = [product over interior keys s whose first letter is below x, in key order, of rho_s(pi_{B_s}(L))] . lambda(L) . [the same over keys whose first letter is above x]; phi(w) is primitive and D_x(phi w) = w. (T2) For b != c in B exactly one key K has b, c in B_K and rho_K(b) != rho_K(c): the block key if lambda(b) != lambda(c), otherwise the longest common suffix of v_b and v_c. (T3) BWT_<(phi w) is lambda(L) with constant blocks inserted whose lengths depend only on the Parikh vector of w, for every w, iff lambda is injective; for w perfectly clustering for <_phi, BWT_<(phi w) is a function of the Parikh vector of w and r(BWT_< phi w) <= sum_K r(rho_K(B_K listed in decreasing <_phi order)) <= |phi(B)| total length. (T4, B a sub-alphabet of A with the induced order) (a) if (G) holds and <_phi is < or > on B, then 0 <= Delta(w) <= N_int for every primitive w; (b) if (G) holds and <_phi is neither, Delta is unbounded; (c) conjecture: if (G) fails, Delta is unbounded; (d) if |B| = 2, (G) and the order condition always hold. (O1) For phi = (ab, a) over a < b, bwt(phi w) = E(bwt(w)^R) a^{|w|_a}, E the letter exchange; the form printed in FRSU Lemma 20 omits E."
hypotheses = ["phi injective on letters; images begin with the marker x, which occurs nowhere else in any image; images ending with x and containing it nowhere else are conjugate to this case and give the same BWT", "w primitive and nonempty, read cyclically; not every letter of B need occur in w", "T4: B a subset of A carrying the induced order, so that r(BWT_< w) is defined; T4b needs |B| >= 3 and uses the episturmian witnesses of part A", "T3's clustering clause: perfectly clustering means BWT_{<_phi}(w) non-increasing for <_phi"]
sources = [
  "G. Fici, G. Romana, M. Sciortino and C. Urbina, On the impact of morphisms on BWT-runs, CPM 2023, LIPIcs 259, paper 10 (open access, doi 10.4230/LIPIcs.CPM.2023.10); PDF sha256 d3b248968605e941a98df410231215ae8f5f97ce2ca0e31ac4b77e31f06f6962; Lemma 19 and Lemma 20 (p. 10:8), Theorem 21 (p. 10:9)",
  "Synthesis evidence: research/explore/bwt-marked-morphism-keys/ (LOG.md, check.py, k1.out, k3post.out, k5.out, k6.out, k7.out, mutants.py, mutants.out, findings.tsv)"
]
dependencies = ["library/laws/episturmian-bwt-shells.md", "library/laws/bwt-run-sensitivity-k-letters.md", "library/laws/return-derivation-branching-bwt.md", "library/laws/episturmian-bwt-run-count.md"]
```

# When the BWT of a morphic image factors through the BWT of the preimage

Three records prove formulas for the Burrows-Wheeler transform of a morphic image, and they all make the same move without saying so. The [shell law](../laws/episturmian-bwt-shells.md) (S1) cuts mu_x(w) at every x. The [block-sorting criterion](../laws/bwt-run-sensitivity-k-letters.md) (C) cuts phi(w) at block starts and controls the rest by bounded lookahead. [Return derivation](../laws/return-derivation-branching-bwt.md) (L1) reads the rows that begin with a factor u as the BWT of the derived word. Each describes the rows that start at a cut. None says, in general, what the *other* rows look like, and that is where the question "does the BWT of the image factor through a coarse observation of the preimage?" is actually decided.

For morphisms whose images all begin with one marker letter x that occurs nowhere else in them, the answer is complete and short. The BWT of phi(w) is assembled from copies of one word, the BWT of w under an order that phi induces, each copy projected to a sub-alphabet and relabelled. Which coarse observations the image factors through can then be read off the shapes of the images.

## Setting

phi(b) = x v_b, with no x in any v_b, and distinct images. Write lambda(b) for the last letter of phi(b). The complete return words phi(b) x to x form a prefix code: x occurs in phi(b) x only at its two ends. So for infinite words u, v over B first differing at letters b != c, phi(u) and phi(v) compare as phi(b) x and phi(c) x do. This defines the *induced order* <_phi on B, and phi is strictly order-preserving from (B^omega, <_phi) to (A^omega, <).

A row of the BWT matrix of phi(w) starts inside some block phi(b). Its *key* is the rest of that block: phi(b) itself for a row at a block start, a nonempty suffix s of v_b otherwise. For an interior key s, B_s is the set of letters whose v_b ends in s, and rho_s(b) is the letter in front of s in phi(b).

## T1. The key decomposition (proved)

**Theorem T1.** For primitive w over B, with L = BWT_{<_phi}(w),

BWT_<(phi w) = [rho_s(pi_{B_s} L) over interior keys s with s_1 < x, in key order] . lambda(L) . [rho_s(pi_{B_s} L) over interior keys with s_1 > x, in key order],

where s precedes t in key order iff s x^omega <_lex t x^omega.

*Proof.* phi(w) is primitive: x marks exactly the block starts, so a rotation fixing phi(w) maps blocks to blocks and, phi being injective on letters, induces a nontrivial rotation fixing w. Take the row starting at offset j of the block of w_i. It reads s . phi(R)^omega, where s is its key and R is the rotation of w starting at i + 1.

*Rows at block starts* (j = 0) begin with x. They are phi(R')^omega for the rotation R' starting at i, so they sort as the rotations of w under <_phi. The letter before such a row is the last letter of the previous block, lambda(w_{i-1}). Reading these letters in row order gives lambda applied to the BWT of w under <_phi: the block part is lambda(L). It is the x-block of the BWT, and the derived word D_x(phi w) is w. This is L1 of return derivation, with last-letter map lambda.

*Interior rows* (j >= 1) begin with a letter of v_b, not x, so they lie before or after the block part according to their first letter. Two interior rows with keys s != t compare as s x^omega and t x^omega. If neither key is a prefix of the other, the keys decide. If s is a proper prefix of t, the next letters are x (the start of phi(R)) against a letter of t, which is not x. Both comparisons are decided at the same place with the same letters. Rows with the same key s compare as phi(R) does, that is, as the rotations R under <_phi. The rotation R starting at i + 1 is preceded in w by w_i = b, and the row's own preceding letter is rho_s(b). So listing the rows with key s in order means walking through L, keeping the letters in B_s and replacing each b by rho_s(b): the output is rho_s(pi_{B_s} L). ∎

*Special cases.* For mu_x (v_x empty, v_y = y), each interior key y has B_y = {y} and rho = x, <_phi = <, and lambda is the identity. T1 then reads x^{|w|_{<x}} . BWT(w) . x^{|w|_{>x}}, which is the shell law S1. For (ab, abb) over a < b, the block part lambda(L) is constant b^n. The key b collects both letters with rho = identity, so the whole BWT(w) reappears there, and the key bb contributes a^{|w|_b}.

## T2. Every pair of letters is separated by exactly one key (proved)

Call a key K a *separator* of b != c if both lie in B_K and rho_K(b) != rho_K(c).

**Lemma T2.** Exactly one key separates b and c: the block key if lambda(b) != lambda(c), otherwise the longest common suffix t of v_b and v_c.

*Proof.* The keys containing both letters are the block key and the nonempty common suffixes of v_b and v_c. For a proper suffix s of t, the letter in front of s lies inside t in both images, so rho_s agrees on b and c. For s = t, if both v_b and v_c are longer than t, the letters in front of t differ by maximality. If t = v_b, the letter in front is x in phi(b) and a letter of v_c (not x) in phi(c). Both cannot equal t, because the images are distinct. So t separates whenever t is nonempty. Finally lambda(b) = lambda(c) iff t is nonempty: two empty v's would give equal images, and one empty v gives lambda = x against a letter other than x. ∎

So the image's BWT always carries the full information of L, but distributed across keys. The ways it can be distributed are exactly what the observations below measure.

## T3. Factoring through the Parikh vector (proved)

**Corollary T3.** (i) BWT_<(phi w) is lambda(L) with constant blocks inserted at fixed key positions, with lengths given by the Parikh vector of w, for every w, iff lambda is injective. (ii) If w is perfectly clustering for <_phi, then BWT_<(phi w) depends only on the Parikh vector of w, and r(BWT_< phi w) <= sum over keys K of r(rho_K(B_K listed in decreasing <_phi order)), which is at most the total image length.

*Proof.* (i) By T2, lambda separates every pair iff no interior key separates any pair, that is, iff every rho_s is constant on B_s. Then rho_s(pi_{B_s} L) = rho_s^{|w|_{B_s}}. If some rho_s separates b and c, its output on words over {b, c} is a relabelling of L itself, which changes with the conjugacy class inside a Parikh class. (ii) If L is non-increasing, so is each pi_{B_s} L, and it is determined by the counts of the letters. Relabelling a non-increasing word over B_K yields at most as many runs as rho_K has along the decreasing listing of B_K. ∎

(i) is criterion C of the sensitivity record with lookahead K = 0, together with its converse in this class. The sharper bound sum_K |rho_K(B_K)| in (ii), which was frozen before the check, is false. A non-injective rho can return to a letter after leaving it (a, b, a along three decreasing letters), and 3,888 clustering cases exceed it (LOG, K3ii). The stated bound is the post-freeze repair (0 failures on 337,236 cases).

So on the family of words that cluster for <_phi (Christoffel conjugates over two letters, and the standard episturmian words of S4 of the shell law), the BWT of the image factors through the Parikh vector alone. Iterating T1 with mu_x, where every interior key is constant, is the nested shell S3. That is why episturmian BWTs are computable from Parikh vectors.

## T4. Factoring through the run count (T4a, b, d proved; T4c conjectured)

Now let B be a sub-alphabet of A with the induced order, and compare r(BWT_< phi w) with r(BWT_< w). Let t be the longest common suffix of all the v_b, and K* the key t (if t is nonempty) or the block key (if t is empty). B_{K*} = B, and rho_{K*} is not constant. Condition **(G)**: rho_{K*} is injective on B. Equivalently, after the common suffix t is moved to the front of every image (a conjugation, which does not change the BWT), the last letters are distinct.

**Theorem T4.** (a) If (G) holds and <_phi is < or > on B, then 0 <= r(BWT phi w) - r(BWT w) <= N_int for every primitive w. (b) If (G) holds and <_phi is neither, the difference is unbounded. (d) If |B| = 2, (G) and the order condition always hold, so every injective binary marked morphism satisfies 0 <= Delta <= N_int.

*Proof.* Under (G), K* separates every pair, so by T2 no other key separates anything, and every other key outputs one constant block. The output of K* is a contiguous factor of the BWT equal to an injective relabelling of L, so r(BWT phi w) >= r(L). Each of the other N_int keys adds at most one run. Since r is invariant under reversing the order (part A of the sensitivity record), r(L) = r(BWT_< w) when <_phi is < or >. This gives (a). For (b), part A supplies standard episturmian words w_q over three letters of B with r_{<_phi}(w_q) - r_<(w_q) = 2q - 1, and r(BWT phi w_q) >= r_{<_phi}(w_q). For (d), the unique separator of the only pair is K*, and both orders on two letters are < or >. ∎

phi is order-preserving (or order-reversing) on infinite words exactly when <_phi is < (or >). So (b) proves the sensitivity record's Conjecture N (bounded sensitivity forces order preservation or reversal) for every marked morphism satisfying (G). (d) gives, for marked binary morphisms, an exact formula and the explicit bound N_int for the sufficiency half of FRSU's binary theorem. Marked morphisms preserve primitivity, as T1's proof shows.

**Conjecture T4c.** If (G) fails, the run sensitivity is unbounded. Then a marked morphism is bounded iff (G) holds and phi preserves or reverses the order. When (G) fails, some non-full key K separates a pair b, c that K* does not, and some d outside B_K is separated from both by K*. Each factor b d^+ c of the BWT is then counted twice. What is missing is a family of words whose BWTs contain unboundedly many such factors. The episturmian family cannot supply one: in a shell, each side lists the letters that have a smaller (left) or larger (right) letter later, and this prevents b d c on one side.

## Evidence

- K1-K4 (frozen): all 1,020 marked morphisms with B = A of size 2 or 3, or B = {0, 1} inside three letters, sum |v_b| <= 4, every marker and order, Lyndon words up to length 9 (binary) or 7 (ternary). T1: 2,205,228 cases, 0 failures. T2: 13,584 pairs. T4a: 595,884 cases. T4d: 2,244. All had 0 failures. Four predictor mutants were each caught.
- K5 (against the recorded census of the sensitivity record): 324 of its 5,856 ternary morphisms are marked at the start or the end. All 60 satisfying (G) and the order condition are in its bounded-looking set (and all 60 are criterion-C certified). All 120 satisfying (G) with another order grow, as T4b requires. All 48 failing (G) with the right order grow (evidence for T4c), and so do all 96 failing both. None of the six flat morphisms that escape criterion C is marked, so the Thue-Morse type lies outside this class.
- K7: all 384 ternary marked morphisms with sum |v_b| of 4 or 5 that fail (G) with the right order grow on Lyndon words up to length 10 (evidence for T4c).

## O1. A correction to the printed form of FRSU Lemma 20

FRSU Lemma 20 (p. 10:8) states bwt(phi(w)) = bwt(w)^R a^{|w|_a} for phi = (ab, a). This phi is a-marked with v_a = b and v_b empty. Its induced order is the reverse (aa < aba), and lambda exchanges the letters. T1 therefore gives E(bwt(w)^R) a^{|w|_a}. Their own proof observes that phi(a) ends with b and phi(b) with a, which is this exchange. For w = ab: phi(w) = aba and bwt(aba) = baa, while the printed form gives aba. The printed form fails on all 8,032 primitive binary words of length up to 12, and the corrected form holds on all of them (K6). The lemma's conclusion about run counts is unaffected, since E and reversal both preserve r. The sources line of the shell law repeats the printed form. That record's own statements do not use it, so the record is left unedited and this note is the correction.

## What the observation question now has

For which morphisms does the BWT of the image factor through a coarse observation of w? For marked morphisms:

| observation of w | the BWT of phi(w) factors through it when | standing |
|---|---|---|
| BWT of w under <_phi (equivalently, the derived word D_x) | always (T1) | proved |
| Parikh vector, all w | lambda injective; then constant insertions around lambda(L) (T3 i) | proved |
| Parikh vector, w clustering for <_phi | always (T3 ii); for mu_x along a directive word, this is the nested shell | proved |
| run count up to an additive constant | (G) and phi preserves or reverses order: sufficient (T4a), order necessary under (G) (T4b), (G) necessary conjecturally (T4c) | proved / conjecture |

## Open

1. Prove T4c. This needs a family of primitive words whose BWTs contain unboundedly many factors b d^+ c, with b, c separated by a non-full key.
2. Extend T1 from a marker letter to a marker word u, where the images are the complete return words to u. Such a morphism is not letter-marked: mu_x o mu_y is the first example. Rows starting inside u then need lookahead into the next block, which is criterion C's K. The decomposition should still hold with keys taken as words over the derived alphabet.
3. The 168 bounded-looking census morphisms that are not marked, including the six Thue-Morse-type ones, need an analogue of T2's separation structure.
