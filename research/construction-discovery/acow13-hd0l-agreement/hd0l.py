"""R1/R2: cycle reduction from a two-morphism subset family to an HD0L instance; exact checks.
A family is a list of slots (coord, g1, g2); coord 0 = always present."""
import itertools, math, sys

R = "ababa"
LAYERS = ["ab", "a", "ba"]
# Example 13.3.4 with the y coordinate (coord 4): u = c X1 X2 X3 (layer 1) ... (layer 3) d
FAMILY4 = [(4, R, "")] + [(i, w, w) for w in LAYERS for i in (1, 2, 3)] + [(4, "", R)]

def apply(fam, M):
    s1 = "".join(g1 for c, g1, g2 in fam if c == 0 or c in M)
    s2 = "".join(g2 for c, g1, g2 in fam if c == 0 or c in M)
    return s1, s2

def depth_ok(fam, d):
    full = set(range(1, d + 1))
    for k in range(d + 1):
        for M in itertools.combinations(range(1, d + 1), k):
            s1, s2 = apply(fam, set(M))
            if (s1 == s2) != (k < d):
                return False
    return True

def build(fam, p):
    """Return (alphabet list, alpha dict, gamma1, gamma2, w). Letters are tuples."""
    d = len(p); P = math.prod(p)
    target = [(P - 1) % pi for pi in p]
    alpha, g1, g2, alph, w = {}, {}, {}, [], []
    for si, (c, a1, a2) in enumerate(fam):
        if c == 0:
            L = ("s", si, 0); alph.append(L); alpha[L] = [L]; g1[L] = a1; g2[L] = a2; w.append(L)
            continue
        pi = p[c - 1]
        for j in range(pi):
            L = ("s", si, j); alph.append(L)
            alpha[L] = [("s", si, (j + 1) % pi)]
            g1[L] = a1 if j == target[c - 1] else ""
            g2[L] = a2 if j == target[c - 1] else ""
        w.append(("s", si, 0))
    return alph, alpha, g1, g2, w

def agreement_length(alpha, beta, g1, g2, w, imax, maxlen=10**6):
    u, v = list(w), list(w)
    for i in range(imax + 1):
        if "".join(g1[x] for x in u) != "".join(g2[x] for x in v):
            return i
        u = [y for x in u for y in alpha[x]]; v = [y for x in v for y in beta[x]]
        if len(u) > maxlen or len(v) > maxlen:
            return None
    return None  # no failure up to imax

def coprime(p):
    return all(math.gcd(a, b) == 1 for a, b in itertools.combinations(p, 2))

if __name__ == "__main__":
    assert depth_ok(FAMILY4, 4), "family not depth 4"
    print("FAMILY4 depth 4: ok; slots per coordinate:",
          {c: sum(1 for s in FAMILY4 if s[0] == c) for c in (1, 2, 3, 4)})
    insts = set()
    for p in itertools.product(range(1, 31), repeat=4):
        if sum(p) <= 30 and math.prod(p) <= 2500 and coprime(p):
            insts.add(p)
    insts |= {(2, 3, 5, 7), (3, 4, 5, 7)}
    fails = 0; best = {}
    for p in sorted(insts):
        alph, alpha, g1, g2, w = build(FAMILY4, p)
        P = math.prod(p)
        N = agreement_length(alpha, alpha, g1, g2, w, P + 2)
        ok = (N == P - 1)
        fails += not ok
        n = len(alph)
        if ok and (n not in best or N > best[n][0]):
            best[n] = (N, p)
        if not ok:
            print("MISMATCH", p, N, P - 1)
    print(f"instances {len(insts)}; mismatches {fails}")
    print("n\tbest N found\tp")
    m = 0
    for n in sorted(best):
        if best[n][0] > m:
            m = best[n][0]; print(f"{n}\t{best[n][0]}\t{best[n][1]}")
    for p in [(2, 3, 5, 7), (3, 4, 5, 7)]:
        alph, *_ = build(FAMILY4, p)
        print("instance", p, "n =", len(alph), "N =", math.prod(p) - 1)
