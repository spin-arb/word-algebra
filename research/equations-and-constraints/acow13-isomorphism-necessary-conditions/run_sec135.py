"""H6-H11: Problem 13.2.1, Examples 13.5.11, 13.5.7, Theorem 13.5.1(ii), Example 13.5.3, Problem 13.1.2.
Usage: python3 run_sec135.py > runs/sec135.txt"""
import time
from itertools import product, combinations
from collections import defaultdict

t0 = time.time()

# ------------------------------------------------------------------ H6
def tmonoid(n):
    return list(product(range(n), repeat=n))

def comp(f, g):  # f then g
    return tuple(g[f[i]] for i in range(len(f)))

def powers(x, N):
    p = [None, x]
    for _ in range(2, N + 1):
        p.append(comp(p[-1], x))
    return p

for n in (3, 4):
    T = tmonoid(n)
    P = {x: powers(x, 4 + 12 * 4) for x in T}
    res = {}
    for k in range(0, 5):
        for m in range(1, 5):
            fails = 0; example = None
            idx_sub = [k + j * m for j in range(k)]
            idx_all = [k + j * m for j in range(13) if k + j * m >= 1]
            for x in T:
                px = P[x]
                for y in T:
                    py = P[y]
                    if all(px[i] == py[i] for i in idx_sub):
                        bad = [i for i in idx_all if px[i] != py[i]]
                        if bad:
                            fails += 1
                            if example is None: example = (x, y, bad[0])
            res[(k, m)] = (fails, example)
    for (k, m), (f, ex) in sorted(res.items()):
        if f or k == 0:
            print(f"H6 T_{n} k={k} m={m}: {f} failing pairs; first {ex}")
    print(f"H6 T_{n}: k>=1 failures: {sum(f for (k,m),(f,_) in res.items() if k>=1)} over k<=4, m<=4")

# ------------------------------------------------------------------ H7  Baumslag-Solitar <a,b | a^-1 b^2 a = b^3>
def bs_reduce(tokens):
    """tokens: 'a', 'A' or int (power of b). Britton reduction by a stack."""
    st = []
    for t in tokens:
        if isinstance(t, int):
            if t == 0: continue
            if st and isinstance(st[-1], int):
                s = st.pop() + t
                if s: st.append(s)
            else:
                st.append(t)
            continue
        # stable letter t
        e = 0; pinched = False
        if st and isinstance(st[-1], int):
            e = st[-1]
            if len(st) >= 2 and st[-2] != t:
                s = st[-2]
                if s == 'A' and t == 'a' and e % 2 == 0:
                    st.pop(); st.pop(); pinched = True; new = 3 * e // 2
                elif s == 'a' and t == 'A' and e % 3 == 0:
                    st.pop(); st.pop(); pinched = True; new = 2 * e // 3
        elif st and st[-1] != t and not isinstance(st[-1], int):
            st.pop(); continue  # free cancellation a A / A a (e = 0)
        if pinched:
            if st and isinstance(st[-1], int):
                s = st.pop() + new
                if s: st.append(s)
            elif new:
                st.append(new)
        else:
            st.append(t)
    return st

def tok(word):  # word over a,A,b,B
    return [c if c in 'aA' else (1 if c == 'b' else -1) for c in word]

def fg_mul(*gs):
    out = []
    for g in gs:
        for c in g:
            if out and out[-1] == c.swapcase(): out.pop()
            else: out.append(c)
    return "".join(out)
inv = lambda g: g[::-1].swapcase()
comm = lambda g, h: fg_mul(inv(g), inv(h), g, h)

def subst(word, m):  # free-group morphism on letters (lowercase images; uppercase = inverse)
    return fg_mul(*[m[c] if c.islower() else inv(m[c.lower()]) for c in word])

phi = {'a': 'a', 'b': 'bb'}
is1 = lambda w: bs_reduce(tok(w)) == []
print("H7 phi well defined (a^-1 b^4 a b^-6 = 1):", is1("Abbbbabbbbbb".replace("bbbbbb", "BBBBBB", 1) if False else fg_mul("Abbbba", "BBBBBB")))
print("H7 defining relation holds (A bb a BBB = 1):", is1("AbbaBBB"))
print("H7 phi([a,b^-1]) = b:", is1(fg_mul(subst(comm('a', 'B'), phi), 'B')))
g = comm(fg_mul('A', 'b', 'a'), 'b')
print("H7 g = [a^-1ba, b] =", g, "; reduced:", bs_reduce(tok(g)), "; g != 1:", not is1(g), "; phi(g) = 1:", is1(subst(g, phi)))
u = comm(fg_mul('X', 'y', 'x'), 'y')
psi = {'x': 'x', 'y': comm('x', 'Y')}
alpha = {'x': 'a', 'y': 'b'}
tab = {}
psij = u
for j in range(0, 6):
    if j: psij = subst(psij, psi)
    w = subst(psij, alpha)
    for i in range(0, 6):
        tab[(i, j)] = is1(w)
        w = subst(w, phi)
ok = all(tab[(i, j)] == (j < i) for i in range(6) for j in range(6) if j <= i)
print("H7 phi^i alpha psi^j (u) = 1 iff j < i, for 0 <= j <= i <= 5:", ok)
print("H7 (extra) j > i cases equal to 1:", [(i, j) for i in range(6) for j in range(6) if j > i and tab[(i, j)]])

# ------------------------------------------------------------------ H8  free monogenic inverse semigroup (Munn intervals)
def fim(x, y):
    l1, r1, t1 = x; l2, r2, t2 = y
    return (min(l1, t1 + l2), max(r1, t1 + r2), t1 + t2)
A_, B_ = (0, 1, 1), (-1, 0, -1)
def pw(x, n):
    r = x
    for _ in range(n - 1): r = fim(r, x)
    return r
N = 12
rel = all(fim(fim(A_, B_), A_) == A_ and fim(fim(B_, A_), B_) == B_ for _ in [0])
rel = rel and all(fim(fim(pw(A_, m), pw(B_, m + n)), pw(A_, n)) == fim(fim(pw(B_, n), pw(A_, n + m)), pw(B_, m))
                  for m in range(1, N + 1) for n in range(1, N + 1))
print("H8 presentation relations hold in the model (m, n <= 12):", rel)
e = {n: fim(pw(A_, n), pw(B_, n)) for n in range(1, N + 1)}
print("H8 a^n b^n idempotent:", all(fim(e[n], e[n]) == e[n] for n in e))
le = lambda x, y: fim(y, x) == x == fim(x, y)
print("H8 a^n b^n <= a^m b^m iff n >= m:", all(le(e[n], e[m]) == (n >= m) for n in e for m in e))
print("H8 x1^i x2^i y = y solved by y -> a^j b^j iff i <= j:",
      all((fim(fim(pw(A_, i), pw(B_, i)), e[j]) == e[j]) == (i <= j) for i in e for j in e))
print("H8 distinct idempotents a^n b^n:", len(set(e.values())) == N)

# ------------------------------------------------------------------ H9  Fin(A*), theta_k
W = ["", "a", "b", "aa", "ab", "ba", "bb"]
fam = [frozenset(c) for r in range(1, 8) for c in combinations(W, r)]
def setmul(X, Y): return frozenset(x + y for x in X for y in Y)
def cls(X, k): return frozenset(w for w in X if len(w) < k)
cong_ok = True
for k in range(0, 4):
    byc = defaultdict(list)
    for X in fam: byc[cls(X, k)].append(X)
    for grp in byc.values():
        X0 = grp[0]
        for Y in grp[1:]:
            for Z in fam:
                if cls(setmul(Z, X0), k) != cls(setmul(Z, Y), k) or cls(setmul(X0, Z), k) != cls(setmul(Y, Z), k):
                    cong_ok = False
print("H9 theta_k congruence on the family (k <= 3):", cong_ok)
maxlen = lambda X: max(map(len, X))
def sep(k_of):
    return [(sorted(X), sorted(Y)) for X, Y in combinations(fam, 2) if cls(X, k_of(X, Y)) == cls(Y, k_of(X, Y))]
f1 = sep(lambda X, Y: max(maxlen(X), maxlen(Y)))
f2 = sep(lambda X, Y: max(len(X), len(Y)))
f3 = sep(lambda X, Y: 1 + max(maxlen(X), maxlen(Y)))
print(f"H9 k = max word length: {len(f1)} unseparated pairs, e.g. {f1[:1]}")
print(f"H9 k = max cardinality: {len(f2)} unseparated pairs, e.g. {f2[:1]}")
print(f"H9 k = 1 + max word length: {len(f3)} unseparated pairs")

# ------------------------------------------------------------------ H10  trace monoids into P(k)
def lexnf(w, R):
    w = list(w); out = []
    while w:
        best = None
        for i, c in enumerate(w):
            if all((w[j], c) in R for j in range(i)):
                if best is None or c < w[best]: best = i
        out.append(w.pop(best))
    return tuple(out)
def tau(w, k, R):
    return tuple("".join('a' if c == j else ('' if (c, j) in R else 'b') for c in w) for j in range(k))
summary = []
for k in (2, 3, 4):
    pairs = list(combinations(range(k), 2))
    L = 7 if k <= 3 else 6
    allw = [w for n in range(0, L + 1) for w in product(range(k), repeat=n)]
    bad_rel = 0
    for mask in range(1 << len(pairs)):
        R = set()
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1: R |= {(i, j), (j, i)}
        img = {}
        for w in allw:
            t = lexnf(w, R); v = tau(w, k, R)
            if v in img and img[v] != t:
                bad_rel += 1; summary.append((k, sorted(R), w, img[v])); break
            img[v] = t
        # commutation of generators
        for i, j in pairs:
            ci = tau((i, j), k, R) == tau((j, i), k, R)
            if ci != ((i, j) in R): bad_rel += 1
    print(f"H10 k={k}: {1 << len(pairs)} relations, words <= {L}: failures {bad_rel}")
print("H10 first failures:", summary[:3])

# ------------------------------------------------------------------ H11  xy^iz = zy^ix
Wd = ["".join(t) for n in range(1, 7) for t in product("ab", repeat=n)]
cnt = {s: [0, 0] for s in [(1, 2), (1, 3), (2, 3)]}
for x in Wd:
    for z in Wd:
        for y in Wd:
            s = [x + y * i + z == z + y * i + x for i in (1, 2, 3)]
            for (p, q) in cnt:
                if s[p - 1] and s[q - 1]:
                    cnt[(p, q)][0] += 1
                    third = ({1, 2, 3} - {p, q}).pop()
                    if not s[third - 1]: cnt[(p, q)][1] += 1
print("H11 (subset: solutions of both, of which violate the third):", cnt)
print(f"elapsed {time.time() - t0:.1f}s")
