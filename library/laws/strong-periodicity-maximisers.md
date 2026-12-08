+++
id = "law.strong-periodicity-maximisers"
kind = "law"
notation = "sp(S): least m such that every m-tuple of S has a factor s_i...s_j that is idempotent. g(N): the largest sp over semigroups of order N (law.semigroup-finiteness-conditions). f(c) = floor((c+1)^2/4). A stack read from the top: chain r_1, group Z_(s_1), ..., chain r_k, group Z_(s_k), built with trivial action (lemmas (a), (b) below). Optimal pairs: (r, s) in {(1,2), (1,3), (2,2), (2,3)}."
standing = "independently-proved (classification of the semigroups attaining g(N), the count of their isomorphism classes, Lemma H, the monoid maximum max_u u g(N-u)); computational-evidence (exhaustive constrained completion for N <= 13, every labelled semigroup of order <= 5, Lemma H for r <= 7 and r + s <= 9, the monoid closed form to N = 1000); no second reader"
statement = "For N >= 3 a semigroup S of order N has sp(S) = g(N) iff it is isomorphic to a trivial-action stack whose pairs (r_i, s_i) are optimal pairs and whose costs r_i + s_i form an optimal composition of N: all 3s, plus one 4 when N = 1 mod 3, plus one 5 or two 4s when N = 2 mod 3. There are 1, 2k and k + 2k(k-1) isomorphism classes at N = 3k, 3k+1, 3k+2. For N = 1, 2 the maximisers are the trivial semigroup, and Z_2 and the null semigroup {a, 0}. Every maximiser of order >= 3 is commutative and not a monoid. Among monoids of order N the largest sp is max over 1 <= u <= N of u g(N-u)."
hypotheses = ["S finite", "N >= 3 for the stack description; the orders 1 and 2 are listed separately", "groups of order 2 and 3 are cyclic, so the group layers are Z_2 and Z_3"]
sources = [
  "acow; acow-ms; manuscript pp. 137-138; ch. 4, sec. 4.5.2; strongly m-periodic, Theorem 4.5.9 (the notion only; the maximum g(N) and this classification are not in the source)",
]
dependencies = ["library/laws/semigroup-finiteness-conditions.md"]
evidence = ["research/algebra-and-congruences/sp-maximiser-classification/LOG.md", "research/algebra-and-congruences/sp-maximiser-classification/findings.tsv", "research/algebra-and-congruences/sp-maximiser-classification/complete.c", "research/algebra-and-congruences/sp-maximiser-classification/classify.py", "research/algebra-and-congruences/sp-maximiser-classification/monoids.py", "research/algebra-and-congruences/sp-maximiser-classification/runs/"]
+++

# Which semigroups attain the maximum strong periodicity

A finite semigroup is *strongly m-periodic* when every sequence of m elements has a run s_i⋯s_j whose product is idempotent (Lothaire II, sec. 4.5.2, manuscript p. 137); sp(S) is the least such m. The record [semigroup-finiteness-conditions](semigroup-finiteness-conditions.md) proves that the largest sp at order N is g(N) = 1, 2, 4, 6, 9, 16, 24, 36, 64, … (4^k, 6·4^{k−1}, 9·4^{k−1} at N = 3k, 3k+1, 3k+2 ≥ 3). It shows that stacks of chains and cyclic groups attain this value. This record finds every semigroup that attains it. Up to isomorphism they are exactly those stacks, built from four kinds of layer. The source states neither g(N) nor this classification. Only the notion of strong periodicity comes from the source.

## The stacks

Two operations from the finiteness record, both with *trivial action*:

- **(a) A group on top.** A finite group G is placed above T, with g·t = t·g = t. The identity of G becomes an identity of G ∪ T, and sp(G ∪ T) = |G|·sp(T).
- **(b) A chain on top of a monoid.** A chain a, …, a^r is placed above a monoid T with identity u. Here a^i a^j = a^{i+j} for i + j ≤ r, and the product is u otherwise. Each a^i acts as the identity on T, and sp = (r+1)·sp(T).

Alternating them from a group at the bottom gives the stack chain r_1, Z_{s_1}, …, chain r_k, Z_{s_k} (read from the top), with sp = Π (r_i + 1) s_i. A pair of cost c = r + s is worth at most f(c) = ⌊(c+1)²/4⌋. For costs 3, 4 and 5 the *optimal pairs* that reach f(c) are (1,2) for c = 3, (1,3) and (2,2) for c = 4, and (2,3) for c = 5.

## Theorem (independently proved)

For N ≥ 3, sp(S) = g(N) exactly when S is isomorphic to a stack whose pairs are all optimal and whose costs form an optimal composition of N. An optimal composition consists of all 3s, plus one 4 when N ≡ 1 (mod 3), plus either one 5 or two 4s when N ≡ 2 (mod 3).

Different layer sequences give non-isomorphic semigroups. The number of isomorphism classes of maximisers is therefore 1 at N = 3k, 2k at N = 3k + 1, and k + 2k(k − 1) at N = 3k + 2. For example, N = 3, …, 13 gives 1, 2, 1, 1, 4, 6, 1, 6, 15, 1, 8. At N = 1 the only maximiser is the trivial semigroup. At N = 2 there are two, Z_2 and the null semigroup {a, 0}.

*Examples.* At N = 4 the maximisers are K(3,1) = chain 1 over Z_3 and K(2,2) = chain 2 over Z_2. At N = 7 there are four: chain 1, Z_2 over either N = 4 maximiser, and either N = 4 maximiser over chain 1, Z_2.

## Proof outline

The full argument is Steps 0-6 of the investigation log. It is an induction on N that reads off when each inequality in the exact-maximum proof is an equality.

1. **Arithmetic.** Each exchange in the closed-form proof of g is strict. So for N ≥ 3 every optimal composition uses only parts 3, 4 and 5, and the top pair (r, s) is an optimal pair: s ∈ {2, 3} and r ∈ {1, 2}. The remainder has order 0 or at least 3.
2. **Shape forced by equality.** Let I be the ideal generated by the idempotents, J a maximal J-class in I, and K = I ∖ J. When sp(S) = g(N):
   - S/I is a nilpotent semigroup of order r + 1 in which some product of r elements is nonzero, so it is monogenic and S ∖ I = {a, …, a^r};
   - J has a single idempotent, so it is a group G of order s;
   - K is an ideal and a maximiser of order N − r − s, hence a stack by induction.
3. **G acts trivially on K.** The block decomposition of the tight ideal inequality yields a maximal sequence of K whose first letter is c·k. Here c ≠ e is a product of G-letters. Every maximal sequence of the stack K begins with its top element b, and b lies outside K². These facts force c·b = b, so G fixes b. Every other element of K has the form b·k̃, so G fixes them as well. The mirror argument handles the right side.
4. **a acts through a group element.** The top letter a acts on I as α = a·e. If α lay in K, the first G-letter of a maximal sequence would have to be c = a^{r+1}, and then c² would fall in both G and K, a contradiction. So α ∈ G, a fixes every element of K, and a^{r+1} = α^{r+1}.
5. **α = e.** Let H = {a, …, a^r} ∪ G. **Lemma H:** if α has order o, then sp(H) ≤ s(⌊r/o⌋ + 1). The proof is a pigeonhole count. Positions separated by a G-letter must have distinct values in G. Two positions inside one run of a's can share a value only when their exponent difference is a multiple of o that is at most r. A factor that contains a K-letter takes the value of its K-letters alone. Hence sp(S) ≤ sp(K)·sp(H), and equality forces sp(H) = s(r+1), which forces o = 1.
6. **Conclusion.** With α = e, S is lemma (b) applied over I, and I is lemma (a) applied over K. That is a stack of optimal pairs. The converse is the stacking lemmas.

## Corollaries (independently proved)

- Every maximiser of order N ≥ 3 is commutative and is not a monoid. Its idempotents are the identities of its group layers, and they form a chain. The largest sp over commutative semigroups of order N is therefore also g(N).
- **Monoids.** In a finite monoid of order N, let U be the group of units, of order u. U is the top J-class and S ∖ U is an ideal, so the principal-factor bound gives sp(S) ≤ u·g(N − u). Placing Z_u on top of a maximiser of order N − u attains it. So the maximum over monoids is max_{1≤u≤N} u·g(N − u), which is 1, 2, 3, 4, 8, 12, 18, 32, 48, 72, 128, 192 for N = 1, …, 12. For N ≥ 5 it equals 3·4^{k−1}, 18·4^{k−2}, 2·4^k at N = 3k, 3k+1, 3k+2. This closed form has been computed up to N = 1000 but not proved.

## Evidence

- An exhaustive search over all associative completions consistent with the structure forced in step 2 (`complete.c`, `classify.py`), run for N = 3, …, 13, finds exactly the predicted stacks: no other maximiser and no missing stack. At order 6 the count is 1, which agrees with the earlier unrestricted search of all 17 061 118 labelled order-6 tables. Every maximiser found was re-checked by an independent sp routine. This search is only as complete as the lemmas of step 2. The proof does not depend on it.
- Every labelled semigroup of order ≤ 5 was checked (1 + 8 + 113 + 3492 + 183732 tables). Every maximiser table is commutative, none of order ≥ 3 is a monoid, and the monoid maxima are 1, 2, 3, 4, 8. Lemma H was checked for every r ≤ 7, r + s ≤ 9 and every α in Z_s. There were no failures (`monoids.py`, `runs/monoids.txt`).

## Open edges

The step that makes c a generator of G uses the fact that s is prime, which optimal pairs guarantee. Not examined: maximisers under extra constraints, such as a prescribed number of idempotents, inverse semigroups or bands, and a proof of the monoid closed form. No second reader has checked the proof.
