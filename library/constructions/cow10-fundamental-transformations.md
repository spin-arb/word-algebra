```toml
id = "cow10-fundamental-transformations"
kind = "construction"
notation = "w = a_1...a_m over a totally ordered A; F w first letter; increasing factorisation (w_1,...,w_r); w-hat first fundamental transformation; Phi second fundamental transformation, gamma_a its a-step; i inversion of permutations; Psi = i Phi i Phi^{-1} i; for real words: sigma_k partial sums, Pi_{m,k}, rho, R, S, p_k"
standing = "source-stated (cow) + computational-evidence (exhaustive small families) + independently-proved (convention bridges, written here, no second reader)"
statement = "Three rearrangement bijections, each mapping every rearrangement class onto itself. (1) The first fundamental transformation w -> w-hat = Delta^{-1}(Gamma(w)) transports exceedance pairs to descent pairs: nu_{a,b}(w) = xi_{a,b}(w-hat) for a < b, so E(w) = D(w-hat) (cow Theorems 10.2.3, 10.5.2). (2) The second fundamental transformation Phi gives INV Phi(w) = MAJ w (Theorem 10.6.2); on permutations it preserves IDOWN, and Psi = i Phi i Phi^{-1} i swaps INV and MAJ (Problem 10.6.3). (3) For real sequences, p_k gives Pi_{m,j}(p_k w) = k whenever Pi_{m,k}(w) = j (Theorem 10.7.3), hence Sparre-Andersen's symmetry (Theorem 10.7.1). All are realised in rearr.py and invertible."
hypotheses = ["A totally ordered; for 10.7, A = R with its order and addition", "dominated = first letter strictly greater than all others; increasing factorisation has weakly increasing first letters (cow p. 186)", "Psi composed right to left (rightmost i applied first)"]
sources = ["cow / cow-ch10-scan (sha256 e1bf2171...28b04, 1983 printing; relation to the 1997 printing unknown), printed pp. 184-189 (10.1-10.2: (10.1.1)-(10.1.2), (10.2.1)-(10.2.3), Lemma 10.2.1, q(tau), Example 10.2.2, Theorem 10.2.3), pp. 197-200 (10.5: (10.5.1)-(10.5.6), Theorems 10.5.1-10.5.2, Example 10.5.3), pp. 200-203 (10.6: (10.6.1)-(10.6.5), Algorithm 10.6.1, worked example, Theorem 10.6.2), pp. 203-207 (10.7: (10.7.1)-(10.7.9), Theorems 10.7.1, 10.7.3, Example 10.7.4, Figures 10.1-10.2); Problems 10.6.1, 10.6.3 p. 212", "D. Foata, On the Netto inversion number of a sequence, Proc. AMS 19 (1968); D. Foata and M.-P. Schutzenberger, Major index and inversion number of permutations, Math. Nachr. 83 (1978); E. Sparre-Andersen (1962); all cited by cow pp. 207-208, bibliographic only, not read"]
dependencies = ["library/structures/cow10-flow-and-circuit-monoids.md", "library/laws/cow10-rearrangement-laws.md", "library/constructions/biword-commutation-algorithm.md", "library/constructions/gessel-normalisation.md"]
evidence = ["research/transformations-and-realisations/cow10-rearrangements/LOG.md", "research/transformations-and-realisations/cow10-rearrangements/rearr.py", "research/transformations-and-realisations/cow10-rearrangements/check.py", "research/transformations-and-realisations/cow10-rearrangements/check.out", "research/transformations-and-realisations/cow10-rearrangements/bridge.py", "research/transformations-and-realisations/cow10-rearrangements/bridge.out", "research/transformations-and-realisations/cow10-rearrangements/extra.out"]
```

# Foata's fundamental transformations and the Sparre-Andersen bijection (cow ch. 10)

## The pattern (10.1, p. 184)

Each construction is a bijection of a set X of words onto itself. It sends every w to a rearrangement w' of w, and it turns one statistic into another: D(w') = E(w). Then D and E are equidistributed on every rearrangement class (10.1.2). Every construction below is realised in `rearr.py`, with the printed page cited on each function.

## 1. First fundamental transformation

**Increasing factorisation (Lemma 10.2.1, p. 186).** A word is *dominated* if its first letter is strictly larger than every other letter. An increasing factorisation is w = w_1 ⋯ w_r with every w_i dominated and Fw_1 ≤ ⋯ ≤ Fw_r. To construct it, cut before every *outstanding* letter, meaning a letter that is ≥ every earlier letter. It exists and is unique. Checked by enumerating all 2^{m-1} cuttings of 15,753 words. Examples: 563182947 → (5, 631, 82, 947), and 311264622665175 → (3112, 64, 622, 6, 651, 75).

**Permutation case (pp. 186-188).**
- Take the cycles of w. For a cycle tau on the set B, with M = max B, write q(tau) = tau^m(M) tau^{m-1}(M) ⋯ tau(M). This is M followed by the cycle of tau^{-1}.
- Concatenate these words, ordering the cycles by increasing maximum.
- Inverse: take the increasing factorisation x_1 ⋯ x_m of each factor and set tau(x_{k+1}) = x_k, with tau(x_1) = x_m.
- Example 10.2.2: 386951427 ↦ 563182947.

**Word case (10.5, pp. 197-200).**
- Delta(v) = ∏ gamma(v_i), the product of the dominated circuits over the increasing factorisation of v (10.5.1). Delta is a bijection A* → C(A).
- w-hat = Delta^{-1}(Gamma(w)) (10.5.4). Computing it means peeling the dominated circuit factorisation of Gamma(w) and reading the bottoms. The walk is given in the [structure record](../structures/cow10-flow-and-circuit-monoids.md).
- Inverse: w = Pi(Delta(w-hat)), i.e. stable-sort the columns of Delta(w-hat) by top letter and read the bottom row.
- Cost: O(m + |A|) for each direction, by inspection of the realisation; not measured.
- Example 10.5.3 reproduces: 31514226672615 ↦ 31126422665175, whose factorisation is (3112, 6422, 6, 651, 75), and E = D = 6.

**Agreement.** On permutations the word construction coincides with the cycle construction (n ≤ 8).

**Convention bridges (written here).**
- acow ch. 11 (p. 332) writes each cycle *forward* from its maximum. The cow map reads it backward. So cow-FFT(w) = acow-FFT(w^{-1}), checked for n ≤ 8 against the existing acow ch. 11 implementation. A record composing the two volumes must say which convention it uses.
- On permutations, the increasing factorisation equals the Lyndon factorisation for the reversed order (n ≤ 7). The [Gessel normalisation record](gessel-normalisation.md) uses that Lyndon factorisation. On words with repeated letters the two differ; the smallest example is 221.
- The cow word map equals acow's phi = T(·, Com_CF) ([biword commutation record](biword-commutation-algorithm.md)) on 31,686 words. Both output the bottom of the unique dominated circuit factorisation of Gamma(w). So cow Theorem 10.5.2 is the Cartier-Foata member of that record's Com_Q family.

## 2. Second fundamental transformation (10.6, pp. 200-203)

**The step gamma_a (p. 201).** Take a letter a and a nonempty word w.
- If the last letter of w is ≤ a, cut w after each letter ≤ a. If it is > a, cut after each letter > a.
- In each block v_i b_i, move the last letter to the front: gamma_a(w) = b_1 v_1 b_2 v_2 ⋯.

**Definition.** Phi(a) = a for a single letter, and Phi(va) = gamma_a(Phi(v)) a (10.6.3)-(10.6.4).

**Algorithm 10.6.1** is the same map, computed one prefix at a time. The worked example reproduces in every printed intermediate:
- the prefixes are 4, 44, 442, 2443, 24434, 244341, 2344143, 32444132 and 321444323;
- Phi(442341323) = 321444323;
- INV of the output is 14, which is MAJ of the input.

**Inverse (Problem 10.6.1).** Work right to left:
- peel off the last letter b;
- if the first letter of the remaining word is > b, split it *before* each letter > b, and otherwise before each letter ≤ b;
- in each compartment, move the first letter to the end.

**Costs.** Both directions are O(m^2) as written. Faster realisations were not examined here.

**Checks.** Checked exhaustively (3 letters, length ≤ 8; 2 letters, length ≤ 12):
- the recursion equals the algorithm;
- Phi is a bijection preserving content;
- INV Phi = MAJ;
- the inverse algorithm inverts Phi;
- the proof's relations INV wa = INV w + r_a(w), and, for a last letter ≤ a (resp. > a), INV gamma_a(w) = INV w - r_a(w) (resp. + l_a(w)) and MAJ wa = MAJ w (resp. + |w|).

**Permutations (Problem 10.6.3).** On permutations Phi preserves IDOWN, the descent set of the inverse (n ≤ 8). The map Psi = i Phi i Phi^{-1} i, applied right to left, is a bijection of S_n with MAJ Psi(w) = INV w and INV Psi(w) = MAJ w (n ≤ 8). Read left to right, the same symbols give a map that fails from n = 4. The source's composition order is therefore the functional one.

## 3. Sparre-Andersen bijection p_k (10.7, pp. 203-207)

**Statistics.**
- For a real sequence w of length m, let sigma_0 = 0, sigma_1, …, sigma_m be its partial sums.
- Pi_{m,k}(w) counts the i < k with sigma_i ≥ sigma_k, plus the i > k with sigma_i > sigma_k (10.7.2).
- Pi_{m,0}(w) = L(w), the number of positive partial sums.
- Pi_{m,k}(w) = 0 exactly when k is the index of the first maximum.

**rho (10.7.4).** rho(wa) = rho(w) a if sigma_{m+1}(wa) ≤ 0, and rho(wa) = a rho(w) otherwise.

**R and S (10.7.6).** Every w factors uniquely as w = rs:
- r ∈ R: every proper suffix of r, and r itself, has sum > 0;
- s ∈ S: every nonempty prefix of s has sum ≤ 0;
- |r| is the index of the first maximum.

**p_k, steps 1-4 (pp. 205-206).**
1. Cut w = w_1 w_2 with |w_1| = k.
2. Factor rho(reverse w_1) = r_1 s_1 and rho(w_2) = r_2 s_2.
3. Set u_1 = rho^{-1}(r_2 s_1) and u_2 = rho^{-1}(r_1 s_2).
4. Output p_k(w) = reverse(u_1) u_2.

Example 10.7.4 reproduces in every intermediate, and p_5(1,-2,0,3,-1,1,-2,1) = (-2,-1,1,-2,1,3,0,1). rho^{-1} is realised here by inverting rho on the class. A direct inverse is in cow ch. 5, which this investigation did not read: **unknown**.

**Checks.** Checked for all 97,655 sequences of length ≤ 7 over {-2, …, 2} and every k:
- rho is a bijection of each class;
- (10.7.5): Pi_{m,0}(w) = j gives Pi_{m,j}(rho w) = 0;
- (10.7.6) and (10.7.9);
- p_k is a bijection with Pi_{m,j}(p_k w) = k for j = Pi_{m,k}(w);
- the count symmetry of Theorem 10.7.1.

## Boundary and empty cases

- Empty and one-letter words are fixed by all the maps.
- Nondecreasing words are fixed by w ↦ w-hat, since their increasing factorisation is all single letters.
- Over a one-letter alphabet every map is the identity.
- p_0 is not the identity: with w_1 empty, u_1 = rho^{-1}(r_2) and u_2 = rho^{-1}(s_2). On every sequence checked it equals rho itself (all 19,530 sequences of length ≤ 6 over {-2, …, 2}; extra.out). So (10.7.5) is the case k = 0 of Theorem 10.7.3, as the source says. p_m is not the identity either. Both statements are computational evidence only.

## Transport

- All maps preserve content, so they act inside rearrangement classes.
- They use the order of A. A strictly increasing relabelling commutes with them, and an order-reversing one does not.
- The FFT and Phi are not inverse to each other, and they transport different statistics. Combining them is the subject of the [law record](../laws/cow10-rearrangement-laws.md).
