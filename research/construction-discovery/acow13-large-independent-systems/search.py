"""(S) Bounded search for layered selection families of depth d (LOG.md item S).
A family w[l][i] (layers l<L, positions i<d) has depth d if for every proper subset M of
positions, f(M) = prod_l prod_{i in M} w[l][i] (positions in increasing order inside a layer)
lies in r^* for one primitive r, while f(full) does not.  Symmetric case: w[l][i] = w[l]."""
import itertools, sys, time

def prim_root(w):
    n = len(w)
    for p in range(1, n+1):
        if n % p == 0 and w[:p] * (n//p) == w:
            return w[:p]
def words(maxlen, alph="ab", empty=True):
    out = [""] if empty else []
    for L in range(1, maxlen+1):
        out += ["".join(t) for t in itertools.product(alph, repeat=L)]
    return out
def in_root(w, r):
    return len(w) % len(r) == 0 and r * (len(w)//len(r)) == w

def depth_ok(fam, d):
    L = len(fam)
    r = None
    for size in range(d):          # proper subsets
        for M in itertools.combinations(range(d), size):
            f = "".join(fam[l][i] for l in range(L) for i in M)
            if not f: continue
            if r is None: r = prim_root(f)
            elif not in_root(f, r): return False
    if r is None: return False
    full = "".join(fam[l][i] for l in range(L) for i in range(d))
    return not in_root(full, r)

def sym(d, L, maxlen):
    W = words(maxlen); hits = []
    for ws in itertools.product(W, repeat=L):
        fam = [[w]*d for w in ws]
        if depth_ok(fam, d): hits.append(ws)
    return hits

def gen(d, L, maxlen, limit=None):
    W = words(maxlen); hits = 0; first = []
    for flat in itertools.product(W, repeat=d*L):
        fam = [flat[l*d:(l+1)*d] for l in range(L)]
        if depth_ok(fam, d):
            hits += 1
            if len(first) < 3: first.append(fam)
    return hits, first
if __name__ == "__main__":
    t0 = time.time()
    for d in (3, 4, 5):
        for L in range(1, 5):
            ml = 3 if L <= 4 else 2
            h = sym(d, L, ml)
            print(f"symmetric d={d} L={L} |w|<={ml}: {len(h)} families; first: {h[:4]}", flush=True)
    print(f"time {time.time()-t0:.1f}s", flush=True)

    for (d, L, ml) in [(3, 2, 2), (3, 3, 1), (4, 2, 2), (4, 3, 1)]:
        t = time.time()
        print(f"general d={d} L={L} |w|<={ml}:", gen(d, L, ml), f"{time.time()-t:.0f}s", flush=True)
