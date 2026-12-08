"""R3/R4: exhaustive search for two-morphism subset families with ONE slot per coordinate,
constants interleaved: u = k0 x1 k1 x2 ... xd kd (coordinates in positional order, WLOG
because labels are arbitrary). Images over {a,b}; length caps from argv.
Depth d: g1(u_M) = g2(u_M) for every proper M subset of {1..d}, != for M = {1..d}."""
import itertools, sys, time

def words(L):
    out = [""]
    for n in range(1, L + 1):
        out += ["".join(t) for t in itertools.product("ab", repeat=n)]
    return out

def side(ks, xs, M, s):
    """ks: d+1 constant pairs; xs: up to d slot pairs (missing slots read as empty)."""
    out = ks[0][s]
    for i in range(len(ks) - 1):
        if i + 1 in M and i < len(xs):
            out += xs[i][s]
        out += ks[i + 1][s]
    return out

def eq(ks, xs, M):
    return side(ks, xs, M, 0) == side(ks, xs, M, 1)

def search(d, Lk, Lx, limit=5):
    K = [(a, b) for a in words(Lk) for b in words(Lk)]
    X = [(a, b) for a in words(Lx) for b in words(Lx) if a != b or True]
    found = []; nconst = 0
    for ks in itertools.product(K, repeat=d + 1):
        if side(ks, [], set(), 0) != side(ks, [], set(), 1):
            continue
        nconst += 1
        def rec(xs):
            i = len(xs) + 1
            for x in X:
                xs2 = xs + [x]
                ok = True
                # all subsets M of {1..i} containing i: proper (wrt d) must be equal
                for k in range(0, i):
                    for M in itertools.combinations(range(1, i), k):
                        Mi = set(M) | {i}
                        full = (len(Mi) == d)
                        e = eq(ks, xs2 + [("", "")] * (d - i), Mi)
                        if full == e:
                            ok = False; break
                    if not ok: break
                if not ok: continue
                if i == d:
                    found.append((ks, xs2))
                    if len(found) >= limit: return True
                elif rec(xs2):
                    return True
            return False
        if rec([]):
            break
    return found, nconst

if __name__ == "__main__":
    d, Lk, Lx = map(int, sys.argv[1:4])
    t = time.time()
    found, nconst = search(d, Lk, Lx)
    print(f"d={d} const-len<={Lk} slot-len<={Lx}: constant tuples satisfying E(empty) {nconst}; families found {len(found)} ({time.time()-t:.1f}s)")
    for ks, xs in found:
        print("  k:", ks, " x:", xs)
