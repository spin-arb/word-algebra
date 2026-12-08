"""Post-freeze extension of H1-H2: 60 random generalized patterns (seeded), placements reading.
Binary words of length 1-3, |W_i| <= 2, d <= 3; memoryless p_a = 1/3 (exact) and the Markov source (fit)."""
import random, sys
from fractions import Fraction as F
from math import factorial
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from gsub import moments, printed_mean_terms, printed_sigma2, poly_fit, poly_eval
from check_gsub import memoryless, MARKOV

rng = random.Random(20261208)
words = [w for L in (1, 2, 3) for w in __import__("itertools").product("ab", repeat=L)]
words = ["".join(w) for w in words]
fails = {"mean": 0, "placements": 0, "ordered": 0}
total = 0
for trial in range(60):
    d = rng.choice([1, 2, 2, 3])
    W = [set(rng.sample(words, rng.choice([1, 2]))) for _ in range(d)]
    for sname, src in (("iid1/3", memoryless(F(1, 3))), ("markov", MARKOV)):
        Lmax = sum(max(len(w) for w in B) for B in W)
        nmax = 100 if sname == "markov" else Lmax + 4 * d + 8
        E, E2 = moments(nmax, W, src)
        V = [E2[n] - E[n] ** 2 for n in range(nmax + 1)]
        n0 = nmax - 2 * d - 3 if sname != "markov" else nmax - 2 * d - 1
        cE = poly_fit([F(x) for x in range(n0, n0 + d + 1)], [E[x] for x in range(n0, n0 + d + 1)])
        cV = poly_fit([F(x) for x in range(n0, n0 + 2 * d)], [V[x] for x in range(n0, n0 + 2 * d)])
        PW, T, Cw = printed_mean_terms(W, src)
        pr_sub = PW * F(d + 1, 2 * factorial(d - 1)) + PW * (Cw - T) / factorial(d - 1)
        tol = (lambda a, b: a == b) if sname != "markov" else (lambda a, b: abs(float(a - b)) < 1e-9 * max(1e-30, abs(float(b))) + 1e-15)
        total += 1
        okm = tol(cE[d], PW / factorial(d)) and tol(cE[d - 1], pr_sub)
        fails["mean"] += not okm
        res = []
        for r in ("ordered", "placements"):
            ok = tol(cV[2 * d - 1], printed_sigma2(W, src, r))
            fails[r] += not ok
            res.append(f"{r}:{'PASS' if ok else 'FAIL'}")
        print(trial, sname, [sorted(B) for B in W], "mean:" + ("PASS" if okm else "FAIL"), *res)
print("cases", total, "failures", fails)
