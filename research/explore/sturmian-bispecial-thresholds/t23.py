"""T2 and T3 (LOG.md): Fine-Wilf extremal bispecials, their returns, and R(n)."""
import sys, time
from math import gcd
import sbt
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
PREF = 40000

def fw_pairs(w):
    n = len(w)
    per = set(sbt.periods(w)) | {n + 1}
    return [(p, n + 2 - p) for p in sorted(per) if p <= n + 2 - p and (n + 2 - p) in per
            and gcd(p, n + 2 - p) == 1]

for name, ds in sbt.SLOPES:
    t = time.time()
    x = sbt.standard(ds, PREF)
    for m in (0, 7, 33):
        Lg = sbt.Lang(x[m:])
        sat = all(Lg.saturated(n) for n in range(NMAX + 2))
        bad2a, bad2b, nonbis = [], [], []
        B, Rm, G3a_bad = [], [], []
        for n in range(NMAX + 1):
            facs = Lg.facs(n)
            for u in facs:
                pairs = fw_pairs(u)
                bis = Lg.rs(u) and Lg.ls(u)
                if bis:
                    B.append(n)
                    p0 = sbt.period(u)
                    if not pairs or p0 != pairs[0][0] and n > 0:
                        bad2a.append((n, u[:20], pairs, p0))
                    if n > 0:
                        p, q = n + 2 - (n + 2 - p0), n + 2 - p0
                        r = Lg.returns(u)
                        if sorted(r) != sorted({p0, n + 2 - p0}):
                            bad2b.append((n, r, (p0, n + 2 - p0)))
                    else:
                        if sorted(Lg.returns(u)) != [1]:
                            bad2b.append((0, Lg.returns(u)))
                elif pairs:
                    nonbis.append((n, u if len(u) < 30 else u[:12] + "..", pairs[:2]))
            # T3: max return over factors of length n, and via bispecial closure
            if n >= 1 and m == 0:
                mx = 0
                for u in facs:
                    g = max(Lg.returns(u))
                    w = Lg.closure(u)
                    qw = max(Lg.returns(w))
                    if g != qw:
                        G3a_bad.append((n, u, g, qw))
                    mx = max(mx, g)
                Rm.append((n, n - 1 + mx))
        print(f"== {name} shift {m}: saturated(n<={NMAX+1})={sat}")
        print(f"   G2a fails: {bad2a[:5]} ({len(bad2a)})")
        print(f"   G2b fails: {bad2b[:5]} ({len(bad2b)})")
        print(f"   G2c: FW-extremal non-bispecial factors: {len(nonbis)}; first {nonbis[:6]}")
        if m == 0:
            print(f"   G3a fails: {G3a_bad[:5]} ({len(G3a_bad)})")
            jumps = [(n, r) for (n, r), (n0, r0) in zip(Rm[1:], Rm) if r - n != r0 - n0]
            print(f"   B: {B[:16]}")
            print(f"   R(n)-n+1 at n=1: {Rm[0][1]}; jumps (n, R(n)): {jumps}")
            # G3c: on each constancy interval the max of R(n)/n is at the left end (trivially,
            # since R(n) - n is constant there); record the left-end quotients
            print("   R(n)/n at jumps: " + ", ".join(f"{n}:{r/n:.4f}" for n, r in [Rm[0]] + jumps))
        sys.stdout.flush()
    print(f"   [{time.time()-t:.1f}s]", flush=True)
