"""S3c (added after S3 reported 5 failures of its Problem 2.2.13 test): that test compared fixed
1500-letter windows, so a suffix agreeing with 0c on the whole window counted as a failure. Here the
comparison runs to the first difference inside an exact 40 000-letter prefix; agreement up to the
end is reported as undecided, not as a failure."""
from sturm import *
from s2_slopes import SLOPES
N = 40000
fails, und, cases = [], 0, 0
for name, a in SLOPES.items():
    c = characteristic(a, N)
    for first, want in (("0", "0"), ("1", "1")):
        w = first + c
        for i in range(1, 3000):
            j = next((k for k in range(len(w) - i) if w[k] != w[i + k]), None)
            cases += 1
            if j is None:
                und += 1
            elif w[j] != want:
                fails.append((name, first, i, j))
print("Problem 2.2.13 cases", cases, "undecided", und, "FAILURES", len(fails), fails[:5])
