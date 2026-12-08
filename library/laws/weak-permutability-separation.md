+++
id = "law.weak-permutability-separation"
kind = "law"
notation = "S a semigroup. An n-tuple s_1, ..., s_n is permutable if s_1...s_n = s_sigma(1)...s_sigma(n) for some sigma != id in S_n; S is n-permutable if every n-tuple is. S is weakly n-permutable if every n-tuple has sigma != tau with s_sigma(1)...s_sigma(n) = s_tau(1)...s_tau(n). B_omega: matrix units e_ij (i, j in N) with zero. Bicyclic monoid <b, c | bc = 1>, element c^i b^j, product c^i b^j c^k b^l = c^(i-j+M) b^(l-k+M), M = max(j, k)."
standing = "source-stated (definitions and Problem 4.5.3 statement); independently-proved (both separating examples, their least weak-permutability indices, and monotonicity in n); computational-evidence (check.py: exhaustive triples of B_6, 4-sets of bicyclic exponents <= 5, 20000 random bicyclic tuples); unknown (whether a finitely generated periodic semigroup can separate the two notions)"
statement = "Weak permutability does not imply permutability (Lothaire II Problem 4.5.3). The Brandt semigroup B_omega is periodic, weakly 3-permutable and not n-permutable for any n. The bicyclic monoid is finitely generated, weakly n-permutable exactly for n >= 4 and not n-permutable for any n. Every separating example is infinite."
hypotheses = ["permutations may move equal entries, so a tuple with a repeated element is permutable and every finite S is (|S|+1)-permutable", "B_omega is not finitely generated; the bicyclic monoid is not periodic"]
sources = [
  "acow; acow-ms; manuscript pp. 133-134; sec. 4.5.1; permutable tuples, n-permutable, permutable, Theorems 4.5.4 and 4.5.5",
  "acow; acow-ms; manuscript p. 141; Problem 4.5.3 (statement only; the solution here is independent)",
  "acow; acow-ms; manuscript pp. 142-143; Notes on sec. 4.5 (Restivo-Reutenauer 1984; De Luca-Varricchio 1990 on omega-permutability, not consulted)",
]
dependencies = ["library/laws/semigroup-finiteness-conditions.md"]
evidence = ["research/algebra-and-congruences/acow4-weakly-permutable/LOG.md", "research/algebra-and-congruences/acow4-weakly-permutable/findings.tsv", "research/algebra-and-congruences/acow4-weakly-permutable/check.py", "research/algebra-and-congruences/acow4-weakly-permutable/check-output.txt"]
+++

# Weak permutability does not imply permutability

Lothaire II sec. 4.5.1 introduces the permutation property of Restivo and Reutenauer: a finitely generated periodic semigroup is finite iff some n makes every n-tuple's product invariant under a nontrivial rearrangement (Theorem 4.5.4, p. 134). Problem 4.5.3 (p. 141) weakens the requirement: for every n-tuple, *some two* distinct rearrangements must agree, not necessarily one of them with the original order. It asks to show that the weaker property is strictly weaker. This record gives two examples, one for each hypothesis of Theorem 4.5.4 that it drops, with proofs. Locators are `acow-ms` manuscript pages; printed pages are unknown. Nothing of the source is transcribed.

## Elementary facts

- Permutable implies weakly permutable: take τ = id.
- Both properties are monotone in n. If σ ≠ τ work for s_1, …, s_n, extend both by fixing position n+1; the products stay equal after right multiplication by s_{n+1}. The same extension turns σ ≠ id into a nontrivial permutation of n+1 entries.
- A tuple with a repeated entry is permutable (exchange the equal entries), so a finite S is (|S|+1)-permutable and can never separate the two notions. Any example is infinite.

## Example 1: the Brandt semigroup B_ω (periodic, not finitely generated)

B_ω consists of a zero and the matrix units e_ij, i, j ∈ ℕ, with e_ij e_jk = e_ik and every other product 0. Each element has square e_ij (if i = j) or 0, so B_ω is periodic. A finite set of elements mentions finitely many indices, and every product of them is 0 or a unit with those indices, so B_ω is not finitely generated.

**Not n-permutable for any n ≥ 2.** Take s_k = e_{k−1,k} for k = 1, …, n; the product is e_{0n} ≠ 0. If σ ≠ id, some k has σ(k+1) ≠ σ(k) + 1. Otherwise σ(k) = σ(1) + k − 1 for all k, and σ maps onto {1, …, n} only if σ(1) = 1. At that k the adjacent factors e_{σ(k)−1,σ(k)} e_{σ(k+1)−1,σ(k+1)} do not match, so the rearranged product is 0.

**Not weakly 2-permutable**, since e_00 e_01 = e_01 and e_01 e_00 = 0.

**Weakly 3-permutable.** Let x, y, z be given. If one of them is 0 all six products are 0. Otherwise write x = e_{x1 x2} and so on. The ordering xyz is nonzero iff x2 = y1 and y2 = z1. Split the six orderings into the two cyclic classes {xyz, yzx, zxy} and {xzy, zyx, yxz}. If two orderings in one class are nonzero, their two conditions together are the three conditions x2 = y1, y2 = z1, z2 = x1 (or the reversed triangle), which make the third ordering nonzero too. So each class has at most one nonzero ordering or three. If some class has at most one nonzero ordering, it has two zero orderings, which agree. If both classes are entirely nonzero, all six matching conditions hold, so x1 = x2 = y1 = y2 = z1 = z2 and x = y = z; then all six products agree. In every case two distinct orderings give the same product.

So B_ω is weakly n-permutable exactly for n ≥ 3 and never permutable. check.py B2 confirms the triple statement by exhausting all 50653 triples of B_6. That is complete for B_ω, because a triple uses at most six indices and an injective relabelling of indices is an isomorphism of the Brandt semigroups on those indices.

## Example 2: the bicyclic monoid (finitely generated, not periodic)

B = ⟨b, c | bc = 1⟩ has normal forms c^i b^j and the product formula in the notation above (also used in library/laws/semigroup-finiteness-conditions.md, Theorem 4.5.10). It is generated by b and c, and b has infinite order.

**Walk description.** Read c^a b^d as a lattice walk that first goes down a steps and then up d steps. Concatenating walks multiplies elements: for a tuple (a_1, d_1), …, (a_n, d_n) with prefix nets P_0 = 0, P_k = Σ_{i≤k}(d_i − a_i), let D = P_n and M = min_k (P_{k−1} − a_k) ∧ 0. Then the product is c^{−M} b^{D−M}. Induction on n: the product formula takes max(j, k), and the new lowest point is the old lowest point or the dip of the new factor, whichever is lower. check.py C1 compares the formula with direct multiplication on 20000 random tuples. Every rearrangement has the same D, so **two orderings have the same product iff their walks reach the same lowest point.**

**Weakly n-permutable for every n ≥ 4.** Over all orderings, the lowest point attained at a position k with factor e is the net of the set of factors placed before e, minus a_e. Its least possible value is m* = min over e of (−a_e + Σ of the negative nets d_i − a_i among the other factors). Fix e attaining m* and let N be the other factors of negative net and R the remaining ones. Every ordering of the form (N in any order), e, (R in any order) has lowest point at most m*, because position e reaches m*, and at least m*, by the definition of m*. So all of them give the same product. Since |N| + |R| = n − 1 ≥ 3, one of N and R has two elements, and exchanging them gives a second ordering. check.py C3a exhausts all 58905 4-sets with exponents ≤ 5 and C3b checks the two orderings named here on 20000 random tuples of length 4-7 with exponents ≤ 40, including that they attain the least lowest point.

**Not weakly 3-permutable.** The triple b², c b³, c⁴ has six ordering products c^m b^m for m = 0, …, 5, all distinct (check.py C2). So 4 is the least n.

**Not n-permutable for any n ≥ 2.** Take s_k = c^k b^{k+1} for k = 0, …, n−1, the staircase whose walk dips back exactly to 0 each time. In the identity order the height before s_k is k, so the lowest point is 0 and the product is b^n. In another order, let k be the first position holding some s_j with j ≠ k. Then j > k, the height before that position is k, and the walk dips to k − j < 0. The lowest point differs, and so does the product (check.py C4 for n ≤ 8).

## What the examples show

Theorem 4.5.4 needs both finite generation and periodicity for its finiteness conclusion. These examples show that each hypothesis alone also leaves weak permutability strictly weaker than permutability: B_ω keeps periodicity and drops finite generation; the bicyclic monoid keeps finite generation and drops periodicity.

## Unknown here

Whether a finitely generated periodic semigroup can be weakly permutable and not permutable, equivalently (by Theorem 4.5.4) weakly permutable and infinite. The Notes on sec. 4.5 (p. 143) cite De Luca and Varricchio 1990 for an extension of Theorem 4.5.4 to ω-permutability; that paper was not consulted, and its bearing on weak permutability is not claimed. The least n with the finite Brandt semigroup B_k n-permutable is 2 for k = 1 and 4 for k = 2, and more than 5 for k = 3 (check.py INFO lines); the chain gives at least k in general. No closed form was sought.
