```toml
id = "cow1-border-and-delay-algorithms"
kind = "construction"
notation = "w = a_1...a_n; phi(i) = length of the longest proper border of a_1...a_i (Problem 1.1.3); psi(i) = greatest j <= i-1 with a_1...a_{j-1} = a_{i-j+1}...a_{i-1} and a_i != a_j, else 0 (Problem 1.3.5); lambda_r Fibonacci lengths 1, 1, 2, 3, 5, ...; r(n) defined by lambda_{r+3} <= n < lambda_{r+4}"
standing = "source-stated (cow Problems 1.1.3, 1.3.4, 1.3.5) + computational-evidence (exhaustive binary/ternary families) + independently-proved (binary delay <= 1) + two printed defects with checked repairs; no second reader"
statement = "The border table phi is computed in at most 2n - 3 letter comparisons; n - phi(n) is the least period and gives the primitive root; the KMP 'next' table psi is computed by the printed loop once its else branch reads psi(i) <- j; the loop's delay at one position is at most r(n), attained over three letters by Fibonacci prefixes followed by a new letter and never exceeding 1 over two letters."
hypotheses = ["finite word over a finite alphabet", "line 5 of 1.1.3 read a_{j+1}; line 1 of 1.3.5 read psi(1) <- 0; line 6 of 1.3.5 repaired"]
sources = ["cow / cow-ch1-ms (sha256 8b0490eb...4cb076), manuscript pp. 13 (Problem 1.1.3), 15 (Problems 1.3.4, 1.3.5); printed 1997 pages unknown", "Knuth, Morris and Pratt (1977), Aho, Hopcroft and Ullman (1974), Duval (1981), as cited there (bibliographic only, not read)"]
dependencies = ["library/laws/cow1-words-free-monoid-series-and-borders.md", "library/laws/fine-wilf.md", "library/constructions/appcw1-word-algorithms.md"]
evidence = ["research/word-structures/cow1-words-remainder/LOG.md", "research/word-structures/cow1-words-remainder/r5_r6_borders.py", "research/word-structures/cow1-words-remainder/r6b_delay.py", "research/word-structures/cow1-words-remainder/recheck_defects.py", "research/word-structures/cow1-words-remainder/runs/r5_r6.txt", "research/word-structures/cow1-words-remainder/runs/r6b_delay.txt"]
```

# Borders, periods and the KMP delay (cow Problems 1.1.3, 1.3.4, 1.3.5)

These three problems at the end of Lothaire I chapter 1 hold the whole Knuth-Morris-Pratt construction. For the later algorithmic treatment see [appcw1-word-algorithms](appcw1-word-algorithms.md).

## Border table (Problem 1.1.3)

- **Input and output.** The input is w = a_1...a_n. The output is phi(1..n), where phi(i) is the length of the longest proper border of a_1...a_i.
- **The loop.** Set phi(1) = 0. For i = 2..n, start from j = phi(i-1). While j > 0 and a_i != a_{j+1}, set j = phi(j). Then phi(i) = j + 1 if a_i = a_{j+1}, and 0 otherwise. Line 5 is printed with a_{j=1}, a misprint for a_{j+1}.
- **Correctness.** The borders of a_1...a_i are exactly the extensions by a_i of borders of a_1...a_{i-1}, and those borders form the chain phi(i-1), phi^2(i-1), ... It agrees with brute force on all binary words of length <= 16 and all ternary words of length <= 10.
- **Cost.** The problem asks for at most 2n letter comparisons. The exact maximum observed is 2n - 3 for every n >= 2, attained by a^{n-1}b. The hint gives the reason: j rises by at most one per i, and each comparison that fails lowers it.
- **String matching (part c).** Running the loop on w = uv does not by itself say whether u is a factor of v. Testing phi(i) >= |u| at some i > |u| is wrong; the first counterexample is u = aa, v = a. Restricting to i >= 2|u| is still wrong: u = aba, v = bab, where phi(6) = 4 on ababab. Two tests are right on all 63 364 pairs tested:
  - |u| lies on the border chain of some i >= 2|u|;
  - run the loop on u#v, with a letter # that occurs in neither word, and test phi(i) = |u|.

## Periods and primitive roots (Problem 1.3.4)

- **Repaired statement.** phi(w) = u iff w = (st)^{k+1}s and u = (st)^k s, where st != 1 has minimal length. Equivalently, p = |w| - phi(w) is the least period of w.
- **Printed defect.** The manuscript says "with |s| minimal". That does not determine u, because s = 1 is always possible. Take t = w and k = 0: this gives u = 1. On w = aa both u = 1 and u = a occur with s = 1. The literal reading identifies phi(w) for only 2 276 of the 8 190 binary words of length <= 12. The repaired reading holds for all of them.
- **Primitive root.** If p divides |w|, the primitive root of w is a_1...a_p. Otherwise w is primitive. This follows from Fine-Wilf: a second period q dividing |w| with q < |w| would give gcd(p, q) as a period. Checked on 219 642 words.

## The next table (Problem 1.3.5)

psi(i) is the greatest j <= i - 1 such that a_1...a_{j-1} = a_{i-j+1}...a_{i-1} and a_i != a_j, and 0 if there is none. It is the table the matcher jumps by after a mismatch at pattern position i.

- **Algorithm (repaired).** psi(1) = 0; i = 1; j = 0. While i < n:
  - while j > 0 and a_i != a_j, set j = psi(j);
  - set i = i + 1 and j = j + 1;
  - if a_i = a_j then psi(i) = psi(j), else psi(i) = j.
- **Printed defects.** The manuscript prints psi(i) = psi(j) in both branches of the last step. That version is wrong already at w = ab: it gives psi(2) = 0, where the definition gives 1. It agrees with the definition on only 69 of 790 005 words. The repaired version agrees on all of them: binary words of length <= 18 and ternary words of length <= 11. The hint holds too: j at the last step equals phi(i-1) + 1. Line 1 is printed psi(i) <- 0 for psi(1) <- 0.
- **Delay (part c).** The problem bounds the number of consecutive executions of the inner while loop at one i by r(n), where lambda_{r+3} <= n < lambda_{r+4}, and says the Fibonacci sequence of Example 1.3.6 reaches it.
  - *Two letters: the delay is at most 1 (proved).* If psi(j) > 0 then a_{psi(j)} != a_j, while the loop ran because a_i != a_j. Over two letters this forces a_{psi(j)} = a_i, so the loop stops. The binary Fibonacci words therefore never reach r(n) once n >= 5.
  - *Three letters: the bound is reached.* The maximum equals r(n) exactly for every n = 3..13 (exhaustive). Write g_m for the left factor of f_m of length lambda_m - 2. The word g_m c x, with c a new letter and x any letter, reaches r = m - 3 at n = lambda_m for m = 5..14, that is n up to 377. The final letter x is needed only because the loop never runs at i = n.
  - So the attainment claim is right if a third letter follows the Fibonacci prefix. The mismatch letter has to be outside {a, b}.
- **Matching delay.** The bound concerns the loop of part a. When a pattern is matched against arbitrary text letters (part b), the delay can be larger: the pattern ab against the text letter c already shifts twice, where r(2) = 0. Ternary maxima for n = 1..9 are 1, 2, 2, 3, 3, 3, 4, 4, 4. The matching bound in Knuth-Morris-Pratt was not read here.

## Costs

Building phi or psi takes O(n) time and n integers of space; a query reads one entry. Each check above enumerates whole word families, so its cost is exponential in n. That cost belongs to the evidence, not to the construction.
