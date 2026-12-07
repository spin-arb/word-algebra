+++
id = "construction.appcw8-local-periods"
kind = "construction"
notation = "w = uv with |u| = i, 1 <= i <= n-1 (position i); a square xx centred at i: x suffix-comparable with u and prefix-comparable with v; internal if x is a suffix of u and a prefix of v, right-external if v is a proper prefix of x, left-external if u is a proper suffix of x; MLP_w(i): period |x| of the smallest square centred at i (the local period); p(w) the least period; LNS_w, RS(i) as below"
standing = "source-stated (appcw ch. 8, sec. 8.7, pp. 421-427); computational-evidence (c3.out); clarification of Lemma 8.7.2's statement (the symmetric case) checked exhaustively"
statement = "Local periods never exceed the global period, the minimal squares that overflow both ends have period exactly p(w), and every p(w) consecutive cuts contain one whose local period is p(w) (Critical Factorisation Theorem). All local periods are computable in O(n): internal minimal squares by running the maximal-repetition frontier machinery over an s-factorisation with non-overlapping copies, testing only O(p - q) candidate centres per new period p because a smaller square at c_q excludes minimality at centres strictly between c_q + (p - q) and c_q + q; external ones from LS_w by a dominance sweep."
hypotheses = ["finite words; constant-size alphabet for the O(n) claims (p. 422)", "squares in sec. 8.7.1 are internal unless stated", "Lemma 8.7.2 compares a minimal (internal) square with any smaller internal square"]
sources = [
  "appcw; appcw-ms; manuscript pp. 421-422; ch. 8, sec. 8.7; centred squares, internal and external squares, minimal local square, MLP_w(i) with footnote (period of xx is |x|); Theorem 8.7.1 (Critical Factorisation Theorem, pointer)",
  "appcw; appcw-ms; manuscript pp. 422-425; ch. 8, sec. 8.7.1; the use of Maximal-Repetitions with the non-overlapping s-factorisation, the copy rule for squares inside a factor, the restriction of a run to an interval of centres, the p >= 2q and p < 2q cases, inequalities (8.7.1)-(8.7.2), Lemma 8.7.2 with Figure 8.4, the 3(p - q) count, Theorem 8.7.3",
  "appcw; appcw-ms; manuscript p. 426; ch. 8, sec. 8.7.1; Right-Local-Squares (pointer; not executed)",
  "appcw; appcw-ms; manuscript pp. 426-427; ch. 8, sec. 8.7.2; right-external squares from LS_w, LNS_w, the dominance deletion and sweep defining RS(i), Lemma 8.7.4, both-external squares have period p(w), Theorem 8.7.5",
  "appcw; appcw-ms; manuscript p. 442; ch. 8, sec. 8.9 Notes (Duval 1998, Duval et al. 2001, 2003; CFT in Lothaire 1997, 2002)",
]
dependencies = ["library/constructions/critical-factorisation/local-period.md", "library/constructions/critical-factorisation/critical-factorisation-theorem.md", "library/constructions/appcw8-longest-extension-frontier.md", "library/structures/appcw8-maximal-repetitions.md"]
evidence = ["research/factorisation-and-periodicity/appcw8-periodic-structures/c3_local.py", "research/factorisation-and-periodicity/appcw8-periodic-structures/c3.out"]
+++

# Computing local periods

Manuscript pages of `appcw-ms`; printed locators unknown. Checks in `c3.out`.

## The notion (source-stated, pp. 421-422)

At a cut w = uv (|u| = i) a square xx is centred there when x agrees with u from the right and with v from the left as far as each goes; either side may overflow. The **local period** MLP_w(i) is |x| for the smallest such square; it is always defined (x = the whole of w, padded, works) and lies in [1, n]. This is the ρ = 2 case of the central local period already in the library ([local-period](critical-factorisation/local-period.md), from acow ch. 8); appcw ch. 8 adds the algorithms.

## Laws

- **MLP_w(i) <= p(w)** at every cut (p. 427, source-stated): the square of period p(w) centred at i always matches. Checked on 62 284 words (binary up to 14, ternary up to 9).
- **Both-external minimal squares have period p(w)** (p. 427, source-stated): if the minimal square overflows both ends, its period p has w[1..n−p] = w[p+1..n], so p >= p(w), and the previous law gives equality. Checked in the same range.
- **Critical Factorisation Theorem (Theorem 8.7.1, source-stated, pointer to Lothaire 1997 and 2002).** Some cut has MLP = p(w), and in fact every window of p(w) consecutive cuts (within 1..n−1) contains one. Both forms checked in the same range. The repository's proved record is [critical-factorisation-theorem](critical-factorisation/critical-factorisation-theorem.md).

## Internal minimal squares in O(n) (sec. 8.7.1)

Run the first stage of the maximal-repetition algorithm ([appcw8-longest-extension-frontier](appcw8-longest-extension-frontier.md)) over the s-factorisation **with non-overlapping copies** (so that a factor and its copy do not interact), treating a run as an interval of square centres. For factor f_j: squares wholly inside f_j copy their MLP values from the copy, Δ_j to the left (O(|f_j|)); squares that start before f_j and end in it are generated period by period in increasing p, restricted to centres in f_j and starts before it. The first time a centre receives a square, that square is minimal.

The pruning that keeps this linear is **Lemma 8.7.2 (source-stated, p. 424):** if s_p is the minimal square at centre c_p and s_q is any smaller square (q < p) at c_q, then either |c_p − c_q| <= p − q, or c_p lies at or beyond the far end of s_q. Proof idea: otherwise the stretch between the centres is copied q letters back, the copy overlaps the left root of s_p in p − q letters, and that overlap recurs on both sides of c_p, giving a square of period p − q < p at c_p. Hence for each new period p only about 3(p − q) centres need testing, and the work telescopes.

- **Statement clarification (computational evidence).** Inequality (8.7.2) is printed as c_p >= c_q + q, which is the case c_p > c_q; the proof says the case c_p < c_q is symmetric. Read literally for both orders the lemma is false (smallest: w = 01011, minimal square 0101 centred at 2 against the square 11 centred at 4); with the mirrored clause c_p <= c_q − q when c_p < c_q it holds on all 146 276 (minimal square, smaller square) pairs in binary words up to 13 and ternary up to 8. The algorithm itself (line 13 of Right-Local-Squares) only uses the side c_p > c_q and computes the other side "similarly", so this is a defect of the stated inequality, not of the method.
- Right-Local-Squares (p. 426) and Theorem 8.7.3 were not executed here.

## External minimal squares (sec. 8.7.2)

A right-external square of period p centred at i (in the right half) exists iff LS_w(n − p) >= n − i: its left root must copy the whole of w[i+1..n] from p letters earlier. The source defines LNS_w(j) = LS_w(j), capped at n − j − 1, drops every j dominated by a later j' with LNS at least as large, sorts the survivors by decreasing LNS, and sweeps: centres i below n − (largest LNS) get RS(i) = 0, and each survivor (j, LNS(j)) assigns RS(i) = n − j to the centres from n − LNS(j) up to just before the next survivor's threshold.

- **Lemma 8.7.4 (source-stated, p. 427):** RS(i) is the smallest period of a right-external square centred at i, or 0 if none exists. Implemented as described, with the last survivor's range closed at n − 1 (the page leaves the end of the sweep implicit), it equals the smallest period of a square that is right-external **and not left-external**, which is how RS is defined two paragraphs earlier, on all binary words up to 12 and ternary up to 8; it is not the smallest right-external square without that qualifier (already for w = 00 at i = 1 the both-external square of period 2 exists while RS = 0). The both-external case is handled separately by p(w).
- **Theorem 8.7.5 (source-stated):** all local periods in O(n), by combining the two stages. Not executed end to end; the components above are what was checked.
