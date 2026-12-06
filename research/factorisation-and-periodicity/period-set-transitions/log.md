# One-letter period transitions

## 1. Question and frozen verification rules

Given exact period sets before and after appending a letter, construct every binary witness or exhibit an obstruction. The conventions include period 0 and the length, including for the empty word. The alphabet has two distinct symbols. Where specified, the appended letter is fixed.

The source base is acow Theorem 8.1.11 (acow-ms, manuscript pp. 242–245), through the [period-set](../../../library/structures/period-set/period-set.md) and [binary realisation](../../../library/constructions/binary-period-realisation/binary-period-realisation.md) records at 16cb8a27bc07c46e80545fc7da26bbe0eb17ed27. The existing construction supplies the two steps of the tail recursion. The transition constraints and proof are developed here.

The effort bound is one construction and one independent finite oracle, with repairs of any discrepancy. Freeze the following checks before enumeration.

- **T1.** For every prefix length 0–6, compare all generated witnesses with direct scans of all binary words and both appended letters for every pair of endpoint subsets containing their required boundary periods. Count each pair once, including empty fibres.
- **T2.** For prefix lengths 7–11, compare with the same direct scan for every pair of individually realisable binary period sets of the two lengths. Require equality of the witness sets and absence of duplicate outputs. Apply the duplicate check to T1 as well.
- **T3.** For every empty fibre examined by T1 or T2 with compatible period ranges, require the reported structural obstruction or rejected partial assignments to cover every assignment that meets the mandatory periods and append constraints. Check that a rejected partial assignment's claimed extra old period holds for every completion of its bits. Search the same finite range for failures of individual endpoint realisability plus period nesting as a proposed sufficiency test, and give verified examples.
- **T4.** Check that fixing either append letter restricts the output of the generator to exactly the corresponding half on all nonempty fibres in T1 and T2. Check separately the empty predecessor and invalid endpoint or alphabet arguments.

The theorem requires a proof for unbounded word length, including a justification of the recursion, every constraint and how rejection certifies impossibility. The finite oracle is a separate check of the implementation.

## 2. First implementation failed T1

The direct scan rejected the generator's output for `{0,1,3} -> {0,1,4}`. The first implementation copied the short tail as in the valid-input single-set construction without enforcing its overlap equalities. The prescribed old set in this example is unrealizable, so the construction's condition (4a) cannot supply those equalities. Repair by identifying tail positions at distance equal to the gap before accepting any assignment. Keep T1–T4 unchanged.

## 3. Repaired implementation and verdict

The short step now closes the required equalities before placing the two overlapping copies. The proof and construction are in the [library record](../../../library/constructions/binary-period-transitions/binary-period-transitions.md). The implementation can also produce contradictions, each with its necessary period or the assigned positions that force it.

Run `python3 -I research/factorisation-and-periodicity/period-set-transitions/check.py` from the repository root. The [finite results](results.txt) pass T1 and T2 for 4,816 pairs, T3 for 4,453 empty fibres, and T4 for 726 fixed-letter queries. The earliest nested individually realisable counterexamples in the checked range are `{0,1,2} -> {0,2,3}` and `{0,2,3} -> {0,4}`, with different obstruction mechanisms. The latter becomes realisable by `aba` followed by `c` over three letters. The all-length result comes from the proof; further bounds and the complexity of deciding existence without search remain open here.
