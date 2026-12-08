"""R5: D0L agreement lengths. For morphisms alpha != beta over an alphabet of size k with image
lengths <= L and words w of length 1..m, the first failure index N (alpha^N(w) != beta^N(w)),
computed for i <= IMAX or until a term exceeds MAXLEN letters (then 'undetermined').
Exact for every instance that fails within range."""
import itertools, sys, collections

def words(alph, L, minlen=0):
    out = []
    for n in range(minlen, L + 1):
        out += ["".join(t) for t in itertools.product(alph, repeat=n)]
    return out

def run(k, L, m, IMAX=10, MAXLEN=4000):
    alph = "abc"[:k]
    imgs = words(alph, L)
    morphs = [dict(zip(alph, t)) for t in itertools.product(imgs, repeat=k)]
    ws = words(alph, m, 1)
    dist = collections.Counter(); witnesses = {}; undet = 0; never = 0
    # group by image of w to cut pairs: alpha(w) == beta(w) needed for N >= 2
    for w in ws:
        groups = collections.defaultdict(list)
        for idx, h in enumerate(morphs):
            groups["".join(h[x] for x in w)].append(idx)
        total_pairs = len(morphs) * (len(morphs) - 1)
        agreeing = 0
        for key, g in groups.items():
            for i1 in g:
                for i2 in g:
                    if i1 == i2: continue
                    agreeing += 1
                    a, b = morphs[i1], morphs[i2]
                    u = v = key
                    N = None
                    for i in range(2, IMAX + 1):
                        u = "".join(a[x] for x in u); v = "".join(b[x] for x in v)
                        if u != v: N = i; break
                        if len(u) > MAXLEN: N = "undet"; break
                    if N is None: never += 1
                    elif N == "undet": undet += 1
                    else:
                        dist[N] += 1
                        if N not in witnesses: witnesses[N] = (a, b, w)
        dist[1] += total_pairs - agreeing
    return dist, witnesses, never, undet

if __name__ == "__main__":
    k, L, m = map(int, sys.argv[1:4])
    dist, wit, never, undet = run(k, L, m)
    print(f"alphabet {k}, image length <= {L}, |w| in 1..{m}, alpha != beta")
    print("first-failure index N: count", dict(sorted(dist.items())))
    print(f"no failure up to i = 10: {never}; undetermined (term > 4000 letters): {undet}")
    for N in sorted(wit): print(f"  witness N={N}: alpha={wit[N][0]} beta={wit[N][1]} w={wit[N][2]}")
