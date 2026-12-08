"""R3/R4 general patterns: a pattern is a sequence of coordinate labels (0 = constant).
Assign image pairs coordinate by coordinate (constants first), pruning by every subset
equation that is fully determined. Images over {a,b}, length <= Lx (slots), <= Lk (constants).
Prints the first family found per pattern, or none."""
import itertools, sys, time

def words(L):
    out = [""]
    for n in range(1, L + 1):
        out += ["".join(t) for t in itertools.product("ab", repeat=n)]
    return out

def check_family(pattern, imgs, d):
    """independent re-check of depth d (used to confirm hits)."""
    for k in range(d + 1):
        for M in itertools.combinations(range(1, d + 1), k):
            S = set(M) | {0}
            s1 = "".join(imgs[j][0] for j, c in enumerate(pattern) if c in S)
            s2 = "".join(imgs[j][1] for j, c in enumerate(pattern) if c in S)
            if (s1 == s2) != (k < d):
                return False
    return True

def search(pattern, d, Lk, Lx):
    W = {0: words(Lk)}
    Wx = words(Lx)
    pos = {c: [j for j, cc in enumerate(pattern) if cc == c] for c in range(d + 1)}
    def pairs(c):
        ws = W[0] if c == 0 else Wx
        return [(a, b) for a in ws for b in ws]
    imgs = [None] * len(pattern)
    def ok_upto(c):
        # check all subsets M of {1..c} containing c (or M=empty when c=0)
        Ms = [()] if c == 0 else [M + (c,) for k in range(c) for M in itertools.combinations(range(1, c), k)]
        for M in Ms:
            S = set(M) | {0}
            s1 = "".join(imgs[j][0] for j, cc in enumerate(pattern) if cc in S)
            s2 = "".join(imgs[j][1] for j, cc in enumerate(pattern) if cc in S)
            full = len(M) == d
            if (s1 == s2) == full:
                return False
        return True
    def rec(c):
        slots = pos[c]
        for choice in itertools.product(pairs(c), repeat=len(slots)):
            for j, pr in zip(slots, choice):
                imgs[j] = pr
            if ok_upto(c):
                if c == d or rec(c + 1):
                    return True
        return False
    return list(imgs) if rec(0) else None

def patterns(profile, nconst):
    labels = [c for c, k in enumerate(profile, 1) for _ in range(k)] + [0] * nconst
    seen = set()
    for p in itertools.permutations(labels):
        if p in seen: continue
        seen.add(p); yield p

if __name__ == "__main__":
    d = int(sys.argv[1]); Lk, Lx = int(sys.argv[2]), int(sys.argv[3]); nconst = int(sys.argv[4])
    profile = tuple(int(x) for x in sys.argv[5].split(","))
    t = time.time(); hits = 0; tried = 0
    for p in patterns(profile, nconst):
        # canonical: first occurrences of coordinates in increasing order (labels arbitrary)
        firsts = [p.index(c) for c in range(1, d + 1)]
        if firsts != sorted(firsts): continue
        tried += 1
        f = search(p, d, Lk, Lx)
        if f:
            assert check_family(p, f, d)
            hits += 1
            print("HIT", p, f); break
    print(f"d={d} profile={profile} const={nconst} Lk={Lk} Lx={Lx}: patterns {tried}, hits {hits} ({time.time()-t:.1f}s)")
