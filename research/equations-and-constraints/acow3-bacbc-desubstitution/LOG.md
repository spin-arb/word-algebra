# Does h(b4) avoid ab.bacbc? A desubstitution proof

Investigation `equations-and-constraints--acow3-bacbc-desubstitution` (session d409073d6592), entered 2026-12-08 from the routine "word 049552 bacbc-desubstitution" (run 20261208T101643Z-049552), whose preference named handoff (a) of #135. Draws on (read-only, pinned at master 94c25d2d): `research/equations-and-constraints/acow3-four-variable-index-3-or-4` (LOG.md Runs 3-4 and Handoff (a); final.tsv).

## Question

Let b4 be the fixed point of phi: 0 -> 01, 1 -> 21, 2 -> 03, 3 -> 23, and h: 0 -> 00112, 1 -> 10122, 2 -> 00221, 3 -> 20211. Does the ternary word w = h(b4) avoid the formula ab.bacbc, that is, are there no nonempty words A, B, C with AB and BACBC both factors of w? If yes, the four rows abacbdbc, abcacdba, abcbadbd, abcdadba (index 3 or 4 in the parent's final.tsv) have index exactly 3: the parent's lower bound (a terminated binary search) and its reduction of each row to the formula (isolated variable) are inherited.

## Inputs and their standing

- Parent reduction and lower bound (inherited, independently proved there, no second reader).
- The definitions of b4, h and the 2000-letter screen (parent, computational evidence only).
- Nothing from the literature is used for the proof itself. Walnut is not used (building it was refused in this environment in both earlier investigations; not retried).

## Method (written before any run)

A state is a set of fragments over variables and constant letters, attached to a level: level W is w = h(x) (q = 5), level X is x = b4 = phi(x) (q = 2); in both cases the word y at the level is g(x) for a q-uniform injective g and the preimage x = b4. An occurrence of a state is a choice of nonempty words for its variables that makes every fragment a factor of y. Its measure is the sum of the image lengths.

Facts computed exactly (not from prefixes): the set F_n(x) of length-n factors of b4 (2-factors by closure under phi from the 2-factors of phi(0), then F_n as the length-n factors of phi(v), v in F_m, m = ceil((n-1)/2) + 1); F_n(w) as the length-n factors of h(v), v in F_m(x), m = ceil((n-1)/5) + 1. The synchronisation length L_s(y): the least L such that every length-L factor of y occurs in y at one residue mod q only (each occurrence of a length-L factor lies inside g(v) for some v in F_m(x), so the residues are computed exactly).

The step from a state S with an occurrence (L = max(L_s, 2q - 1)):
1. Each variable is either short (image length < L) or long. Short variables are replaced by each of their possible images (factors of y of length < L); a fragment that becomes constant must be a factor of y.
2. If no variable is long, the state is terminal; a terminal state none of whose constant fragments fails the factor test is reported as a possible occurrence (the proof then fails).
3. Otherwise every long V has all its occurrences at one residue s_V (synchronisation), ends at residue e_V, and is sigma_V g(V') tau_V, with sigma_V the suffix of length q - s_V of some block (empty if s_V = 0), tau_V the prefix of length e_V of some block, V' nonempty since |V| >= 2q - 1. Enumerate (s_V, e_V, sigma_V, tau_V) consistent with the residues along every fragment. In each fragment the text between consecutive cores g(V') is then known; it must be a concatenation of whole blocks, decoded through g^-1. The partial blocks at the two ends of a fragment are completed by each letter whose block agrees. The result is a state at level X whose occurrence has measure sum |V'| < sum |V|.
States are normalised (variables renamed canonically, duplicate fragments and fragments that are contiguous pieces of another removed, constant fragments tested and dropped) and explored to closure.

Soundness (R1). If the closure is finite and has no reported terminal state, the initial state (ab.bacbc at level W) has no occurrence: an occurrence of minimal measure among all closure states would, by the step, give an occurrence of a successor state of smaller measure, or a terminal state that passed the factor test. This is a desubstitution argument in the spirit of Cassaigne's algorithm, as the parent's handoff asked; it is written and checked here, not taken from a source.

## Frozen rules (2026-12-08, before any run on ab.bacbc)

R1 (proof). The program `desub.py` runs the method above from ab.bacbc at level W. A finite closure with no reported terminal state proves that h(b4) avoids ab.bacbc, hence index 3 for the four rows. Standing: independently-proved (computer-checked), no second reader unless one is recorded.
R2 (gate, before R1 counts). The same program, unchanged except for its input, must (a) prove that the Thue-Morse word (0 -> 01, 1 -> 10, both levels) avoids AAA and ABABA (overlaps), (b) report a terminal state for AA and for ABA.BAB on Thue-Morse, and for AB.AC.BA.CA.CB on w (index 4, so w must contain it; literature-stated value, used only as a test), and (c) every terminal state reported in the gate must be confirmed by an explicit occurrence found by brute force in a prefix of the word.
R3 (sanity, evidence only). For every closure state, a brute-force search in a prefix of its level word (images of length <= 12) finds no occurrence.
R4. If R1 fails (a reported terminal state with no real occurrence, or no finite closure within budget), the result is recorded as such and the rows stay at "3 or 4"; a changed method is a new frozen rule.
Budget: 2 core-hours.

## Runs (2026-12-08)

1. **Gate R2 passed** before R1 was counted. Thue-Morse: AAA and ABABA proved avoided (closures of 3 and 47 states); AA and ABA.BAB each give a surviving terminal state (`runs/gate-tm.txt`), confirmed by brute-force occurrences (a = 0; a = 0, b = 1; `runs/gate-bf.txt`). h(b4): AB.AC.BA.CA.CB gives surviving terminal states (closure of 193,983 states, `runs/gate-hb4-bmt.txt`), confirmed by the occurrence a = b = c = 0 (00 is a factor).
2. **R1: proved.** From ab.bacbc at level W the closure has 4242 states and 7590 edges and no surviving terminal state (`runs/desub-hb4-ab.bacbc.txt`, 10 s). Synchronisation lengths: 5 for h(b4) (so L = 9) and 1 for b4 (L = 3). The closure with each state's successors is `runs/closure-hb4-ab.bacbc.txt` (sha256 efdbb0ffce0a1fc07a04d44e2abf2ad5e3ccf9b4bbcd096c3fc94c4ef9719a6d). Verdict: h(b4) avoids ab.bacbc, so abacbdbc, abcacdba, abcbadbd and abcdadba have index exactly 3.
3. **R3: no occurrence.** A brute-force search for every one of the 4242 closure states in a 300-letter prefix of its level word, images up to 8 letters, finds none (`runs/r3-hb4-ab.bacbc.txt`). Evidence only.
4. **By-products, same program.** b4 avoids ab.bacbc (3337 states) and AB.AC.BA.CA.CB (172,065 states) (`runs/gate-b4.txt`). The second agrees with Ochem and Rosenfeld, sec. 3, as cited in the law record (b4 "essentially avoids" AB.AC.BA.CA.CB). These are computed here and not used by R1.

## Added cross-checks (after the freeze; evidence only)

The R2 gate formulas all occur with one-letter images, so they do not exercise the pull-back branch on a passing case. A test option `--long` was added: at the start state every variable is long (the start state is expanded once that way; if it recurs as a successor it is expanded normally). With it, 16 formulas on Thue-Morse, b4 and h(b4) were compared with a brute-force search for images of length at least L, up to 24 letters, in a 400-letter prefix (`bf.py` was given a minimum image length). Every verdict agrees: each surviving terminal state goes with a brute-force occurrence with long images (for example squares with |a| = 4 in Thue-Morse, and ab.bca.cab in h(b4) with images of 9, 12 and 19 letters), and each proof goes with no occurrence (`runs/longtest.txt`). Batteries of small formulas compare the default mode with brute force on b4 and h(b4): no proved formula has a brute-force occurrence (57 formulas each; b4: 46 proved, 11 with surviving terminal states; h(b4): 19 proved, 38 with surviving terminal states, each with a brute-force occurrence; `runs/battery-b4.txt`, `runs/battery-hb4.txt`). The default code path used by R1 is the same before and after the option; R1 was re-run with the final file and gave the same closure.

## Deviations

1. The `--long` test option and the brute-force minimum length were added after the freeze, for cross-checks only.
2. The first version of the `--long` option expanded the start state only with long images even when it recurred as its own successor; this made `tm aa --long` report a proof although Thue-Morse has squares with |a| = 4. It was a defect of the test option (the start state was never expanded with short images), not of the method; fixed as described, and the run is not kept.

## Verdict

h(b4) avoids ab.bacbc. Index 3 for abacbdbc, abcacdba, abcbadbd, abcdadba (`final.tsv`). Standing: independently-proved by a computer-checked desubstitution argument written here; the lower bound and the reduction to the formula are inherited from the parents; no second reader.

## Handoff

- A second reader of the Method's soundness argument and of `desub.py` (about 300 lines).
- `desub.py` turns any uniform morphic candidate into a fast proof attempt. The remaining classes ab.bcbac, ab.cbcac, ab.cacbc and aba.bcac (12 rows at 3 or 4) need either a finished exhaustive tree (index 4) or a morphic avoider (index 3); a candidate found by screening can now be checked by adding a LEVELS entry.
