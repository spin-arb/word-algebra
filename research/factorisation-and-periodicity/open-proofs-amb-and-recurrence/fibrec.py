"""Q2 checks: each lemma of the proof of R(n) = n + G_{i+2} - 1 (G_i <= n < G_{i+1})
for the Fibonacci word f = phi^omega(a), phi: a -> ab, b -> a, on a long prefix.
D_k  f_k f_{k-1} and f_{k-1} f_k agree except their last two letters, which are swapped
S_k  occurrences of p_{G_k - 1} in the prefix are exactly the k-block starts
P    Ret(l) (largest gap between consecutive occurrences of p_l) = G_k for G_k-1 <= l <= G_{k+1}-2
W_k  the singular word w_k = lambda_{k-1} p_{G_k - 1} first ends at G_{k+2} - 1
FF   f_k f_k is a prefix of f for k >= 2
A    A(n) (end of the last first occurrence of a length-n factor) in [G_{i+2}-1, G_{i+3}-2]
E    every occurrence of w (|w| = n) is an occurrence of p_{l(w)} shifted by l(w) - n
R    brute-force recurrence function equals the closed form
"""
import sys
N = int(sys.argv[1]); NMAX = int(sys.argv[2])
f = "a"
while len(f) < N:
    f = "".join("ab" if c == "a" else "a" for c in f)
f = f[:N]
G = [1, 2]
while G[-1] < 10 * N: G.append(G[-1] + G[-2])
fk = ["a", "ab"]
while len(fk[-1]) < N: fk.append(fk[-1] + fk[-2])
fails = []
def check(name, cond, info=""):
    if not cond: fails.append((name, info)); print("FAIL", name, info)

# D_k
K = 0
for k in range(1, len(fk) - 1):
    u, v = fk[k] + fk[k - 1], fk[k - 1] + fk[k]
    check("D", u[:-2] == v[:-2] and u[-2:] == v[-1] + v[-2] and u[-1] != u[-2], k); K = k
print(f"D_k: k = 1..{K}")

def occ(p, s=f):
    out, i = [], s.find(p)
    while i != -1: out.append(i); i = s.find(p, i + 1)
    return out

# k-block starts: f = phi^k(f); block lengths G_k (letter a) / G_{k-1} (letter b)
def block_starts(k):
    out, pos, j = [], 0, 0
    while pos < N:
        out.append(pos); pos += G[k] if f[j] == "a" else (G[k - 1] if k >= 1 else 1); j += 1
    return out
kmax = 0
for k in range(1, 40):
    if 4 * G[k + 1] > N: break
    L = G[k] - 1
    occs = occ(f[:L]) if L > 0 else list(range(N))
    starts = [s for s in block_starts(k) if s + L <= N]
    check("S", occs == starts, k)
    # block contents really are f_k / f_{k-1}
    bs = block_starts(k)
    check("blocks", all(f[s:s + G[k] if f[j] == "a" else s + G[k - 1]] == (fk[k] if f[j] == "a" else fk[k - 1])
                       for j, s in enumerate(bs[:2000]) if s + G[k] <= N), k)
    kmax = k
print(f"S_k: k = 1..{kmax} (prefix length {N})")

# P: Ret(l) for l up to bound
def ret(l):
    o = occ(f[:l]); o = [x for x in o if x + l <= N]
    return max(b - a for a, b in zip(o, o[1:]))
lmax = 0
for k in range(1, 40):
    if 8 * G[k + 1] > N: break
    for l in range(G[k] - 1, G[k + 1] - 1):
        if l == 0: continue
        check("P", ret(l) == G[k], (k, l)); lmax = l
print(f"P: l = 1..{lmax}")

# W_k and FF
for k in range(1, 40):
    if G[k + 2] > N // 4: break
    lam = fk[k - 1][-1]
    w = lam + f[:G[k] - 1]
    check("W", f.find(w) + G[k] == G[k + 2] - 1, k)
    if k >= 2: check("FF", f.startswith(fk[k] + fk[k]), k)
print(f"W_k, FF: k = 1..{k - 1}")

# A, E, R for n <= NMAX
def idx(n):
    i = 0
    while not (G[i] <= n < G[i + 1]): i += 1
    return i
for n in range(1, NMAX + 1):
    i = idx(n)
    # factors of length n with first-occurrence end, from a window that surely contains them all
    first = {}
    for p in range(0, 2 * G[i + 3]):
        first.setdefault(f[p:p + n], p + n)
    check("count", len(first) == n + 1, n)
    A = max(first.values())
    check("A", G[i + 2] - 1 <= A <= G[i + 3] - 2, (n, A))
    if n <= 120:
        for w, l in first.items():
            check("E", [q - (l - n) for q in occ(w) if q + G[i + 4] < N] ==
                  [q for q in occ(f[:l]) if q + (l - n) + G[i + 4] < N], (n, w))
    # brute-force R(n): least m with every length-m factor containing all length-n factors,
    # computed from the max gap M(n) and confirmed by direct window scan at m-1 and m
    W = 3 * G[i + 4]
    gap = 0
    for w in first:
        o = [q for q in occ(w, f[:W])]
        gap = max(gap, max(b - a for a, b in zip(o, o[1:])))
    R = n - 1 + gap
    check("R", R == n + G[i + 2] - 1, (n, R))
    if n <= 60:
        facs = set(f[p:p + n] for p in range(W - n))
        def all_contain(m):
            return all(len(set(f[q + t:q + t + n] for t in range(m - n + 1))) == len(facs) for q in range(W - m))
        check("Rscan", all_contain(R) and not all_contain(R - 1), n)
print(f"A, R: n = 1..{NMAX}; E and window scan for small n")
print("failures:", len(fails))
