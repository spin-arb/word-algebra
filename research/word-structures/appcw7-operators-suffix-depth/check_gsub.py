"""H1-H3: Theorem 7.5.1 and the operator identities (7.5.5)-(7.5.14) on a frozen panel."""
import sys
from fractions import Fraction as F
from math import comb, factorial

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from gsub import (brute, moments, printed_mean_terms, printed_sigma2, poly_fit, poly_eval,
                  c_coef, c_coef_truncated, gap_sum_matrix, lang_prob, mat_mul)

PANEL = [
    ("P1", [{"ab"}]),
    ("P2", [{"a"}, {"b"}]),
    ("P3", [{"a"}, {"a"}]),
    ("P4", [{"ab"}, {"ba"}]),
    ("P5", [{"a", "bb"}, {"ab"}]),
    ("P6", [{"a"}, {"b"}, {"a"}]),
    ("P7", [{"aba"}, {"b"}]),
    ("P8", [{"aa"}]),
    ("P9", [{"ab", "b"}, {"ba"}]),
]


def memoryless(pa):
    pi = {"a": pa, "b": 1 - pa}
    return ("ab", pi, {"a": dict(pi), "b": dict(pi)})


Qm = {"a": {"a": F(2, 3), "b": F(1, 3)}, "b": {"a": F(1, 4), "b": F(3, 4)}}
pim = {"a": F(3, 7), "b": F(4, 7)}  # stationary: (3/7)(1/3) = (4/7)(1/4)
MARKOV = ("ab", pim, Qm)
SOURCES = [("iid1/2", memoryless(F(1, 2))), ("iid1/3", memoryless(F(1, 3))), ("markov", MARKOV)]
READINGS = ["set", "union", "ordered", "placements"]  # "ordered" and "placements" added after the freeze


def main():
    print("# H3: operator identities for the Markov source (exact)")
    letters, pi, Q = MARKOV
    G = [[Q[a][b] for b in letters] for a in letters]
    P = [[pi[b] for b in letters] for a in letters]
    N = [[G[i][j] - P[i][j] for j in range(2)] for i in range(2)]
    print("P∘P = P:", mat_mul(P, P) == P)
    Z0 = [[F(0)] * 2 for _ in range(2)]
    print("P∘N = N∘P = 0:", mat_mul(P, N) == Z0 and mat_mul(N, P) == Z0)
    Gi, Ni = G, N
    ok = True
    for i in range(1, 8):
        ok &= all(Gi[r][c] == P[r][c] + Ni[r][c] for r in range(2) for c in range(2))
        Gi, Ni = mat_mul(Gi, G), mat_mul(Ni, N)
    print("G^i = P + N^i (i <= 7):", ok)
    # (7.5.11)-(7.5.12) in the row-vector picture: densities are row vectors f, operator f -> f G
    phi = [pi[b] for b in letters]
    print("phi N = 0:", [sum(phi[i] * N[i][j] for i in range(2)) for j in range(2)] == [0, 0])
    g = [F(5, 11), F(-2, 7)]
    gP = [sum(g[i] * P[i][j] for i in range(2)) for j in range(2)]
    gN = [sum(g[i] * N[i][j] for i in range(2)) for j in range(2)]
    print("g P = phi * sum(g):", gP == [phi[j] * sum(g) for j in range(2)], " sum(gN) = 0:", sum(gN) == 0)
    K = gap_sum_matrix(MARKOV)
    for B, C in [({"ab"}, {"ba"}), ({"a", "bb"}, {"ab"}), ({"b"}, {"a"})]:
        ex = c_coef(B, C, MARKOV, K)
        tr = c_coef_truncated(B, C, MARKOV, 60)
        print(f"c({sorted(B)},{sorted(C)}) closed form {float(ex):.15f} truncated(60) {float(tr):.15f}")
    print()
    print("# brute-force cross-check of the transfer moments (n <= 9)")
    for name, W in PANEL:
        for sname, src in SOURCES:
            E, E2 = moments(9, W, src)
            for n in range(1, 10):
                m1, m2 = brute(n, W, src)
                assert (m1, m2) == (E[n], E2[n]), (name, sname, n)
    print("transfer = brute for all panel x sources, n = 1..9")
    print()
    print("# H1, H2")
    for name, W in PANEL:
        d = len(W)
        Lmax = sum(max(len(w) for w in B) for B in W)
        for sname, src in SOURCES:
            nmax = 120 if sname == "markov" else Lmax + 4 * d + 8
            E, E2 = moments(nmax, W, src)
            V = [E2[n] - E[n] ** 2 for n in range(nmax + 1)]
            PW, T, Cw = printed_mean_terms(W, src)
            # printed mean as polynomial in n: C(n+d,d)PW + C(n+d-1,d-1) PW (C - T)
            if sname != "markov":
                n0 = nmax - 2 * d - 3
                xs = list(range(n0, n0 + d + 1))
                cE = poly_fit([F(x) for x in xs], [E[x] for x in xs])
                exact_poly = all(poly_eval(cE, F(x)) == E[x] for x in range(n0, nmax + 1))
                xs = list(range(n0, n0 + 2 * d))
                cV = poly_fit([F(x) for x in xs], [V[x] for x in xs])
                exact_polyV = all(poly_eval(cV, F(x)) == V[x] for x in range(n0, nmax + 1))
                lead_E, sub_E = cE[d], cE[d - 1]
                lead_V = cV[2 * d - 1]
            else:
                n0 = nmax - 2 * d - 1
                xs = list(range(n0, n0 + d + 1))
                cE = poly_fit([F(x) for x in xs], [E[x] for x in xs])
                xs = list(range(n0, n0 + 2 * d))
                cV = poly_fit([F(x) for x in xs], [V[x] for x in xs])
                exact_poly = exact_polyV = "n/a (fit at n=%d..%d)" % (n0, n0 + 2 * d - 1)
                lead_E, sub_E = cE[d], cE[d - 1]
                lead_V = cV[2 * d - 1]
            # printed: leading n^d coefficient PW/d!; n^{d-1} coefficient of
            # C(n+d,d)PW + C(n+d-1,d-1)PW(C-T)
            pd = F(1, factorial(d))
            # n^{d-1} coefficient of C(n+d,d) = (sum_{k=1..d} k)/d! = (d+1)/(2 (d-1)!)
            pd1 = F(d + 1, 2 * factorial(d - 1))
            pr_lead = PW * pd
            pr_sub = PW * pd1 + PW * (Cw - T) / factorial(d - 1)
            def fmt(x):
                return f"{float(x):.12g}"
            ok_lead = lead_E == pr_lead if sname != "markov" else abs(float(lead_E - pr_lead)) < 1e-12
            ok_sub = sub_E == pr_sub if sname != "markov" else abs(float(sub_E - pr_sub)) < 1e-12
            line = (f"{name} d={d} {sname}: E poly-exact={exact_poly}; n^d coef {fmt(lead_E)} printed {fmt(pr_lead)} "
                    f"[{'PASS' if ok_lead else 'FAIL'}]; n^(d-1) coef {fmt(sub_E)} printed {fmt(pr_sub)} "
                    f"[{'PASS' if ok_sub else 'FAIL'}] (C={fmt(Cw)}, T={fmt(T)})")
            print(line)
            vs = []
            for r in READINGS:
                s2 = printed_sigma2(W, src, r)
                ok = (lead_V == s2) if sname != "markov" else abs(float(lead_V - s2)) < 1e-9 * max(1, abs(float(s2)))
                vs.append(f"{r}={fmt(s2)}[{'PASS' if ok else 'FAIL'}]")
            print(f"   Var poly-exact={exact_polyV}; n^(2d-1) coef {fmt(lead_V)}; printed sigma^2: " + " ".join(vs))
            if sname != "markov":
                print(f"   exact n^(2d-1) coef = {lead_V}")


if __name__ == "__main__":
    main()
