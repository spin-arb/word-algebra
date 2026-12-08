# Long agreement of HD0L systems from subset families (acow ch. 13, Problems 13.2.5 and 13.2.6)

```toml
id = "construction:acow13-hd0l-long-agreement"
kind = "construction"
notation = "A alphabet, n = Card A; alpha, beta, gamma1, gamma2 : A* -> A* morphisms; w in A*; agreement length N = least i with gamma1 alpha^i(w) != gamma2 beta^i(w) (D0L case: gamma1 = gamma2 = id); a two-morphism subset family of depth d: a word u over slots, slot s with coordinate c(s) in {0, 1..d} (0 = always present) and image pair (g1(s), g2(s)); u_M keeps the slots with coordinate in M ∪ {0}; depth d: g1(u_M) = g2(u_M) for every proper M ⊊ {1..d} and g1(u_M) != g2(u_M) for M = {1..d}; cost c_i = number of slots of coordinate i, c_0 = number of constant slots"
standing = "mixed: Problems 13.2.5 and 13.2.6 and the 2n-conjecture are source-stated (acow-ms p. 413); the cycle reduction, the explicit Omega(n^4) HD0L instance, the cheaper families, the single-slot obstruction and the D0L chain example are independently written here, with proofs in this record and exact computation on finite ranges; family searches and the D0L survey are bounded computational evidence only; no second reader"
statement = "Cycle reduction (here): a depth-d two-morphism subset family with coordinate costs c_1..c_d and c_0 constant slots, together with pairwise coprime p_1..p_d, gives an HD0L instance (alpha = beta a permutation of the letters) over n = c_0 + sum c_i p_i letters whose agreement length is exactly p_1⋯p_d − 1. With the depth-4 family made from Example 13.3.4 (costs 3, 3, 3, 2) this is n = 3(p_1+p_2+p_3) + 2p_4 and N = p_1p_2p_3p_4 − 1, so f(n) ≥ (1 − o(1)) n^4/13824: Problem 13.2.5's Omega(n^4). Obstruction (here): in a family of depth d ≥ 2 at most one coordinate has a single slot."
hypotheses = "free monoid A*, erasing morphisms admitted (the source's statement quantifies over all morphisms A* -> A*); the alphabet has at least two letters, so the two letters a, b used in the images can be taken from A; p_i pairwise coprime (p_i = 1 allowed)"
sources = ["acow / acow-ms (sha256 24d07369586bc881c49baad83667ac4761182f2520a3d3f6a20f223fd78abd8e), manuscript p. 413, Problem 13.2.5 (the 2n-conjecture for D0L systems; HD0L agreement f(n) = Omega(n^4) 'by modifying the system of equations in Section 13.3.2'; Plandowski 1995) and Problem 13.2.6 (the 2n-conjecture holds over binary alphabets; Karhumäki 1981), read from a 130 dpi render; printed 2002 locators unknown", "acow / acow-ms, pp. 397-399, sec. 13.2.2: test sets, Thm 13.2.5 (every language has a finite test set), Lemma 13.2.6, Thm 13.2.7 (agreement on a finitely generated endomorphism monoid is decidable), the DT0L problem (13.2.2) and Cor 13.2.8", "acow / acow-ms, p. 402, sec. 13.3.2, Example 13.3.4 (the layered family ab, a, ba with r = ababa used below)", "Plandowski 1995 and Karhumäki 1981, as cited by acow p. 413 (bibliographic pointers only, not read)"]
dependencies = ["construction:acow13-independent-system-constructions (library/constructions/acow13-independent-system-constructions.md): the selection lemma and the layered family of Example 13.3.4; the coordinate-plus-commutation family below is its witness morphism read as a pair of morphisms", "law:acow13-independent-system-bounds (library/laws/acow13-independent-system-bounds.md): the depth ceiling conjecture H3 for symmetric layered families", "Chinese remainder theorem; the free monoid embeds in the free group (external, standard)"]
evidence = ["research/construction-discovery/acow13-hd0l-agreement/LOG.md", "research/construction-discovery/acow13-hd0l-agreement/hd0l.py", "research/construction-discovery/acow13-hd0l-agreement/hd0l.out", "research/construction-discovery/acow13-hd0l-agreement/verify_independent.out", "research/construction-discovery/acow13-hd0l-agreement/check_small.out", "research/construction-discovery/acow13-hd0l-agreement/comm_search.out", "research/construction-discovery/acow13-hd0l-agreement/two_search.out", "research/construction-discovery/acow13-hd0l-agreement/d0l_k2.out", "research/construction-discovery/acow13-hd0l-agreement/d0l_k2_L4.out", "research/construction-discovery/acow13-hd0l-agreement/d0l_k3.out", "research/construction-discovery/acow13-hd0l-agreement/findings.tsv"]
```

## The question in the source

Problem 13.2.5 (acow-ms p. 413) recalls the 2n-conjecture for D0L systems: if α^i(w) = β^i(w) for all i < 2n, where Card A = n, then α^i(w) = β^i(w) for all i. It asks the reader to show, by modifying the system of sec. 13.3.2, that no such polynomial-in-n test of low degree works for HD0L systems: any f with γ1α^i(w) = γ2β^i(w) for i < f(n) ⇒ for all i, over all n-letter instances, must satisfy f(n) = Ω(n⁴). Problem 13.2.6 asks for the binary case of the 2n-conjecture. Behind both sits Thm 13.2.7 (pp. 398-399): agreement on all of a finitely generated monoid of endomorphisms is decidable, because some finite level set is a test set. That proof gives no bound on the level.

An instance over n letters with finite agreement length N shows f(n) > N, and this can be checked exactly by computing N + 1 terms.

## Construction (here): the cycle reduction

**Input.** A depth-d two-morphism subset family (notation above) and pairwise coprime p_1, …, p_d, with P = p_1⋯p_d. Set the target residues t_i = (P − 1) mod p_i.

**Alphabet.** One letter ⟨s⟩ for each constant slot s. For each slot s of coordinate i ≥ 1, one letter ⟨s, j⟩ for each residue j mod p_i. So n = c_0 + Σ c_i p_i.

**Morphisms.**
- α = β fixes each ⟨s⟩ and sends ⟨s, j⟩ ↦ ⟨s, j+1 mod p_i⟩. This is a length-preserving permutation of A, so the sequence is a pure cycle.
- γ1 sends ⟨s⟩ ↦ g1(s), and ⟨s, j⟩ ↦ g1(s) if j = t_i and to ε otherwise. γ2 is the same with g2.
- w is u with every non-constant slot at residue 0.

**Claim.** The agreement length is exactly P − 1.

**Proof.** α^i(w) is u with every slot of coordinate c at residue i mod p_c. Hence γ_k α^i(w) = g_k(u_{M(i)}), where M(i) = {c : i ≡ t_c (mod p_c)} = {c : i ≡ P − 1 (mod p_c)}. By the Chinese remainder theorem, for 0 ≤ i < P we have M(i) = {1..d} iff i = P − 1. For i < P − 1, M(i) is proper and the images agree by depth. At i = P − 1 they differ. ∎

The selection lemma (record acow13-independent-system-constructions) builds n^d *equations*. This builds one *sequence* that runs through ∏p_i combinations, one per step, and meets the full combination last. The letters a and b in the images below can be any two letters of A, since only γ1- and γ2-images are compared.

## The Ω(n⁴) instance for Problem 13.2.5 (here)

The witness morphism of Example 13.3.4 (p. 402), together with the commutation unknown y, read as a pair of morphisms, is a depth-4 family. Take r = ababa:

u = c · x₁ x₂ x₃ · x₁′ x₂′ x₃′ · x₁″ x₂″ x₃″ · d

| slot | coordinate | (g1, g2) |
|---|---|---|
| c | 4 | (r, ε) |
| x_i, x_i′, x_i″ | i = 1, 2, 3 | (ab, ab), (a, a), (ba, ba) for the three layers |
| d | 4 | (ε, r) |

- If 4 ∉ M, then c and d vanish and g1 = g2 slot by slot.
- If 4 ∈ M, then the equation is r·f(M′) = f(M′)·r with M′ = M ∖ {4}. By Example 13.3.4 this holds iff M′ is proper: f is ε, ababa or (ababa)² for |M′| ≤ 2, and (ab)³a³(ba)³ ∉ (ababa)* for |M′| = 3.

So the depth is 4, with costs (3, 3, 3, 2) and no constants. The reduction gives n = 3(p₁+p₂+p₃) + 2p₄ letters and N = p₁p₂p₃p₄ − 1.

**Asymptotics.** Choose distinct primes p₁, p₂, p₃ ~ n/12 and p₄ ~ n/8, all different. Then f(n) > N ≥ (1 − o(1)) n⁴/(12³·8) = (1 − o(1)) n⁴/13824. This is the Ω(n⁴) of Problem 13.2.5.

**Exact checks** (hd0l.py): all 4,305 pairwise coprime (p₁, …, p₄) with Σp ≤ 30 and ∏p ≤ 2500, plus (2,3,5,7) and (3,4,5,7). Every instance has agreement length exactly ∏p − 1, with 0 mismatches. Examples:

| p | n | N | 2n |
|---|---|---|---|
| (2,3,5,7) | 44 | 209 | 88 |
| (3,4,5,7) | 50 | 419 | 100 |
| (5,6,7,11) | 76 | 2309 | 152 |

## Cheaper families and an obstruction (here)

**Lemma (at most one single-slot coordinate).** In a two-morphism subset family of depth d ≥ 2, at most one coordinate has exactly one slot.

*Proof.* Work in the free group on A, which contains A*.

First take a family where every coordinate has one slot. Write it as u = k₀ x₁ k₁ ⋯ x_m k_m, merging adjacent constants. Let a_j = g1(k_j), b_j = g2(k_j), X_j = g1(x_j), Y_j = g2(x_j), A_j = a₀⋯a_{j−1} and B_j = b₀⋯b_{j−1}.

- From E(∅), a₀⋯a_m = b₀⋯b_m.
- Combining E({j}) with E(∅) gives A_j X_j A_j⁻¹ = B_j Y_j B_j⁻¹.
- For any M, g1(u_M) = (∏_{j∈M, in order} A_j X_j A_j⁻¹)·a₀⋯a_m. The conjugates telescope. The same holds for g2 with B and b.

So E(∅) and the E({j}) imply E(M) for every M.

Now suppose coordinates i ≠ j both have a single slot in a family of depth d ≥ 2. Let S be the set of the other d − 2 coordinates and treat their slots as constants. The sets S, S ∪ {i} and S ∪ {j} are proper, so by the one-slot case E(S ∪ {i, j}) = E({1..d}) holds, which contradicts depth d. ∎

So the cost is at least 2d − 1. For d = 2 and d = 3 this bound is attained by the following families. The search found them, and their depth is checked in check_small.py.

- **Depth 2, cost (2, 1):** u = x₁ x₂ x₁′ with x₁ ↦ (ε, a), x₂ ↦ (b, b), x₁′ ↦ (a, ε). It is commutation of b with a.
- **Depth 3, cost (2, 2, 1):** u = x₁ x₂ x₃ x₂′ x₁′ with x₁ ↦ (ε, ab), x₂ ↦ (a, a), x₃ ↦ (ab, ab), x₂′ ↦ (b, b), x₁′ ↦ (ab, ε).
  - The inner word x₂ x₃ x₂′ gives ε, ab, ab and aabb, a nested (non-layered) depth-2 commutation family for r = ab.
  - Commutation with ab, carried by x₁ and x₁′, adds a coordinate.
  - The full image pair is aabbab ≠ abaabb.

With the reduction these give HD0L instances of degree n² and n³ over very few letters. Exact over all coprime p with ∏p ≤ 5000, with 0 mismatches:

- **Depth-3 family:** n = 15 gives N = 29 (p = (2,3,5)), n = 17 gives N = 41, and n = 23 gives N = 104.
- **Depth-2 family:** n = 17 gives N = 35.

So in these families the D0L threshold 2n is exceeded from n = 17 on. Smaller n were not searched by other means.

**Commutation families** (g1 = g2 on every slot, with the commutation coordinate added afterwards) are where depth costs most. The searches below were exhaustive within the stated caps, with images over {a, b}:

- **Depth 2:** cost 3 is enough. Examples: the pattern 1 2 1 with (a, ab, b), and the pattern 1 2 1 2 with (a, a, b, b).
- **Depth 3, words of length ≤ 3:** none for any profile of total cost ≤ 6.
- **Depth 3, words of length ≤ 2:** none for the cost-7 profiles (4,2,1), (3,3,1), (3,2,2), (5,1,1) or the cost-8 profiles (3,3,2), (4,2,2), (4,3,1). The cost-8 profiles (5,2,1) and (6,1,1) were not searched.
- **Depth 4, cost (2,2,2,1), words of length ≤ 2:** none.
- **Cost 9:** the layered (3, 3, 3) family of Example 13.3.4 is the cheapest one known. The pruned search rediscovers it when restricted to the layered pattern (calibration). The search over all cost-9 patterns did not finish within 900 s, so whether any other cost-9 pattern works is unknown.

These are bounded negatives, not proofs.

**Where the degree stops.** By the reduction, a two-morphism family of depth 5 would give HD0L agreement Ω(n⁵). It would also give, choosing each target in turn as in the selection lemma, an independent system of n⁵ equations in O(n) unknowns in free monoids. That would beat Thm 13.3.5's n⁴, whose improvement is open Problem 13.3.4. Whether depth 5 exists is **unknown**. Whether a two-morphism family of depth 4 can be cheaper than cost 11 is also **unknown**. The general search over profile (2,2,2,1) with words of length ≤ 2 did not finish within 1200 s, so it is recorded as incomplete in the log, with no result.

## The D0L side (Problem 13.2.6)

**Chain example (here): agreement for i < n does not suffice.** Take α: a₁ ↦ a₂ ↦ ⋯ ↦ a_n ↦ ε and β the same except a_n ↦ a₁, with w = a₁. Then α^i(w) = β^i(w) = a_{i+1} for i < n, while α^n(w) = ε ≠ a₁ = β^n(w). So the agreement length is n, and any valid threshold for the D0L problem is at least n + 1. The 2n-conjecture claims 2n is enough.

**Exhaustive survey** (d0l.py, α ≠ β, computed to i ≤ 10 or until a term passes 4000 letters):

| alphabet | image length | \|w\| | largest first-failure index N | counts |
|---|---|---|---|---|
| binary | ≤ 3 | 1..4 | 2 | N = 2: 20,132 instances; 4,696 never fail by i = 10; 2,124 undetermined |
| binary | ≤ 4 | 1..5 | 2 | N = 2: 249,888; 24,340 never fail; 22,528 undetermined |
| ternary | ≤ 2 | 1..3 | 3 | N = 3: 71,280, among them the chain example; 1,039,788 never fail |

So no binary instance in range agrees at i = 0, 1, 2 and then fails. The 2n = 4 of Problem 13.2.6 is consistent with this data but not attained in range. Whether the binary threshold is really 3 rather than 4 is **unknown** here: Karhumäki 1981 was not read, and "never fails by i = 10" is not a proof of agreement for all i. Every failing instance is an exact witness. None contradicts the source's statement.

## What is not done here

- Problem 13.2.4 (deciding test sets via Makanin) is not recorded here. Lemma 13.2.3 and Problem 13.2.3 are treated in library/constructions/rational-system-solution-potentials.md, and Thm 13.2.7 and Cor 13.2.8 as statements in library/laws/acow13-compactness-necessary-conditions.md.
- No upper bound for HD0L agreement in n is known from this work.
- The ternary survey is small. Problem 13.3.1 (test sets of size three over binary alphabets, open as printed) is untouched.
- The proofs above have no second reader.
