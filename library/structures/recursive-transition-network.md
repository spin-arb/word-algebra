+++
id = "structure.recursive-transition-network"
kind = "structure"
notation = "A family of finite automata (A_X) indexed by names X, over an alphabet of terminal symbols together with the names; an edge labelled Y invokes A_Y; A_S the main automaton; invocation graph X -> Y when A_X has an edge labelled Y"
standing = "source-stated (local grammars, sub-automaton invocation, substitution when acyclic, size blow-up example, nondeterministic matching, context-free equivalence when cyclic, recursion elimination by cycles and bounded central embedding: appcw-ms pp. 189-194); independently-proved (substitution is well defined iff the invocation graph is acyclic; the grammar translation; bounded-depth elimination gives a regular subset that is in general strict)"
statement = "Linguistic patterns are described by finite automata (local grammars) that may invoke other automata through labelled edges; such a family is a recursive transition network (RTN). If the invocation graph is acyclic, replacing each invoking edge by a copy of the invoked automaton terminates and yields one finite automaton recognising the same language, at a size that can grow multiplicatively with invocation depth; the source reports about 100 date automata becoming a 50-Mb automaton, which is why matching keeps sub-automata separate and runs nondeterministically. If invocations are cyclic, the family is equivalent to a context-free grammar with one variable per automaton. Eliminating recursion by turning terminal (tail) embeddings into cycles and bounding central embeddings at a fixed depth gives a finite automaton recognising a subset of the RTN language, equal to it only when central-embedding depth is already bounded."
hypotheses = ["each automaton is finite; invocation is by edge label; acceptance of the main automaton defines the language", "the 50-Mb figure is an empirical report about one grammar (attributed to M. Gross), not reproduced"]
sources = [
  "appcw; appcw-ms; manuscript pp. 189-190; sec. 3.2.2; patterns with variants as finite automata (Fig. 3.25), local grammars (Fig. 3.26), linking two monolingual local grammars for translation",
  "appcw; appcw-ms; manuscript p. 190; sec. 3.2.2; matching small automata: compile, determinise, match at each text position; weights for relevance",
  "appcw; appcw-ms; manuscript pp. 190-192; sec. 3.2.2; automata invoking sub-automata (Fig. 3.27, numbers 1-999 invoking 1-99); invocation equivalent to substitution; without cycles, equivalent to one finite automaton; size explosion (about 100 automata, 50 Mb); nondeterministic matching with separate sub-automata",
  "appcw; appcw-ms; manuscript p. 192; sec. 3.2.2; with cycles, equivalent context-free grammar: labels as variables, main automaton as axiom, each automaton giving finitely many productions; recursive transition network",
  "appcw; appcw-ms; manuscript pp. 192-193; sec. 3.2.3; parsing with RTNs; free constituents as invoked labels; parameterised RTNs and tables of syntactic properties (Fig. 3.28)",
  "appcw; appcw-ms; manuscript pp. 193-194; sec. 3.2.3; open problems of selectional constraints; finite-state vs context-free controversy; recursion eliminable by cycles for terminal embeddings and a fixed maximal depth of central embeddings",
]
dependencies = []
evidence = ["research/transformations-and-realisations/appcw3-symbolic-language-processing/LOG.md"]
+++

# Recursive transition networks

Printed-edition locators are unknown. Page numbers are the manuscript's running heads.

## Substitution (independently proved)

Define flattening of A_X: replace each edge p --Y--> q by an ε-entry into a fresh copy of the flattened A_Y and ε-exits from its final states to q. This recursion terminates iff no name reaches itself in the invocation graph, and then the flattened automaton recognises the RTN language by induction on invocation depth. If A_X invokes A_Y along m edges and the chain has depth d with branching m at each level, the flattened size is of order m^d times the leaf size, which is the mechanism behind the source's size report (p. 192). ∎

## Grammar translation (source-stated, p. 192; spelled out here)

Give each automaton A_X a variable X and each state q of A_X a variable X_q; productions X -> X_{q_0}, X_q -> σ X_{q'} for each edge q --σ--> q' (σ a terminal or a name), and X_q -> ε for final q. Each automaton contributes finitely many productions; the grammar generates the RTN language. (The source collapses each automaton to its name; the state variables are a standard way to keep the production set finite.) With an acyclic invocation graph the grammar is non-self-embedding through names, consistent with regularity.

## Recursion elimination is an approximation (independently proved)

Turning a tail invocation (an invoking edge into a final state with no continuation) into a loop back to the invoked automaton's start preserves the language. Central embeddings cannot be removed this way in general: the RTN with A_S having paths a·S·b and the empty path recognises {a^n b^n}, which no finite automaton recognises; bounding the depth at D yields {a^n b^n : n ≤ D}, a strict subset. So the source's 'eliminated ... by limiting central embeddings to a fixed maximal depth' (p. 194) is a regular under-approximation, exact only when the described language already bounds that depth (the source's own justification is that deep central embedding is rare in practice).
