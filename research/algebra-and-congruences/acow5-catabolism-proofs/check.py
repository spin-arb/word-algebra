"""Frozen checks K1-K9 for Problem 5.6.1 (catabolism) and the standard case of charge
(rule in log.md, fixed before this script).

Imports research/algebra-and-congruences/acow5-taquin-schur-cyclage/check.py read-only
for insertion, crystal operators, sigma_i, cocharge, the Kostant computation of
Kostka-Foulkes polynomials and the canonical embeddings. Every check is computational
evidence for a statement proved in the records; none is a proof.
Run: python3 check.py   (exits 1 on any failure)
"""
import importlib.util
import itertools
import os
import sys
import time
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "acow5-taquin-schur-cyclage", "check.py")
spec = importlib.util.spec_from_file_location("acow5base", BASE)
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

P, reading, shape, ev, words, partitions = B.P, B.reading, B.shape, B.ev, B.words, B.partitions
tableaux, all_tabs, std_tableaux = B.tableaux, B.all_tabs, B.std_tableaux
unpaired, f_op, sigma, gamma, coch = B.unpaired, B.f_op, B.sigma, B.gamma, B.coch
kostka_foulkes, embed = B.kostka_foulkes, B.embed

FAIL = []
MUT = os.environ.get("MUTATE", "")


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip(), flush=True)
    if not ok:
        FAIL.append(name)


def rot(w, j):
    w = tuple(w)
    return w[j:] + w[:j]


def kappa(t):
    """Catabolism: t = u v (v bottom row) -> P(v u). Rows are fixed."""
    if len(t) <= 1:
        return t
    if MUT == "top-row":
        v = t[-1]
        u = reading(t[:-1])
        return P(tuple(v) + u)
    v = t[0]
    u = reading(t[1:])
    return P(tuple(v) + u)


def phi(t, steps):
    out = []
    for _ in range(steps):
        out.append(shape(t))
        t = kappa(t)
    return tuple(out)


def f1(w):
    if MUT == "f-first":
        a, b = unpaired(w, 1)
        if not a:
            return None
        w = list(w)
        w[a[0]] = 2
        return tuple(w)
    return f_op(w, 1)


def sharp(w):
    m = len(w)
    if MUT == "reverse-only":
        return tuple(reversed(w))
    return tuple(m + 1 - x for x in reversed(w))


def rec(t):
    row_of = {x: r for r, row in enumerate(t) for x in row}
    m = len(row_of)
    return frozenset(i for i in range(1, m) if row_of[i + 1] > row_of[i])


def ides(w):
    pos = {x: p for p, x in enumerate(w)}
    return frozenset(i for i in range(1, len(w)) if pos[i + 1] < pos[i])


def comaj(D, m):
    return sum(m - i for i in D)


# ------------------------------------------------------------------ checks

def K1():
    ok = True
    n = 3
    for m in range(1, 8):
        count = Counter()
        for r in range(1, m + 1):
            rows = [tuple(v) for v in itertools.combinations_with_replacement(range(1, n + 1), r)]
            for lb in partitions(m - r):
                if len(lb) > n:
                    continue
                for U in tableaux(lb, n):
                    for v in rows:
                        count[(r, lb, P(v + reading(U)))] += 1
        ok &= max(count.values()) <= 1
    report("K1 Pieri factorisation s = v . U (v a row of length r, U of shape lam-bar) unique", ok,
           "n=3, |s|<=7")


def K2():
    ok = True
    for n in range(1, 5):
        for m in range(1, 9):
            seen = {}
            for t in all_tabs(n, m):
                key = (shape(t), kappa(t))
                if key in seen and seen[key] != t:
                    ok = False
                seen[key] = t
    for m in range(1, 10):
        seen = {}
        for lam in partitions(m):
            for t in std_tableaux(lam):
                key = (shape(t), kappa(t))
                if key in seen:
                    ok = False
                seen[key] = t
    report("K2 t -> (shape t, kappa t) injective", ok, "all tableaux n<=4, |t|<=8; STab m<=9")


def K3():
    ok = True
    for n in range(2, 5):
        for m in range(1, 8):
            for w in words(n, m):
                for i in range(1, n):
                    s = sigma(w, i)
                    for j in range(m + 1):
                        ok &= sigma(rot(w, j), i) == rot(s, j)
    report("K3 sigma_i commutes with every rotation gamma^j", ok, "n<=4, |w|<=7")


def K4():
    ok = True
    for n in range(2, 6):
        for m in range(1, 8):
            if n ** m > 80000:
                continue
            for t in all_tabs(n, m):
                for i in range(1, n):
                    st = P(sigma(reading(t), i))
                    ok &= kappa(st) == P(sigma(reading(kappa(t)), i))
                    ok &= len(st[0]) == len(t[0])
    report("K4 kappa(sigma_i t) = sigma_i kappa(t); bottom-row length kept", ok, "n<=5, |t|<=7, n^m<=80000")


def K5():
    ok = True
    cnt = 0
    for n in range(2, 5):
        for m in range(1, 9):
            for t in all_tabs(n, m):
                mu = ev(reading(t), n)
                if not mu[0] > mu[1]:
                    continue
                cnt += 1
                v = tuple(t[0])
                u = reading(t[1:])
                a = f1(v + u)
                b = f1(u + v)
                if a is None or b is None or a != rot(b, len(u)):
                    ok = False
                    continue
                changed = [p for p in range(len(v)) if a[p] != v[p]]
                last1 = max(p for p in range(len(v)) if v[p] == 1)
                ok &= changed == [last1]
                ok &= kappa(P(f1(reading(t)))) == P(f1(reading(kappa(t))))
    report("K5 f_1 commutes with kappa when mu_1 > mu_2 (changed letter = last 1 of bottom row)", ok,
           f"n<=4, |t|<=8, {cnt} tableaux")


def K6():
    # (1) injective on each evaluation with n-1 terms; minimal terms reported
    ok1 = True
    need = 0
    first_pair = None
    for n in range(1, 5):
        for m in range(1, 9):
            groups = defaultdict(list)
            for t in all_tabs(n, m):
                groups[ev(reading(t), n)].append(t)
            for mu, ts in groups.items():
                for t in ts:
                    ok1 &= len(phi(t, n)[-1]) == 1  # kappa^{n-1} t is a row
                keys = Counter(phi(t, max(n - 1, 1)) for t in ts)
                ok1 &= max(keys.values()) == 1
                k = 0
                while len(set(phi(t, k) for t in ts)) < len(ts) and k <= m + 2:
                    k += 1
                need = max(need, k - (n - 1))
                if n >= 3 and first_pair is None:
                    d = defaultdict(list)
                    for t in ts:
                        d[phi(t, n - 2)].append(t)
                    for v in d.values():
                        if len(v) > 1:
                            first_pair = (mu, v[0], v[1])
                            break
    std_ok = True
    std_max = 0
    for m in range(1, 10):
        ts = [t for lam in partitions(m) for t in std_tableaux(lam)]
        std_ok &= len(set(phi(t, max(m - 1, 1)) for t in ts)) == len(ts)
        k = 0
        while len(set(phi(t, k) for t in ts)) < len(ts) and k <= m + 2:
            k += 1
        std_max = max(std_max, k)
    report("K6(1) phi (first n-1 terms) injective on every Tab(., mu); kappa^{n-1} t a row", ok1,
           "n<=4, |mu|<=8")
    report("K6(1) phi (first m-1 terms) injective on STab", std_ok, "m<=9")
    print(f"INFO K6 terms needed beyond n-1 over evaluations: {need}; most terms needed on STab m<=9: {std_max}")
    print(f"INFO K6 smallest same-evaluation pair whose first n-2 terms agree: {first_pair}")
    ok2 = True
    for n in range(2, 6):
        for m in range(1, 8):
            if n ** m > 80000:
                continue
            for t in all_tabs(n, m):
                for i in range(1, n):
                    ok2 &= phi(P(sigma(reading(t), i)), n) == phi(t, n)
    report("K6(2) phi(sigma_i t) = phi(t)", ok2, "n<=5, |t|<=7")
    ok3 = True
    for m in range(1, 8):
        for mu in partitions(m):
            mu_p = tuple(mu) + (0,) * (m - len(mu))
            I = embed(mu_p, (1,) * m, m)
            if I is None:
                ok3 = False
                continue
            for t, s in I.items():
                ok3 &= phi(t, m) == phi(s, m)
    report("K6(3) phi invariant under the canonical embedding Tab(., mu) -> STab", ok3, "mu |- m <= 7")


def K7():
    oka = okb = okc = okd = True
    for m in range(1, 9):
        img = {}
        for w in itertools.permutations(range(1, m + 1)):
            t = P(w)
            oka &= ides(w) == rec(t)
            s = P(sharp(w))
            okc &= shape(s) == shape(t)
            if t in img and img[t] != s:
                okb = False
            img[t] = s
        for t, s in img.items():
            okd &= img.get(s) == t
            okd &= rec(s) == frozenset(m - i for i in rec(t))
    report("K7(a) iDes(w) = Rec(P(w))", oka, "S_m, m<=8")
    report("K7(b) P(w) = P(w') => P(w#) = P(w'#)", okb, "S_m, m<=8")
    report("K7(c) shape P(w#) = shape P(w)", okc, "S_m, m<=8")
    report("K7(d) eps involution of STab(lam), Rec(eps t) = m - Rec(t)", okd, "m<=8")
    oke = True
    for m in range(1, 10):
        for lam in partitions(m):
            ts = std_tableaux(lam)
            oke &= Counter(sum(rec(t)) for t in ts) == Counter(comaj(rec(t), m) for t in ts)
    report("K7(e) maj and comaj equidistributed on STab(lam)", oke, "m<=9")


def K8():
    ok = True
    for m in range(1, 9):
        for lam in partitions(m):
            for t in std_tableaux(lam):
                ok &= coch(reading(t), m) == comaj(rec(t), m)
    report("K8 coch(t) = comaj(t) on standard tableaux", ok, "m<=8")
    ok2 = True
    for m in range(1, 8):
        nm = m * (m - 1) // 2
        for lam in partitions(m):
            g = Counter(sum(rec(t)) for t in std_tableaux(lam))
            kf = kostka_foulkes(lam, (1,) * m, m)
            ok2 &= g == Counter({nm - k: v for k, v in kf.items()})
    report("K8 sum_{STab(lam)} q^maj = q^{n(1^m)} K_{lam,1^m}(1/q)", ok2, "m<=7")


def evac(t):
    """Schutzenberger evacuation by repeated deletion of the least entry and jeu de taquin."""
    t = [list(r) for r in t]
    m = sum(len(r) for r in t)
    out = {}
    for lab in range(m, 0, -1):
        r, c = 0, 0  # least entry sits at the corner
        while True:
            up = t[r + 1][c] if r + 1 < len(t) and c < len(t[r + 1]) else None
            right = t[r][c + 1] if c + 1 < len(t[r]) else None
            if up is None and right is None:
                break
            if right is None or (up is not None and up < right):
                t[r][c] = up
                r += 1
            else:
                t[r][c] = right
                c += 1
        t[r].pop(c)
        out[(r, c)] = lab
        t = [[x - 1 for x in row] for row in t if row]
    rows = defaultdict(dict)
    for (r, c), x in out.items():
        rows[r][c] = x
    return tuple(tuple(rows[r][c] for c in sorted(rows[r])) for r in sorted(rows))


def K9():
    same = True
    for m in range(1, 9):
        for w in itertools.permutations(range(1, m + 1)):
            if P(sharp(w)) != evac(P(w)):
                same = False
                break
    print(f"INFO K9 eps = jeu-de-taquin evacuation on STab, m<=8: {'yes' if same else 'no'}")


if __name__ == "__main__":
    for f in (K1, K2, K3, K4, K5, K6, K7, K8, K9):
        t0 = time.time()
        f()
        print(f"  ({f.__name__} {time.time() - t0:.1f}s)", flush=True)
    print("ALL PASS" if not FAIL else f"FAILURES: {FAIL}")
    sys.exit(1 if FAIL else 0)
