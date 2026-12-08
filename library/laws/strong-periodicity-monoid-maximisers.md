+++
id = "law.strong-periodicity-monoid-maximisers"
kind = "law"
notation = "sp(S): least m such that every m-tuple of S has a factor s_i...s_j that is idempotent. g(N): the largest sp over semigroups of order N, g(0) := 1 (law.semigroup-finiteness-conditions). M(N): the largest sp over monoids of order N. U: the group of units, u = |U|. 'G on top of K': lemma (a) of law.strong-periodicity-maximisers, a group placed above K acting as the identity on it."
standing = "independently-proved (closed form of M(N) for N >= 5; the order of the units group of a maximiser; classification of the maximising monoids for N >= 5 and their class count); computational-evidence (every labelled monoid of order <= 6 enumerated, and order 7 up to a relabelling symmetry, which also gives the classification for N <= 4; closed form against the recursion to N = 3000); second reading of law.strong-periodicity-maximisers recorded here (agrees); no second reader of this record"
statement = "M(N) = max over 1 <= u <= N of u g(N - u). For N >= 5, M(N) = 3*4^(k-1), 18*4^(k-2), 2*4^k at N = 3k, 3k+1, 3k+2, and a monoid S of order N has sp(S) = M(N) iff S is isomorphic to Z_u on top of a semigroup maximiser of order N - u with trivial action, where u is 2 or 3 when N = 0 or 1 mod 3 and u = 2 when N = 2 mod 3. The number of isomorphism classes of maximising monoids is 2k - 1, (k-1)(2k-1), 1 at N = 3k, 3k+1, 3k+2. For N = 1, ..., 4, M(N) = 1, 2, 3, 4, and the maximisers are any group of order u on top of a semigroup maximiser of order N - u with u * g(N - u) = M(N) (five classes at N = 4)."
hypotheses = ["S a finite monoid", "N >= 5 for the closed form and for the proved classification; N <= 4 rests on exhaustive enumeration"]
sources = [
  "acow; acow-ms; manuscript pp. 137-138; ch. 4, sec. 4.5.2; strongly m-periodic (the notion only; M(N) and its maximisers are not in the source)",
]
dependencies = ["library/laws/semigroup-finiteness-conditions.md", "library/laws/strong-periodicity-maximisers.md"]
evidence = ["research/algebra-and-congruences/sp-monoid-maximisers/LOG.md", "research/algebra-and-congruences/sp-monoid-maximisers/findings.tsv", "research/algebra-and-congruences/sp-monoid-maximisers/menum.c", "research/algebra-and-congruences/sp-monoid-maximisers/check.py", "research/algebra-and-congruences/sp-monoid-maximisers/runs/"]
+++

# Which monoids attain the largest strong periodicity

A finite semigroup is *strongly m-periodic* when every sequence of m elements has a run s_i⋯s_j whose product is idempotent (Lothaire II, sec. 4.5.2, manuscript p. 137), and sp(S) is the least such m. Among semigroups of order N the largest value is g(N) = 4^k, 6·4^{k−1}, 9·4^{k−1} at N = 3k, 3k+1, 3k+2, and the semigroups attaining it are the trivial-action stacks of [strong-periodicity-maximisers](strong-periodicity-maximisers.md). None of those has an identity element. This record answers the same question for monoids. The source states only the notion of strong periodicity.

## Why the units decide

In a finite monoid S a product of two elements is a unit only if both factors are units. So the units form a group U at the top of S, and the rest, S ∖ U, is an ideal. An avoiding sequence of U with a zero adjoined has distinct prefix products, none equal to 1, so it has at most u − 1 letters, and sp(U⁰) = u. The ideal inequality sp(S) ≤ sp(S/I)·sp(I) then gives

  sp(S) ≤ u · g(N − u).

Putting U above a semigroup maximiser of order N − u, acting trivially, attains this. Hence M(N) = max_u u·g(N − u): 1, 2, 3, 4, 8, 12, 18, 32, 48, 72, 128, 192, 288, 512, 768 for N = 1, …, 15.

## Theorem M: the closed form (independently proved)

Since g(n + 3) ≥ 4g(n) for every n ≥ 0, replacing u by u − 3 multiplies the bound by at least 4(u − 3)/u > 1 once u ≥ 5. So only u ≤ 4 can be optimal, and u = 4 never beats u = 1. Comparing u = 1, 2, 3 with the closed form of g gives, for N ≥ 5,

| N | M(N) | optimal unit-group orders | M(N)/g(N) |
|---|---|---|---|
| 3k | 3·4^{k−1} | 2 and 3 | 3/4 |
| 3k + 1 | 18·4^{k−2} | 2 and 3 | 3/4 |
| 3k + 2 | 2·4^k | 2 only | 8/9 |

N = 5 is checked directly (values 6, 8, 6, 4, 5 for u = 1, …, 5). This settles the closed form that the earlier record had computed only up to N = 1000.

## Theorem C: the maximising monoids (independently proved for N ≥ 5)

For N ≥ 5, sp(S) = M(N) exactly when S is Z_u on top of a semigroup maximiser of order N − u, acting as the identity on it, with u an optimal order from the table.

The proof reuses Step 3 of the semigroup classification. Equality forces u to be optimal, so u ∈ {2, 3} is prime and U is cyclic. It also forces S ∖ U to be a semigroup maximiser of order at least 3, so S ∖ U is a stack whose top element b is the only element outside (S ∖ U)², and every maximal avoiding sequence of S ∖ U starts and ends with b. A maximal avoiding sequence of S splits into blocks: u − 1 units followed by one element of the ideal. The first block product must be b, which forces c·b = b for a non-identity unit c. Since c generates U, every unit fixes b on the left, and symmetrically on the right. Every element of the ideal has the form b·k and k′·b, so every unit fixes all of it.

Distinct choices of u and of the stack below are non-isomorphic, so the number of maximising monoids is 2k − 1 at N = 3k, (k − 1)(2k − 1) at N = 3k + 1 and **exactly one** at N = 3k + 2: Z_2 on top of the unique semigroup maximiser of order 3k. For N = 5, …, 16 this gives 1, 3, 3, 1, 5, 10, 1, 7, 21, 1, 9, 36. Every maximising monoid of order N ≥ 5 is commutative, and its idempotents form a chain.

*Small orders, by enumeration.* For N ≤ 4 the maximisers are the trivial monoid, Z_2, Z_3, and at N = 4 five classes: Z_4, Z_2 × Z_2, Z_2 over Z_2, Z_2 over the null semigroup {a, 0}, and K(2,1) with an identity adjoined. In every case they are some group of an optimal order u placed above a semigroup maximiser of order N − u. Here u = 4 is optimal, and the group need not be cyclic.

## Evidence

- An enumerator written for this investigation (`menum.c`) lists every labelled monoid with identity 0. Its counts are 1, 2, 11, 156, 4122, 208672 for N ≤ 6, and those for N ≤ 5 equal the number of identity-at-0 tables in the independent enumerator enum2.c. At N = 7 the run covered every table with t[1][1] ∈ {0, 1, 2, 3}. A relabelling maps each region t[1][1] = v ≥ 2 onto any other, so these regions contain every isomorphism class and every value of sp. For every N ≤ 7 the maximum is M(N), and the maximisers up to isomorphism are exactly the predicted classes: 3 at N = 7, with 900 labelled tables implied, which matches the automorphism count (see `runs/` and `check.py` K5).
- `check.py`: the closed forms of g and M and the optimal orders, checked against the recursion to N = 3000 (K1). The optimal compositions are exactly those used in the classification for 3 ≤ N ≤ 30 (K2). Every predicted semigroup stack for N ≤ 12 and every predicted monoid for 5 ≤ N ≤ 13 was rebuilt here and measured with an independent sp routine (K3). The class-count formula was checked (K4). Lemma H was rebuilt for 1 ≤ r ≤ 6, 1 ≤ s ≤ 7 (K6).

## Second reading of the semigroup classification

The proof of [strong-periodicity-maximisers](strong-periodicity-maximisers.md) (Steps 0–6) was re-derived step by step in this investigation's LOG.md, and it stands. The notes are clarifications only, not repairs:

- in Step 0, "2 next to 4" loses by re-splitting as 3 + 3, not by merging;
- in Step 1, K = I ∖ J is an ideal of S by maximality of J, which the proof uses silently;
- in Step 4, one parenthetical is redundant.

The constrained completion search was not re-run.

## Open edges

The N ≤ 4 classification rests on enumeration only. A uniform proof would have to handle non-cyclic unit groups. Not examined: the maximum under other constraints, such as a fixed number of idempotents, inverse monoids or bands.
