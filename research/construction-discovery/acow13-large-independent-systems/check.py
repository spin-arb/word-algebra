"""Exact finite checks for acow ch. 13 secs. 13.3-13.4 (items A-H of LOG.md).
Run: python3 check.py > check.out"""
import itertools, sys
from functools import reduce

def subst(word, sol):
    return "".join(sol[v] for v in word)

def check_system(eqs, witness_for, label):
    """eqs: dict key -> (lhs list of vars, rhs list of vars); witness_for(key) -> dict var->word.
    Verify each witness fails exactly its own equation. Returns count."""
    bad = 0
    for k0 in eqs:
        sol = witness_for(k0)
        for k, (l, r) in eqs.items():
            ok = subst(l, sol) == subst(r, sol)
            if (k == k0) == ok:
                bad += 1
                print(f"  FAIL {label}: witness {k0} on eq {k}: holds={ok}")
    return bad

out = []
# ---------- (A) Example 13.3.2 and Thm 13.3.3(ii) ----------
for n in range(1, 6):
    eqs = {}
    for j in range(1, n+1):
        for k in range(1, n+1):
            mid = [f"p{j}", f"z{k}", f"q{j}"]
            eqs[(j, k)] = (["x"] + mid + ["y"], ["y"] + mid + ["x"])
    def wit(key, n=n):
        j0, k0 = key
        s = {"x": "bbab", "y": "b"}
        for t in range(1, n+1):
            s[f"p{t}"] = "ba" if t == j0 else "bab"
            s[f"z{t}"] = "babb" if t == k0 else "b"
            s[f"q{t}"] = "ba" if t == j0 else "a"
        return s
    b = check_system(eqs, wit, f"13.3.2 n={n}")
    print(f"A Example 13.3.2 n={n}: {len(eqs)} equations, {3*n+2} unknowns, witness failures {b}")
for n in range(1, 5):
    eqs = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            for k in range(1, n+1):
                mid = [f"p{j}", f"z{k}", f"q{j}"]
                eqs[(i, j, k)] = ([f"x{i}"] + mid + [f"y{i}"], [f"y{i}"] + mid + [f"x{i}"])
    def wit(key, n=n):
        i0, j0, k0 = key
        s = {}
        for t in range(1, n+1):
            s[f"x{t}"] = "bbab" if t == i0 else "a"
            s[f"y{t}"] = "b" if t == i0 else "a"
            s[f"p{t}"] = "ba" if t == j0 else "bab"
            s[f"z{t}"] = "babb" if t == k0 else "b"
            s[f"q{t}"] = "ba" if t == j0 else "a"
        return s
    b = check_system(eqs, wit, f"13.3.3(ii) n={n}")
    # rank-2 solution: x_i = y_i
    s = {v: "" for v in []}
    print(f"A Thm 13.3.3(ii) system E' n={n}: {len(eqs)} equations, {5*n} unknowns, witness failures {b}")

# ---------- (B) Example 13.3.4 and (C) explicit n^4 monoid system ----------
def layered(j, k, l):
    return [f"x{j}", f"p{k}", f"q{l}", f"x'{j}", f"p'{k}", f"q'{l}", f"x''{j}", f"p''{k}", f"q''{l}"]
def wit1334(j0, k0, l0, n):
    s = {}
    for t in range(1, n+1):
        for pre in ["x", "p", "q", "x'", "p'", "q'", "x''", "p''", "q''"]:
            s[f"{pre}{t}"] = ""
    for pre, w in [("", "ab"), ("'", "a"), ("''", "ba")]:
        s[f"x{pre}{j0}"] = w; s[f"p{pre}{k0}"] = w; s[f"q{pre}{l0}"] = w
    return s
for n in range(1, 5):
    eqs = {(j, k, l): (["y"] + layered(j, k, l), layered(j, k, l) + ["y"])
           for j in range(1, n+1) for k in range(1, n+1) for l in range(1, n+1)}
    def wit(key, n=n):
        s = wit1334(*key, n); s["y"] = "ababa"; return s
    b = check_system(eqs, wit, f"13.3.4 n={n}")
    print(f"B Example 13.3.4 n={n}: {len(eqs)} equations, {9*n+1} unknowns, witness failures {b}")
for n in range(1, 4):
    eqs = {(h, j, k, l): ([f"y{h}"] + layered(j, k, l), layered(j, k, l) + [f"y{h}"])
           for h in range(1, n+1) for j in range(1, n+1) for k in range(1, n+1) for l in range(1, n+1)}
    def wit(key, n=n):
        h0, j0, k0, l0 = key
        s = wit1334(j0, k0, l0, n)
        for t in range(1, n+1):
            s[f"y{t}"] = "ababa" if t == h0 else ""
        return s
    b = check_system(eqs, wit, f"C n={n}")
    # rank-2 solution over {a,b}: all y = eps, x1 = a, p1 = b, others eps
    s = wit1334(1, 1, 1, n)
    for v in s: s[v] = ""
    for t in range(1, n+1): s[f"y{t}"] = ""
    s["x1"] = "a"; s["p1"] = "b"
    allok = all(subst(l, s) == subst(r, s) for (l, r) in eqs.values())
    print(f"C explicit n^4 system n={n}: {len(eqs)} equations, {10*n} unknowns, witness failures {b}; rank-2 solution (y=eps, x1=a, p1=b) solves all: {allok}")

# ---------- (E) Thm 13.3.6 free group ----------
def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return "".join(st)
def inv(w):
    return "".join(c.swapcase() for c in reversed(w))
def comm(u, v):  # [u,v] = u^-1 v^-1 u v
    return red(inv(u) + inv(v) + u + v)
for n in range(2, 9):
    fails = 0; maxlen = 0
    for j in range(1, n+1):
        X, Y, Z = "a", "a"*j, "b"   # x=a, y=a^j, z=b (and bars are inverses)
        v = {k: red(inv(Z)*k + X*k + inv(Y) + Z*k) for k in range(1, n+1)}
        for i in range(1, n+1):
            seq = [v[k] for k in range(1, n+1) if k != i]
            w = reduce(comm, seq)
            maxlen = max(maxlen, len(w))
            trivial = (w == "")
            if trivial != (i != j):
                fails += 1
    print(f"E Thm 13.3.6 n={n}: w_i trivial iff i != j for all i,j: {fails == 0} (max reduced length {maxlen})")

# ---------- (F) Problem 13.3.3 roots of unity ----------
primes = [2, 3, 5, 7, 11, 13, 17, 19]
for N in range(1, 9):
    P = primes[:N]
    m = [reduce(lambda a, b: a*b, [p for t, p in enumerate(P) if t != i], 1) for i in range(N)]
    ok = True
    for j, pj in enumerate(P):
        for i in range(N):
            # z primitive pj-th root: z^(1+m_i) = z iff pj | m_i
            holds = (m[i] % pj == 0)
            if holds != (i != j): ok = False
    print(f"F Problem 13.3.3 N={N}: system x^(1+m_i)=x, m_i=prod_(t!=i) p_t, independent via primitive p_j-th roots: {ok}")

# ---------- (G) Example 13.4.1 ----------
def yset(n):
    M = 2*n + 2
    return {(i, j) for i in range(M+1) for j in range(M+1)
            if (i + j < n) or (j >= n+1) or (i >= n+1)}
def equal_threshold(n, imax):
    M = 2*n + 2; Y = yset(n); R = range(0, 2*M + 1)
    byp = {}
    for (p, q) in Y: byp.setdefault(p, set()).add(q)
    res = {}
    # after reading r_0
    layer = set()
    for r0 in R:
        S = frozenset(q for s in range(M+1) for q in byp.get(r0 - s, ()))
        layer.add(S)
    for i in range(1, imax+1):
        ok = all(any(0 <= r - q <= M for q in S) for S in layer for r in R)
        res[i] = ok
        new = set()
        for S in layer:
            for r in R:
                new.add(frozenset(q2 for q in S for q2 in byp.get(r - q, ())))
        layer = new
    return res
def member_y(word_runs, n):
    """runs r_0..r_i of a word with i b's; is it in sigma_n(x y^i x)?"""
    M = 2*n + 2; Y = yset(n); byp = {}
    for (p, q) in Y: byp.setdefault(p, set()).add(q)
    S = {q for s in range(M+1) for q in byp.get(word_runs[0] - s, ())}
    for r in word_runs[1:-1]:
        S = {q2 for q in S for q2 in byp.get(r - q, ())}
    return any(0 <= word_runs[-1] - q <= M for q in S)
for n in range(1, 7):
    res = equal_threshold(n, n + 3)
    eq_is = [i for i, v in res.items() if v]
    runs = [0] + [n]*n + [0]
    print(f"G Example 13.4.1 n={n}: i with sigma_n(xy^ix)=sigma_n(xz^ix) among 1..{n+3}: {eq_is}; (ba^n)^n b in sigma_n(xy^(n+1)x): {member_y(runs, n)}")

# ---------- (H) Example 13.4.3 ----------
import re
def in_I(w):
    for mt in re.finditer(r"(?=a(b+)a(b+)a)", w):
        k, j = len(mt.group(1)), len(mt.group(2))
        if 1 <= j <= k: return True
    return False
def rees_eq(u, v):
    return u == v or (in_I(u) and in_I(v))
fails = 0
for m in range(1, 7):
    for k in range(1, 7):
        for j in range(1, m+1):
            u = "a" + "b"*(m*k) + "a" + "b"*j + "a"
            if not rees_eq(u, u + "a"): fails += 1
    u = "a" + "b"*m + "a" + "b"*(m+1) + "a"
    if rees_eq(u, u + "a"): fails += 1
print(f"H Example 13.4.3: sigma (x=a,y=b^m,z=b) solves all (k<=6, j<=m) and not (1,m+1), m<=6: {fails == 0}")
