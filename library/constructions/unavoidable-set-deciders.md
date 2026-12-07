+++
id = "construction.unavoidable-set-deciders"
kind = "construction"
notation = "A a finite alphabet with k >= 2 letters; X a finite subset of A*; S_X the set of two-sided infinite words with no factor in X; X unavoidable when S_X is empty; P(X) the set of prefixes of words of X; n = max length of a word of X"
standing = "source-stated (Props. 1.6.3, 1.6.4, 1.6.6, 1.6.10, 1.6.11; Problem 1.5.1); independently-proved (the repaired automaton test and the greedy derivation test below); located defect with exhibited counterexample (Prop. 1.6.7 as stated, and as amended by the errata); computational-evidence (agreement of four deciders on all 32768 subsets of binary words of length <= 3)"
statement = "For a finite X the following are equivalent: X is unavoidable; finitely many words avoid X (Prop. 1.6.3); every periodic two-sided word has a factor in X (Prop. 1.6.6); some derivation leads from X to {eps} (Prop. 1.6.11); the trie automaton of X with a state marked when some suffix of its label lies in X has no cycle through unmarked states. Every elementary derivation lowers the total length and preserves S_X, so following derivations greedily decides unavoidability in at most (total length) steps. The graph test of Prop. 1.6.7, which marks only states whose label is itself in X, is not equivalent: X = {a, bb, baa} is unavoidable but its graph has the X-free cycle b -> ba -> b."
hypotheses = ["A finite with at least two letters (sec. 1.6 convention, p. 29)", "X finite for Props. 1.6.6, 1.6.7, 1.6.11; Prop. 1.6.6 fails for infinite X (squares over three letters, p. 31)"]
sources = [
  "acow; acow-ms; manuscript pp. 29-33; ch. 1, sec. 1.6.1; Example 1.6.1-1.6.2, Propositions 1.6.3, 1.6.4, 1.6.6, 1.6.7, 1.6.10, 1.6.11, Examples 1.6.8, 1.6.9, 1.6.12, case (iii) shortcut (p. 32)",
  "acow; acow-ms; manuscript p. 37; Problems, Section 1.5 heading (the problems on sec. 1.6 are numbered 1.5.x in the manuscript); Problem 1.5.1 (bound k^n + n - 1), Problem 1.5.3 (two-sided derivations, cited from p. 33)",
  "acow; acow-errata (sha256 6c43cd6e...); 'page 35, line -10' amends the last sentence of the proof of Prop. 1.6.7 to 'to a vertex in X iff A*X meets A^n'; printed page 35 is therefore the printed locator of that proof (inferred from the matching sentence; other printed locators unknown)",
]
dependencies = []
evidence = ["research/word-structures/acow1-finite-infinite-words/LOG.md", "research/word-structures/acow1-finite-infinite-words/unavoidable.py", "research/word-structures/acow1-finite-infinite-words/check_deciders.py", "research/word-structures/acow1-finite-infinite-words/check_deciders.out", "research/word-structures/acow1-finite-infinite-words/check_examples.out"]
+++

# Deciding unavoidability of a finite set of words

Manuscript page numbers of the pinned `acow-ms`; printed locators unknown except where the errata fixes one. "Factor" means value, not occurrence; a two-sided word *avoids* X when none of its factors (at any position, overlaps allowed) lies in X.

## Four equivalent tests

Let X ⊂ A* be finite, n the maximal length in X.

1. **Finite avoiders (Prop. 1.6.3, p. 30).** X is unavoidable iff A* − A*XA* is finite. One direction is König's lemma; the other is immediate. *Prop. 1.6.4:* any unavoidable set (finite or not) contains a finite unavoidable subset, namely its words of length at most one more than the longest avoider.

2. **Periodic witnesses (Prop. 1.6.6, pp. 30-31).** A finite X is unavoidable iff every periodic two-sided word has a factor in X. If x avoids X, a factor u of length n occurring twice in x gives a factor uzu, and (uz)^ζ avoids X because all its length-n windows are windows of uzu. Fails for infinite X.

3. **Derivations (Props. 1.6.10, 1.6.11, pp. 31-32).** Elementary derivations: (i) delete v ∈ X having a proper factor in X; (ii) replace x = ya ∈ X by y when for every letter b some suffix z of y has zb ∈ X. The shortcut (iii) (p. 32) replaces all ya, a ∈ A, by y at once. Each step preserves S_X, and a finite X is unavoidable iff a derivation reaches {ε}.

   *Greedy form (independently proved).* Each elementary derivation strictly lowers the total length l(X), and preserves S_X, so a derived set is unavoidable iff X is. Prop. 1.6.11's proof shows that every unavoidable Y ≠ {ε} admits some elementary derivation. Hence: apply any applicable derivation until none applies; X is unavoidable iff the process ends at {ε}, after at most l(X) steps. No backtracking is needed. (`d_greedy` in `unavoidable.py`; a breadth-first search over all derivations agrees on the 32768-set family but is far slower.)

4. **Trie automaton (repair of Prop. 1.6.7, independently proved).** States: P(X). Transition p –a→ the longest suffix of pa in P(X) (the Aho–Corasick automaton). Mark p when *some suffix of p* lies in X. Reading a word y from ε visits, after each prefix y', the longest suffix of y' in P(X), and that state is marked iff y' has a suffix in X (any suffix of y' in X is a suffix of the longest suffix of y' lying in P(X), because words of X are prefixes). So the words avoiding X are exactly the labels of paths from ε through unmarked states, and X is unavoidable iff the unmarked part reachable from ε is acyclic. The longest avoider is the longest such path, computed exactly.

## The defect in Prop. 1.6.7 (located; p. 31)

As stated, the graph G has vertices P(X), the same longest-suffix edges, and X is declared unavoidable iff every cycle of G contains a vertex *in X*. This is false.

- **Counterexample (shortest by total length, exhaustive over all subsets of binary words of length ≤ 3).** X = {a, bb, baa}: unavoidable because it contains {a, bb} (Example 1.6.2). In G, from b reading a goes to ba (the longest suffix of ba in P(X) is ba itself, which is not in X), and from ba reading b goes back to b. The cycle b → ba → b meets no vertex of X, so the test reports "avoidable". The label of the cycle, (ab)^ζ, contains a, which the test misses because a is a proper suffix of the vertex ba.
- Read literally ("every cycle in G", including cycles not reachable from ε without passing X), the test also fails on X = {a, b, aab}: the vertex aa carries an X-free self-loop.
- Counts: among the 32768 subsets of binary words of length ≤ 3, the literal test disagrees with the truth on 2000, the reachable-cycle reading on 330; tests 2, 3 and 4 disagree on none (`check_deciders.out`).
- The gap in the proof: the path from ε labelled y ends at the longest suffix of y in P(X), and that vertex lies in X only if that longest suffix is itself in X, not whenever y ends with a word of X. The errata (acow-errata, "page 35, line -10") rewrites the last sentence of the proof to "there is a path of length n from ε to a vertex in X iff A*X ∩ A^n ≠ ∅". That sentence is true, since paths may pass through vertices of X, but it does not imply the cycle criterion, and the counterexample above is unaffected. Repair: mark the vertices having a suffix in X (test 4). Equivalently, delete from G every vertex with a factor in X.

Whether the 2005 printing changed the statement is unknown.

## Length bound (Problem 1.5.1, p. 37)

If X is unavoidable over k letters with maximal length n, every word of length k^n + n − 1 has a factor in X. (An avoider of length ≥ k^n + n − 1 has k^n windows of length n, so one window repeats and Prop. 1.6.6's construction gives a periodic avoider.) Observed maxima of the longest avoider over all unavoidable subsets of binary words of length ≤ 3: 0, 2, 5 for n = 1, 2, 3, against the bound's 1, 4, 9 (`check_deciders.out`). So the bound is not attained in that range.

## Checked instances (verified, finite)

Example 1.6.2 and the two minimal subsets {aa, ab, bb}, {aa, ba, bb} of {aa, ab, ba, bb} (p. 30). Example 1.6.9: each arrow is one elementary derivation. Example 1.6.12 (p. 33): each printed arrow is realised by one or two elementary derivations; the arrows {aaa, aba, abb, bbb} → {aaa, ab, bbb} and {a, b} → {ε} are case (iii), and {aa, ab, bbb} → {a, bbb} is case (ii) followed by case (i), deleting ab (`check_examples.out`).
