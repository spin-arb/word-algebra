"""Gauss (continued-fraction) source of p. 334: is P(w) an eigenvalue of G_w (p. 378)?  w = '1', h_1(t) = 1/(1+t).
Truncated matrix of G_1[f] = |h_1'| f o h_1 on the Taylor basis (t - t*)^j at the fixed point t* = (sqrt5 - 1)/2.
Run: python3 -I gauss.py"""
import mpmath as mp
mp.mp.dps = 50
ts = (mp.sqrt(5) - 1) / 2
h = lambda t: 1 / (1 + t)
wgt = lambda t: 1 / (1 + t) ** 2  # |h_1'(t)|
N = 25
M = mp.matrix(N, N)
for j in range(N):
    f = lambda t, j=j: wgt(t) * (h(t) - ts) ** j
    co = mp.taylor(f, ts, N - 1)
    for i in range(N):
        M[i, j] = co[i]
ev = sorted(mp.eig(M)[0], key=lambda x: -abs(x))
P1 = mp.log(mp.mpf(4) / 3) / mp.log(2)  # Gauss measure of I_1 = (1/2, 1)
lines = [f"t* = {mp.nstr(ts, 12)}; |h'(t*)| = {mp.nstr(wgt(ts), 12)} = phi^-2",
         "leading eigenvalues of the truncated G_1: " + ", ".join(mp.nstr(mp.re(e), 10) for e in ev[:5]),
         "predicted phi^-2 (-phi^-2)^k: " + ", ".join(mp.nstr(wgt(ts) * (-wgt(ts)) ** k, 10) for k in range(5)),
         f"P(1) under the Gauss density = log2(4/3) = {mp.nstr(P1, 12)}; exceeds the spectral radius {mp.nstr(wgt(ts), 12)}",
         f"int_0^1 G_1[1](t) dt = {mp.nstr(mp.quad(wgt, [0, 1]), 12)} (Lebesgue length of I_1) versus P(1) * int 1 = {mp.nstr(P1, 12)}"]
print("\n".join(lines))
open("gauss.out", "w").write("\n".join(lines) + "\n")
