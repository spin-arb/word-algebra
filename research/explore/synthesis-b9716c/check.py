"""Frozen checks K1-K6 of LOG.md.  Run: python3 check.py > check.out
python3 check.py --mutant m1|m2|m3|m4 runs the named mutant (see mutants.py)."""
import sys
from collections import Counter, defaultdict
from common import *

MUT = sys.argv[sys.argv.index("--mutant") + 1] if "--mutant" in sys.argv else None
FAIL = Counter()
NOTE = []


def fail(tag, detail):
    if FAIL[tag] < 3:
        print(f"  FAIL {tag}: {detail}")
    FAIL[tag] += 1


# ---------------- K1 ----------------
def K1():
    tie = "right" if MUT == "m1" else "left"
    ncls = 0
    for n in range(0, 9):
        P = perms(n)
        for c in compositions(n) if n else [()]:
            S = partial_sums(c) if c else frozenset()
            y = comp_word(c)
            R = rearrangements(c) if c else [()]
            img = {std(w, tie) for w in R}
            if len(img) != len(R):
                fail("K1.injective", (c,))
            target = {s for s in P if iDes(s) <= S}
            if img != target:
                fail("K1.image", (c, len(img), len(target)))
            for w in R:
                if destd(std(w, tie), y) != w:
                    fail("K1.inverse", (c, w)); break
            ncls += 1
    print(f"K1: {ncls} rearrangement classes (n <= 8, every composition); failures {sum(v for k, v in FAIL.items() if k.startswith('K1'))}")


# ---------------- K2 ----------------
def K2(rearr, biword, bbwt):
    maps = {
        "fft_word (cow FFT, w-hat)": rearr.fft_word,
        "Phi (cow second fundamental)": rearr.Phi,
        "phi = T(.,Com_CF) (acow)": biword.phi,
        "Psi = T(.,Com_H) (acow)": biword.Psi,
        "bbwt (bijective BWT)": lambda w: bbwt.bbwt(w),
        "T (BWT last column)": lambda w: bbwt.T(w),
        "Schensted reading word of P": lambda w: reading(rsk(w)[0]),
        "reversal": lambda w: tuple(reversed(w)),
    }
    print("K2: classification (std-equivariance on W; iDes inclusion on S_n)")
    for name, T in maps.items():
        first = None; neq = 0; tot = 0
        for w in W():
            tot += 1
            t = tuple(T(w))
            if Counter(t) != Counter(w) or std(t) != tuple(T(std(w))):
                neq += 1
                if first is None:
                    first = (w, t, tuple(T(std(w))))
        equiv = neq == 0
        incl = {}
        viol_small = 0
        for n in range(1, 8):
            bad = 0; ex = None
            for s in perms(n):
                ts = tuple(T(s))
                if sorted(ts) != list(range(1, n + 1)):
                    bad += 1; ex = ex or (s, ts, "not a permutation"); continue
                if not iDes(ts) <= iDes(s):
                    bad += 1; ex = ex or (s, ts)
                    if (n <= 6 and len(iDes(s)) <= 3) or (n == 7 and len(iDes(s)) <= 2):
                        viol_small += 1
            incl[n] = (bad, ex)
        alln = all(b == 0 for b, _ in incl.values())
        print(f"  {name}: std-equivariant on W ({tot} words): {equiv}" + ("" if equiv else f" [{neq} failures; first w={first[0]} T(w)={first[1]} T(std w)={first[2]}]"))
        firstbad = next(((n, b, ex) for n, (b, ex) in incl.items() if b), None)
        print(f"     iDes(T s) subset iDes(s) on S_n, n<=7: {alln}" + ("" if alln else f" [first at n={firstbad[0]}: {firstbad[1]} of {len(perms(firstbad[0]))}, e.g. {firstbad[2]}]"))
        if equiv and viol_small:
            fail("K2.consequence", name)
    print(f"K2: failures {sum(v for k, v in FAIL.items() if k.startswith('K2'))}")


# ---------------- K3 ----------------
def K3(biword):
    stats = {"des": des, "maj": maj, "inv": inv, "(des,maj)": lambda w: (des(w), maj(w)), "(des,inv)": lambda w: (des(w), inv(w))}
    others = {"exc": exc, "imv": imv,
              "den": lambda w: biword.den_via_circuit(w, max(w) if w else 1)}
    print("K3: std-invariance on W")
    for name, f in list(stats.items()) + list(others.items()):
        bad = 0; ex = None
        for w in W():
            if f(w) != f(std(w)):
                bad += 1; ex = ex or (w, f(w), std(w), f(std(w)))
        print(f"  {name}: invariant {bad == 0}" + ("" if bad == 0 else f" [{bad} counterexamples; first w={ex[0]} value {ex[1]}, std={ex[2]} value {ex[3]}]"))
        if name in stats and bad:
            fail("K3.invariance", name)
    D = Des if MUT == "m2" else iDes
    # iDes-refined distributions on S_n
    refined = {}
    for n in range(0, 9):
        r = defaultdict(lambda: defaultdict(Counter))
        for s in perms(n):
            S = D(s)
            for name, f in stats.items():
                r[name][S][f(s)] += 1
        refined[n] = r
    ncls = 0
    for n in range(1, 9):
        for c in compositions(n, maxparts=4 if n <= 7 else 3):
            S = partial_sums(c)
            R = rearrangements(c)
            for name, f in stats.items():
                brute = Counter(f(w) for w in R)
                pred = Counter()
                for T, dist in refined[n][name].items():
                    if T <= S:
                        pred.update(dist)
                if brute != pred:
                    fail("K3.sum", (n, c, name))
            ncls += 1
    # Mobius direction, n <= 7, all compositions
    nrec = 0
    for n in range(1, 8):
        g = {}
        for c in compositions(n):
            S = partial_sums(c)
            g[S] = {name: Counter(f(w) for w in rearrangements(c)) for name, f in stats.items()}
        for S in g:
            for name in stats:
                rec = Counter()
                Sl = sorted(S)
                for k in range(len(Sl) + 1):
                    for sub in itertools.combinations(Sl, k):
                        sign = (-1) ** (len(Sl) - k)
                        for v, m in g[frozenset(sub)][name].items():
                            rec[v] += sign * m
                rec = Counter({v: m for v, m in rec.items() if m})
                if rec != refined[n][name].get(S, Counter()):
                    fail("K3.mobius", (n, sorted(S), name))
                nrec += 1
    print(f"K3: {ncls} classes summed, {nrec} refined distributions recovered by Mobius inversion; failures {sum(v for k, v in FAIL.items() if k.startswith('K3'))}")


# ---------------- K4 ----------------
def K4():
    nw = 0
    for w in W():
        P, Q = rsk(w)
        Ps, Qs = rsk(std(w))
        y = sorted(w)
        if Q != Qs:
            fail("K4.Q", w)
        if tuple(tuple(y[v - 1] for v in r) for r in Ps) != P:
            fail("K4.P", w)
        if maj(w) != maj_syt(Q, strict_lower=(MUT != "m3")):
            fail("K4.majQ", w)
        nw += 1
    ncls = 0
    M = {}
    for n in range(1, 9):
        for lam in partitions(n):
            M[lam] = Counter(maj_syt(T, strict_lower=(MUT != "m3")) for T in syts(lam))
    for n in range(1, 9):
        for c in compositions(n, maxparts=4 if n <= 7 else 3):
            brute = Counter(maj(w) for w in rearrangements(c))
            pred = Counter()
            for lam in partitions(n):
                K = ssyt_count(lam, c)
                for v, m in M[lam].items():
                    pred[v] += K * m
            pred = Counter({v: m for v, m in pred.items() if m})
            if brute != pred:
                fail("K4.sum", (n, c))
            ncls += 1
    print(f"K4: {nw} words (Q, P, maj = maj Q), {ncls} classes (Kostka sum); failures {sum(v for k, v in FAIL.items() if k.startswith('K4'))}")


# ---------------- K5 ----------------
def K5(bbwt):
    D = Des if MUT == "m4" else iDes
    ncls = 0; nneck = 0
    for n in range(1, 9):
        cyc = [s for s in perms(n) if cycle_type(s) == (n,)]
        cycD = Counter(D(s) for s in cyc)
        for c in compositions(n):
            S = partial_sums(c)
            y = comp_word(c)
            necks = [w for w in rearrangements(c) if is_primitive(w) and w == min(w[i:] + w[:i] for i in range(n))]
            pred = sum(m for T, m in cycD.items() if T <= S)
            if len(necks) != pred:
                fail("K5.count", (n, c, len(necks), pred))
            for w in necks:
                L = tuple(bbwt.T(w))
                s = std(L)
                if cycle_type(s) != (n,) or destd(s, y) != L:
                    fail("K5.cycle", w)
                nneck += 1
            ncls += 1
    print(f"K5: {ncls} classes, {nneck} primitive necklaces; failures {sum(v for k, v in FAIL.items() if k.startswith('K5'))}")


# ---------------- K6 ----------------
def K6(bbwt):
    seen = {}
    pairs = {}
    nw = 0
    bridge = Counter()
    for w in W():
        n = len(w)
        if n == 0:
            continue
        sg = tuple(bbwt.gessel_sigma(w))
        key = (sg, tuple(sorted(w)))
        B = tuple(bbwt.bbwt(w))
        if key in seen and seen[key] != B:
            fail("K6.function", (w, key))
        seen.setdefault(key, B)
        if key in pairs and pairs[key] != w:
            fail("K6.injective", (w, pairs[key]))
        pairs.setdefault(key, w)
        # convention bridge (reported, not gated): which of four readings gives std(B)
        r = lambda s: tuple(n + 1 - s[n - i - 1] for i in range(n))  # r o s o r
        cand = {"r.sigma.r": r(sg), "inverse(r.sigma.r)": inverse(r(sg)), "sigma": sg, "inverse(sigma)": inverse(sg)}
        for k, v in cand.items():
            if std(B) == v:
                bridge[k] += 1
        nw += 1
    print(f"K6: {nw} words; (gessel_sigma, content) -> BBWT functional and injective; failures {sum(v for k, v in FAIL.items() if k.startswith('K6'))}")
    print(f"  convention bridge (not gated): std(BBWT w) equals, on how many of {nw} words: {dict(bridge)}")


if __name__ == "__main__":
    rearr, biword, bb = lib()
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else ["K1", "K2", "K3", "K4", "K5", "K6"]
    if "K1" in only: K1()
    if "K2" in only: K2(rearr, biword, bb)
    if "K3" in only: K3(biword)
    if "K4" in only: K4()
    if "K5" in only: K5(bb)
    if "K6" in only: K6(bb)
    print("TOTAL FAILURES", sum(FAIL.values()), dict(FAIL))
