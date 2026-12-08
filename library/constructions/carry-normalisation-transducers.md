# Carry transducers: normalisation, addition and their limits in integer, negative, balanced and complex bases

```toml
id = "construction:carry-normalisation-transducer"
kind = "construction"
notation = "base b (integer >= 2, or -b, or a Gaussian integer beta); A canonical digits; C a finite digit alphabet containing A; words msd first, w = c_k..c_0, pi(w) = sum c_j b^j; nu_C the normalisation C* -> A*, w |-> <pi(w)>; transducer edges s -c/a-> s' with s + c = b s' + a; gamma = m/(|b| - 1), m = max |c - a|"
standing = "mixed: Lemma 7.1.1, Props 7.1.3, 7.1.4, 7.1.7, Cor 7.1.5, 7.1.8 source-stated with proofs; Prop 7.1.6 source-stated (boundary slip located); the unambiguity step of Prop 7.1.7, Figure 7.2's state set and Prop 7.4.6 refuted as printed with repairs independently-proved; Problems 7.1.1-7.1.5 independently-proved here; all corroborated by computational-evidence (no second reader)"
statement = "For any finite C containing A, the carry machine on Q = {s : |s| < gamma} is a letter-to-letter right subsequential transducer computing a representation over A of pi(w), with terminal output <s>; it is the normalisation exactly when the output has no leading zero, which is automatic for C of nonnegative integers in an integer base but fails in complex base -n+i, where normalisation restricted to C* minus 0C* is not right subsequential at all."
hypotheses = "Integer base b >= 2 (secs. 7.1.1-7.1.2); negative and balanced bases (Problems 7.1.4-7.1.5); Gaussian base beta = -n +/- i, n >= 1, with A = {0..n^2} (Prop 7.4.6). Real numbers: inputs in C^N with value in [0, 1)."
sources = ["acow / acow-ms (livre.ps sha256 8b0beed1…20218), manuscript pp. 204-208, ch. 7 sec. 7.1: Lemma 7.1.1, Example 7.1.2, Figure 7.1 (p. 206), Props 7.1.3, 7.1.4, 7.1.6, Cor 7.1.5, sec. 7.1.2, Prop 7.1.7, Cor 7.1.8, Example 7.1.9, Figure 7.2 (p. 208); printed pages unknown", "acow / acow-ms, manuscript p. 230, sec. 7.4.1: normalisation in complex base and Prop 7.4.6 with proof (pp. 230-231)", "acow / acow-ms, manuscript pp. 231-232, Problems 7.1.1-7.1.5", "acow / acow-ms, manuscript p. 203, sec. 7.0 introduction (signed-digit parallel addition, multiplication not by finite automaton: remarks only)"]
dependencies = ["construction:linear-numeration-zero-automaton (library/constructions/numeration-zero-automata.md: the same carry idea for linear numeration systems, sec. 7.3)", "library/constructions/appcw1-transducer-constructions.md (sequential and subsequential transducers, Choffrut's characterisation)"]
evidence = ["research/transformations-and-realisations/acow7-numeration-transducers/LOG.md", "research/transformations-and-realisations/acow7-numeration-transducers/numeration.py", "research/transformations-and-realisations/acow7-numeration-transducers/numeration.out (parts a-d, f)"]
```

## The construction (source-stated, acow-ms pp. 204-205)

Lothaire II ch. 7 sec. 7.1 fixes an integer base b >= 2 and digits A = {0, ..., b-1}. Every integer N >= 0 has one representation over A without leading zero, the *normal* one, written <N> (msd first; <0> is the empty word). For any finite set C of integers the numerical value pi(w) of a word over C is the usual polynomial evaluation at b; the *normalisation* nu_C sends w with pi(w) >= 0 to <pi(w)>.

**Lemma 7.1.1** (paraphrase). Let m be the largest |c - a| over c in C and a in A, and gamma = m/(b - 1). For a carry s and a digit c, Euclidean division gives unique a in A and s' with s + c = b s' + a, and |s| < gamma forces |s'| < gamma, because (gamma + m)/b = gamma. The machine with states Q = {s in Z : |s| < gamma}, initial state 0, edges s -c/a-> s' and terminal output <s> for s >= 0, read from the least significant digit, outputs for w = c_k..c_0 the word <s_{k+1}> a_k..a_0, whose value is pi(w). The edges are letter-to-letter. The output is normal exactly when it has no leading zero (Remark following the Lemma).

Consequences stated in the source: **Prop 7.1.3**, for C a set of nonnegative integers containing A, normalisation restricted to words without leading zero is right subsequential; **Prop 7.1.4**, for any C containing A normalisation is computable by a finite transducer (compose with a left sequential machine deleting leading zeros); **Cor 7.1.5**, addition (C = {0..2(b-1)}) and subtraction (C = {-(b-1)..b-1}) are right subsequential when leading zeros are allowed in the result. Multiplication by a fixed integer is right subsequential and division left subsequential (Problems). **Prop 7.1.6**: multiplication is not computable by any finite transducer, since squaring maps the recognisable set {1^n} of base-2 words to a non-recognisable set.

*Why Prop 7.1.3 needs C >= 0 (independently-proved).* With nonnegative digits every carry is nonnegative, so if the input's top digit c_k is nonzero and the final carry is 0 then a_k = c_k + s_k > 0. With a signed alphabet a carry can cancel a nonzero top digit (base 2: 1 followed by -1 has value 1 and is output as 01). The run found 72,254 such inputs among signed alphabets in bases 2-6 (numeration.out part a).

## Real numbers (source-stated with repairs, pp. 206-208)

For x in [0, 1] the b-ary expansion is the infinite word over A not ending in (b-1)^omega. **Prop 7.1.7** reverses the edges of the Lemma machine: B has edges t -c/a-> s whenever s -c/a-> t, every state terminal, start 0. Along a path 0 = s_0 -c_1/a_1-> s_1 -> ... -> s_n one has, by telescoping s_i + c_i = b s_{i-1} + a_i,

  sum_{i <= n} c_i b^-i = sum_{i <= n} a_i b^-i - s_n b^-n,

and since the carries are bounded the two infinite sums agree. A final stage rewrites an improper tail (b-1)^omega, which is a rational relation. **Figure 7.2** draws B for base-2 real addition (C = {0, 1, 2}) on carries {0, 1}.

**Correction 1 (refuted as printed, p. 208): B is not unambiguous.** The proof asserts that each input has a unique infinite path from 0. Input 0 1^omega (value 1/2) has two: stay at 0 and loop 1/1 (output 0 1^omega), or move 0 -0/1-> 1 and loop 1/0 (output 1 0^omega). Among the 7,310 eventually periodic inputs u v^omega with |u|, |v| <= 4 and value in [0, 1], 232 have several infinite paths in Figure 7.2 and 464 in the machine on all Lemma carries {-1, 0, 1}. *Repair (independently-proved, the identity above):* every infinite path outputs a word of the input's value, so B realises a relation contained in "equal value", and composing with the improper-tail rewriting gives the normalisation as a function. Proposition 7.1.7 survives; its "unambiguous" step does not.

**Correction 2 (refuted as printed, p. 208): Figure 7.2 needs the carry -1 at x = 1.** The figure keeps the carries accessible from 0 in the forward machine, but the reversed machine needs those co-accessible to 0. Exactly the 40 tested inputs of value 1 (2 0^omega, 2 (00)^omega, ...) have no infinite path in the figure; with the carry -1 added (edges 0 -2/1-> -1, loop -1 -0/1-> -1, and the other reversed edges) every tested input with value in [0, 1] has a path, and outputs agree in value. For value in [0, 1) the figure is complete on the tested range. The source's normalisation is defined for x in [0, 1] onto expansions avoiding (b-1)^omega, which x = 1 does not have; the coherent domain is [0, 1).

Figure 7.2 itself is otherwise exactly the reversal of the Lemma machine on {0, 1}: six edges, checked edge by edge. Figure 7.1 (base 2, C = {-1, 0, 1}, p. 206) is rebuilt exactly: the Lemma's Q is {-1, 0, 1}, the carries reachable from 0 are {-1, 0}, and the six edges and the single terminal state 0 match the render.

## Multiplication and the Problems (independently-proved; computational-evidence)

- **Prop 7.1.6 boundary (p. 206).** <(2^n - 1)^2> = 1^(n-1) 0^n 1 holds for n >= 2 (checked to n = 16), but at n = 1 the square is 1, whose normal representation is 1, not 01. The image of {1^n} is {1} together with {1^(n-1) 0^n 1 : n >= 2}; still not recognisable, so the proposition stands.
- **Problem 7.1.1 (addition is not left subsequential).** Encode an addition input as a word over digit pairs, msd first. The inputs (0 1^n, 0 0^n) and (0 1^n, 0^n 1), as words of n + 1 digit pairs, share their first n letters; their sums are 0 1^n and 1 0^n, which differ in the first letter. A left subsequential machine has emitted, after the common prefix, a common prefix of all outputs of extensions of it, here the empty word, so it must emit n + 1 letters from the last input letter and the final output, which is bounded by the machine. Contradiction for large n.
- **Problem 7.1.2.** Multiplication by k: carries 0..k-1, s + k d = b s' + a; division by k: remainders 0..k-1 read msd first, r b + d = k q + r', q in A. Both checked for k <= 7, bases 2-5, all words up to length 6 (base <= 3) or 4.
- **Problem 7.1.3.** Long division of p/q has finitely many remainders; conversely the value of u v^omega is a rational number whose expansion is u v^omega unless v is (b-1)^omega. Checked for q <= 60 and 200 random lassos per base 2-10.
- **Problem 7.1.4 (negative base -b, digits 0..b-1).** Every nonzero integer in the tested window has exactly one representation without leading zero (bases -2..-5, windows |N| <= (b^(L-1)-1)/(b+1) with L = 13, 9, 7, 6). Addition is the Lemma machine with s + c = -b s' + a, carries bounded by gamma = m/(b - 1); value preserved on all words up to length 5 (b <= 3) or 3. The source's real-number claim (every real without sign) is pointed at only.
- **Problem 7.1.5 (balanced digits).** Base 3 with digits -1, 0, 1, and odd bases 5, 7 with digits -(b-1)/2..(b-1)/2: unique integer representation on |N| <= 3000 (or the full range of the tested lengths). For even bases there is no symmetric complete residue system; the near-symmetric set {-b/2 + 1, ..., b/2} gives unique representations for b = 4, 6 on |N| <= 300 (an observation for the problem's "generalise" clause, which the source leaves open).

## Complex base (sec. 7.4, p. 230): Prop 7.4.6 fails as stated

The source transfers the construction to base beta = -n + i with A = {0, ..., n^2} (a complete residue system mod beta by Theorem 7.4.1): states are Gaussian integers of modulus below gamma = m/(|beta| - 1), edges s -c/a-> s' with s + c = beta s' + a, terminal output <s>. It then states (**Prop 7.4.6**) that normalisation restricted to C* minus 0C* is right subsequential, "in particular addition is right subsequential".

*The machine is correct as a representation transducer (computational-evidence).* For n = 1, 2, 3 and C = A + A = {0..2n^2}: |Q| = 21, 113, 221 Gaussian integers (gamma = 4.83, 7.57, 8.33), with 5, 11, 14 reachable; every carry stays in Q; value preserved on 3,000 random words each.

*The output need not be normal (refuted as printed).* Over Z[i] a carry can cancel a nonzero top digit: in base -1 + i the word 1 2 2 has value beta^2 + 2 beta + 2 = 0 and the machine outputs 000. 213, 103 and 42 of 3,000 random inputs without leading zero gave outputs with leading zeros for n = 1, 2, 3.

*No right subsequential machine can do it (independently-proved).* A right subsequential function f (reading from the right) has bounded variation: there is K with |f(u)| + |f(v)| - 2|common suffix of f(u), f(v)| <= K (|u| + |v| - 2|common suffix of u, v|) on its domain, since after a common suffix the machine has emitted the same output and the rest is bounded by the number of remaining letters times the longest label plus the final output. In base -1 + i with C = {0, 1, 2} take u_k = 1 2 2 0^k 1 and v_k = 1 2 1 0^k 1 (no leading zero). They share a suffix of length k + 1, so the right side is 6K. But <pi(u_k)> = 1 while <pi(v_k)> = <1 - beta^(k+1)> has length at least k (checked k <= 30: lengths 6, 7, 8, ... growing by one), so the left side is at least k - 1. Hence normalisation on C* minus 0C*, and addition in normal form, are not right subsequential in base -1 + i.

*Repair.* As in Prop 7.1.4 and Cor 7.1.5: the carry machine computes addition and normalisation **with possibly leading zeros** as a right subsequential function, and normalisation proper is the composite with a left sequential zero-stripping machine, so it is computable by a finite transducer. Prop 7.1.3's integer argument (nonnegative carries) has no complex analogue.

## Boundaries and what is not covered

- Printed (2002) pages are unknown; acow-errata (which refers to the printed edition) was not consulted for these slips, so whether the published book corrects them is unknown.
- Example 7.1.9's "non normalized addition" and the general rationality of the improper-tail rewriting (Chapter 1 reference) are taken as stated.
- The intro's claim that signed-digit addition is parallel (p. 203) is a remark pointed at only.
