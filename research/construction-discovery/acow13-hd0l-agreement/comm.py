"""Commutation families (gamma1 = gamma2 on X-slots): a pattern of coordinate labels and one
word per slot; f(M) = product over slots with label in M. Depth d: all nonempty f(M), M proper,
share one primitive root rho (and at least one is nonempty), and f(full) is not a power of rho.
Adding the commutation coordinate (c -> (rho, eps), d -> (eps, rho)) gives a two-morphism
family of depth d+1 (selection lemma / R1)."""
import itertools, sys, time

def words(L, alph="ab"):
    out = []
    for n in range(1, L + 1):
        out += ["".join(t) for t in itertools.product(alph, repeat=n)]
    return out

def root(w):
    n = len(w)
    for p in range(1, n + 1):
        if n % p == 0 and w[:p] * (n // p) == w:
            return w[:p]

def depth_ok(pattern, imgs, d):
    rho = None
    for k in range(1, d):
        for M in itertools.combinations(range(1, d + 1), k):
            f = "".join(imgs[j] for j, c in enumerate(pattern) if c in M)
            if f:
                r = root(f)
                if rho is None: rho = r
                elif r != rho: return None
    if rho is None: return None
    full = "".join(imgs)
    if full and root(full) == rho: return None
    if not full: return None
    return rho

def patterns(profile):
    labels = [c for c, k in enumerate(profile, 1) for _ in range(k)]
    seen = set()
    for p in itertools.permutations(labels):
        if p in seen: continue
        seen.add(p)
        firsts = [p.index(c) for c in range(1, len(profile) + 1)]
        if firsts == sorted(firsts): yield p

def search(profile, L, eps=True):
    d = len(profile)
    W = ([""] if eps else []) + words(L)
    hits = []
    for p in patterns(profile):
        for imgs in itertools.product(W, repeat=len(p)):
            if imgs[0] == "" : continue  # leading empty slot = shorter pattern
            r = depth_ok(p, imgs, d)
            if r:
                return p, imgs, r
    return None

if __name__ == "__main__":
    L = int(sys.argv[1]); profile = tuple(int(x) for x in sys.argv[2].split(","))
    t = time.time()
    h = search(profile, L)
    print(f"profile={profile} L<={L}: {'HIT ' + str(h) if h else 'none'} ({time.time()-t:.1f}s)", flush=True)
