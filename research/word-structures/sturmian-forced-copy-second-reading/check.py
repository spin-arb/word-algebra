"""Second-reading witness: W1 (sam.c vs brute force) and W2 (Theorems 1-3 vs sam.c).
Run: python3 check.py /path/to/sam  (writes nothing; prints a summary)."""
import itertools, math, subprocess, sys

SAM = sys.argv[1]

def run_full(word):
    out = subprocess.run([SAM, "full"], input=word.encode(), capture_output=True, check=True).stdout.decode()
    O, N = [], []
    for line in out.split("\n"):
        if not line: continue
        t = line.split()
        if t[0] == "O": O.append(tuple(map(int, t[1:])))
        else: N.append(tuple(map(int, t[1:])))
    return O, N

def brute(word):
    n = len(word); O = []; x = 0
    while x < n:
        L = 0
        while x + L < n and any(word[s:s + L + 1] == word[x:x + L + 1] for s in range(x)):
            L += 1
        if L == 0: O.append((x, 1, 0, 0)); x += 1; continue
        f = word[x:x + L]
        forced = int(f not in word[:x])
        d = min(x - s for s in range(x) if word[s:s + L] == f)
        O.append((x, L, forced, d)); x += L
    N = []; x = 0
    while x < n:
        L = 0
        while x + L < n and word[x:x + L + 1] in word[:x]:
            L += 1
        L = max(L, 1); N.append((x, L)); x += L
    return O, N

# W1
fails = cases = 0
for m in range(1, 15):
    batch = ["".join(t) for t in itertools.product("ab", repeat=m)]
    # one sam call per word is slow; group words separated is impossible, so sample all for m <= 11, every word anyway
    for wd in batch:
        if m > 11 and int(wd.replace('a','0').replace('b','1'), 2) % 8: continue
        cases += 1
        if run_full(wd) != brute(wd): fails += 1
print(f"W1 sam.c vs brute force: {cases} binary words of length <= 14 (all for <= 11, the words whose binary value is 0 mod 8 for 12-14), failures {fails}")

def standard(ds, n):
    s_prev, s = "b", "a"
    for d in ds:
        s_prev, s = s, s * d + s_prev
        if len(s) >= n and len(s_prev) >= 1: pass
    return s_prev, s

def characteristic(ds, n):
    sp, s = "b", "a"; k = 0
    while len(s) < n:
        sp, s = s, s * ds[k] + sp; k += 1
    return s[:n]

def predict(ds, n):
    """Theorem 1 phrases (start, len, forced, dist) and Theorem 3 non-overlap pieces, complete up to n."""
    p = [1]; d1 = ds[0]; p.append(d1 + 1)
    for k in range(1, len(ds)): p.append(ds[k] * p[k] + p[k - 1])
    O = [(0, 1, 0, 0)]
    if d1 >= 2: O.append((1, d1 - 1, int(d1 >= 3), 1))
    O.append((d1, 1, 0, 0))
    x = p[1]; nn = 1
    while True:
        e = p[nn + 1] + p[nn] - 2          # i_{n+1}
        if e > n: break
        O.append((x, e - x, int(ds[nn] >= 2), p[nn])); x = e; nn += 1
    N = []
    for (s, L, f, dist) in O:
        if not f: N.append((s, L)); continue
        off, piece = 0, dist
        while off < L:
            q = min(piece, L - off); N.append((s + off, q)); off += q; piece *= 2
    return O, N, x

fails = cases = forced_seen = 0
for head in itertools.product(range(1, 7), repeat=5):
    for tail in (1, 2, 3):
        ds = list(head) + [tail] * 60
        n = 100000
        w = characteristic(ds, n)
        PO, PN, end = predict(ds, n)
        O, N = run_full(w)
        Oc = [t for t in O if t[0] + t[1] <= end]
        Nc = [t for t in N if t[0] + t[1] <= end]
        ok = Oc == PO and Nc == PN
        # z-count formula on prefix i_{N+1} = end
        Nlev = len([t for t in PO if t[0] >= ds[0] + 1])
        zs = Nlev + 2 + (ds[0] >= 2)
        extra = (ds[0] >= 3) * (math.ceil(math.log2(ds[0])) - 1) + sum(math.ceil(math.log2(ds[k] + 1)) - 1 for k in range(1, Nlev + 1))
        ok = ok and len(Oc) == zs and len(Nc) - len(Oc) == extra
        forced_seen += sum(t[2] for t in Oc)
        cases += 1; fails += not ok
        if not ok and fails <= 3: print("FAIL", head, tail, Oc[:8], PO[:8])
print(f"W2 Theorems 1-3 on {cases} directive prefixes, length 100000: failures {fails}; forced phrases seen {forced_seen}")
