```toml
id = "cow1-words-free-monoid-series-and-borders"
kind = "law"
notation = "A* free monoid, 1 empty word, |w| length, <= left-factor order; psi_k(n) conjugacy classes of primitive words of length n over k letters, mu Moebius; f_1 = b, f_2 = a, f_{n+1} = f_n f_{n-1}, lambda_n = |f_n|, g_n left factor of f_n of length lambda_n - 2; K<<A>> formal series, <sigma, w> coefficient, X bold = characteristic series, sigma* = sum sigma^i; phi(w) longest proper border; P = A* - A*WA*, X_u, R_{u,v} as in Problem 1.4.2"
standing = "source-stated (cow ch. 1) + computational-evidence (exhaustive finite families) + independently-proved (short arguments below) + three printed defects with checked repairs (Problems 1.3.4, 1.3.5a, 1.4.2); no second reader"
statement = "Equidivisibility of A*; psi_k(n) = (1/n) sum_{d|n} mu(d) k^{n/d}; consecutive Fibonacci words make Fine-Wilf sharp; sigma* is the unique two-sided inverse of 1 - sigma; characteristic series turn disjoint union, unambiguous product and the star of a code into +, x and *; even palindromes generate a two-sided unitary submonoid with a bifix basis; inverse morphic images of free submonoids are free; Problem 1.4.2 computes the avoidance series by a linear system once W is factor-free and (a.2) carries the subscripts X_u, X_v."
hypotheses = ["A an alphabet; finite where a count is taken", "K = Z (characteristic zero) for Prop. 1.4.2", "Problem 1.4.2: W a set of nonempty words, factor-free (no element a factor of another); without it (a.1) fails"]
sources = ["cow / cow-ch1-ms (sha256 8b0490eb...4cb076, 'Version March 11, 1998'); manuscript pp. 1-4 (sec. 1.1, Prop. 1.1.1), pp. 8-10 ((1.3.6), (1.3.7), Example 1.3.6), pp. 10-11 (sec. 1.4, Props. 1.4.1-1.4.2), pp. 12-16 (Notes, Problems 1.1.1-1.4.2); printed 1997 pages unknown", "Fine and Wilf (1965), Schutzenberger (1964), Eilenberg (1974), Knuth, Morris and Pratt (1977), Duval (1981), as cited by cow pp. 9, 12-16 (bibliographic only, not read)"]
dependencies = ["library/constructions/cow1-border-and-delay-algorithms.md", "library/laws/fine-wilf.md", "library/laws/conjugacy-equation.md", "library/constructions/free-hull.md", "library/laws/pattern-occurrence-generating-functions.md", "library/constructions/avoidance-automaton-from-forbidden-words.md"]
evidence = ["research/word-structures/cow1-words-remainder/LOG.md", "research/word-structures/cow1-words-remainder/findings.tsv", "research/word-structures/cow1-words-remainder/runs/"]
```

# Words, free monoids, formal series: cow ch. 1 outside secs. 1.2-1.3

The rest of chapter 1 (secs. 1.2-1.3 up to Fine-Wilf) is recorded in [free-hull](../constructions/free-hull.md), [conjugacy-equation](conjugacy-equation.md) and [fine-wilf](fine-wilf.md). This record covers what remained: the free monoid itself, the necklace count, the sharpness example for Fine-Wilf, the formal-series calculus of sec. 1.4 and the chapter's problems. The string algorithms of Problems 1.1.3, 1.3.4 and 1.3.5 have their own [construction record](../constructions/cow1-border-and-delay-algorithms.md).

## The free monoid (sec. 1.1, pp. 1-4)

- **Universal property (Prop. 1.1.1).** Every map A -> M into a monoid extends to exactly one morphism A* -> M, namely a_1...a_n -> alpha(a_1)...alpha(a_n). Uniqueness is forced by multiplicativity, by induction on length. The same holds for A+ and semigroups. Checked on 80 random maps into 2x2 matrices over Z/5 and into transformations of a 3-element set.
- **Equidivisibility.** If vw = v'w', then either v = v's and sw = w', or v' = vt and w = tw'. In particular two left factors of one word are comparable. Checked on all 208 893 factorisation pairs of binary words of length <= 10. Levi's lemma (Problem 1.1.1) characterises free monoids by equidivisibility together with a length function; it is a pointer here.
- **Length.** w -> |w| is a morphism onto the additive monoid of non-negative integers. The manuscript says "positive integers" (p. 3); |1| = 0, so 0 must be included.
- **Vocabulary.** Factor (contiguous), left and right factor, reversal (uv)~ = v~u~, palindrome, and subword (a scattered subsequence). The Notes (p. 12) warn that other authors use "subword" for factor.

## Necklaces ((1.3.6), (1.3.7), pp. 8-9)

A word w = z^q with z primitive and |w| = qd has exactly d conjugates. Grouping the k^n words of length n by conjugacy class gives k^n = sum_{d|n} d psi_k(d). Moebius inversion (Problem 1.3.2) then gives psi_k(n) = (1/n) sum_{d|n} mu(d) k^{n/d}. Both identities were checked against brute-force class counts for k <= 4 and every n with k^n <= 3*10^5. Binary values: 2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335, 630, 1161, 2182, 4080, 7710, 14532. The same count underlies [ebwt-multi-necklace-first-return](ebwt-multi-necklace-first-return.md).

## Fine-Wilf is sharp along the Fibonacci words (Example 1.3.6, pp. 9-10)

Let f_1 = b, f_2 = a and f_{n+1} = f_n f_{n-1}, with lengths lambda_n = 1, 1, 2, 3, 5, 8, ... Consecutive lengths are coprime. Let g_n be the left factor of f_n of length lambda_n - 2. Then:

- g_{n+1} = f_{n-1}^2 g_{n-2} for n >= 5 (the first n at which g_{n-2} is defined);
- f_{n+1} is a left factor of f_n^2;
- g_{n+1} is a left factor of f_{n-1}^3.

So f_n^2 and f_{n-1}^3 share a left factor of length lambda_n + lambda_{n-1} - 2. That is one less than the bound n + m - gcd(n, m) of Prop. 1.3.5, and f_n, f_{n-1} are not powers of one word. Every claim holds as printed for n = 3..30. The longest common left factor is exactly lambda_n + lambda_{n-1} - 2 for the squares and cubes, and also for the infinite powers. The displayed instance reproduces: g_7 = abaababaaba, with f_6 = abaababa and f_5 f_5 = abaababaab as its left factors. For extremal Fine-Wilf words beyond this family see [fine-wilf](fine-wilf.md).

## Formal series (sec. 1.4, pp. 10-11)

K<<A>> is the ring of maps A* -> K, under pointwise sum and the Cauchy product <sigma tau, w> = sum_{w = uv} <sigma, u><tau, v>. Polynomials form the free K-algebra K<A>, and Problem 1.4.1 gives its universal property (pointer). A family is summable when it is locally finite.

- **Star (Prop. 1.4.1).** If <sigma, 1> = 0, then sigma* = 1 + sigma + sigma^2 + ... is locally finite, and it is the only series tau with (1 - sigma) tau = 1, and likewise on the other side. Proof of uniqueness: comparing coefficients gives <tau, w> = [w = 1] + sum_{w = uv, u != 1} <sigma, u><tau, v>, a recursion on |v| < |w|. This recursion is also how the series were computed here. Checked on 300 random integer series.
- **Sets as series (Prop. 1.4.2, characteristic zero).**
  - X ∪ Y has characteristic series X + Y iff the union is disjoint.
  - XY has characteristic series X·Y iff every product xy factors uniquely.
  - For X ⊆ A+, (char X)* = char(X*) iff X is a code. The reason is that <(char X)*, w> counts the factorisations of w over X.

  (i) and (ii) were checked on 19 384 pairs each. (iii) was checked on all 16 383 sets of binary words of length 1-3 (1 033 codes by Sardinas-Patterson). Every non-code already showed a coefficient >= 2 by length 12.

## Submonoids (Problems 1.2.2-1.2.4, p. 14)

- **1.2.2.** A submonoid N is right unitary (m, mn ∈ N ⇒ n ∈ N) iff its minimal generating set is a prefix code. Checked on 3 469 binary submonoids with generators of length <= 3, up to length 9.
- **1.2.3.** P = {w w~} is the set of even palindromes. The basis of P* is a prefix code and a suffix code: aa, bb, abba, baab, abaaba, abbbba, baaaab, babbab, ... (86 words up to length 14). P* is right and left unitary up to length 14.
- **1.2.4, proved.** Let h: A* -> B* be any morphism, erasing allowed, and let P ⊆ B* be free. Suppose p, q, pw, wq ∈ h^{-1}(P). Then h(p), h(p)h(w), h(w)h(q) and h(q) all lie in P. The stability criterion (Prop. 1.2.3) puts h(w) in P, so w ∈ h^{-1}(P), which is therefore free. Consistent with 500 random instances.

## Avoidance series (Problem 1.4.2, pp. 15-16)

Fix W ⊆ A+ and let P = A* - A*WA* be the words that avoid W. For u ∈ W, X_u = A*u - A*WA+ is the set of words whose only occurrence from W is a final u. R_{u,v} = {t ∈ A+ - A*v : ut ∈ A*v} is the finite set of overlap tails.

- **The system.** If W is factor-free:
  - (a.1) 1 + P·A = P + sum_{u ∈ W} X_u
  - (a.2) P·u = X_u + sum_{v ∈ W} X_v·R_{v,u}, for each u ∈ W.

  The reason: in a word p·u with p ∈ P, the first occurrence from W ends somewhere inside the final u. Either it is u itself, or it is some v followed by a proper overlap tail t ∈ R_{v,u}. Both identities hold to length 12 for all 175 factor-free W of 1-3 binary words of length <= 3.
- **Printed defects.** The manuscript prints (a.2) as **P**u = **X**u + sum_v **X** **R**_{v,u}, with no subscripts. Reading X as sum_u X_u fails for 160 of the 175 sets. The problem also omits the hypothesis that W is factor-free. Without it, (a.1) fails for 102 of 294 sets. The smallest failure is W = {a, ba}: the word ba lies in both X_a and X_{ba}, so it is counted twice. Replacing W by its factor-minimal elements leaves P unchanged, so the hypothesis costs nothing.
- **Rationality (b, c).** The commutative image a -> z turns the system into a linear system over Z(z). For W = {aba}, lambda(z) = (1 + z^2)/(1 - 2z + z^2 - z^3), so lambda_n = 2 lambda_{n-1} - lambda_{n-2} + lambda_{n-3} for n >= 3. This holds as printed: 1, 2, 4, 7, 12, 21, 37, 65, 114, ..., checked to n = 24. Seven further factor-free sets give rational functions whose coefficients match direct counts to n = 20.
- **Related records.** This is the clustered form of the correlation-polynomial method in [pattern-occurrence-generating-functions](pattern-occurrence-generating-functions.md). [avoidance-automaton-from-forbidden-words](../constructions/avoidance-automaton-from-forbidden-words.md) is the automaton realisation of the same P.

## Not checked

Problems 1.1.1 (Levi), 1.1.2 (free groups), 1.2.1 (Schreier systems and Schreier's formula), 1.3.1 (conjugacy in the free group), 1.3.3 (two-element codes without the defect theorem) and 1.4.1 are source-stated pointers. The printed 1997 locators are unknown.
