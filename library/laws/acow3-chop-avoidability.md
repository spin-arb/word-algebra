+++
id = "law.acow3-chop-avoidability"
kind = "law"
notation = "patterns and formulas over variables; a formula f is a finite set of fragments (nonempty words over variables); w encounters f when some non-erasing h makes every h(fragment) a factor of w; f divides g when some non-erasing h maps every fragment of f to a factor of a fragment of g; AG(f): vertices x^L, x^R, edge x^L -- y^R iff xy is a factor of a fragment; f locked iff AG(f) is connected; c_k(p) the k-chop (all factors of length k of p); G(p) the digraph of 2-factors of p (loops allowed); B(G) its bipartite double cover; w(1) = phi_1^omega(a_0) over {a_0, a_1, b_0, b_1}; Z_t the Zimin word"
standing = "independently-proved (phase descent for locked formulas; the digraph theorem for formulas with fragments of length <= 2; the 2-chop dichotomy of Problem 3.2.3; aba.bab has no locked divisor); computational-evidence (exhaustive agreement with the source's reduction algorithm on 5,646 distinct 2-chops; 1,338 explicit Zimin certificates; 3-unavoidability of the Problem 3.3.4 formula by a terminating search; w(1) meets none of the 17,702 avoidable 3-chops of the family with small images); conjecture (w(1) avoids every avoidable 3-chop); source-stated (Problem 3.2.3 and its hint, Problem 3.1.2, Proposition 3.1.4)"
statement = "Phase descent holds for locked formulas: w(1) avoids every locked formula. A formula whose fragments have length at most 2 is a digraph G. Either G contains a locked subdigraph, and then w(1) avoids it, so the formula is 4-avoidable; or it contains none, and then the formula divides the Zimin word Z_t with t the number of variables at most, by an explicit morphism, so it is unavoidable. The free-set reduction of such a formula is confluent in verdict and is decided by deleting eligible variables one at a time. The 2-chop of a pattern is such a formula, which settles Problem 3.2.3; index 4 is attained (the 2-chop of abacabca). For k = 3 the hint's argument fails: the 3-chop aba.bab of abab is avoidable, its 2-chop is unavoidable, and no locked formula divides it."
hypotheses = ["morphisms non-erasing; formulas finite; alphabets finite", "for the dichotomy: fragments of length <= 2 (2-chops are the case where the fragment set is the set of 2-factors of a pattern of length >= 2)", "phase descent: w satisfies (A) and (B) of law.acow3-locked-patterns-phase-descent for some d >= 2"]
sources = [
  "acow; acow-ms; manuscript p. 102; ch. 3, sec. 3.2.1; adjacency graph, free sets, reduction, Theorem 3.2.1; Propositions 3.1.3-3.1.4 (Zimin words unavoidable)",
  "acow; acow-ms; manuscript p. 115; ch. 3, Problem 3.1.2 (simple formulas; f = p_1...p_m avoidable on A iff p_1 z_1 p_2 ... z_{m-1} p_m is)",
  "acow; acow-ms; manuscript p. 117; ch. 3, Problem 3.2.3 (k-chops; the 2-chop of a pattern is 4-avoidable or unavoidable; hint via locked 2-chops; what prevents k-chops) and Problem 3.3.4 (the locked pattern with Greek variables, renamed abwbcxcaybazac, index 4; its simple formula 3-unavoidable)",
  "acow; acow-ms; manuscript p. 118; ch. 3, Notes (formulas defined by Cassaigne 1993b; Baker, McNulty and Taylor 1989 defined locked patterns); literature named there not read",
]
dependencies = ["library/laws/acow3-locked-patterns-phase-descent.md", "library/constructions/zimin-reduction.md", "library/constructions/acow3-universal-pattern-avoider.md", "library/laws/acow3-avoidability-index-bounds.md"]
evidence = ["research/construction-discovery/acow3-k-chop-avoidability/LOG.md", "research/construction-discovery/acow3-k-chop-avoidability/findings.tsv", "research/construction-discovery/acow3-k-chop-avoidability/check.py", "research/construction-discovery/acow3-k-chop-avoidability/chop3.py", "research/construction-discovery/acow3-k-chop-avoidability/sharp.py", "research/construction-discovery/acow3-k-chop-avoidability/runs/"]
+++

# Chops of patterns: 2-chops are unavoidable or 4-avoidable

Printed-edition locators are unknown; pages are the manuscript's running heads. Patterns, AG, free sets and reduction are as in `library/constructions/zimin-reduction.md`. The word w(1) and the phase-descent theorem are in `library/laws/acow3-locked-patterns-phase-descent.md`.

## The question (source-stated, p. 117)

For a pattern p = x_1 ... x_m and k <= m, the **k-chop** of p is the simple formula whose fragments are the factors of length k of p. Problem 3.1.2 (p. 115) makes a simple formula f_1 · ... · f_r equivalent, for avoidability on any alphabet, to the pattern f_1 z_1 f_2 ... z_{r-1} f_r with new variables z_i. Problem 3.2.3 asks to show that **the 2-chop of a pattern is either 4-avoidable or unavoidable**. Its hint: if the 2-chop is irreducible, the reduction stops on a locked 2-chop, which is 4-avoidable by Problem 3.2.2 and divides the 2-chop of p. The problem then asks what prevents the proof from extending to k-chops.

Two facts make formulas easy to handle. A formula is encountered by w exactly when every fragment has an image that is a factor of w; repetitions and the order of fragments do not matter, so the k-chop is a set. And divisibility is transitive and goes the right way: if f divides g and w avoids f, then w avoids g, because composing the two non-erasing morphisms sends every fragment of f into an image of a fragment of g.

## 1. Phase descent for locked formulas (independently proved)

**Theorem 1.** Let w satisfy (A) and (B) of the phase-descent theorem for some d >= 2: each letter lies in one residue class mod d, and every phase r has an injective uniform block coding psi_r. Then w avoids every locked formula. In particular w(1) avoids every locked formula.

*Proof.* The proof for patterns carries over with one change: the fragments occur at independent positions. Suppose w encounters a locked formula f, and choose h minimising S = sum of |h(x)| over the variables. Every occurrence of h(x) starts at a position congruent to s(x) and ends before one congruent to e(x) = s(x) + |h(x)|, by (A). If xy is a factor of a fragment, the occurrence of that fragment's image puts h(y) right after h(x), so e(x) = s(y): the labelling x^L -> e(x), y^R -> s(y) is constant along each edge of AG(f). AG(f) is connected, so the labelling is a constant rho, and each |h(x)| is a positive multiple of d. Each fragment's image occurs at some position n_i congruent to rho, and every occurrence of every h(x) inside it starts at a position congruent to rho. By (B) each h(x) equals psi_rho(g(x)) for one word g(x), well defined because psi_rho is injective and uniform. Decoding block by block, g(fragment i) occurs at (n_i - rho)/d. So g is a non-erasing encounter with sum S/d < S, a contradiction. ∎

The proof never used that the fragments are factors of one word, which is the only difference between a pattern and a formula. A variable occurring only in fragments of length 1 has isolated vertices x^L and x^R, so a locked formula has every variable inside a fragment of length >= 2.

## 2. Formulas with fragments of length at most 2 (independently proved)

A formula f whose fragments have length <= 2 is the same thing as a digraph G: the vertices are the variables, the edges are the 2-letter fragments (a fragment xx is a loop), and a 1-letter fragment only adds a vertex. AG(f) is the bipartite double cover B(G), with an edge x^L -- y^R for each edge x -> y. A **locked subdigraph** is a subdigraph H with at least one edge, whose vertex set is the set of endpoints of its edges, and whose double cover B(H) is connected. Its formula f_H divides f (its fragments are fragments of f). Call x **eligible** when x^L and x^R lie in different components of B(G): exactly then {x} is a free set.

**Lemma A (locked subdigraphs survive).** If H is a locked subdigraph of G and F is free for f, then F contains no vertex of H.
*Proof.* For x in H, x^L and x^R are joined in B(H), hence in B(G), and a free set contains no such x. ∎

**Lemma B (no eligible vertex means a locked subdigraph).** If G has at least one vertex and no eligible vertex, G contains a locked subdigraph.
*Proof.* Take a component C of B(G) and the set V_C of variables with x^L in C. Since no vertex is eligible, x^R is in C exactly when x^L is. The edges of G with both ends in V_C give a subdigraph H_C with B(H_C) = C. C contains the two distinct vertices x^L and x^R and is connected, so it has an edge. Hence H_C is locked. ∎

**Construction (lifting into a Zimin word).** Write Z_{t+1} = a_0 tau(Z_t), where tau(a_i) = a_{i+1} a_0, and let rho(u) be tau(u) without its final a_0. Suppose G has an eligible vertex z, and let G' be G with z and its edges deleted, all other vertices kept. Suppose h' sends every vertex of G' to a nonempty word, with h'(x) and h'(x)h'(y) (for each edge x -> y of G') factors of Z_t. Label each component K of B(G) by lambda(K) = 1 if it contains z^L, 0 if it contains z^R, and 0 otherwise. This is consistent because z is eligible. Put h(z) = a_0 and, for x != z,

h(x) = [a_0 if lambda(x^R) = 0] rho(h'(x)) [a_0 if lambda(x^L) = 1].

*Claim.* h(x) and h(x)h(y) (for each edge x -> y of G) are factors of Z_{t+1}.
*Proof.* Every a_0 tau(v), with v a factor of Z_t, is a factor of Z_{t+1}, and it reads a_0 rho(v_1) a_0 rho(v_2) ... a_0. Along an edge x -> y the vertices x^L and y^R are in one component, so h(x) ends with a_0 exactly when h(y) does not start with a_0. For x, y != z this gives h(x)h(y) = [a_0] rho(h'(x) h'(y)) [a_0], since rho(uv) = rho(u) a_0 rho(v); this is a factor of a_0 tau(h'(x)h'(y)), and h'(x)h'(y) is a factor of Z_t. For an edge x -> z, x^L shares the component of z^R, so h(x) does not end with a_0 and h(x) a_0 = [a_0] rho(h'(x)) a_0 is a factor. The edge z -> y is symmetric. An edge z -> z cannot exist because z is eligible. Single vertices are [a_0] rho(h'(x)) [a_0], factors as well. ∎

**Theorem 2.** For a formula f with fragments of length <= 2 and digraph G on n variables, the following are equivalent:
1. G has no locked subdigraph;
2. deleting eligible vertices one at a time empties G;
3. every maximal sequence of free-set deletions empties G;
4. f divides Z_t for some t <= n, by the morphism the construction builds from the deletion sequence of (2);
5. f is unavoidable.
If they fail, w(1) avoids f, so f is 4-avoidable.

*Proof.* (1) is inherited by subdigraphs. With (1), Lemma B gives an eligible vertex at every stage, so (2) holds, and every maximal deletion sequence ends at a formula with no free set, hence with no eligible vertex, hence empty by Lemma B and (1): this is (3). (3) implies (2) because single eligible vertices are free sets. (2) implies (4) by applying the construction backwards along the deletion sequence, starting from h(z_last) = a_0 in Z_1. (4) implies (5) because Z_t is unavoidable (Propositions 3.1.3-3.1.4, source-stated) and composing an encounter of Z_t with the dividing morphism gives an encounter of f. If (1) fails, a locked subdigraph H exists; by Theorem 1, w(1) avoids f_H, which divides f, so w(1) avoids f and (5) fails. ∎

So for these formulas the reduction is confluent in its verdict, unlike general patterns (where the source's own example on p. 103 shows that the deletion order matters). It is decided in polynomial time, not by search. The argument uses neither Theorem 3.2.1 nor Lemma 3.2.2. Its only source-stated input is that Zimin words are unavoidable.

**Corollary (Problem 3.2.3).** For a pattern p of length >= 2, the 2-chop of p is the formula of the digraph G(p) of 2-factors of p. It is unavoidable when G(p) has no locked subdigraph, and otherwise w(1) avoids it. So it is unavoidable or 4-avoidable. ∎

This is the source's hint made exact. A free-set deletion cannot join two letters inside a 2-letter fragment, because no two letters of a free set are adjacent. So each formula met during reduction is a subformula, and the terminal one (by Lemma B) is a union of locked subdigraphs that divides the 2-chop.

**The bound 4 is attained (computational evidence by an exhaustive search that terminates).** The pattern abacabca has 2-factors ab, ba, ac, ca and bc, so its 2-chop is AB.BA.AC.CA.BC. That is the simple formula of Problem 3.3.4's pattern, and it is locked. Exhaustive search finds no ternary word of length 8 that avoids it. The longest ternary avoiders have length 7, for example xyxzxyx: there are 18 of them, and a brute-force pass over all 3^8 words confirms the bound. So this 2-chop has avoidability index exactly 4. The source states only that the formula is 3-unavoidable, as a hint.

## 3. What fails for k >= 3

**Where the argument breaks (independently proved).** For k >= 3, deleting a free set can delete an interior letter of a fragment, which joins its neighbours into a new adjacency. The terminal locked formula then need not divide the k-chop. The smallest case is the 3-chop of abab, the formula aba.bab:

- Its 2-chop, ab.ba, is unavoidable: G(abab) is a 2-cycle with no locked subdigraph, and h(a) = a_0, h(b) = a_1 sends ab and ba into Z_2 = a_0 a_1 a_0.
- aba.bab is avoidable. The source's reduction algorithm finds it irreducible (`runs/chop3.out`, D1). A 3-letter word of length 100 avoiding it was found, which is evidence of 3-avoidability and not proof. A terminating search shows it is 2-unavoidable: the longest binary avoider has length 8.
- {a} is free, and deleting it turns bab into bb, so the reduction ends at the square bb. That square does not divide aba.bab.
- **No locked formula divides aba.bab.** Suppose g divides it by h. For an edge x^L -- y^R of AG(g), h(x)h(y) is a factor of aba or bab, so the last letter of h(x) differs from the first letter of h(y). Label x^L by the last letter of h(x) and y^R by the letter other than the first letter of h(y). Edges preserve the label. If g were locked, the label would be constant, say c. Then every h(x) would start with the letter other than c and end with c. In an alternating word that forces |h(x)| to be even, hence at least 2. A fragment of g with two or more letters would then have an image of length at least 4 inside a word of length 3, which is impossible, and a locked g has such a fragment. ∎

So the hint's mechanism, finding a locked 4-avoidable divisor, cannot work for 3-chops. Within the family, 744 distinct 3-chops have an unavoidable 2-chop and are avoidable. 643 of them contain a factor xyxy (x != y), so aba.bab divides them. The other 101 are more varied; the shortest have length 8, for example abacdbcd. Fourteen of these were tested, and all are 2-unavoidable by terminating searches.

When c_2(p) is avoidable, the theorem already covers c_3(p), because c_2(p) divides c_k(p) for every k >= 2. The open cases are exactly the k-chops whose 2-chop is unavoidable.

**Conjecture (computational evidence only).** w(1) avoids every avoidable 3-chop. If so, the dichotomy survives for k = 3 even though its proof does not. Evidence: on the family of all patterns of length at most 9 over at most 5 variables, none of the 17,702 avoidable 3-chops has an occurrence in w(1) with |h(x)| <= 3 on 4,096 letters. None of the 744 hard ones has an occurrence with |h(x)| <= 6 on 16,384 letters. For aba.bab, phase descent gives part of an argument. The labelling is constant on the two components {a^L, b^R} and {b^L, a^R} of AG, so a minimal occurrence in w(1) must give both |h(a)| and |h(b)| odd lengths. Excluding those occurrences needs more of w(1) than (A) and (B), and it is not done here.

## Validation (computational evidence)

On every normalised pattern p with 2 <= |p| <= 9 and at most 5 variables (22,978 patterns), `check.py` found 5,646 distinct 2-chops. For each, the source's reduction algorithm (Theorem 3.2.1, an exhaustive search over free-set deletions, `zimin.py`) was applied to the Problem 3.1.2 pattern. It agrees with Theorem 2's peeling criterion in every case: 1,338 unavoidable and 4,308 avoidable. Reversing the fragment order changes no verdict in a sample of 400. Each unavoidable 2-chop has a lifted morphism into Z_t (t <= 5), and all 1,338 were verified exactly. Each avoidable 2-chop's peeled core is a union of locked subdigraphs, all 4,308 of them. w(1) meets none of them with |h(x)| <= 3. A sample of 300 random locked formulas with fragments of length 2-3 is also not met.

## Not established here

- The proofs have no second reader.
- The conjecture for 3-chops is open. So is whether any avoidable k-chop has index 5 or more, which would make the extension fail in substance and not only in proof.
- Cassaigne's thesis and papers on formulas (1993-1994), which the Notes cite, were not read. Whether Theorem 2 or the dichotomy appears there is unknown.
- Family results cover only the enumerated family. Encounter searches with bounded images on prefixes are sanity checks, not proofs of avoidance.
