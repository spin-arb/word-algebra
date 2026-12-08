"""Checks for the Fibonacci-shift synchronisation theorem (see LOG.md and
library/laws/sturmian-copy-factorisations.md, Theorem 8).
Run: gcc -O2 -o /tmp/sam ../sturmian-forced-copy-second-reading/sam.c
     python3 check.py /tmp/sam > check.out
Indexing: F_1 = F_2 = 1, F_3 = 2, ...; B(m) = F_m - 2; f = abaab...; positions from 0.
Positions of T^k f are written in f-coordinates X = x + k."""
import subprocess, sys
SAM = sys.argv[1]
Fi = [0, 1]
while Fi[-1] < 10 ** 9: Fi.append(Fi[-1] + Fi[-2])
def B(m): return Fi[m] - 2
def fibword(n):
    sp, s = "b", "a"
    while len(s) < n: sp, s = s, s + sp
    return s[:n]
W = fibword(800000)

# --- P1: prefix-period facts (Lemma A for f, Lemma P', Lemma P, alternation), small indices exhaustively
def least_period(s):
    n = len(s)
    for p in range(1, n + 1):
        if all(s[i] == s[i + p] for i in range(n - p)): return p
fails = []
for i in range(3, 16):
    # Lemma A: f[0,B(i+2)) has period F_i and f[B(i+2)] != f[B(i+2)-F_i]
    pre = W[:B(i + 2)]
    if not all(pre[x] == pre[x + Fi[i]] for x in range(len(pre) - Fi[i])): fails.append(("A-period", i))
    if W[B(i + 2)] == W[B(i + 2) - Fi[i]]: fails.append(("A-break", i))
    # Lemma P': least period of f[0,N) is F_i for B(i+1) < N <= B(i+2)
    for N in range(B(i + 1) + 1, B(i + 2) + 1):
        if least_period(W[:N]) != Fi[i]: fails.append(("P'", i, N)); break
for n in range(4, 22):
    w = W[:Fi[n] - 1]
    occ = [q for q in range(1, Fi[n + 1]) if W.startswith(w, q)]
    if occ != [Fi[n]]: fails.append(("P", n, occ[:5]))
for i in range(2, 28):
    if W[Fi[i] - 1] == W[Fi[i + 1] - 1]: fails.append(("alternation", i))
print("P1 prefix facts (Lemma A i=3..15, P' i=3..15 every N, P n=4..21, alternation i=2..27): failures", fails)

# --- P2: brute-force s-factorisation (quadratic, from the definition) vs sam on T^k f, k < 300, prefix 1500
def brute(u):
    out, x = [], 0
    while x < len(u):
        L = 0
        while x + L < len(u):
            w = u[x:x + L + 1]
            i = u.find(w)
            if i < x: L += 1
            else: break
        L = max(L, 1) if L else 1
        # forced: no occurrence of u[x,x+L) entirely inside u[0,x) (only for copies, L counted >= 1 when copy)
        copy = u.find(u[x:x + L]) < x
        forced = copy and u.find(u[x:x + L]) + L > x and u[:x].find(u[x:x + L]) == -1
        out.append((x, L, int(forced)))
        x += L
    return out
def samfull(u):
    o = subprocess.run([SAM, "full"], input=u.encode(), capture_output=True, check=True).stdout.decode()
    res = []
    for l in o.split("\n"):
        if l.startswith("O"):
            x, L, fo, d = map(int, l.split()[1:])
            res.append((x, max(L, 1), fo))
    return res
bad = []
for k in range(300):
    u = W[k:k + 1500]
    a, b = brute(u), samfull(u)
    if a[:-1] != b[:-1]: bad.append(k)  # last phrase may be truncated differently
print("P2 brute force vs sam on T^k f, k < 300, prefix 1500: mismatching k", bad)

# --- P3: for every k < K: phrase starts in f-coordinates; first level m with a start in W_m = [k+F_{m-1}, B(m)];
# that phrase ends at B(m+1); every later phrase is [B(n), B(n+1)) and unforced; last forced end; formulas.
K = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
N = 400000
open("/tmp/fw_check.txt", "w").write(W[:K + N + 10])
def Mpred(k): return min(m for m in range(7, len(Fi)) if Fi[m - 4] >= k + 2)
phi = (1 + 5 ** 0.5) / 2
issues, nonef, exact, hist = [], [], 0, {}
# use 'forced' mode per k is too slow; use 'full' in batches via one process per k for small k, shifts for counts
o = subprocess.run([SAM, "shifts", str(K), str(N)], stdin=open("/tmp/fw_check.txt"), capture_output=True, check=True).stdout.decode()
last = {int(l.split()[0]): int(l.split()[2]) for l in o.split("\n") if l}
nf = {int(l.split()[0]): int(l.split()[1]) for l in o.split("\n") if l}
for k in range(K):
    if nf[k] == 0: nonef.append(k); continue
    M = Mpred(k)
    pred = Fi[M + 1] - 2 - k
    if last[k] == pred: exact += 1
    else: issues.append(("exact", k, last[k], pred))
    if last[k] > (phi ** 6 - 1) * (k + 1) + 1: issues.append(("bound", k, last[k]))
    if pred > N - 1000: issues.append(("prefix too short", k))
print("P3 shifts k < %d, prefix %d: no forced phrase for k in %s; last forced end = F_{M+1} - 2 - k with M = min{m: F_{m-4} >= k+2} for %d of %d shifts with forced phrases; issues %s" % (K, N, nonef, exact, K - len(nonef), issues[:10]))

# --- P4: synchronisation structure on k < 2000 from full factorisations (prefix long enough for 4 levels past sync)
probs, synclev = [], {}
for k in range(2000):
    M = Mpred(k) if k >= 1 else 7
    L = B(M + 5) - k
    u = W[k:k + L]
    ph = samfull(u)
    starts = [(x + k, Lx, fo) for x, Lx, fo in ph[:-1]]
    sset = {s for s, _, _ in starts}
    hit = None
    for m in range(6, M + 4):
        if k + Fi[m - 1] <= B(m) and any(k + Fi[m - 1] <= s <= B(m) for s in sset):
            hit = m; break
    if hit is None: probs.append(("no sync", k)); continue
    synclev[k] = hit
    if k >= 2 and hit != M: probs.append(("sync level", k, hit, M))
    X = min(s for s in sset if k + Fi[hit - 1] <= s <= B(hit))
    for s, Lx, fo in starts:
        if s == X and s + Lx != B(hit + 1): probs.append(("sync phrase end", k))
        if s >= B(hit + 1):
            n = next(n for n in range(hit + 1, M + 6) if B(n) == s) if s in {B(n) for n in range(hit + 1, M + 6)} else None
            if n is None or s + Lx != B(n + 1) or fo: probs.append(("after sync", k, s, Lx, fo))
        if fo and s + Lx > B(hit + 1): probs.append(("forced after sync", k))
print("P4 full factorisations k < 2000 (prefix to B(M+5)): first window hit at level M for every k >= 2 (k = 0, 1 sync earlier), sync phrase ends at B(M+1), all later phrases are [B(n), B(n+1)) unforced; problems", probs[:10])

# --- P5: two Sturmian words of slope 1/phi^2 that are not shifts of f: a.f and b.f (f is left special), prefix 300 000
for name, u in (("a.f", "a" + W[:299999]), ("b.f", "b" + W[:299999])):
    ph = samfull(u)
    print("P5 %s, prefix 300000: forced phrases (x len) %s" % (name, [(x, L) for x, L, fo in ph[:-1] if fo]))
