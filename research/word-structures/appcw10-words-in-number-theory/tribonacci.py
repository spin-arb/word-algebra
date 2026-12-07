"""Finite checks for appcw ch. 10, secs. 10.7-10.9 and Problem 10.7.1 (manuscript pp. 506-531).

Bounds fixed before running. Floating point (double) throughout, with the
tolerances printed beside each check. Computational evidence only.
"""
import sys
import numpy as np

NMAX = 10 ** 6
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails.append(name)

# Tribonacci word
h = {1: (1, 2), 2: (1, 3), 3: (1,)}
u = [1]
while len(u) < NMAX + 10:
    u = [c for x in u for c in h[x]]
u = np.array(u[:NMAX + 10], dtype=np.int8)

roots = np.roots([1, -1, -1, -1])
beta = max(r.real for r in roots if abs(r.imag) < 1e-12)
alpha = [r for r in roots if r.imag > 1e-12][0]
check("beta is the real root > 1, |alpha| < 1, 1/beta = alpha * conj(alpha)",
      beta > 1 and abs(alpha) < 1 and abs(1 / beta - abs(alpha) ** 2) < 1e-12, "beta = %.12f" % beta)
Msig = np.array([[1, 1, 1], [1, 0, 0], [0, 1, 0]])
vb = np.array([1 / beta, 1 / beta ** 2, 1 / beta ** 3])
check("v_beta = (1/beta, 1/beta^2, 1/beta^3) is a beta-eigenvector of M_sigma with coordinate sum 1",
      np.allclose(Msig @ vb, beta * vb) and abs(vb.sum() - 1) < 1e-12)

# Tribonacci numbers and Lemma 10.7.1
T = [1, 2, 4]
while T[-1] < 4 * NMAX:
    T.append(T[-1] + T[-2] + T[-3])
def lengths():
    w = [1]; L = []
    for _ in range(12):
        L.append(len(w)); w = [c for x in w for c in h[x]]
    return L
check("T_n = |sigma^n(1)| for n < 12", lengths() == T[:12])

def greedy(N):
    eps = [0] * len(T)
    for i in range(len(T) - 1, -1, -1):
        if T[i] <= N:
            eps[i] = 1; N -= T[i]
    assert N == 0
    return eps
LIM = 1 << 15
reps = {}
from itertools import product
# enumerate all admissible digit strings of length <= 16 and check uniqueness/existence on [0, T_16)
K = 16
count = {}
def admissible_strings(K):
    out = [[]]
    for _ in range(K):
        out = [s + [b] for s in out for b in (0, 1) if not (b == 1 and len(s) >= 2 and s[-1] == 1 and s[-2] == 1)]
    return out
for s in admissible_strings(K):      # s[i] is the digit of T_i
    N = sum(T[i] for i in range(K) if s[i])
    count[N] = count.get(N, 0) + 1
check("Lemma 10.7.1: admissible 0/1 strings of length %d hit every N < T_%d exactly once" % (K, K),
      sorted(count) == list(range(T[K])) and set(count.values()) == {1})
# greedy is admissible
ok = True
for N in range(0, 200000):
    e = greedy(N)
    if any(e[i] and e[i+1] and e[i+2] for i in range(len(e) - 2)):
        ok = False; break
check("greedy representation is admissible for N < 200000", ok)

# Lemma 10.7.2: prefix of length N = sigma^n(p_n) ... p_0 with p_i = 1 iff eps_i = 1
sig_pow = [[1]]
for _ in range(20):
    sig_pow.append([c for x in sig_pow[-1] for c in h[x]])
ok = True
for N in range(1, 20000):
    e = greedy(N)
    w = []
    for i in range(len(e) - 1, -1, -1):
        if e[i]:
            w += sig_pow[i]
    if list(u[:N]) != w:
        ok = False; print("  mismatch at N =", N); break
check("Lemma 10.7.2: u_0..u_{N-1} = concatenation of sigma^i(1) over the normal representation, N < 20000", ok)

# Prop 10.7.4: bounded discrepancy and densities
cnt = np.zeros((NMAX + 1, 3))
for i in range(3):
    cnt[1:, i] = np.cumsum(u[:NMAX] == i + 1)
Ns = np.arange(NMAX + 1)
disc = np.abs(cnt - np.outer(Ns, vb))
check("Prop 10.7.4: max_N<=10^6 | |u_0..u_N-1|_i - N/beta^i | stays bounded", disc.max() < 3, "max over i = %s" % np.round(disc.max(axis=0), 4))

# sec. 10.8.2: delta(N), B, z
delta = Ns[:, None] * np.array([1 / beta, 1 / beta ** 2]) - cnt[:, :2]
b = 1 / beta
B = np.array([[-b, -b], [1 - b * b, -b * b]])
z = np.array([b - 1, b * b])
check("z = delta(1)", np.allclose(delta[1], z))
# coordinates of pi_0(f(sigma(w))) = B coords(pi_0(f(w))) for the letters and some words
def coords(vec3):
    x, y, zz = vec3
    s = x + y + zz
    return np.array([s / beta - x, s / beta ** 2 - y])
ok = all(np.allclose(coords(Msig @ e), B @ coords(e)) for e in np.eye(3))
check("B intertwines sigma: coords(pi_0 f(sigma w)) = B coords(pi_0 f(w)) on the letters", ok)
ev = np.linalg.eigvals(B)
check("eigenvalues of B are alpha and conj(alpha)", np.allclose(sorted(ev, key=lambda c: c.imag), sorted([alpha, alpha.conjugate()], key=lambda c: c.imag)))
check("Remark 10.8.9: B^3 = B^2 + B + I", np.allclose(B @ B @ B, B @ B + B + np.eye(2)))
check("det B = 1/beta (proof of Lemma 10.8.8)", abs(np.linalg.det(B) - 1 / beta) < 1e-12)
# delta(N) = sum eps_i B^i z
Bp = [np.eye(2)]
for _ in range(40):
    Bp.append(B @ Bp[-1])
Bz = np.array([P @ z for P in Bp])
err = 0
for N in range(0, 100000, 7):
    e = greedy(N)
    s = sum(Bz[i] for i in range(len(e)) if e[i]) if N else np.zeros(2)
    err = max(err, np.abs(s - delta[N]).max())
check("Prop 10.8.5 (finite form): delta(N) = sum eps_i B^i z for N < 10^5 (step 7)", err < 1e-8, "max err %.2e" % err)

# Lemma 10.8.7 coding: u_N = 1 if eps_0 = 0; 2 if eps_0 eps_1 = 10; 3 if 11
ok = True
for N in range(0, 300000):
    e = greedy(N)
    want = 1 if e[0] == 0 else (2 if e[1] == 0 else 3)
    if u[N] != want:
        ok = False; print("  mismatch at", N); break
check("Lemma 10.8.7 digit rule for u_N, N < 300000", ok)

# Rauzy norm, p. 516: M = [[conj(alpha)+1/beta, 1/beta], [-(alpha+1/beta), -1/beta]]
ac = alpha.conjugate()
Mr = np.array([[ac + b, b], [-(alpha + b), -b]])
D = Mr @ B @ np.linalg.inv(Mr)
print("INFO M B M^-1 =", np.round(D, 10).tolist())
diag_ok = np.allclose(D, np.diag([alpha, ac])) or np.allclose(D, np.diag([ac, alpha]))
check("p. 516: M B M^-1 is diagonal with entries alpha, conj(alpha) (in some order)", diag_ok)
# Run 1 used the Euclidean norm of M x in C^2 and found every printed constant off by sqrt(2).
# Run 2 uses |(M x)_1|, the modulus of the first coordinate (the second is its conjugate),
# i.e. ||M x||_2 / sqrt(2); under it the printed constants of pp. 516-517 are tested again.
rn_c2 = lambda x: np.linalg.norm(Mr @ x)
rn = lambda x: abs((Mr @ x)[0])
# (run 2 asserted conjugacy; the printed second row gives minus the conjugate, so run 3 tests equal moduli)
check("the two coordinates of M x have equal modulus for real x (second = -conj(first))", all(abs((Mr @ x)[1] + np.conj((Mr @ x)[0])) < 1e-12 for x in np.random.default_rng(2).normal(size=(20, 2))))
check("||B x|| = |alpha| ||x|| for random x", all(abs(rn(B @ x) - abs(alpha) * rn(x)) < 1e-12 for x in np.random.default_rng(1).normal(size=(20, 2))))
print("INFO ||z|| = %.12f ; |alpha|^4 = %.12f ; 1/beta^2 = %.12f" % (rn(z), abs(alpha) ** 4, 1 / beta ** 2))
scale = rn(z) / abs(alpha) ** 4
check("p. 516: ||z|| = |alpha|^4 = 1/beta^2 under the printed M", abs(scale - 1) < 1e-9, "||z|| / |alpha|^4 = %.9f" % scale)
Fset = [np.zeros(2), z, B @ z, B @ B @ z, z + B @ z, z + B @ B @ z, B @ z + B @ B @ z]
mx = max(rn(y) for y in Fset)
check("Lemma 10.8.10 proof: max over F of ||y|| = ||z||", abs(mx - rn(z)) < 1e-12, "max %.6f, ||z|| %.6f" % (mx, rn(z)))
bound = rn(z) / (1 - abs(alpha) ** 3)
print("INFO bound (10.8.4) ||z||/(1-|alpha|^3) = %.6f" % bound)
check("(10.8.4) bound < 1/2 with ||z|| as computed", bound < 0.5)
# ellipse {||x|| < 0.53} inside the open square |x|,|y| < 1: maximise each coordinate on the ellipse
th = np.linspace(0, 2 * np.pi, 200001)
Minv = np.linalg.inv(Mr)
# x = Minv w with w in C^2 such that Mx is real-compatible: parametrise x in R^2 directly
pts = np.stack([np.cos(th), np.sin(th)], 1)
norms = np.array([rn(p) for p in pts[::50]])
radii = 0.53 / norms
ext = np.abs(pts[::50] * radii[:, None]).max()
check("p. 517: {||x|| < 0.53} lies in the square max(|x|,|y|) < 1", ext < 1, "max coordinate on the ellipse %.4f" % ext)
dn = np.array([rn(d) for d in delta[:200001]])
check("delta(N) in the square and ||delta(N)|| <= (10.8.4) bound, N <= 2*10^5",
      np.abs(delta[:200001]).max() < 1 and dn.max() <= bound + 1e-12, "max ||delta|| %.4f, max coord %.4f" % (dn.max(), np.abs(delta[:200001]).max()))
# Lemma 10.8.10 with C = 0.03: if ||N v_beta - v|| < C then v = N v_beta - delta(N)
vbeta2 = np.array([1 / beta, 1 / beta ** 2])
ok, hits = True, 0
for N in range(1, NMAX + 1):
    base = N * vbeta2
    fl = np.floor(base)
    for dx in (-1, 0, 1, 2):
        for dy in (-1, 0, 1, 2):
            v = fl + np.array([dx, dy])
            if rn(base - v) < 0.03:
                hits += 1
                if not np.allclose(v, base - delta[N], atol=1e-6):
                    ok = False
    if N > 200000:
        break
check("Lemma 10.8.10 with C = 0.03, N <= 2*10^5", ok, "%d (N, v) pairs within C" % hits)
# ||delta(T_n)|| = |alpha|^(n+4)
r = [rn(delta[T[n]]) / abs(alpha) ** (n + 4) for n in range(len(T)) if T[n] <= NMAX]
check("p. 516: ||delta(T_n)|| = |alpha|^(n+4) (T_n <= 10^6)", np.allclose(r, 1, atol=1e-6), "ratios %s" % np.round(r[:6], 6))

# Thm 10.9.1 (3): best approximations for the Rauzy norm are the T_n
def dist_int(N):
    base = N * vbeta2
    fl = np.floor(base)
    return min(rn(base - fl - np.array([dx, dy])) for dx in (0, 1) for dy in (0, 1))
best, recs = 1e9, []
for N in range(1, 200001):
    d = dist_int(N)
    if d < best - 1e-13:
        best = d; recs.append(N)
check("Thm 10.9.1(3): record minima of |||N v||| (Rauzy norm), N <= 2*10^5, are exactly the T_n", recs == [t for t in T if t <= 200000], "records %s" % recs)
# Thm 10.9.1 (1) and (4)
vals = [np.sqrt(N) * dist_int(N) for N in range(1, 200001)]
print("INFO min_{N<=2*10^5} sqrt(N) |||N v||| (Rauzy norm) = %.6f" % min(vals))
lim = [np.sqrt(T[n]) * rn(delta[T[n]]) for n in range(5, len(T)) if T[n] <= NMAX]
claimed = 1 / np.sqrt(beta ** 2 + 2 * beta + 3)
print("INFO sqrt(T_n) ||delta(T_n)|| for the last T_n <= 10^6: %s; printed limit 1/sqrt(beta^2+2beta+3) = %.6f" % (np.round(lim[-4:], 6), claimed))
check("Thm 10.9.1(4): sqrt(T_n) ||delta(T_n)|| approaches the printed limit (rel. err < 1e-3)", abs(lim[-1] / claimed - 1) < 1e-3, "ratio %.6f" % (lim[-1] / claimed))

# Thm 10.8.16 coding, finite form: label the orbit points delta(N), N < 2*10^5, by u_N; for N' in a later
# window reduce N' v mod Z^2 into the nearest translate and read the label of the nearest labelled point
# (run 2 imported scipy, absent here; run 3 uses a plain grid index)
P = delta[:200000]
G = 0.01
grid = {}
for i, (x, y) in enumerate(P):
    grid.setdefault((int(np.floor(x / G)), int(np.floor(y / G))), []).append(i)
class _Tree:
    def query(self, q):
        cx, cy = int(np.floor(q[0] / G)), int(np.floor(q[1] / G))
        best = (1e9, None)
        for r in range(1, 6):
            for gx in range(cx - r, cx + r + 1):
                for gy in range(cy - r, cy + r + 1):
                    for i in grid.get((gx, gy), ()):
                        d = np.hypot(*(P[i] - q))
                        if d < best[0]:
                            best = (d, i)
            if best[1] is not None and best[0] < (r - 0.5) * G:
                break
        return best
tree = _Tree()
agree, total = 0, 0
for N in range(200000, 220000):
    base = N * vbeta2
    best_d, best_lab = 1e9, None
    for dx in (-1, 0, 1, 2):
        for dy in (-1, 0, 1, 2):
            q = base - np.floor(base) - np.array([dx, dy])
            dd, ii = tree.query(q)
            if dd < best_d:
                best_d, best_lab = dd, u[ii]
    total += 1; agree += (best_lab == u[N])
check("Thm 10.8.16 (finite proxy): nearest labelled orbit point mod Z^2 predicts u_N for >= 99%% of N in [2*10^5, 2.2*10^5)", agree / total >= 0.99, "%d / %d" % (agree, total))

# Problem 10.7.1: complexity 2n+1, unique right special factor; Fibonacci n+1
s = ''.join(map(str, u[:200000]))
ok = True
for n in range(1, 41):
    facs = set(s[i:i+n] for i in range(len(s) - n))
    # (run 3 looked the extensions up among length-n factors; run 4 uses length n + 1)
    facs1 = set(s[i:i+n+1] for i in range(len(s) - n - 1)) if n <= 20 else None
    rs = [w for w in facs if sum((w + a) in facs1 for a in '123') >= 2] if n <= 20 else None
    if len(facs) != 2 * n + 1 or (rs is not None and len(rs) != 1):
        ok = False; print("  n =", n, len(facs))
check("Problem 10.7.1: P(u, n) = 2n + 1 for n <= 40 and a unique right special factor for n <= 20 (prefix 2*10^5)", ok)
fib = '0'
while len(fib) < 200000:
    fib = ''.join('01' if c == '0' else '0' for c in fib)
check("Problem 10.7.1e: Fibonacci word has n + 1 factors of length n, n <= 40",
      all(len(set(fib[i:i+n] for i in range(len(fib) - n))) == n + 1 for n in range(1, 41)))

print("SUMMARY fails:", fails)
sys.exit(1 if fails else 0)
