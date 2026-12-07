"""Finite checks for sec. 1.5 (acow-ms pp. 23-29): minimal forbidden words of the
printed subshifts, entropy examples 1.5.15-1.5.16, Theorem 1.5.14 on random sofic
systems, and the recurrence index of Thue-Morse (Example 1.5.10)."""
import itertools, math, random, sys, os
import numpy as np

def words(A, n):
    return ("".join(t) for t in itertools.product(A, repeat=n))

# ---- factor languages of the printed subshifts, from automata (trim, all states initial and final)
def labels(aut, n):
    """set of labels of length-n paths in aut = {state: [(letter, state)]}"""
    cur = {"": set(aut)}
    for _ in range(n):
        nxt = {}
        for w, Q in cur.items():
            for q in Q:
                for a, r in aut[q]:
                    nxt.setdefault(w + a, set()).add(r)
        cur = nxt
    return set(cur)

GOLDEN = {0: [("b", 0), ("a", 1)], 1: [("b", 0)]}            # Fig. 1.3, a always followed by b
ONE_B = {0: [("a", 0), ("b", 1)], 1: [("a", 1)]}             # Fig. 1.10, at most one b
EVEN = {0: [("b", 0), ("a", 1)], 1: [("a", 0)]}              # Fig. 1.11, even a-runs between b's

def minimal_forbidden(aut, N):
    F = [labels(aut, n) for n in range(N + 1)]
    out = []
    for n in range(1, N + 1):
        for w in words("ab", n):
            if w not in F[n] and w[1:] in F[n - 1] and w[:-1] in F[n - 1]:
                out.append(w)
    return out

N = 12
mf = {name: minimal_forbidden(a, N) for name, a in (("golden", GOLDEN), ("one-b", ONE_B), ("even", EVEN))}
print("Ex 1.5.2 golden mean, minimal forbidden words up to length", N, ":", mf["golden"])
print("Ex 1.5.4 one-b: minimal forbidden = {b a^k b : k>=0} up to length", N, ":",
      mf["one-b"] == ["b" + "a" * k + "b" for k in range(N - 1)])
print("Ex 1.5.5 even: minimal forbidden = {b a^(2k+1) b} up to length", N, ":",
      mf["even"] == ["b" + "a" * (2 * k + 1) + "b" for k in range((N - 1) // 2)])

# ---- Example 1.5.15: even shift, s_n vs ||M^n|| and log tau
M = np.array([[1, 1], [1, 0]])
s = [len(labels(EVEN, n)) for n in range(1, 21)]
nm = [int(np.linalg.matrix_power(M, n).sum()) for n in range(1, 21)]
tau = (1 + 5 ** 0.5) / 2
print("Ex 1.5.15 even shift s_n:", s)
print("   ||M^n|| (sum of entries):", nm, " s_n <= ||M^n|| <= 2 s_n:", all(a <= b <= 2 * a for a, b in zip(s, nm)))
print("   s_20/s_19 =", s[-1] / s[-2], " tau =", tau, " max eigenvalue M =", max(np.linalg.eigvals(M)).real)

# ---- Example 1.5.16: X = {a^n b^n}, factors of X* vs Q X* P
def xstar_factors(L):
    """all factors of length <= L of words of X*"""
    F = set()
    # a factor of length <= L lies in a product of at most L+2 words of X of length <= 2L+2
    import functools
    ws = ["a" * n + "b" * n for n in range(1, L + 2)]
    # build all concatenations with total length <= 3L + 4 (enough room on both sides)
    frontier = [""]
    seen = set()
    while frontier:
        nxt = []
        for u in frontier:
            for i in range(len(u)):
                for j in range(i + 1, min(len(u), i + L) + 1):
                    F.add(u[i:j])
            for w in ws:
                v = u + w
                if len(v) <= 3 * L + 4 and v not in seen:
                    seen.add(v)
                    nxt.append(v)
        frontier = nxt
    F.add("")
    return F

def in_xstar(w):
    i = 0
    while i < len(w):
        n = 0
        while i + n < len(w) and w[i + n] == "a":
            n += 1
        if n == 0 or w[i + n:i + 2 * n] != "b" * n:
            return False
        i += 2 * n
    return True

def qxp(w, Pset, Qset):
    return any(w[:i] in Qset and in_xstar(w[i:j]) and w[j:] in Pset
               for i in range(len(w) + 1) for j in range(i, len(w) + 1))

L = 10
Fx = xstar_factors(L)
allw = [w for n in range(L + 1) for w in words("ab", n)]
X = {"a" * n + "b" * n for n in range(1, L + 2)}
P_print = {"a" * k + x for k in range(1, L + 1) for x in X} | {""}           # a+X u eps
Q_print = {x + "b" * k for k in range(1, L + 1) for x in X} | {""}           # Xb+ u eps
P_true = {"a" * n + "b" * m for n in range(1, L + 2) for m in range(n)} | {""}  # proper prefixes
Q_true = {"a" * m + "b" * n for n in range(1, L + 2) for m in range(n)} | {""}  # proper suffixes
P_trueF = {w for w in P_true if len(w) <= L}
missing = sorted((w for w in P_true if len(w) <= 4 and w not in P_print), key=lambda w: (len(w), w))
print("Ex 1.5.16 proper left factors of X not in a+X u eps (length <= 4):", missing)
ok_true = all((w in Fx) == qxp(w, P_true, Q_true) for w in allw)
bad_print = [w for w in allw if (w in Fx) != qxp(w, P_print, Q_print)]
print(f"   F(X*) = Q X* P with the true P, Q on all words of length <= {L}:", ok_true)
print(f"   with the printed P = a+X u eps, Q = Xb+ u eps: {len(bad_print)} disagreements, shortest:",
      sorted(bad_print, key=lambda w: (len(w), w))[:4])
cnt = [sum(1 for w in Fx if len(w) == n) for n in range(L + 1)]
print("   factor counts s_n of X*:", cnt, " s_n/s_(n-2):", [round(cnt[n] / cnt[n - 2], 3) for n in range(4, L + 1)])

# ---- Theorem 1.5.14 on random deterministic strongly connected automata over {a,b}
def strongly_connected(aut):
    Q = list(aut)
    for q in Q:
        seen, st = {q}, [q]
        while st:
            p = st.pop()
            for _, r in aut[p]:
                if r not in seen:
                    seen.add(r); st.append(r)
        if len(seen) != len(Q):
            return False
    return True

def first_return_root(aut, q):
    Q = list(aut)
    idx = {p: i for i, p in enumerate(Q)}
    M = np.zeros((len(Q), len(Q)))
    for p in Q:
        for _, r in aut[p]:
            M[idx[p], idx[r]] += 1
    o = [idx[p] for p in Q if p != q]
    i = idx[q]
    def fX(z):
        val = z * M[i, i]
        if o:
            B = M[np.ix_(o, o)]
            val += z * z * M[i, o] @ np.linalg.solve(np.eye(len(o)) - z * B, M[o, i])
        return val
    rho_o = max(abs(np.linalg.eigvals(M[np.ix_(o, o)]))) if o else 0
    lo, hi = 0.0, (1 / rho_o if rho_o > 1e-12 else 1.0) - 1e-12
    for _ in range(200):
        mid = (lo + hi) / 2
        if fX(mid) < 1: lo = mid
        else: hi = mid
    return lo, max(abs(np.linalg.eigvals(M)))

random.seed(20261207)
worst = 0; tried = 0
for trial in range(4000):
    n = random.randint(1, 5)
    aut = {p: [(a, random.randrange(n)) for a in "ab" if random.random() < 0.8] for p in range(n)}
    if any(not v for v in aut.values()) or not strongly_connected(aut):
        continue
    tried += 1
    for q in aut:
        r, rho = first_return_root(aut, q)
        worst = max(worst, abs(-math.log(r) - math.log(rho)))
print(f"Thm 1.5.14: {tried} random deterministic strongly connected automata (<= 5 states), every state as base; "
      f"max |(-log r) - log rho(M)| = {worst:.2e}")

# ---- Example 1.5.10: Thue-Morse recurrence index
t = "0"
while len(t) < 1 << 15:
    t = t + t.translate(str.maketrans("01", "10"))
print("Ex 1.5.10: 000 or 111 in a 32768-prefix of t:", "000" in t or "111" in t)
def rec_index(x, n, cap):
    F = {x[i:i + n] for i in range(len(x) - n)}
    for m in range(n, cap):
        if all(len({x[j + k:j + k + n] for k in range(m - n + 1)}) == len(F) for j in range(0, len(x) - m, 1)):
            return m
    return None
ri = [rec_index(t[:4096], n, 400) for n in range(1, 13)]
print("   recurrence index r_t(n) on a 4096-prefix, n = 1..12:", ri)
