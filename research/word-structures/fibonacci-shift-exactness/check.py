"""Checks for Theorem 10 of library/laws/sturmian-copy-factorisations.md (exactness of the
last forced phrase of every Fibonacci shift T^k f, k >= 2).
Run: gcc -O2 -o /tmp/sam ../sturmian-forced-copy-second-reading/sam.c
     python3 check.py /tmp/sam [K] > check.out
Indexing as in the law record: F_1 = F_2 = 1; B(m) = F_m - 2; A(m) = F_{m-1} + F_{m-4} - 2;
f = abaab...; positions from 0; positions of T^k f in f-coordinates X = x + k."""
import subprocess, sys
SAM = sys.argv[1]
K = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
Fi = [0, 1]
while Fi[-1] < 10 ** 9: Fi.append(Fi[-1] + Fi[-2])
def B(m): return Fi[m] - 2
def A(m): return Fi[m - 1] + Fi[m - 4] - 2
def fibword(n):
    sp, s = "b", "a"
    while len(s) < n: sp, s = s, s + sp
    return s[:n]
W = fibword(3_000_000)
def occ_below(w, lim):
    out, i = [], W.find(w)
    while i != -1 and i < lim:
        out.append(i); i = W.find(w, i + 1)
    return out
fails = []
# Q1 pairs: f[F_i-2, F_i) = ab (i odd), ba (i even), i = 3..30
for i in range(3, 31):
    if W[Fi[i] - 2:Fi[i]] != ("ab" if i % 2 else "ba"): fails.append(("pair", i))
# Q2 decomposition w_n = pair_n . f[0, F_{n-1}-1), n = 5..28
for n in range(5, 29):
    if W[B(n):B(n + 1) + 1] != W[B(n):Fi[n]] + W[:Fi[n - 1] - 1]: fails.append(("w-decomp", n))
# Q3 Lemma R+: occurrences of w_n = f[B(n), B(n+1)] below B(n+2) + F_n are exactly B(n), B(n+2), n = 5..24
for n in range(5, 25):
    o = occ_below(W[B(n):B(n + 1) + 1], B(n + 2) + Fi[n])
    if o != [B(n), B(n + 2)]: fails.append(("R+", n, o[:6]))
# Q4 identities used: A(n) - F_{n-4} = B(n-1); f[B(n-1), A(n)] = w_{n-3}; f[F_{n-3}, A(n)) has period F_{n-4}
for n in range(8, 30):
    if A(n) - Fi[n - 4] != B(n - 1): fails.append(("A-id", n))
    if W[B(n - 1):A(n) + 1] != W[B(n - 3):B(n - 2) + 1]: fails.append(("suffix", n))
    p = Fi[n - 4]
    if any(W[x] != W[x + p] for x in range(Fi[n - 3], A(n) - p)): fails.append(("run", n))
print("Q1-Q4 (pairs i=3..30, w_n decomposition n=5..28, Lemma R+ n=5..24, identities/run n=8..29): failures", fails)

# Q5 Lemma S (cap*) exhaustively on small parameters: for n = 8..16 and every X <= B(n-1),
# every occurrence of f[X, A(n)] starting before X starts at X - F_{n-2} (so none in [k, X) when X < k + F_{n-2}).
bad = []
for n in range(8, 17):
    for X in range(0, B(n - 1) + 1):
        w = W[X:A(n) + 1]
        o = occ_below(w, X)  # every start < X
        # cap* says every start s < X is either < k or equals X - F_{n-2}; i.e. o subset of {X - F_{n-2}} union [0, k)
        # so for each k it holds iff all s in o with s != X - F_{n-2} are < k; the binding k is max over those + 1
        others = [s for s in o if s != X - Fi[n - 2]]
        # the proof shows the only possible earlier start is X - F_{n-2}: so 'others' must be empty
        if others: bad.append((n, X, others[:4]))
print("Q5 Lemma S (cap*): the only earlier occurrence of f[X, A(n)], X <= B(n-1), is X - F_{n-2}; n = 8..16, every X: failures", bad[:5])

# Q6 factorisations: for 2 <= k < K, with M the least m >= 7 with F_{m-4} >= k+2:
#   (a) the phrase containing B(M-3) starts in J = [max(F_{M-4}, k+F_{M-6}), min(B(M-3), k+F_{M-4}-1)] (k >= 7)
#   (b) phrases start at A(M-2), A(M-1), A(M); [A(M), B(M+1)) is a forced phrase
#   (c) no phrase starts in W_{M-2} or W_{M-1}; last forced phrase ends at B(M+1)
def M_(k): return min(m for m in range(7, len(Fi)) if Fi[m - 4] >= k + 2)
def full(k, N):
    o = subprocess.run([SAM, "full"], input=W[k:k + N].encode(), capture_output=True, check=True).stdout.decode()
    return [tuple(map(int, l.split()[1:])) for l in o.split("\n") if l.startswith("O")]
issues = []; badcase = 0
for k in range(2, K):
    M = M_(k)
    ph = [(x + k, L if L else 1, fo) for x, L, fo, d in full(k, B(M + 2) - k + 5)]
    starts = {X: (L, fo) for X, L, fo in ph}
    if k >= 7:
        cov = max(X for X in starts if X <= B(M - 3))
        lo, hi = max(Fi[M - 4], k + Fi[M - 6]), min(B(M - 3), k + Fi[M - 4] - 1)
        if not (lo <= cov <= hi): issues.append(("a", k, cov, lo, hi))
        if cov + starts[cov][0] != A(M - 2): issues.append(("a-end", k))
    for n in (M - 2, M - 1):
        if n >= 8 and (A(n) not in starts or A(n) + starts[A(n)][0] != A(n + 1)): issues.append(("b", k, n))
    if A(M) not in starts or A(M) + starts[A(M)][0] != B(M + 1) or starts[A(M)][1] != 1: issues.append(("b-final", k))
    for m in (M - 2, M - 1):
        if any(k + Fi[m - 1] <= X <= B(m) for X in starts): issues.append(("c-window", k, m))
    lastf = max((X + L for X, L, fo in ph if fo and X + L <= B(M + 2)), default=None)
    if lastf != B(M + 1): issues.append(("c-last", k, lastf))
print("Q6 factorisations of T^k f, 2 <= k < %d (prefix through B(M+2)): issues" % K, issues[:10], "count", len(issues))
