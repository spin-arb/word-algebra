#!/usr/bin/env python3
"""Checks for the k-chop investigation (see LOG.md). Run: python3 check.py > runs/check.out

Formulas are sets of fragments (tuples of ints). A formula with fragments of length <= 2 is a
digraph G: vertices = variables, edges = 2-letter fragments (loops allowed).

K1  2-chop family: every normalised pattern p, 2 <= |p| <= 9, <= 5 variables. The 2-chop c_2(p)
    is decided (a) by the source's reduction algorithm (Theorem 3.2.1, exhaustive search over
    free-set deletions, zimin.py) applied to the pattern f_1 z_1 f_2 ... z_{r-1} f_r of
    Problem 3.1.2, and (b) by the peeling criterion (delete eligible variables one at a time;
    avoidable iff something remains). Disagreements are listed.
K2  For each 2-chop the criterion calls unavoidable: the explicit lifting h of the law record
    (built step by step from the peeling sequence) is verified exactly: every h(fragment) is a
    factor of Z_t, t = number of peeling steps.
K3  For each 2-chop the criterion calls avoidable: the locked core H is locked (B(H) connected),
    and w(1) has no occurrence of c_2(p) with all |h(x)| <= 3 on a 4096-letter prefix (sanity).
K4  3-chops on the same family: source verdict; for irreducible ones, whether w(1) encounters
    them (|h(x)| <= 3, prefix 4096), with the exact witness re-verified; whether a locked
    sub-formula made of factors of fragments (same variables) exists.
K5  formula phase descent sanity: random locked formulas over <= 4 variables are not
    encountered by w(1) with |h(x)| <= 3.
"""
import sys, os, itertools, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'equations-and-constraints', 'zimin-avoidability'))
import zimin  # noqa: E402  (source reduction algorithm; patterns as tuples of ints)

sys.setrecursionlimit(10000)


# ---------- w(1) ----------
def w1(n):
    phi = {(0, 0): [(0, 0), (1, 0)], (0, 1): [(0, 0), (1, 1)],
           (1, 0): [(0, 1), (1, 0)], (1, 1): [(0, 1), (1, 1)]}
    w = [(0, 0)]
    while len(w) < n:
        w = [y for x in w for y in phi[x]]
    return tuple(w[:n])


W = w1(4096)


def factor_sets(w, maxlen):
    fs = set()
    for L in range(1, maxlen + 1):
        for i in range(len(w) - L + 1):
            fs.add(w[i:i + L])
    return fs


FAC = factor_sets(W, 12)
BYLEN = {}
for f in FAC:
    BYLEN.setdefault(len(f), []).append(f)


def encounter(frags, maxl=3, facset=FAC, bylen=BYLEN):
    """a non-erasing h with |h(x)| <= maxl and every h(fragment) in facset, or None.
    facset must contain all factors up to length maxl * max fragment length."""
    vs = sorted({x for f in frags for x in f})
    order = []
    for f in sorted(frags, key=len, reverse=True):  # bind long fragments first
        for x in f:
            if x not in order:
                order.append(x)
    order += [v for v in vs if v not in order]
    checks = {i: [f for f in frags if all(order.index(x) <= i for x in f)
                  and order[i] in f] for i in range(len(order))}
    h = {}

    def rec(i):
        if i == len(order):
            return True
        x = order[i]
        for L in range(1, maxl + 1):
            for u in bylen.get(L, []):
                h[x] = u
                if all(tuple(c for y in f for c in h[y]) in facset for f in checks[i]):
                    if rec(i + 1):
                        return True
        del h[x]
        return False
    return dict(h) if rec(0) else None


# ---------- formulas ----------
def chop(p, k):
    return frozenset(tuple(p[i:i + k]) for i in range(len(p) - k + 1))


def formula_pattern(frags, order=None):
    frags = sorted(frags) if order is None else order
    base = 1 + max(x for f in frags for x in f)
    out = []
    for i, f in enumerate(frags):
        if i:
            out.append(base + i)
        out.extend(f)
    return zimin.normalise(tuple(out))


def components(vs, edges):
    par = {}

    def find(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for v in vs:
        find(('L', v)); find(('R', v))
    for (x, y) in edges:
        a, b = find(('L', x)), find(('R', y))
        if a != b:
            par[a] = b
    return find


def ag_edges(frags):
    return {(f[i], f[i + 1]) for f in frags for i in range(len(f) - 1)}


def locked(frags):
    vs = {x for f in frags for x in f}
    find = components(vs, ag_edges(frags))
    roots = {find((s, v)) for v in vs for s in 'LR'}
    return len(roots) == 1


def peel(vs, edges):
    """repeatedly delete one eligible variable; returns (steps, core_vertices, core_edges)."""
    vs, edges, steps = set(vs), set(edges), []
    while vs:
        find = components(vs, edges)
        elig = sorted(v for v in vs if find(('L', v)) != find(('R', v)))
        if not elig:
            break
        x = elig[0]
        steps.append(x)
        vs.discard(x)
        edges = {e for e in edges if x not in e}
    return steps, vs, edges


def zimin_word(t):
    z = ()
    for i in range(t):
        z = z + (i,) + z
    return z


def lift_certificate(vs, edges):
    """Build h with every h(xy), h(x) a factor of Z_t, following the law record's proof:
    peel eligible variables (free singletons) one at a time; lift backwards with
    Z_{n+1} = a_0 tau(Z_n), tau(a_i) = a_{i+1} a_0, rho(u) = tau(u) minus its last a_0."""
    steps, core, _ = peel(vs, edges)
    assert not core
    # states[j] = vertex set before step j
    states, cur = [], set(vs)
    for x in steps:
        states.append(set(cur)); cur.discard(x)
    h = {}  # over Z_0 nothing; build from the last step backwards
    t = 0
    for j in range(len(steps) - 1, -1, -1):
        V = states[j]; F = steps[j]
        E = {e for e in edges if e[0] in V and e[1] in V}
        find = components(V, E)
        lab = {}
        lab[find(('L', F))] = 1
        lab[find(('R', F))] = 0
        new = {F: (0,)}
        for x in V - {F}:
            u = tuple(a + 1 for a in h[x])
            rho = []
            for i, a in enumerate(u):
                if i:
                    rho.append(0)
                rho.append(a)
            e = lab.get(find(('L', x)), 0)          # h(x) ends with a_0 iff label of x^L is 1
            s = 1 - lab.get(find(('R', x)), 0)      # starts with a_0 iff label of x^R is 0 (unlabelled components: label 0)
            new[x] = ((0,) if s else ()) + tuple(rho) + ((0,) if e else ())
        h = new
        t += 1
    return h, t


def is_factor(u, z):
    n = len(u)
    return any(z[i:i + n] == u for i in range(len(z) - n + 1))


# ---------- runs ----------
def main():
    t0 = time.time()
    pats = [p for p in zimin.patterns(5, 9) if len(p) >= 2]
    print(f"family: {len(pats)} normalised patterns, length 2..9, <= 5 variables")

    # K1-K3
    seen2 = {}
    for p in pats:
        c = chop(p, 2)
        key = formula_pattern(c)
        seen2.setdefault(key, (p, c))
    print(f"K1 distinct 2-chops (as normalised Problem 3.1.2 patterns): {len(seen2)}")
    dis, nun, nav, certok, certbad, lockok, enc2 = [], 0, 0, 0, 0, 0, []
    tmax = 0
    for key, (p, c) in seen2.items():
        src = not zimin.reducible(key)       # True = irreducible = avoidable (Theorem 3.2.1)
        vs = {x for f in c for x in f}
        steps, core, cedges = peel(vs, c)
        crit = bool(core)
        if src != crit:
            dis.append((p, sorted(c)))
        if not crit:
            nun += 1
            h, t = lift_certificate(vs, c)
            z = zimin_word(t)
            tmax = max(tmax, t)
            ok = all(len(h[x]) >= 1 for x in vs) and all(
                is_factor(tuple(a for y in f for a in h[y]), z) for f in c)
            certok += ok; certbad += (not ok)
        else:
            nav += 1
            # the core splits into the components of B(core); each must be a locked subdigraph
            find = components(core, cedges)
            pieces = {}
            for e in cedges:
                pieces.setdefault(find(('L', e[0])), set()).add(e)
            if all(locked(P) for P in pieces.values()) and \
                    {x for P in pieces.values() for e in P for x in e} == core:
                lockok += 1
            if encounter(c, 3) is not None:
                enc2.append(p)
    print(f"K1 source verdict vs peeling criterion: {len(dis)} disagreements; "
          f"{nun} unavoidable, {nav} avoidable")
    for d in dis[:10]:
        print("   DISAGREE", d)
    print(f"K2 lifting certificates: {certok} verified, {certbad} failed; largest Zimin index used {tmax}")
    print(f"K3 avoidable 2-chops whose peeled core is locked (or a union of locked pieces): {lockok}/{nav}; "
          f"encountered by w(1) with |h|<=3 on 4096 letters: {len(enc2)}")
    print(f"   time {time.time() - t0:.1f}s")

    # order independence of the Problem 3.1.2 transport (sanity, reversed order)
    bad = 0
    for key, (p, c) in list(seen2.items())[:400]:
        k2 = formula_pattern(c, order=sorted(c, reverse=True))
        if zimin.reducible(k2) != zimin.reducible(key):
            bad += 1
    print(f"K1' fragment order (sorted vs reversed) changes the source verdict: {bad} of 400")

    # K4 3-chops
    t1 = time.time()
    seen3 = {}
    for p in pats:
        if len(p) < 3:
            continue
        c = chop(p, 3)
        seen3.setdefault(formula_pattern(c), (p, c))
    irr, encs, nolocked = [], [], []
    for key, (p, c) in seen3.items():
        if time.time() - t1 > 600:
            print("K4 stopped by the 10-minute cap"); break
        if zimin.reducible(key):
            continue
        irr.append(p)
        # locked sub-formula on the same variables made of factors of fragments
        subs = {f[i:j] for f in c for i in range(3) for j in range(i + 2, 4)}
        has = any(locked(set(S)) for r in range(1, len(subs) + 1)
                  for S in itertools.combinations(sorted(subs), r)) if len(subs) <= 14 else None
        if has is False:
            nolocked.append(p)
        h = encounter(c, 3)
        if h is not None:
            encs.append((p, c, h))
    print(f"K4 distinct 3-chops: {len(seen3)}; irreducible (avoidable): {len(irr)}")
    print(f"K4 irreducible 3-chops with no locked sub-formula of fragment factors: {len(nolocked)}")
    for p in sorted(nolocked, key=lambda q: (len(q), q))[:8]:
        print("   no-locked-divisor", ''.join('abcde'[x] for x in p), sorted(''.join('abcde'[x] for x in f) for f in chop(p, 3)))
    print(f"K4 irreducible 3-chops encountered by w(1) (|h|<=3, 4096 letters): {len(encs)}")
    names = {(0, 0): 'a0', (0, 1): 'a1', (1, 0): 'b0', (1, 1): 'b1'}
    for p, c, h in sorted(encs, key=lambda e: (len(e[0]), e[0]))[:8]:
        frs = sorted(''.join('abcde'[x] for x in f) for f in c)
        hs = {'abcde'[x]: ' '.join(names[a] for a in h[x]) for x in sorted(h)}
        occ = []
        for f in sorted(c):
            img = tuple(a for y in f for a in h[y])
            pos = next(i for i in range(len(W)) if W[i:i + len(img)] == img)
            occ.append((''.join('abcde'[x] for x in f), pos))
        print("   ENCOUNTER", ''.join('abcde'[x] for x in p), frs, hs, "first positions", occ)
    print(f"   time {time.time() - t1:.1f}s")

    # K5 random locked formulas
    rnd = random.Random(1)
    tested = enc = 0
    while tested < 300:
        nv = rnd.randint(1, 4)
        frags = {tuple(rnd.randrange(nv) for _ in range(rnd.randint(2, 3))) for _ in range(rnd.randint(1, 4))}
        if len({x for f in frags for x in f}) != nv or not locked(frags):
            continue
        tested += 1
        if encounter(frags, 3) is not None:
            enc += 1
            print("   K5 ENCOUNTER of a locked formula", frags)
    print(f"K5 random locked formulas (<= 4 variables, fragments of length 2-3): {tested} tested, {enc} encountered")
    print(f"total time {time.time() - t0:.1f}s")


if __name__ == '__main__':
    main()
