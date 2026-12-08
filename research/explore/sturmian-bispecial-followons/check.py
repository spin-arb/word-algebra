"""Checks C1-C4 and mutants M1-M4 frozen in LOG.md.

Every quantity on the word side (bispecial prefixes, returns, R(n), squares) is read off a
60 000-letter prefix by search; the formulas being tested are computed separately from the
directive sequence. Run: python3 -I check.py  (from this directory).
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../factorisation-and-periodicity/acow8-infinite-words-local-periods"))
from lp import central  # window-criterion oracle used by #133 and K1

L = 60000
JMAX = 2000      # cuts / bispecial lengths for C2, C4
BMAX = 5000      # bispecial prefix lengths for C1, so that E is determined below JMAX
NMAX = 300       # R(n) range for C3
SLOPES = [
    ("S1 [1,1,1,...]", [1]),
    ("S2 [2,1,1,...]", [2, 1]),
    ("S3 [1,2,1,2,...]", [1, 2] * 30),
    ("S4 [3,3,3,...]", [3]),
    ("S5 [1,1,2,3,1,4,1,1,...]", [1, 1, 2, 3, 1, 4, 1]),
    ("S6 [2,2,2,...]", [2]),
    ("S7 [5,1,5,1,...]", [5, 1] * 30),
    ("S8 [0,2,3,1,1,...]", [0, 2, 3, 1]),
    ("S9 [1,4,1,1,2,2,...]", [1, 4, 1, 1, 2]),
]

def directive(ds, k):  # d_k, k >= 1
    return ds[k - 1] if k - 1 < len(ds) else ds[-1]

def standard_seq(ds, L):
    """s_{-1}, s_0, s_1, ... until length >= L; returns dict k -> word."""
    s = {-1: "b", 0: "a"}
    k = 0
    while len(s[k]) < L:
        k += 1
        s[k] = s[k - 1] * directive(ds, k) + s[k - 2]
    return s

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)

def bispecial_prefixes(X, nmax):
    """Lengths n < nmax such that the prefix X[:n] is left and right special in X.
    (Bispecial factors are prefixes: Prop 2.1.23; checked by brute force below 400.)"""
    out = []
    for n in range(nmax):
        w = X[:n]
        if all((c + w) in X for c in "ab") and all((w + c) in X for c in "ab"):
            out.append(n)
    return out

def bispecial_bruteforce(X, nmax):
    out = []
    for n in range(nmax):
        F = set(X[i:i + n + 2] for i in range(len(X) - n - 2))
        mids = {}
        for f in F:
            mids.setdefault(f[1:-1], set()).add(f)
        for u, ext in mids.items():
            if len({f[0] for f in ext}) == 2 and len({f[-1] for f in ext}) == 2:
                out.append(n)
                break
    return out

def occurrences(X, w, limit):
    pos, i = [], X.find(w)
    while i != -1 and i < limit:
        pos.append(i)
        i = X.find(w, i + 1)
    return pos

def predicted(ds):
    """P1 for d_1 >= 1; for d_1 = 0 apply P1 to the letter-exchanged directive."""
    swapped = ds[0] == 0
    dd = ds[1:] if swapped else ds
    s = standard_seq(dd, L)
    B, levels = [], {}
    k = 0
    while len(s[k]) < 4 * L:
        for m in range(1, directive(dd, k + 1) + 1):
            b = m * len(s[k]) + len(s[k - 1]) - 2
            B.append(b)
            levels[b] = (k, m, s[k], s[k] * (m - 1) + s[k - 1], directive(dd, k + 1) - m + 1)
        k += 1
        if k not in s:
            s[k] = s[k - 1] * directive(dd, k) + s[k - 2]
    sw = str.maketrans("ab", "ba")
    if swapped:
        levels = {b: (k, m, R.translate(sw), I.translate(sw), D) for b, (k, m, R, I, D) in levels.items()}
    return sorted(B), levels

def E_of(B):
    Bs = set(B)
    return [b for i, b in enumerate(B[:-2]) if B[i + 2] == B[i + 1] + b + 2]

def R_brute(X, n):
    last, best = {}, 0
    for i in range(len(X) - n + 1):
        u = X[i:i + n]
        g = i - last.get(u, -1)
        if g > best:
            best = g
        last[u] = i
    return n - 1 + best

mutants = {"M1": False, "M1'": False, "M2": False, "M3": False, "M4": False}
report = []
for name, ds in SLOPES:
    s = standard_seq(ds, L)
    X = s[max(s)][:L]
    assert len(X) == L
    Bp, levels = predicted(ds)
    # C1
    B = bispecial_prefixes(X, BMAX)
    Bbf = bispecial_bruteforce(X, 400)
    check(Bbf == [b for b in B if b < 400], f"{name} C1 bispecial prefixes != all bispecials below 400")
    check(B == [b for b in Bp if b < BMAX], f"{name} C1 B != P1")
    check(sum(b >= JMAX for b in B) >= 2, f"{name} C1 E not determined below JMAX")
    E = E_of(B)
    kmin = 2 if ds[0] == 0 else 1
    Ep = [len(s[k]) - 2 for k in sorted(s) if k >= kmin and len(s[k]) - 2 <= max(E)]
    check(E == Ep, f"{name} C1 E+2 != standard lengths: {E[:6]} vs {Ep[:6]}")
    M1 = [len(s[k]) - 2 for k in sorted(s) if k >= 0 and 0 <= len(s[k]) - 2 <= max(E)]
    if M1 != E: mutants["M1"] = True
    # M1' (added after the run; LOG.md entry 2): E = the m = 1 levels |s_k| + |s_{k-1}| - 2
    M1b = sorted(b for b, lev in levels.items() if lev[1] == 1 and b <= max(E))
    if M1b != E: mutants["M1'"] = True
    # C2
    nlev = 0
    for b in [b for b in B if b < JMAX]:
        w = X[:b]
        pos = occurrences(X, w, L - 3 * JMAX)
        gaps = [q - p for p, q in zip(pos, pos[1:])]
        vals = sorted(set(gaps))
        if b == 0:
            continue
        check(len(vals) == 2, f"{name} C2 b={b} returns {vals}")
        p_, q_ = vals
        rep = {g for g, h in zip(gaps, gaps[1:]) if g == h}
        check(len(rep) == 1, f"{name} C2 b={b} repeated loops {rep}")
        Rl = rep.pop(); Il = p_ + q_ - Rl
        check(gaps[0] == Rl, f"{name} C2 b={b} y_0 != R")
        Rw = X[pos[gaps.index(Rl)]:pos[gaps.index(Rl)] + Rl]
        Iw = X[pos[gaps.index(Il)]:pos[gaps.index(Il)] + Il]
        k, m, PR, PI, D = levels[b]
        check((Rw, Iw) == (PR, PI), f"{name} C2 b={b} return words")
        if (Rw, Iw) != (PI, PR): mutants["M4"] = True
        runs, r = [], 0
        for g in gaps:
            if g == Rl: r += 1
            else: runs.append(r); r = 0
        runs = runs[1:]  # drop the run before the first I (prefix)
        check(min(runs) == D and max(runs) == D + 1, f"{name} C2 b={b} runs {min(runs)},{max(runs)} vs D={D}")
        nlev += 1
    # C3
    for n in range(1, NMAX + 1):
        r = R_brute(X[:30000], n)
        k = max(kk for kk in s if kk >= 0 and len(s[kk]) <= n)
        pred = n - 1 + len(s[k]) + len(s[k + 1])
        check(r == pred, f"{name} C3 R({n})={r} vs {pred}")
        # M2: jumps at e + 1 (|s_k| - 1 <= n < |s_{k+1}| - 1)
        k2 = max(kk for kk in s if kk >= 0 and len(s[kk]) - 1 <= n)
        if n - 1 + len(s[k2]) + len(s[k2 + 1]) != r: mutants["M2"] = True
    # C4
    Eset, Bset = set(E), set(B)
    ext = 0
    for j in range(JMAX - 2):
        p, internal = central(X, j, 2)
        check(p not in ("unknown", None), f"{name} C4 j={j} undetermined")
        check((not internal) == (j in Eset), f"{name} C4 j={j} external={not internal}, j in E={j in Eset}")
        if not internal:
            ext += 1
            check(p == j + 2, f"{name} C4 j={j} rho2={p}")
        if (not internal) != (j in Bset): mutants["M3"] = True
        if j in Eset:
            check(X[j] != X[j + 1], f"{name} C4 j={j} x=y")
            check(X[j + 2:j + 2 + j + 1] == X[:j + 1], f"{name} C4 j={j} prefix agreement")
    report.append(f"{name}: |B<{BMAX}|={len(B)} E={E[:8]}{'...' if len(E) > 8 else ''} levels={nlev} external cuts={ext} R(n) n<={NMAX}")

for line in report:
    print(line)
for mname, caught in mutants.items():
    print(f"mutant {mname}: {'caught' if caught else 'SURVIVED'}")
    if not caught and mname != "M1":
        fails.append(f"mutant {mname} survived")
# M1 as frozen is the law itself once the negative length |s_0| - 2 = -1 is discarded,
# so it cannot be caught; LOG.md entry 2 records this and adds M1'.
print(f"failures: {len(fails)}")
for f in fails[:40]:
    print("  ", f)
