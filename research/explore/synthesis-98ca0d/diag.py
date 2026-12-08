"""Diagnostics after the frozen run (not a rule change): split K2 and K3 failures by cause; list K4 failures."""
import sys; sys.argv = ["x", "none"]
exec(open("check.py").read().split("# K4:")[0].replace("fail = Counter()", "fail = Counter()\nimport builtins") if False else "")
from math import gcd
def christoffel(n, h):
    return "".join("b" if (j * h) % n >= n - h else "a" for j in range(n))
def periods(u):
    return [q for q in range(1, len(u) + 1) if all(u[j] == u[j + q] for j in range(len(u) - q))]
def lc(x):
    n = len(x); h = x.count("b")
    if n == 1: return True
    return 0 < h < n and gcd(h, n) == 1 and x == christoffel(n, h)
from collections import Counter
c2 = Counter(); c3 = Counter()
for n in range(3, 301):
    for h in range(1, n):
        if gcd(h, n) != 1: continue
        w = christoffel(n, h); q = pow(h, -1, n); u = w[1:-1]; P = periods(u)
        ok = all(x in P or x > len(u) for x in (q, n - q)) and P[0] == min(q, n - q)
        c2[ok] += 1
        bua = "b" + u + "a"
        cuts = [c for c in range(n) if w[c:] + w[:c] == bua]
        c3[("bua at n-q", cuts == [n - q])] += 1
        c3[("split at q Christoffel", lc(w[:q]) and lc(w[q:]))] += 1
        c3[("split at n-q Christoffel", lc(w[:n - q]) and lc(w[n - q:]))] += 1
        c3[("w[q:]+w[:q] == bua", w[q:] + w[:q] == bua)] += 1
print("K2 with periods > |u| counted as vacuous:", dict(c2))
for k in sorted(c3): print("K3 diag", k, c3[k])

# K4: re-run the frozen K4 loop, attributing each failure to its branch
import itertools
src = open("check.py").read()
k4 = src.split("# K4: finite binary words with Christoffel-conjugate roots")[1].split('print("K1-K4 totals"')[0]
k4 = k4.replace('fail["K4"] += 1\n                if fail["K4"] < 5: print("K4", w, p, crit, inner)', 'fail[("K4 inner", p)] += 1')
k4 = k4.replace('fail["K4"] += 1\n            # H4', 'fail[("K4 iff", p)] += 1\n            # H4')
k4 = k4.replace('fail["K4"] += 1; print("K4 gap", w)', 'fail[("K4 gap", p)] += 1')
MUT = None; fail = Counter(); tot = Counter()
exec(k4)
print("K4 failures by branch and least period:", dict(fail), "words:", tot["K4"])
