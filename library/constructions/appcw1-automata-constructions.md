+++
id = "construction.appcw1-automata-constructions"
kind = "construction"
notation = "an automaton (Q, E, I, T) with E a subset of Q x A* x Q; literal when labels are letters or eps; deterministic when synchronous with one initial state and at most one a-edge from each state, p.a its end; x^{-1}S = {y : xy in S}; the Nerode equivalence p ~ q iff L_p = L_q; the shuffle u sh v the set of interleavings; F(K) the factors of words of K; n(e) the state count of the pattern-matching (Thompson) automaton of a regular expression e and |e| its length without parentheses"
standing = "source-stated (appcw ch. 1, secs. 1.3, 1.4, 1.6 and 1.7.1, appcw-ms pp. 15-38, 50-67, Problems 1.3.1, 1.3.2, 1.8.5); computational-evidence (determinisation, Moore, Hopcroft and acyclic minimisation against a table-filling Nerode oracle on 3000 random complete DFAs and 1500 random finite sets; Thompson's construction on 3000 random expressions; the Gilbreath formula on all words to length 12; LL(1) and SLR(1) tables; automata.out, parsing.out); independently-proved (n(e) <= 2|e|, below); counterexamples to seven printed statements, with repairs"
statement = "Determinisation by subsets of states (NFAtoDFA with on-the-fly Explore) recognises the same language; the minimal automaton has states x^{-1}S and is obtained by refining the terminal/non-terminal partition until stable (Moore, O(n^2 k)), by splitting blocks against the smaller half (Hopcroft, O(kn log n)), or, for a finite language, by grouping states of equal height with equal signatures (O(n + m + k)); Thompson's inductive construction yields an automaton with one initial and one terminal state, out-degree at most 2 and n(e) <= 2|e| states; the minimal automaton of A*aA^n has 2^(n+1) states; F((ab)*) sh F((ab)*) = F((ab+ba)*) (the Gilbreath card trick); Lukasiewicz and Dyck languages satisfy L = Mb and the delta-walk characterisations."
hypotheses = [
  "Hopcroft's main loop terminates only if the pair (P, a) taken by First(S) is also removed from S; the printed line 6 does not say so (implemented with removal, agreement with Nerode on all 3000 DFAs); the automaton must be complete",
  "AcyclicMinimization needs k <- 1 at its line 5 (class 0 is already used for height 0); with the printed k <- 0 the first class of height 1 is merged with height 0 (X = {a, ab} gives 2 classes instead of 3); Example 1.3.12 itself numbers height-1 classes from 1",
  "AutomatonStar assigns Next1(TerminalA) twice (lines 4 and 5) and returns an undefined C; read literally the edge back to InitialA is lost and the result recognises W(e) + eps (for e = a: {eps, a}); with Next2 at line 5 and return B it recognises W(e)*",
  "the shuffle recursion of p. 24 is wrong in its case a = b: ua sh vb must be (ua sh v)b union (u sh vb)a in every case (printed (u sh v)a loses a letter: a sh ba gives {ba}, not {aba, baa}); 178 of the 225 pairs of binary words of length <= 3 disagree",
  "the Golden mean automaton recognises F_(n+2) words of length n (F_0 = 0, F_1 = 1), as Example 1.7.1 says on p. 67, not F_n as Example 1.3.5 says on p. 21; Example 1.7.1 also calls the set 'without factor bb' where aa is meant",
  "Example 1.7.1's summed equation S = S(b + ab) + eps has least solution (b + ab)*, which misses a, ba, aba, ...; from the printed S1, S2 equations S = S(b + ba) + a + eps",
  "the radix lists of Example 1.6.2 omit aaabbb: D begins ab, aabb, aaabbb, aababb and D* begins eps, ab, aabb, abab, aaabbb, aababb, aabbab",
  "Viterbi (Problem 1.3.1) is correct when d(p, i) is read as the distance over words of length i + 1 with d(p, -1) = 0 at the initial state; the printed definition of d is shifted by one",
]
sources = [
  "appcw; appcw-ms; manuscript pp. 15-18; ch. 1, sec. 1.3.1; tries (Example 1.3.1), IsInTrie, LongestPrefixInTrie, AddToTrie, RemoveFromTrie, DAWGs (Example 1.3.2) (procedures pointed at, not executed)",
  "appcw; appcw-ms; manuscript pp. 18-25; ch. 1, secs. 1.3.2-1.3.3; automata, Examples 1.3.3-1.3.9, Next, IsAccepted (O(nmd)), Explore, NFAtoDFA, the shuffle definition and formula (1.3.1) with Figures 1.15-1.17",
  "appcw; appcw-ms; manuscript pp. 26-34; ch. 1, sec. 1.3.4; minimal automaton, Example 1.3.10, Nerode equivalence, MooreMinimization and Refine, Example 1.3.11, HopcroftMinimization and Update, the partition data structure of Figure 1.21, heights, signatures, AcyclicMinimization and Example 1.3.12 (the latter pointed at: its automaton is a figure)",
  "appcw; appcw-ms; manuscript pp. 35-38; ch. 1, sec. 1.4; regular expressions, AutomatonLetter, AutomataUnion, AutomataProduct, AutomatonStar, Figure 1.26 (21 states, 27 edges), the size recurrences and n(e) <= 2|e|",
  "appcw; appcw-ms; manuscript pp. 50-66; ch. 1, sec. 1.6; grammars as equations, Examples 1.6.1-1.6.2, L = Mb, top-down parsing (EvalExp, EvalTerm, EvalFact), Epsilon, First, Follow, the LL(1) conditions and Table 1.1, bottom-up parsing (Figures 1.43-1.47), LRParse, SLR(1)",
  "appcw; appcw-ms; manuscript pp. 66-67; ch. 1, sec. 1.7.1; Examples 1.7.1-1.7.2 (u_2n Catalan, f_2n = C(2n-2,n-1)/n, D^2 - D + z^2 = 0)",
  "appcw; appcw-ms; manuscript pp. 92-95; ch. 1, Problems 1.3.1 (Viterbi), 1.3.2 (suffix automaton at most 2n states; pointed at, see library/structures/suffix-index-structures.md), 1.8.5; Notes pp. 96-98 (Moore 1956, Hopcroft 1971, Revuz 1992, Thompson 1968, Gardner 1966, Knuth 1965; not consulted)",
]
dependencies = ["library/constructions/appcw1-word-algorithms.md", "library/structures/suffix-index-structures.md", "library/laws/cycle-lemma.md", "library/constructions/catalan-factorisation.md", "library/structures/recursive-transition-network.md"]
evidence = ["research/transformations-and-realisations/appcw1-algorithms-on-words/LOG.md", "research/transformations-and-realisations/appcw1-algorithms-on-words/automata.py", "research/transformations-and-realisations/appcw1-algorithms-on-words/automata.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/parsing.py", "research/transformations-and-realisations/appcw1-algorithms-on-words/parsing.out", "research/transformations-and-realisations/appcw1-algorithms-on-words/findings.tsv"]
+++

# Automata constructions of Lothaire III, chapter 1

Printed (2005) locators are unknown; pages are `appcw-ms` manuscript pages.

## Determinisation (pp. 21-25)

For a literal automaton, Next(S, a) is the epsilon-closure of the a-successors of S. NFAtoDFA explores the closure of the initial states depth first. Its states are the subsets reached, and a subset is terminal when it meets T. The cost is the size of the result times the cost of the membership test. The result can be exponentially larger, and A*aA^n is the witness. Its minimal automaton has one state per subset P(x) of {0, ..., n}, the positions of a among the last n + 1 letters, so 2^(n+1) states against n + 2 nondeterministic ones (pp. 26-27; checked n <= 6). Examples 1.3.7 and 1.3.8 reproduce: the first gives exactly the subsets {1,2} and {1} and the Golden mean language, the second the two-state automaton for a*b*.

## Minimisation (pp. 26-34)

The minimal automaton of S has the nonempty residuals x^{-1}S as states. Its states are the classes of the Nerode equivalence L_p = L_q of any trim deterministic automaton for S.

- **Moore.** Start from {T, Q - T}. Refine by p == q mod pi_{k+1} iff p == q mod pi_k and p.a == q.a mod pi_k for every letter, with undefined transitions treated alike. At most n rounds; O(n^2 k) with brute-force intersection, or O(nk) per round with a radix sort (p. 28). Checked: agreement with a table-filling Nerode oracle on 3000 random complete DFAs of up to 7 states, at most 5 refining rounds observed.
- **Hopcroft.** Keep a set S of splitters (P, a). Split every block B with both B cap a^{-1}P and B - a^{-1}P nonempty. If (B, b) is pending, replace it by both halves; otherwise add only the smaller half. The halving is what gives O(kn log n), with blocks kept as doubly linked lists, a location array and per-block counters (pp. 29-31, Figure 1.21). Checked with the taken splitter removed from S (see the hypotheses): agreement with the oracle on all 3000 DFAs.
- **Finite languages (Revuz).** A trim automaton for a finite set is acyclic. Equivalent states have equal height h(p), the length of the longest path from p. Process heights upward. The signature of p is its terminal bit followed by (letter, class of target) for each outgoing edge in letter order, and states of one height are equivalent iff their signatures are equal. Radix sorting the signatures gives O(n + m + k) (pp. 31-33). Checked on the tries of 1500 random finite sets, with the class counter starting at 1.
- Example 1.3.11: (a + bc + ab + c)* determinises to 4 states and minimises to 3. Both reproduce.

## Pattern-matching automata (Thompson) (pp. 35-38)

Letters and eps get a two-state automaton. Union adds a new initial and a new terminal state joined by four epsilon edges. Product merges the terminal state of the first factor with the initial state of the second. Star adds new initial and terminal states with edges i -> i_A, i -> t, t_A -> i_A and t_A -> t. Every state has out-degree at most 2, and a state with two out-edges has two epsilon edges. There is a unique initial state with no incoming edge and a unique terminal state with no outgoing edge.

**Size law.** n(a) = n(eps) = 2, n(e + f) = n(e) + n(f) + 2, n(ef) = n(e) + n(f) - 1, n(e*) = n(e) + 2. *Independently proved:* n(e) <= 2|e| by induction, counting each letter, eps, + and * once (concatenation implicit): the base case is 2 <= 2, a union adds 2 states for one symbol, a product subtracts 1, a star adds 2 for one symbol. Edges number at most 2n(e) because the out-degree is at most 2. IsAccepted therefore runs in O(|e||w|). The worked expression (a + b)*b(a + 1)(a + b)* gives 21 states and 27 edges, as printed. All of this was checked on 3000 random expressions against an independent matcher. The printed AutomatonStar must be read as described in the hypotheses.

## Shuffle and the Gilbreath card trick (pp. 24-25, Notes p. 96)

The shuffle is ua sh vb = (ua sh v)b union (u sh vb)a, with no special case for a = b. **Formula (1.3.1):** F((ab)*) sh F((ab)*) = F((ab + ba)*). The source proves it by determinising automata for both sides and comparing them (Figures 1.15-1.17). Checked directly on all words of length at most 12 (607 words on each side). The Notes relate it to Gilbreath's principle: after riffling two alternating packets and cutting between two equal colours, each consecutive pair holds one card of each colour.

## Grammars and parsing (pp. 50-66)

A grammar is a system of equations v = W_v whose least solution is (L(G, v)). For the Lukasiewicz language L (v -> avv | b) and the Dyck language M (v -> avbv | eps), the set D = aMb of Dyck primes satisfies M = D* and D = aD*b, and L = Mb because Mb satisfies the equation L = aLL + b, whose solution is unique. Writing delta for the letter-count difference |x|_a - |x|_b, x is in M iff delta(x) = 0 with delta >= 0 on prefixes, and x is in L iff delta(x) = -1 with delta >= 0 on proper prefixes (p. 52). All of these were checked to length 15, together with the printed Lukasiewicz radix list.

Example 1.7.2 counts these words through the cycle lemma (library/laws/cycle-lemma.md). A word of length 2n + 1 with delta = -1 is primitive and has exactly one conjugate in L. Hence u_2n = C(2n+1, n)/(2n+1), the Catalan numbers, and f_2n = C(2n-2, n-1)/n, with D(z)^2 - D(z) + z^2 = 0 (checked n <= 7).

LL(1) is decided by First and Follow. First comes from reachability in a graph of leading symbols behind nullable prefixes (Epsilon needs |V| passes). Follow comes from a second graph. The conditions are disjoint First sets for alternatives, and First(u) disjoint from Follow(x) when x -> eps (p. 58). For grammar (1.6.5), the table built by LLTable equals Table 1.1 and has no conflict. For the SLR(1) grammar (1.6.6), the LR(0) automaton has 12 states plus Accept, the shift and reduce tables are disjoint, and LRParse on (1+2)*3 performs the reductions 6, 4, 2, 6, 4, 1, 5, 4, 6, 3, 2 in the 19 configurations of Figures 1.43 and 1.45. The equivalence of the stack contents with the viable prefixes X (p. 65) is source-stated and was not checked.

## Counting (pp. 66-67, Problem 1.8.5)

For a deterministic automaton, the languages S_q leading from the initial state to q satisfy linear equations, and these give recurrences for the counts (see the hypotheses for the printed slip in Example 1.7.1). The words over {a, b} avoiding a^n have generating series (1 - z^n)/(1 - 2z + z^(n+1)) (Problem 1.8.5; checked n <= 5, lengths <= 14).
