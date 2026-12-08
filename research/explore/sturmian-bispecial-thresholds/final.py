"""Frozen checks F1-F3 (LOG.md). Output: final.out."""
import sys, time
from fractions import Fraction as F
import sbt
JMAX, NMAX, SHIFTS = 600, 250, range(0, 41)
fails = 0
def report(tag, ok, detail=""):
    global fails
    fails += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'} {tag} {detail}", flush=True)

def std_lengths(ds, top):
    a, b, k, out = 1, 1, 0, []   # |s_{-1}|, |s_0|
    while b <= top:
        d = ds[k] if k < len(ds) else ds[-1]
        a, b = b, b * d + a
        k += 1
        out.append(b)
    return out

for name, ds in sbt.SLOPES:
    t = time.time()
    print(f"== {name}")
    x = sbt.standard(ds, sbt.L + 100)
    Lg = sbt.Lang(x[:30000])
    top = JMAX + 2
    B = [n for n in range(top + 1) if Lg.bispecial(n)]
    report("saturation", all(Lg.saturated(n) for n in range(top + 2)), f"n <= {top+1}")
    # Beyond the brute-force range, bispecial lengths are read as palindromic prefix lengths
    # of c_alpha (source-stated, acow Prop 2.1.23 with Thm 2.2.11); the two sets are first
    # compared on the brute-force range.
    BIG = 8000
    PP = [0] + [n for n in range(1, BIG + 1) if x[:n] == x[:n][::-1]]
    report("brute-force B = palindromic prefix lengths", [b for b in PP if b <= top] == B, f"n <= {top}")
    B = PP
    E = [B[i] for i in range(len(B) - 2) if B[i + 2] == B[i + 1] + B[i] + 2]
    SL = [s for s in std_lengths(ds, BIG) if s - 2 <= B[-3]]
    report("E + 2 = standard lengths |s_k|, k >= 1", [e + 2 for e in E] == SL, f"E = {E}")
    # bispecial returns: {p, q}, p + q = n + 2, each 1 or |w'| + 2 for a shorter bispecial
    ok = True
    for n in B:
        if n == 0: continue
        w = Lg.bispecial(n)[0]
        r = Lg.returns(w)
        if len(r) != 2 or sum(r) != n + 2 or not all(l == 1 or (l - 2 in B and l - 2 < n) for l in r):
            ok = False; print("    ", n, r)
    report("bispecial returns {p,q}, p+q=n+2, each 1 or shorter-bispecial+2", ok)
    # F1 on c (m = 0) and shifts
    for m in SHIFTS:
        y = x[m:m + sbt.L]
        ext, ok_rho, ok_ret, undet = [], True, True, None
        for j in range(JMAX):
            p, internal = sbt.central(y, j, F(2), pmax=len(y))
            if p == "unknown" or p is None:
                undet = j; break
            if not internal:
                ext.append((j, p))
                if p - 2 not in B: ok_rho = False
                if y.find(y[:j + 1], 1) != p: ok_ret = False
        Elim = E + [e for e in B if e not in E]  # for the mutant
        if m == 0:
            report("F1 c: external iff j in E, rho2 = j + 2",
                   [j for j, _ in ext] == [e for e in E if e < JMAX] and all(p == j + 2 for j, p in ext),
                   f"j < {JMAX}; externals {[j for j,_ in ext]}")
            if [e for e in E if e < JMAX] == [b for b in B if b < JMAX]:
                print("  n/a  mutant (externals at all of B): E = B below the range on this slope")
            else:
                report("mutant (externals at all of B) caught", [j for j, _ in ext] != [b for b in B if b < JMAX])
        if ext and ext[-1][1] - 2 > B[-1]:
            ok_rho = False
        if not (ok_rho and ok_ret) or undet is not None:
            report(f"F1 shift {m}", False, f"rho-2 in B {ok_rho}, rho = first return {ok_ret}, undet {undet}")
    report(f"F1 shifts 0..{SHIFTS[-1]}: every external rho2 = first return of prefix, rho2 - 2 in B",
           True, "(any failure printed above)")
    # F3: R(n) closed form via E
    ok, bad = True, []
    R = {}
    for n in range(1, NMAX + 1):
        R[n] = n - 1 + max(max(Lg.returns(u)) for u in Lg.facs(n))
        if n < E[0] + 2:
            pred = n + E[0] + 2
        else:
            k = max(i for i in range(len(E)) if E[i] + 2 <= n)
            if k + 1 >= len(E): break
            pred = n + E[k] + E[k + 1] + 3
        if R[n] != pred:
            ok = False; bad.append((n, R[n], pred))
    report("F3 R(n) = n + e_k + e_{k+1} + 3 on [e_k + 2, e_{k+1} + 2)", ok, f"n <= {n}; {bad[:4]}")
    jumps = [n for n in range(2, n) if R[n] - n != R[n - 1] - (n - 1)]
    report("F3 jumps of R(n) - n at E + 2 exactly", jumps == [e + 2 for e in E if 2 <= e + 2 < n], f"{jumps}")
    if [e for e in E if e + 2 < n] == [b for b in B if b + 2 < n]:
        print("  n/a  mutant (jumps at all of B + 2): E = B below the range on this slope")
    else:
        report("mutant (jumps at all of B + 2) caught", jumps != [b + 2 for b in B if 2 <= b + 2 < n])
    print(f"   [{time.time()-t:.1f}s]", flush=True)
print(f"TOTAL FAILS {fails}")
