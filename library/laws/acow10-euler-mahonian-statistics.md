```toml
id = "acow10-euler-mahonian-statistics"
kind = "law"
notation = "S_r permutations of 1..r; des, maj; exc w = #{k : x_k > k}; den by (10.11.3) with imv = weak inversions; SE_r subexcedant words 0 <= x_i <= i-1; sum, eul as acow p. 318; A^r_{r,s}(q) = sum over S_r with des = s of q^maj; [n]_q; (t;q)_n; s_lambda Schur function"
standing = "source-stated + computational-evidence; role swaps and a refuted construction found here"
statement = "An Euler-Mahonian family (f, g) is one built by insertions psi_r : E_{r-1} x [0, r-1] -> E_r that add j to the Mahonian g and keep the Eulerian f below the threshold f(w')+1, raising it by one above. (des, maj) on S_r via slot insertion and (eul, sum) on subexcedant words are Euler-Mahonian, and the codings between them are bijections. The (exc, den) insertion printed in acow Problem 10.5.1 4) is not one, although (exc, den) is jointly equidistributed with (des, maj). The Schur-function route of Problems 10.4.3-10.4.4 holds with the strictly-lower-row descent convention for standard tableaux."
hypotheses = ["permutations of [r], r >= 1", "standard and semistandard Young tableaux in English convention"]
sources = ["acow / acow-ms (sha256 24d07369...abd8e), manuscript pp. 317-319: Problems 10.4.3, 10.4.4, 10.5.1 (questions 1-5, table, (*), (**)); (10.3.3) p. 298 and (10.11.2)-(10.11.3) p. 312 as used; printed 2002 locators unknown"]
dependencies = ["library/laws/acow10-q-counting-and-equidistribution.md", "library/constructions/acow10-macmahon-verfahren-and-insertion.md", "library/laws/maj-den-equidistribution.md"]
evidence = ["research/transformations-and-realisations/acow10-q-calculus/LOG.md", "research/transformations-and-realisations/acow10-q-calculus/check_problems.py", "research/transformations-and-realisations/acow10-q-calculus/results_problems.txt", "research/transformations-and-realisations/acow10-q-calculus/findings.tsv"]
```

# Euler-Mahonian statistics and the Schur-function route (acow ch. 10, Problems 10.4.3-10.5.1)

The closed form, recurrence and Verfahren of sections 10.1-10.4 are in [acow10-q-counting-and-equidistribution](acow10-q-counting-and-equidistribution.md) and [acow10-macmahon-verfahren-and-insertion](../constructions/acow10-macmahon-verfahren-and-insertion.md). This record covers the problems those records left open.

## Statements

| statement | standing | argument / evidence |
|---|---|---|
| E1. **q-Eulerian recurrence** (Problem 10.5.1 (*)): A^r_{r,s} = [1+s]_q A^{r-1}_{r-1,s} + q^s [r-s]_q A^{r-1}_{r-1,s-1}, A_{r,0} = 1, A_{r,s} = 0 for s >= r; the printed table for r <= 4 | source-stated (specialisation of (10.3.3) at c = 1^{r-1}, j = r); computational-evidence | Exact for r <= 9; table reproduced. |
| E2. **Subexcedant model** (question 2). eul(x_1) = 0 and eul rises by one exactly when x_r >= eul(x_1..x_{r-1}) + 1. With f = eul, g = sum and psi(w', j) = w'j, (**) holds, and (eul, sum) on SE_r has the (des, maj) distribution | source-stated; computational-evidence | (**) is immediate from the definitions; distribution checked r <= 8. |
| E3. **Slot insertion for (des, maj)** (question 3, Carlitz, Rawlings). Insert r into w' with x_0 = 0, x_r = infinity: the last slot is labelled 0, descents 1..s from right to left, the remaining slots s+1..r-1 from left to right. This satisfies (**) for (des, maj) and is a bijection; iterating it gives the coding S_r -> SE_r with des = eul and maj = sum | source-stated; computational-evidence | Exhaustive r <= 7. |
| E4. **Schur-function route** (Problems 10.4.3, 10.4.4). With i a descent of a standard tableau Q when i+1 lies in a strictly lower row (English convention), RSK gives Des w = Des Q; Σ_{Q of shape λ} t^{des Q} q^{maj Q} = (t;q)_{\|λ\|+1} Σ_k t^k s_λ(1,q,…,q^k); summing over λ with Kostka numbers recovers the factorial generating function (10.2.9) through the Cauchy identity | source-stated; computational-evidence | The problem cites Problem 6.5.1 for "recoils"; the convention above is the one under which the claims hold (checked: RSK on all words r ≤ 3, \|c\| ≤ 7; the t-extension for all \|λ\| ≤ 6; the chain for r ≤ 3, \|c\| ≤ 5, s ≤ 4). Whether Problem 6.5.1 uses the same orientation was not read: **unknown**. |

## Problem 10.5.1: the printed defects

A family (f, g) is Euler-Mahonian when there are bijections ψ_r : E_{r−1} × [0, r−1] → E_r with g(ψ_r(w′, j)) = g(w′) + j and f staying put for j ≤ f(w′), rising by one otherwise (the condition (**), p. 318). Then f is the Eulerian and g the Mahonian statistic, and the joint distribution satisfies the recurrence (*) of E1.

- Holds: the subexcedant words SE_r with f = eul, g = sum and ψ = append j (r ≤ 8); permutations with (des, maj) and the slot labelling of question 3) (r ≤ 7); the (des, maj)-coding S_r → SE_r (r ≤ 7).
- **Role swaps**: question 2) names the pair "(sum, eul)", question 1) indexes A_{r,s} by g and the q-exponent by f, and question 5) says "f = sum Ψ, g = eul Ψ". Read literally, each contradicts (**) or the table (230 violations of (**) for 2) at r ≤ 5; 1) does not give the table). All three are consistent once f and g are exchanged in them. The initial values "f_1 = g_1 = 1" should be 0, and the second case of (**) writes f_{r−1}(w) for f_{r−1}(w′).
- **Refuted construction**: the (exc, den) insertion of question 4), implemented exactly as worded, reproduces both of its worked examples (ψ_6(32541, 1) = 325641, ψ_6(32541, 3) = 526431) but is not an Euler-Mahonian insertion. In the first example j = 1 ≤ s = 2 yet exc rises from 2 to 3. The map is not injective either: ψ_4(123, 1) = ψ_4(213, 3) = 4123, and at r = 7 it has 3,167 distinct images out of 5,040. Ten variant readings (orders, insertion offset, appending the displaced value, cycle insertion) also fail. The conclusion survives: (exc, den), with den from (10.11.3), has the same joint distribution as (des, maj) on S_r for r ≤ 7 (and is proved equidistributed in `library/laws/maj-den-equidistribution.md`), so *some* ψ with (**) exists. The intended construction (Han 1990b) is **unknown** here, and Θ of question 5) is undefined until it is repaired.

Whether the printed 2002 edition repeats these slips is **unknown**; the author's errata file has no chapter 10 entry.
