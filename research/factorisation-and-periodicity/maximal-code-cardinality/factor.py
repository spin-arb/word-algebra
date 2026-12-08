"""R3: for each 'neither' code in the given maxcodes.py output files, search finite sets P (eps in P,
P among proper prefixes of X, 2 <= |P| <= m/2 dividing m = (n-1)/(k-1)), force S by left division
and accept iff S is a finite set with X - 1 = P(A - 1)S verified by explicit multiplication."""
import sys, itertools
from collections import Counter

def mul(F, G):
    H = Counter()
    for u, x in F.items():
        for v, y in G.items():
            H[u + v] += x * y
    return Counter({w: c for w, c in H.items() if c})

def try_P(P, X, A, L):
    Qp = Counter()                      # Q' = P A - P + 1  (Q = P(A-1) = -1 + Q')
    for p in P:
        for a in A:
            Qp[p + a] += 1
        if p:
            Qp[p] -= 1
    R = Counter(X); R[""] -= 1
    S = {}
    for l in range(0, L + 1):
        for t in itertools.product(A, repeat=l):
            w = "".join(t)
            val = -R.get(w, 0)
            for i in range(1, l + 1):
                q = Qp.get(w[:i], 0)
                if q:
                    val += q * S.get(w[i:], 0)
            if val not in (0, 1):
                return None
            if val:
                if l == L:
                    return None
                S[w] = 1
    Pc = Counter({p: 1 for p in P})
    lhs = mul(mul(Pc, Counter({a: 1 for a in A}) + Counter({"": -1}) if False else
                  Counter({**{a: 1 for a in A}, "": -1})), Counter(S))
    lhs = Counter({w: c for w, c in lhs.items() if c})
    if lhs != R:
        return None
    return sorted(S, key=lambda w: (len(w), w))

def search(X, k):
    A = "abcdefgh"[:k]
    n = len(X); m = (n - 1) // (k - 1); L = max(map(len, X))
    pref = sorted({x[:i] for x in X for i in range(1, len(x))}, key=lambda w: (len(w), w))
    for d in range(2, m // 2 + 1):
        if m % d:
            continue
        for rest in itertools.combinations(pref, d - 1):
            P = ("",) + rest
            S = try_P(P, X, A, L)
            if S is not None:
                return P, S
    return None

tot = found = 0
for fn in sys.argv[1:]:
    k = None
    for line in open(fn):
        if line.startswith("k="):
            k = int(line.split()[0][2:])
        if "neither:" in line:
            X = line.split("neither:")[1].split()
            tot += 1
            r = search(X, k)
            if r:
                found += 1
                P, S = r
                print(f"k={k} n={len(X)} X={' '.join(X)} | P={{{', '.join(p or 'ε' for p in P)}}} S={{{', '.join(s or 'ε' for s in S)}}}")
            else:
                print(f"k={k} n={len(X)} X={' '.join(X)} | not found in restricted domain")
print(f"neither codes: {tot}; positive factorisation found: {found}")
