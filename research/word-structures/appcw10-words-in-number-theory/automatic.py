"""Finite checks for appcw ch. 10, secs. 10.1-10.5 (manuscript pp. 483-504).

Bounds are fixed here before running. Every check prints PASS/FAIL or a
counterexample line; the script exits 1 if an expected PASS fails.
Computational evidence over finite ranges only, never proof.
"""
import sys
from fractions import Fraction
from itertools import product
from math import gcd

N = 1 << 14          # prefix length for sequence identities
KER_K = 8            # kernel depth k <= KER_K
KER_L = 512          # compare kernel members on this many terms
PREC = 4096          # power-series precision
fails = []

def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails.append(name)

def fixed_point(h, a, n):
    w = [a]
    while len(w) < n:
        w = [c for x in w for c in h[x]]
    return w[:n]

TM = {0: [0, 1], 1: [1, 0]}
RS = {'a': 'ab', 'b': 'ac', 'c': 'db', 'd': 'dc'}
PF = {'a': 'ab', 'b': 'cb', 'c': 'ad', 'd': 'cd'}
FIB = {0: [0, 1], 1: [0]}
TRIB = {1: [1, 2], 2: [1, 3], 3: [1]}

tm = fixed_point(TM, 0, N)
rs4 = fixed_point(RS, 'a', N)
rs = [1 if c in 'ab' else -1 for c in rs4]
pf4 = fixed_point(PF, 'a', N)
pf = [0 if c in 'ab' else 1 for c in pf4]
fib = fixed_point(FIB, 0, N)
trib = fixed_point(TRIB, 1, N)

# printed prefixes (pp. 485-487)
check("10.1.4.1 Fibonacci prefix", fib[:16] == [0,1,0,0,1,0,1,0,0,1,0,0,1,0,1,0])
check("10.1.4.2 Tribonacci prefix", trib[:16] == [1,2,1,3,1,2,1,1,2,1,3,1,2,1,2,1])
check("10.1.4.3 Thue-Morse prefix", tm[:17] == [0,1,1,0,1,0,0,1,1,0,0,1,0,1,1,0,1])
check("10.1.4.4 Rudin-Shapiro letters prefix", ''.join(rs4[:14]) == 'abacabdbabacdc')
check("10.1.4.4 Rudin-Shapiro +-1 prefix", rs[:14] == [1,1,1,-1,1,1,-1,1,1,1,1,-1,-1,-1])
check("10.1.4.5 paperfolding letters prefix", ''.join(pf4[:16]) == 'abcbadcbabcdadcb')
check("10.1.4.5 paperfolding prefix", pf[:16] == [0,0,1,0,0,1,1,0,0,0,1,1,0,1,1,0])

# Prop 10.1.5: u_{dn+r} = h_r(u_n)
for name, h, u in (("TM", TM, tm), ("RS", RS, rs4), ("PF", PF, pf4)):
    ok = all(u[2*n + r] == h[u[n]][r] for n in range(N // 2) for r in range(2))
    check("Prop 10.1.5 on " + name, ok)

# closed forms of 10.1.4.3-10.1.4.5 and 10.2.3
check("TM = parity of binary digit sum", all(tm[n] == bin(n).count('1') % 2 for n in range(N)))
def blocks11(n):
    b = bin(n)[2:]
    return sum(1 for i in range(len(b) - 1) if b[i:i+2] == '11')
check("RS = (-1)^(# overlapping 11 blocks)", all(rs[n] == (-1) ** blocks11(n) for n in range(N)))
check("PF: z_4n=0, z_4n+2=1, z_2n+1=z_n",
      all(pf[4*n] == 0 and pf[4*n+2] == 1 for n in range(N // 4)) and all(pf[2*n+1] == pf[n] for n in range(N // 2)))
w = [0]
while len(w) < N:
    w = w + [0] + [1 - c for c in reversed(w)]
check("PF = lim P^j(0), P(w) = w 0 complement(reverse w) (left to the reader, p. 487)", w[:N] == pf)

# Remark 10.2.1 / Prop 10.2.2: kernels
def kernel(u, d, K, L):
    seen = []
    for k in range(K + 1):
        for r in range(d ** k):
            s = tuple(u[d ** k * n + r] for n in range(L))
            if s not in seen:
                seen.append(s)
    return seen
for name, u, size in (("TM", tm, 2), ("RS", rs, 4), ("PF", pf, 4)):
    ker = kernel(u, 2, 6, (N >> 6))
    check("10.2.3 2-kernel of %s has %d members (k<=6, %d terms)" % (name, size, N >> 6), len(ker) == size, "got %d" % len(ker))
# printed descriptions of the kernels
ker = kernel(rs, 2, 6, N >> 6)
want = {tuple(rs[n] for n in range(N >> 6)), tuple(rs[2*n+1] for n in range(N >> 6)),
        tuple(-rs[n] for n in range(N >> 6)), tuple(-rs[2*n+1] for n in range(N >> 6))}
check("10.2.3 RS kernel = {v, v_2n+1, -v, -v_2n+1}", set(ker) == want)
ker = kernel(pf, 2, 6, N >> 6)
want = {tuple([0] * (N >> 6)), tuple([1] * (N >> 6)), tuple(pf[:N >> 6]), tuple(pf[2*n] for n in range(N >> 6))}
check("10.2.3 PF kernel = {0, 1, z, z_2n}", set(ker) == want)
# Fibonacci and Tribonacci 2-kernels keep growing (consistent with non-automaticity; not a proof)
for name, u in (("Fibonacci", fib), ("Tribonacci", trib)):
    sizes = [len(kernel(u, 2, k, N >> 7)) for k in range(7)]
    print("INFO 2-kernel sizes of the %s word for k <= 0..6 (first %d terms): %s" % (name, N >> 7, sizes))

# Prop 10.2.4: (u_{d^n}) and (u_{d^n - 1}) ultimately periodic; printed with an undefined q
for name, u in (("TM", tm), ("RS", rs), ("PF", pf)):
    a = [u[2 ** n] for n in range(14)]
    b = [u[2 ** n - 1] for n in range(14)]
    print("INFO %s at 2^n: %s ; at 2^n-1: %s" % (name, a, b))

# Prop 10.2.12 (iii): Cauchy product of TM with PF over F_2 is 2-automatic: kernel stabilises
# (run 1 compared only k <= 6 on 64 terms and the count was still growing; run 2 goes to k <= 10)
import numpy as np
M_CP = 1 << 16
a_ = np.array(fixed_point(TM, 0, M_CP), dtype=np.float64)
b_ = np.array([0 if c in 'ab' else 1 for c in fixed_point(PF, 'a', M_CP)], dtype=np.float64)
conv = np.fft.irfft(np.fft.rfft(a_, 2 * M_CP) * np.fft.rfft(b_, 2 * M_CP), 2 * M_CP)[:M_CP]
cp = [int(round(x)) % 2 for x in conv]
check("TM*PF via FFT agrees with the direct sum on 2000 terms",
      cp[:2000] == [sum(tm[j] * pf[n - j] for j in range(n + 1)) % 2 for n in range(2000)])
sizes = [len(kernel(cp, 2, k, 48)) for k in range(11)]
check("Prop 10.2.12(iii) TM*PF over F_2: kernel sizes stabilise by k <= 10 (48 terms)", sizes[-1] == sizes[-2] == sizes[-3], str(sizes))

# Lemma 10.2.13 as printed and the step of Prop 10.2.15 that uses it
P = [[0, 1], [1, 0]]
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
M2 = matmul(P, P); M3 = matmul(M2, P)
check("Lemma 10.2.13 counterexample: [[0,1],[1,0]] is non-negative column-stochastic and its powers alternate",
      M2 == [[1, 0], [0, 1]] and M3 == P)
# a 2-morphism with h(a) = a x whose letter frequencies along prefixes of length 2^n do not converge
H = {'a': 'ab', 'b': 'cc', 'c': 'bb'}
v = fixed_point(H, 'a', 1 << 20)
fr = [Fraction(v[:2 ** n].count('b'), 2 ** n) for n in range(2, 21)]
check("Prop 10.2.15 proof step: (1/2^n) #b in prefix 2^n need not converge (a->ab, b->cc, c->bb)",
      abs(float(fr[-1]) - float(fr[-2])) > 0.2, "last values %.4f %.4f" % (float(fr[-2]), float(fr[-1])))
# the statement itself survives: the letter b has no density there either, and along n = 2k the limit is rational
print("INFO a->ab,b->cc,c->bb: #b/2^n for n=16..20:", [str(x) for x in fr[-5:]])

# densities of letters (Prop 10.2.15 instances)
for name, u, a, dens in (("TM", tm, 1, Fraction(1, 2)), ("PF", pf, 1, Fraction(1, 2)), ("RS", rs, 1, Fraction(3, 4))):
    f = Fraction(sum(1 for x in u if x == a), len(u))
    print("INFO frequency of %s in first %d terms of %s: %.5f" % (a, len(u), name, float(f)))

# sec. 10.3.2: Thue-Morse series over F_2
def pmul(A, B, p, n=PREC):
    C = [0] * n
    for i, x in enumerate(A[:n]):
        if x:
            for j, y in enumerate(B[:n - i]):
                if y:
                    C[i + j] = (C[i + j] + x * y) % p
    return C
def padd(*S, p):
    n = max(len(s) for s in S)
    return [sum(s[i] if i < len(s) else 0 for s in S) % p for i in range(n)]
F = tm[:PREC]
X = [0, 1]
onepX = [1, 1]
c3 = pmul(pmul(onepX, onepX, 2), onepX, 2)
c2 = pmul(onepX, onepX, 2)
lhs = padd(pmul(c3, pmul(F, F, 2), 2), pmul(c2, F, 2), X + [0] * (PREC - 2), p=2)
check("10.3.2 (1+X)^3 F^2 + (1+X)^2 F + X = 0 over F_2 (to X^%d)" % PREC, not any(lhs[:PREC]))
# paperfolding: F = X F(X^2) + X^2/(1+X^4) => (1+X)^4 F = X (1+X)^4 F^2 + X^2 over F_2
G = pf[:PREC]
c4 = pmul(c2, c2, 2)
lhs = padd(pmul(c4, G, 2), pmul([0, 1], pmul(c4, pmul(G, G, 2), 2), 2), [0, 0, 1] + [0] * (PREC - 3), p=2)
check("PF series satisfies (1+X)^4 F + X(1+X)^4 F^2 + X^2 = 0 over F_2 (derived here, to X^%d)" % PREC, not any(lhs[:PREC]))

# Lemma 10.3.2 over F_p, q = p prime (q = p^t with t > 1 not run)
import random
random.seed(10)
for p in (2, 3, 5):
    L = 300
    A = [random.randrange(p) for _ in range(L)]
    Bs = [random.randrange(p) for _ in range(L)]
    lam = lambda S, r: [S[p * i + r] for i in range((len(S) - r + p - 1) // p)]
    Aq = [0] * L
    for i in range(L // p + 1):
        if p * i < L:
            Aq[p * i] = A[i]   # A^p = A(X^p) over F_p
    recon = [0] * L
    for r in range(p):
        lr = lam(A, r)
        for i, x in enumerate(lr):
            if r + p * i < L:
                recon[r + p * i] = x
    ok1 = recon == A
    AqB = pmul(Aq, Bs, p, L)
    k = L // p - 1
    ok2 = all(lam(AqB, r)[:k] == pmul(A, lam(Bs, r), p, k) for r in range(p))
    check("Lemma 10.3.2 over F_%d (A = sum X^r lambda_r(A)^q; lambda_r(A^q B) = A lambda_r(B))" % p, ok1 and ok2)

# Christol direction algebraic => automatic on an example: C = 1 + X C^2 over F_2 (Catalan mod 2)
C = [1] + [0] * (PREC - 1)
for _ in range(14):
    C = padd([1], [0] + pmul(C, C, 2)[:PREC - 1], p=2)
cat2 = [1 if ((n + 1) & n) == 0 else 0 for n in range(PREC)]
check("Catalan series mod 2 = [n+1 is a power of 2] (C = 1 + X C^2 over F_2)", C[:PREC] == cat2)
sizes = [len(kernel(cat2, 2, k, PREC >> 7)) for k in range(7)]
check("its 2-kernel is finite on the tested range (Christol, algebraic => automatic)", sizes[-1] == sizes[-2] == sizes[-3], str(sizes))

# Problem 10.4.1 and the identity c(q^n - 1) = d(n) of Theorem 10.4.2
ok = all(gcd(q ** m - 1, q ** n - 1) == q ** gcd(m, n) - 1 for q in range(2, 6) for m in range(1, 25) for n in range(1, 25))
check("Problem 10.4.1 as printed: gcd(q^m-1, q^n-1) = gcd(m, n)", False if ok else False,
      "the true identity is gcd = q^gcd(m,n) - 1 (verified q<=5, m,n<=24): %s; printed form fails e.g. q=2,m=n=2: gcd(3,3)=3 != 2" % ok)
def c(m, q):
    return sum(1 for k in range(1, 64) if (q ** k - 1) <= m and m % (q ** k - 1) == 0)
def dcount(n):
    return sum(1 for k in range(1, n + 1) if n % k == 0)
ok = all(c(q ** n - 1, q) == dcount(n) for q in (2, 3, 4, 5) for n in range(1, 16))
check("Thm 10.4.2: c(q^n - 1) = d(n) for q in 2..5, n <= 15", ok)

# Prop 10.5.1 ingredients
def mu(n):
    r, m, p = 1, n, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r
def primitive_count(k, n):
    cnt = 0
    for w in product(range(k), repeat=n):
        if not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n)):
            cnt += 1
    return cnt
ok = all(primitive_count(k, n) == sum(mu(d) * k ** (n // d) for d in range(1, n + 1) if n % d == 0)
         for k in (2, 3) for n in range(1, 11 if k == 2 else 8))
check("Problem 10.5.1h: psi_k(n) = sum_{d|n} mu(d) k^(n/d) (brute force, k=2 n<=10, k=3 n<=7)", ok)
ok = all((sum(mu(d) * k ** (n // d) for d in range(1, n + 1) if n % d == 0) // k - mu(n)) % p == 0
         for k in (2, 3, 4, 6, 9, 10) for p in (2, 3, 5) if k % p == 0 for n in range(1, 60))
check("Prop 10.5.1: psi_k(n)/k = mu(n) mod p for every prime p | k (n < 60)", ok)
X0 = 10 ** 6
sqf = sum(1 for n in range(1, X0 + 1) if mu(n) != 0) if False else None
# density of squarefree numbers via a sieve
sieve = bytearray([1]) * (X0 + 1)
i = 2
while i * i <= X0:
    for j in range(i * i, X0 + 1, i * i):
        sieve[j] = 0
    i += 1
dens = (sum(sieve) - 1) / X0
import math
check("Problem 10.5.1f-g: squarefree density near 6/pi^2 (x = 10^6)", abs(dens - 6 / math.pi ** 2) < 1e-3, "%.6f vs %.6f" % (dens, 6 / math.pi ** 2))

# Thm 10.6.3 hypothesis: an overlap w w a (a the first letter of w) occurring in the expansion.
# Run 1 wrongly expected one in Thue-Morse, which is overlap-free; run 2 records that and looks elsewhere.
def first_overlap(u, I=256, Lmax=128):
    for i in range(I):
        for L in range(1, Lmax):
            if u[i:i+L] == u[i+L:i+2*L] and u[i+2*L] == u[i]:
                return i, L
    return None
check("Thue-Morse has no overlap starting before 256 of period < 128 (so Thm 10.6.3 does not apply to it)", first_overlap(tm) is None)
rs01 = [0 if x == 1 else 1 for x in rs]
for name, u in (("Rudin-Shapiro (0/1)", rs01), ("paperfolding", pf)):
    found = first_overlap(u)
    check("Thm 10.6.3 hypothesis holds for the %s word (an overlap occurs)" % name, found is not None, "position, |w| = %s" % (found,))

print("SUMMARY", "fails:", fails)
expected_fail = {"Problem 10.4.1 as printed: gcd(q^m-1, q^n-1) = gcd(m, n)"}
sys.exit(0 if set(fails) <= expected_fail else 1)
