+++
id = "law.sesquipower-degree"
kind = "law"
notation = "A: finite alphabet; f in A+; Bord(f): the lengths of the nonempty proper borders of f (words that are both a prefix and a suffix of f, other than f); deg(f): the degree of f, the largest n such that f is the last term of a bi-ideal sequence of order n"
standing = "source-stated (definitions of bi-ideal sequence, sesquipower and degree); independently-proved (border nesting, monotonicity of the degree along borders, the greedy rule and the chain formula below); computational-evidence (three independent computations agree on every binary word of length at most 20 and every ternary word of length at most 12)"
statement = "deg(f) is the largest d for which there is a chain |f| = b_1 > b_2 > ... > b_d >= 1 with b_2, ..., b_d in Bord(f) and 2 b_{i+1} <= b_i. Equivalently deg(f) = 1 + deg(u*), where u* is the longest nonempty border of f with 2|u*| <= |f| (deg(f) = 1 when there is none). So the degree depends only on the set of periods of f and is computed in O(|f|) time from the failure function. Corollaries: deg(f) = 1 iff f is unbordered; over k letters the number of words of length 2m + 1 and degree d is k times the number of length 2m and degree d."
hypotheses = ["bi-ideal sequence as in the source: f_1 nonempty and f_{i+1} = f_i g_i f_i with g_i possibly empty", "f nonempty; the alphabet plays no role beyond f itself"]
sources = [
  "acow; acow-ms; manuscript p. 120; ch. 4, sec. 4.1; definitions of bi-ideal sequence, sesquipower of order n and degree; the example abababababa of degree 3",
  "acow; acow-ms; manuscript p. 119; ch. 4, sec. 4.0; sesquipower of order n as w = uvu with u of order n - 1",
]
dependencies = ["library/constructions/bi-ideal-canonical-factorisation.md"]
evidence = ["research/factorisation-and-periodicity/bi-ideal-sequences/LOG.md", "research/factorisation-and-periodicity/bi-ideal-sequences/bi_ideal.py", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/main.txt", "research/factorisation-and-periodicity/bi-ideal-sequences/runs/census.txt"]
+++

# The degree of a word is read off its border set

Printed-edition locators are unknown. Manuscript pages are the manuscript's running-head numbers.

## Definitions (source-stated, manuscript p. 120)

A *bi-ideal sequence* is a sequence f_1, f_2, … of words with f_1 nonempty and f_{i+1} ∈ f_i A* f_i: each term is both a prefix and a suffix of the next and at most half as long. Its n-th term is a *sesquipower of order n*. A sesquipower of order n is also one of every smaller order. The *degree* deg(f) is the largest order of a bi-ideal sequence that ends in f. The source notes that a word can end several bi-ideal sequences of maximal order: abababababa has degree 3 and ends both (a, aba, f) and (a, ababa, f).

The source gives no method for computing the degree. The rest of this record supplies one.

## The law (independently proved)

**Lemma A (borders nest).** If u and v are borders of f with |v| ≤ |u|, then v is a border of u.
*Proof.* v and u are both prefixes of f, so v is a prefix of u; likewise both are suffixes, so v is a suffix of u. ∎

**Lemma B (the degree rises along borders).** If v is a nonempty border of u, then deg(v) ≤ deg(u).
*Proof.* Let (f_1, …, f_m = v) be a bi-ideal sequence of order m = deg(v). If m = 1 there is nothing to prove. Otherwise f_{m−1} is a border of v with 2|f_{m−1}| ≤ |v| ≤ |u|. By Lemma A applied to the borders f_{m−1} of v and v of u, f_{m−1} is a border of u. So (f_1, …, f_{m−1}, u) is a bi-ideal sequence of order m ending in u. ∎

**Theorem (greedy degree).** Let u* be the longest nonempty border of f with 2|u*| ≤ |f|. Then deg(f) = 1 + deg(u*), and deg(f) = 1 if no such border exists.
*Proof.* Reading the definition backwards gives deg(f) = 1 + max{deg(u) : u a nonempty border of f, 2|u| ≤ |f|}, with the maximum over the empty set taken as 0. Every border u in that set satisfies |u| ≤ |u*|, so by Lemma A it is a border of u*, and by Lemma B deg(u) ≤ deg(u*). ∎

**Corollary (chain formula).** deg(f) is the length d of a longest chain |f| = b_1 > b_2 > … > b_d ≥ 1 with b_2, …, b_d ∈ Bord(f) and 2b_{i+1} ≤ b_i. The greedy walk down the border chain of f gives one such chain of maximal length.
*Proof.* By Lemma A, the borders of f of length b_{i+1} and b_i are nested, so any such chain is a bi-ideal sequence read backwards, and conversely the terms of any bi-ideal sequence ending in f are borders of f. Maximality of the greedy walk follows by induction from the theorem, because the borders of u* are exactly the borders of f shorter than u*. ∎

**Consequences.**
1. The degree depends only on Bord(f), equivalently on the period set {|f| − b : b ∈ Bord(f)} ∪ {|f|} of f (its autocorrelation). Two words with the same autocorrelation have the same degree.
2. *Algorithm.* Compute the failure function of f in O(|f|). Walk down the chain of border lengths, which decreases, keeping the current length c (initially |f|) and a counter. Each border b with 2b ≤ c is taken (c := b, counter + 1). The walk visits each border once, so the whole computation is O(|f|).
3. deg(f) ≤ ⌊log₂|f|⌋ + 1, with equality for every power a^m of a letter, whose borders are all of a, …, a^{m−1}, so that the chain m, ⌊m/2⌋, ⌊m/4⌋, … is available (any chain at least halves at each step, giving the bound). This is the length bound |f_n| ≥ 2^{n−1} already implicit in the definition.
4. *deg(f) = 1 iff f is unbordered.* If f has a border u with 2|u| > |f|, then p = |f| − |u| is a period of f with p < |u|. So u has the border of length |u| − p, which is also a border of f (Lemma A). Repeating this reaches a border of length at most |f|/2. Hence f has a short border iff it has any border. Column d = 1 of `runs/census.txt` is therefore the number of unbordered binary words of each length: 2, 2, 4, 6, 12, 20, 40, 74, 148, 284, …
5. *Odd lengths.* Over a k-letter alphabet, let N(m, d) be the number of words of length m and degree d. Then N(2m + 1, d) = k·N(2m, d). *Proof.* Insert a letter c at the middle of g ∈ A^{2m}, giving g' = g[0:m] c g[m:2m]. Prefixes and suffixes of length ≤ m are unchanged, so g and g' have the same borders of length ≤ m. These are exactly the borders the greedy rule may use for either word (⌊(2m+1)/2⌋ = m), and they are borders of the same word u*. So deg(g') = deg(g). The map (g, c) ↦ g' is a bijection A^{2m} × A → A^{2m+1}. ∎ The binary census confirms the exact doubling at every odd length up to 19. The case d = 1 is the same identity for unbordered words.
6. The Fibonacci prefixes f_0 = b, f_1 = a, f_{n+1} = f_n f_{n−1} of the source's Example 4.1.1 have degrees 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8 for n = 1, …, 15 (computed). This matches the two bi-ideal sequences of the even- and odd-indexed terms in the example. That the pattern continues for all n is not proved here.

## Evidence (computational)

`bi_ideal.py` computes the degree three ways: (i) the greedy walk of the theorem, (ii) the recursive maximum over all short borders (the definition read backwards), and (iii) a forward construction that applies every step u → ugu with |ugu| ≤ L to every word u in increasing length, without reference to borders. They agree on all 2 097 150 binary words of length 1 to 20 and on all ternary words of length 1 to 12 (`runs/main.txt`). The table of binary words by length and degree is in `runs/census.txt`. The agreement checks the implementation. The law itself rests on the proof above.

## Not established here

No closed form for the number of words of length m and degree d is claimed; the census is data only. Whether the source's Theorem 4.1.2 bound M(k, n) can be sharpened using this description of the degree is not examined.
