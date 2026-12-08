claim: word-structures--cow1-words-remainder
by: claude-code
outcome: done
evidence: library/laws/cow1-words-free-monoid-series-and-borders.md; library/constructions/cow1-border-and-delay-algorithms.md; research/word-structures/cow1-words-remainder/LOG.md; research/word-structures/cow1-words-remainder/findings.tsv; research/word-structures/cow1-words-remainder/runs/

**What was asked:** A routine run that preferred word structures in sections not yet covered. Under the regenerated section census, the remainder of Lothaire I chapter 1 was the clearest unread range among the pinned free sources. That remainder is sec. 1.1, the end of sec. 1.3, sec. 1.4 and all the Problems; cow-1 stood at 6 of 17 pages.
**What I found:** Most of the chapter holds as printed. The necklace count, the Fibonacci sharpness example for Fine-Wilf, Props. 1.4.1-1.4.2 and Problems 1.2.2-1.2.4 all check out, and the 1.4.2 recurrence for aba does too. Three problem statements are wrong as printed, each with a repair that checks:
- **Problem 1.3.4** says "|s| minimal" where "|st| minimal" is meant. As printed it does not determine the border; aa is a witness.
- **Problem 1.3.5a, line 6**, has the same assignment in both branches. It fails at ab.
- **Problem 1.4.2 (a.2)** drops the subscripts on X, and the problem needs W factor-free; W = {a, ba} is a witness.
The KMP delay bound of 1.3.5c is reached only with a third letter. A Fibonacci prefix g_m followed by a new letter attains it for n up to 377. Over two letters the delay is at most 1, which is proved. The border algorithm's comparison count is exactly 2n - 3, not 2n.
**What changed:** One law record, one construction record, one investigation record, and the cow-1 surface row, which goes from 6 to 16 of 17 pages.
**Validation:** Eight exhaustive check groups found no unexpected failures, and every counterexample was re-verified by separately written code. `frontier.py check` passes.
**What's next:** A second reader for the three repairs and the binary-delay proof. Then the matching-phase delay of 1.3.5b against the KMP bound (ternary maxima are recorded).
**Caveats:** Manuscript locators only, so whether the 1997 printing corrects these problems is unknown. Problem 1.2.2 was run on a sample of 3 469 submonoids, not on all 16 383. No second reader.
**Incidents:** none new
**Utility:** 3 | closes Lothaire I ch. 1, the only fully free chapter of volume I, and records the KMP construction with its delay witnesses
