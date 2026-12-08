"""Pruned version of comm.py: assign slot words coordinate by coordinate; after coordinate c,
every nonempty f(M) with M a subset of {1..c} containing c (proper w.r.t. d) must have the
common primitive root; at c = d the full product must not. Exhaustive over patterns
(canonical labelling) and slot words over {a,b} of length <= L (empty allowed)."""
import itertools, sys, time
from comm import root, patterns, depth_ok

def words(L):
    out = [""]
    for n in range(1, L + 1):
        out += ["".join(t) for t in itertools.product("ab", repeat=n)]
    return out

def search(profile, L):
    d = len(profile); W = words(L)
    for p in patterns(profile):
        pos = {c: [j for j, cc in enumerate(p) if cc == c] for c in range(1, d + 1)}
        imgs = [""] * len(p)
        def rec(c, rho):
            for choice in itertools.product(W, repeat=len(pos[c])):
                for j, w in zip(pos[c], choice): imgs[j] = w
                r = rho; ok = True
                for k in range(c):
                    for M in itertools.combinations(range(1, c), k):
                        S = set(M) | {c}
                        f = "".join(imgs[j] for j, cc in enumerate(p) if cc in S)
                        if len(S) == d:
                            if not f or (r is not None and root(f) == r) or r is None: ok = False
                        elif f:
                            rf = root(f)
                            if r is None: r = rf
                            elif rf != r: ok = False
                        if not ok: break
                    if not ok: break
                if ok:
                    if c == d:
                        return (p, tuple(imgs), r)
                    res = rec(c + 1, r)
                    if res: return res
            for j in pos[c]: imgs[j] = ""
            return None
        res = rec(1, None)
        if res:
            assert depth_ok(res[0], res[1], d) == res[2]
            return res
    return None

if __name__ == "__main__":
    L = int(sys.argv[1]); profile = tuple(int(x) for x in sys.argv[2].split(","))
    t = time.time(); h = search(profile, L)
    print(f"profile={profile} L<={L}: {'HIT ' + str(h) if h else 'none'} ({time.time()-t:.1f}s)", flush=True)
