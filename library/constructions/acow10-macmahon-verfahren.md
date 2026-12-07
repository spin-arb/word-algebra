```toml
id = "acow10-macmahon-verfahren"
kind = "construction"
notation = "R(c), des, maj, |c| as in library/laws/acow10-macmahon-q-calculus.md; columns (top over bottom); 1-marked word = word with one letter 1 marked"
standing = "source-proved + computational-evidence; one underdetermined step made explicit here (C1)"
statement = "Three bijections behind MacMahon's (des, maj) identities: the Verfahren (bounded sequences per letter <-> threshold, nonincreasing sequence and word), the bold-face involution exchanging the multiplicities of i and i+1 while preserving the descent set, and word marking (word, slot) <-> 1-marked word, which adds one to the 1-multiplicity with controlled des and marked maj."
hypotheses = ["c a sequence of nonnegative integers", "letters 1..r with the usual order"]
sources = ["acow / acow-ms (sha256 24d07369...abd8e), manuscript pp. 295-299: Theorem 10.2.1 and its proof, (10.2.2)-(10.2.7), Example 10.2.2, Prop 10.3.1 proof, (10.3.5)-(10.3.6), Example 10.3.2; Problem 10.2.1 p. 314-315; printed 2002 locators unknown"]
dependencies = ["library/laws/acow10-macmahon-q-calculus.md"]
evidence = ["research/transformations-and-realisations/acow10-q-calculus/LOG.md", "research/transformations-and-realisations/acow10-q-calculus/check.py", "research/transformations-and-realisations/acow10-q-calculus/check_problems.py", "research/transformations-and-realisations/acow10-q-calculus/results.txt", "research/transformations-and-realisations/acow10-q-calculus/results_problems.txt"]
```

# The MacMahon Verfahren, the bold-face involution and word marking

## C1. The Verfahren (acow pp. 295-297)

**Input.** s ≥ 0 and, for each letter j, a nonincreasing sequence a^{(j)} of length c_j with entries in [0, s].

**Forward.** Form the columns (a_{j,k} over j). Sort them so the top row is nonincreasing, **and columns with equal tops have nondecreasing bottoms**; columns with the same bottom keep their order. Call the rows v = y_1…y_m and w = x_1…x_m. Let z_i be the number of descents of x_i…x_m (so z_1 = des w, Σ z_i = maj w), a_i = y_i − z_i, and s′ = s − des w.

**Inverse.** From (s′, a, w): z from w, y = a + z, s = s′ + des w, and a^{(j)} = the y-values over the letter j, in order.

**Property.** (s, a^{(1)},…,a^{(r)}) ↦ (s′, a, w) is a bijection onto {(s′, a, w) : w ∈ R(c), a nonincreasing, s′ ≥ a_1 ≥ ⋯ ≥ a_m ≥ 0, s′ + des w = s}, with Σ_j ‖a^{(j)}‖ = ‖a‖ + maj w. This is identity (10.2.1).

**What the source leaves open.** The source states only "same-bottom columns keep their order, top row nonincreasing", and then asserts that equal tops have nondecreasing bottoms (equivalently (10.2.4): x_k > x_{k+1} ⇒ y_k > y_{k+1}) as a consequence. It is not one: the order of equal tops with different bottoms is free in 169,309 of the 245,889 inputs checked. The convention is forced. Any adjacent equal-top pair with a descent below it gives z_k = z_{k+1} + 1 and so a_k < a_{k+1}, and every other tie order fails on all those inputs.

**Evidence.** Example 10.2.2 reproduces (v = 655431111100, w = 112231122311, z, a = 433210…0, des w = 2, s′ = 5, 28 = 13 + 15). The bijection and the weight identity hold for all inputs with r ≤ 3, |c| ≤ 6, s ≤ 5, with forward and inverse composing to the identity (H3).

## C2. The bold-face involution (Thm 10.2.1; Problem 10.2.1)

For the letters i, i+1: mark every factor (i+1) i. The unmarked i's and (i+1)'s then form maximal blocks i^a (i+1)^b. Replace each block by i^b (i+1)^a.

**Property.** The map R(c) → R(c with c_i and c_{i+1} exchanged) is a bijection, is its own inverse (composed with the map for the swapped class), and preserves the descent *set*, not only des and maj. The descents inside the marked pairs stay where they are, a block has none, and the letters bordering a block compare the same way with i as with i+1. Exhaustive check on 282,336 word-transposition pairs (r ≤ 4, |c| ≤ 8).

**Tableau version** (Problem 10.2.1). Mark the columns holding i above i+1. The free i's and (i+1)'s in each row form a block i^a (i+1)^b; replace it by i^b (i+1)^a. This is the Bender–Knuth involution. It gives semistandard tableaux of the same shape with the contents of i and i+1 exchanged, an involution, checked for |λ| ≤ 7, r ≤ 4. So Schur functions are symmetric.

## C3. Word marking (Prop 10.3.1 proof, pp. 298-299)

For w ∈ R(c) with s descents, the slots are the gaps x_i x_{i+1}, i = 0..m, with x_0 = 0 and x_{m+1} = ∞. A slot is **green** if i = 0, x_i > x_{i+1} or x_i = 1, and **red** otherwise. There are 1+s+c_1 green and m−s−c_1 red slots. Label the green ones 0..c_1+s from right to left and the red ones c_1+s+1..m from left to right. Inserting a marked 1 into the slot labelled ℓ gives w^{(ℓ)} with des w^{(ℓ)} = des w if ℓ ≤ c_1+s and des w + 1 otherwise, and maj* w^{(ℓ)} = maj w + ℓ. Here maj* is maj plus the number of 1's to the right of the marked 1.

**Property.** (w, slot) ↦ w^{(ℓ)} is a bijection onto the 1-marked words of R(c+1_1). Summing q^{maj*} over the c_1+1 markings of a word gives [c_1+1]_q q^{maj}, which yields the coefficient form of the insertion recurrence (library law L5). Checked on 26,433 insertions (r ≤ 3, |c| ≤ 7). Example 10.3.2 reproduces: labels 5 6 4 3 2 1 0 7 8 9, the ten words of its table, des 3 (six times) then 4 (four times), and maj* 11..20.

**Prose slip.** The text before the example says w = 221321233 has "eight green slots and two red slots". It has six and four (c_1 = 2, s = 3, m = 9), as the general count and the printed labels both show.

## C4. Insertion for permutations (Problem 10.5.1, question 3)

Insert r into w′ ∈ S_{r−1}, taking x_0 = 0 and x_r = ∞. The last slot gets label 0. The descent slots get 1..s from right to left, and the remaining slots get s+1..r−1 from left to right. This satisfies the Euler-Mahonian condition for (des, maj) and is a bijection (r ≤ 7). Iterating it codes S_r bijectively by subexcedant words with des = eul and maj = sum. Question 4)'s (exc, den) analogue fails as printed; see the law record.
