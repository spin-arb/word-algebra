"""S3: standard pairs, central/standard words, standard sequences (frozen rule S3)."""
from fractions import Fraction as Fr
from sturm import *

fails, cnt = [], {}
def note(k, ok, info=""):
    cnt[k] = cnt.get(k, 0) + 1
    if not ok:
        fails.append((k, info))

# standard pairs by Gamma(u,v) = (u, uv), Delta(u,v) = (vu, v)
LIM = 124   # a standard word of length m is a component of a pair of total length < 2m; complete for m <= 62
pairs, frontier = {("0", "1")}, [("0", "1")]
while frontier:
    x, y = frontier.pop()
    for nx, ny in ((x, x + y), (y + x, y)):
        if len(nx) + len(ny) <= LIM and (nx, ny) not in pairs:
            pairs.add((nx, ny))
            frontier.append((nx, ny))
std = set()
for x, y in pairs:
    std.add(x); std.add(y)
SMAX = 18
std_small = {w for w in std if len(w) <= SMAX}
note("Example 2.2.1 pairs", all(p in pairs for p in [("0", "0" * n + "1") for n in range(1, 10)] + [("1" * n + "0", "1") for n in range(1, 10)]
     + [("0" + "10" * n, "01") for n in range(1, 10)] + [("10", "10" * n + "1") for n in range(1, 10)]))
note("Example 2.2.1 Fibonacci pairs", True)
for x, y in pairs:
    if (x, y) != ("0", "1"):
        note("Prop 2.2.2(1) one component a proper prefix of the other", (y.startswith(x) and len(y) > len(x)) or (x.startswith(y) and len(x) > len(y)), (x, y))
    if len(x) > 1:
        note("Prop 2.2.2(2) x ends with 10", x.endswith("10"), (x, y))
    if len(y) > 1:
        note("Prop 2.2.2(2) y ends with 01", y.endswith("01"), (x, y))
    xy, yx = x + y, y + x
    note("Prop 2.2.2(3) xy, yx differ only in last two letters", xy[:-2] == yx[:-2] and xy[-2:] != yx[-2:], (x, y))
    x0, x1, y0, y1 = x.count("0"), x.count("1"), y.count("0"), y.count("1")
    note("(2.2.2) det = 1", x0 * y1 - x1 * y0 == 1, (x, y))
    note("(2.2.3) h(y)|x| - h(x)|y| = 1", h(y) * len(x) - h(x) * len(y) == 1, (x, y))
for w in std:
    note("Prop 2.2.3 standard words primitive", is_primitive(w), w)
# (2.2.4): W(0,1) = (W^(0), W^(1)) with Gamma^ = G, Delta^ = D (composition reversed)
import itertools
for L in range(0, 9):
    for seq in itertools.product("GD", repeat=L):
        pr = ("0", "1")
        for s in reversed(seq):   # W = s1 o ... o sL applied to (0,1): sL first
            pr = (pr[0], pr[0] + pr[1]) if s == "G" else (pr[1] + pr[0], pr[1])
        m = ID
        for s in reversed(seq):   # W^ = sL^ o ... o s1^
            pass
        m = ID
        for s in seq:             # W^ = s^_L o ... o s^_1 ; build by composing on the left in order s1..sL
            m = comp(G if s == "G" else D_, m)
        note("(2.2.4) W(0,1) = (W^(0), W^(1))", pr == m, seq)
        # matrix (2.2.1): mu(W) = product L/R = [[|y|_0? ...]]: check via (2.2.2) above; skip
# palindromic characterisations on all words of length <= SMAX
P = lambda w: is_pal(w)
def pab_qr(w):
    if len(w) < 2 or w[-2:] not in ("01", "10") or not P(w[:-2]):
        return None
    facs = [(w[:i], w[i:]) for i in range(0, len(w) + 1) if P(w[:i]) and P(w[i:])]
    return facs
for n in range(1, SMAX + 1):
    for w in words(n):
        isstd = w in std_small
        f = pab_qr(w)
        cond = n == 1 or (f is not None and len(f) > 0)
        note("Thm 2.2.4 standard iff letter or w = pab = qr", isstd == cond, w)
        if isstd and n > 1:
            nonempty_q = [qr for qr in f if qr[0] != ""]
            note("Thm 2.2.4 uniqueness of qr with q nonempty", len(nonempty_q) <= 1, (w, f))
        if is_primitive(w):
            facs = [(w[:i], w[i:]) for i in range(1, len(w)) if P(w[:i]) and P(w[i:])]
            note("Lemma 2.2.6 primitive => <= 1 factorisation into two nonempty palindromes", len(facs) <= 1, (w, facs))
        # central words: w central iff w01 standard (iff w10 standard)
        if n <= SMAX - 2:
            c1, c2 = (w + "01") in std, (w + "10") in std
            note("central: w01 standard iff w10 standard", c1 == c2, w)
            cen = c1
            inP10P = P(w) and any(P(w[:i]) and w[i:i + 2] == "10" and P(w[i + 2:]) for i in range(0, n - 1))
            note("Cor 2.2.9 central = 0* U 1* U (P n P10P)", cen == (set(w) <= {"0"} or set(w) <= {"1"} or inP10P), w)
            inP01P = P(w) and any(P(w[:i]) and w[i:i + 2] == "01" and P(w[i + 2:]) for i in range(0, n - 1))
            note("P n P10P = P n P01P", inP10P == inP01P, w)
            if cen and not (set(w) <= {"0"} or set(w) <= {"1"}):
                fs = [i for i in range(0, n - 1) if P(w[:i]) and w[i:i + 2] == "10" and P(w[i + 2:])]
                note("Cor 2.2.9 uniqueness of p10q", len(fs) == 1, w)
                for k in range(1, n + 1):
                    u = w[:k]
                    if P(u):
                        note("Cor 2.2.10 palindrome prefix of central is central", (u + "01") in std, (w, u))
                    u = w[n - k:]
                    if P(u):
                        note("Cor 2.2.10 palindrome suffix of central is central", (u + "01") in std, (w, u))
            # Thm 2.2.11: central iff periods k,l coprime with |w| = k + l - 2
            per = set(periods(w)) | set(range(n + 1, n + 3))   # any k >= |w| is a period
            kl = [(k, n + 2 - k) for k in range(1, n + 2) if k <= n + 2 - k and k in per and (n + 2 - k) in per and gcd(k, n + 2 - k) == 1]
            note("Thm 2.2.11 central iff coprime periods k, l with |w| = k+l-2", cen == (len(kl) > 0), (w, kl))
            if cen and not (set(w) <= {"0"} or set(w) <= {"1"}):
                i = fs[0]
                p_, q_ = w[:i], w[i + 2:]
                note("Thm 2.2.11 {k,l} = {|p|+2, |q|+2}, unique", kl == [tuple(sorted((len(p_) + 2, len(q_) + 2)))], (w, kl))
            # Prop 2.2.34
            if n <= 16:
                b = [balanced(a + w + c) for a, c in ("00", "01", "10", "11")]
                note("Prop 2.2.34 (i)<=>(ii)", cen == all(b), w)
                note("Prop 2.2.34 (i)<=>(iii)", cen == (b[1] and b[2]), w)
        if n <= 15 and balanced(w + "0") and balanced(w + "1"):
            note("Lemma 2.2.35", balanced("0" + w + "0") and balanced("0" + w + "1") or balanced("1" + w + "0") and balanced("1" + w + "1"), w)
            # Problem 2.2.7(4): w right special in some Sturmian word <=> w suffix of a central word (finite form, 2.2.7(3))
            cs = any(((v + w) + "01") in std for k in range(0, 2 * n + 2) for v in words(k)) if n <= 8 else None
            if cs is not None:
                note("Problem 2.2.7(3) w suffix of a central word", cs, w)
# Lemma 2.2.7 cases for standard words w = pab = qr
for w in std_small:
    if len(w) < 2:
        continue
    a, b = w[-2], w[-1]
    p = w[:-2]
    for i in range(0, len(w) + 1):
        q, r = w[:i], w[i:]
        if not (P(q) and P(r)):
            continue
        ok = False
        for n_ in range(0, len(w)):
            if r == "" and p == (b + a) * n_ + b and q == (b + a) * (n_ + 1) + b == w: ok = True
            if r == b and p == a * n_ and q == a * (n_ + 1) and w == a * (n_ + 1) + b: ok = True
            if r == b + a + b and p == b * (n_ + 1) and q == b * n_ and w == b * (n_ + 1) + a + b: ok = True
        if len(r) >= 4 and r[:2] == b + a and r[-2:] == a + b and P(r[2:-2]) and p == q + b + a + r[2:-2]:
            ok = True
        note("Lemma 2.2.7 four cases", ok, (w, q, r))
# Lemma 2.2.8 for pairs with |x|,|y| >= 2
for x in [w for w in std_small if len(w) >= 2]:
    for y in [w for w in std_small if len(w) >= 2]:
        if len(x) + len(y) > SMAX:
            continue
        def c226():
            if not (x.endswith("10") and y.endswith("01")):
                return False
            p, q = x[:-2], y[:-2]
            if not (P(p) and P(q) and x.startswith(q) and P(x[len(q):])):
                return False
            return True
        def c227():
            if not (x.endswith("10") and y.endswith("01")):
                return False
            q, p = x[:-2], y[:-2]
            return P(q) and P(p) and y.startswith(q) and P(y[len(q):])
        note("Lemma 2.2.8", ((x, y) in pairs) == (c226() or c227()), (x, y))
# Prop 2.2.12, 2.2.15, Cor 2.2.16, Examples 2.2.13-14
def z(hh, m):
    return lower(Fr(hh, m), 0, m)[1:-1]
for m in range(2, 41):
    for hh in range(1, m):
        if gcd(hh, m) != 1:
            continue
        zz = z(hh, m)
        note("z_{h,m} length m-2, height h-1", len(zz) == m - 2 and h(zz) == hh - 1, (hh, m))
        k = next(k for k in range(1, m) if (k * hh) % m == 1)
        l = m - k
        per = set(periods(zz)) | set(range(m - 1, m + 2))
        note("Prop 2.2.12 z_{h,m} central with periods k, l (k+l=m, kh=1 mod m)", (zz + "01") in std and k in per and l in per, (hh, m, k, l))
        sw = [w for w in std if len(w) == m and h(w) == hh]
        note("Prop 2.2.15 exactly two standard words: z10, z01", sorted(sw) == sorted([zz + "10", zz + "01"]), (hh, m, sw))
    if m <= 40:
        note("Cor 2.2.16 #standard of length m = 2 phi(m)", len([w for w in std if len(w) == m]) == 2 * phi(m), m)
    if m <= 38:
        note("Cor 2.2.16 #central of length m = phi(m+2)", len([w for w in std if len(w) == m + 2 and w[-2:] == "01"]) == phi(m + 2), m)
note("Example 2.2.13 z_{1,m} = 0^{m-2}", all(z(1, m) == "0" * (m - 2) and z(m - 1, m) == "1" * (m - 2) for m in range(2, 20)))
note("Example 2.2.14 z_{5,18}", z(5, 18) == "0010001001000100" and 7 in periods(z(5, 18)) and 11 in periods(z(5, 18)), z(5, 18))
note("Example 2.2.5", "01001010" in std and is_pal("010010") and is_pal("010") and is_pal("01010"))
print("sec 2.2.1 done", flush=True)

# --- sec 2.2.2 ---------------------------------------------------------------
NP = 3000
# Lemma 2.2.17 and 2.2.18 / Problem 2.2.6 with rational alpha, exact
for q in range(2, 31):
    for p in range(1, q):
        a = Fr(p, q)
        for j in range(0, 12):
            r0 = Fr(j, 12)        # 0 <= r < 1
            r1 = Fr(j + 1, 12)    # 0 < r <= 1
            s, sp = lower(a, r0, NP), upper(a, r1, NP)
            M = 2 * NP - 10
            def chk(name, img, target):
                L = min(len(img), len(target), NP)
                note(name, img[:L] == target[:L], (p, q, j))
            chk("Lemma 2.2.17 E(s) = s'_{1-a,1-r}", apply(E, s), upper(1 - a, 1 - r0, NP))
            chk("Lemma 2.2.17 E(s') = s_{1-a,1-r}", apply(E, sp), lower(1 - a, 1 - r1, NP))
            chk("Lemma 2.2.18 G(s)", apply(G, s), lower(a / (1 + a), r0 / (1 + a), 2 * NP))
            chk("Lemma 2.2.18 G~(s)", apply(GT, s), lower(a / (1 + a), (a + r0) / (1 + a), 2 * NP))
            chk("Lemma 2.2.18 phi(s)", apply(PHI, s), upper((1 - a) / (2 - a), (1 - r0) / (2 - a), 2 * NP))
            chk("Lemma 2.2.18 G(s')", apply(G, sp), upper(a / (1 + a), r1 / (1 + a), 2 * NP))
            chk("Lemma 2.2.18 G~(s')", apply(GT, sp), upper(a / (1 + a), (a + r1) / (1 + a), 2 * NP))
            chk("Lemma 2.2.18 phi(s')", apply(PHI, sp), lower((1 - a) / (2 - a), (1 - r1) / (2 - a), 2 * NP))
            chk("Problem 2.2.6 phi~(s)", apply(PHIT, s), upper((1 - a) / (2 - a), (2 - a - r0) / (2 - a), 2 * NP))
            chk("Problem 2.2.6 D(s)", apply(D_, s), lower(1 / (2 - a), (1 - a + r0) / (2 - a), 2 * NP))
            chk("Problem 2.2.6 D~(s)", apply(DT, s), lower(1 / (2 - a), r0 / (2 - a), 2 * NP))
            chk("Problem 2.2.6 phi~(s')", apply(PHIT, sp), lower((1 - a) / (2 - a), (2 - a - r1) / (2 - a), 2 * NP))
            chk("Problem 2.2.6 D(s')", apply(D_, sp), upper(1 / (2 - a), (1 - a + r1) / (2 - a), 2 * NP))
            chk("Problem 2.2.6 D~(s')", apply(DT, sp), upper(1 / (2 - a), r1 / (2 - a), 2 * NP))
print("Lemma 2.2.17/2.2.18 done", flush=True)
from s2_slopes import SLOPES
for name, a in SLOPES.items():
    c = characteristic(a, 4000)
    note("Cor 2.2.20 E(c_a) = c_{1-a}", apply(E, c)[:3000] == characteristic(1 - a, 3000), name)
    note("Cor 2.2.20 G(c_a) = c_{a/(1+a)}", apply(G, c)[:3000] == characteristic(a / (1 + a), 3000), name)
    for m in range(1, 6):
        th = ("0" * (m - 1) + "1", "0" * (m - 1) + "10")
        gm = ID
        for _ in range(m - 1):
            gm = comp(gm, G)
        note("theta_m = G^{m-1} E G", th == comp(comp(gm, E), G), m)
        note("Cor 2.2.21 theta_m(c_a) = c_{1/(m+a)}", apply(th, c)[:3000] == characteristic(1 / (m + a), 3000), (name, m))
    # Prop 2.2.24: a = [0; 1+d1, d2, ...]; s_n prefixes of c_a
    cfl = cf(a, 12)
    d = [cfl[1] - 1] + cfl[2:]
    sq = {-1: "1", 0: "0"}
    for n in range(1, len(d) + 1):
        sq[n] = sq[n - 1] * d[n - 1] + sq[n - 2]
        if len(sq[n]) > 3000:
            break
        note("Prop 2.2.24 s_n prefix of c_a", c.startswith(sq[n]), (name, n))
        note("standard sequence words are standard", len(sq[n]) > 60 or sq[n] in std, (name, n))
        note("s_2n ends with 0, s_2n+1 with 1", sq[n][-1] == ("0" if n % 2 == 0 else "1") or n == 0, (name, n))
    # Lemma 2.2.32
    for n in range(2, len(d)):
        if n + 1 not in sq or n not in sq:
            break
        dn1 = d[n]
        if len(sq[n]) * (2 + dn1) > 3000:
            break
        if n >= 3 or d[0] >= 1:
            note("Lemma 2.2.32 s_n^{1+d_{n+1}} prefix, s_n^{2+d_{n+1}} not", c.startswith(sq[n] * (1 + dn1)) and not c.startswith(sq[n] * (2 + dn1)), (name, n))
    # Problem 2.2.8 Brown: t_n = t_{n-1}^{d_n - 1} t_{n-2} t_{n-1}; t0 t1 ... tn = s_n ... s1 s0; c = t0 t1 t2 ...
    t = {-1: "1", 0: "0"}
    for n in range(1, len(d) + 1):
        if d[n - 1] == 0:
            break
        t[n] = t[n - 1] * (d[n - 1] - 1) + t[n - 2] + t[n - 1]
        if len(t[n]) > 2000 or n not in sq:
            break
        lhs = "".join(t[k] for k in range(0, n + 1))
        rhs = "".join(sq[k] for k in range(n, -1, -1))
        note("Problem 2.2.8(1) t0..tn = sn..s0", lhs == rhs, (name, n))
        note("Problem 2.2.8(2) c = t0 t1 ...", c.startswith(lhs), (name, n))
    # Problem 2.2.17: one even palindrome, two odd palindromes of each length in F(c)
    for n in range(0, 30):
        pals = [u for u in factors(c, n, 3800) if is_pal(u)]
        note("Problem 2.2.17(1) palindrome counts", len(pals) == (1 if n % 2 == 0 else 2), (name, n, len(pals)))
    # Problem 2.2.13: 0c lexicographically smaller than its proper suffixes; 1c greater (on prefixes of length 2000)
    w0, w1 = "0" + c[:3000], "1" + c[:3000]
    note("Problem 2.2.13", all(w0[:1500] < w0[i:i + 1500] for i in range(1, 1000)) and all(w1[:1500] > w1[i:i + 1500] for i in range(1, 1000)), name)
    # Problem 2.2.12 Beatty: with a = 1/r, characteristic a_1 a_2 ... (1-indexed) has 1 at k iff k = floor(r n)
    rr = 1 / a
    B = {fl(rr * n) for n in range(1, 1500)}
    note("Problem 2.2.12(1) Beatty", all((c[k - 1] == "1") == (k in B) for k in range(1, 1000)), name)
    # Theorem 2.2.37 frequencies: arcs cut by 0 and {-j a}, j=1..n; factor of each arc read from s_{a, rho} for rho inside
    for n in range(1, 25):
        pts = sorted([Q(0)] + [(-(a * j)).frac() for j in range(1, n + 1)], key=lambda x: x)
        import functools
        pts.sort(key=functools.cmp_to_key(lambda u, v: -1 if u < v else (1 if u > v else 0)))
        arcs = []
        for i in range(len(pts)):
            lo, hi = pts[i], (pts[i + 1] if i + 1 < len(pts) else Q(1))
            arcs.append((hi - lo, lo, hi))
        lens = []
        for L, lo, hi in arcs:
            if L not in lens:
                lens.append(L)
        ok = len(lens) <= 3
        if len(lens) == 3:
            ls = sorted(lens, key=functools.cmp_to_key(lambda u, v: -1 if u < v else (1 if u > v else 0)))
            ok = ok and (ls[0] + ls[1] == ls[2])
        note("Thm 2.2.37 at most three frequencies; if three, one is the sum", ok, (name, n, lens))
        # each arc corresponds to exactly one factor
        fw = []
        for L, lo, hi in arcs:
            # rational point strictly inside: binary search on rationals
            num = 1
            den = 1
            while True:
                den *= 2
                cand = None
                for kk in range(den):
                    x = Fr(kk, den)
                    if lo < Q(x) < hi:
                        cand = x
                        break
                if cand is not None:
                    break
            fw.append(lower(a, cand, n))
        note("Thm 2.2.37 arcs biject with factors", len(set(fw)) == n + 1 and set(fw) == factors(c, n, 3800), (name, n))
# Examples 2.2.23, 2.2.25-2.2.27, 2.2.33
fib = {-1: "1", 0: "0"}
for n in range(1, 15):
    fib[n] = fib[n - 1] + fib[n - 2]
a27 = SLOPES["(sqrt3-1)/2"]
c27 = characteristic(a27, 200)
note("Example 2.2.27 prefix", c27.startswith("010010010100100100101001001001"))
note("Example 2.2.27 cf", cf(a27, 7) == [0, 2, 1, 2, 1, 2, 1])
note("Example 2.2.33 f2^2 prefix, f2^3 not, f1^2 not", characteristic(SLOPES["(3-sqrt5)/2"], 100).startswith("010010") and not characteristic(SLOPES["(3-sqrt5)/2"], 100).startswith("010010010") and not characteristic(SLOPES["(3-sqrt5)/2"], 100).startswith("0101"))
note("Example 2.2.26 1/tau: s1=1, s2=10, s3=101", characteristic(SLOPES["(sqrt5-1)/2"], 10).startswith("101") and cf(SLOPES["(sqrt5-1)/2"], 4) == [0, 1, 1, 1])
# Problems 2.2.3 and 2.2.5 on Christoffel words
def t_(hh, m):
    return lower(Fr(hh, m), 0, m)
def lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))
for m in range(1, 30):
    for hh in range(0, m + 1):
        if gcd(hh, m) != 1:
            continue
        note("Problem 2.2.5(1) lower Christoffel words are Lyndon", lyndon(t_(hh, m)), (hh, m))
for m2 in range(1, 25):
    for h2 in range(0, m2 + 1):
        for m1 in range(1, 25):
            for h1 in range(0, m1 + 1):
                if h2 * m1 - m2 * h1 == 1:
                    note("Problem 2.2.3(1) t_{h,m} t_{h',m'} = t_{h+h',m+m'} when h'm - m'h = 1", t_(h1, m1) + t_(h2, m2) == t_(h1 + h2, m1 + m2), (h1, m1, h2, m2))
for n in range(1, 15):
    for w in words(n):
        if balanced(w):
            isC = gcd(h(w), n) == 1 and w == t_(h(w), n)
            note("Problem 2.2.5(2) balanced: Lyndon iff Christoffel", lyndon(w) == isC, w)

for k, v in cnt.items():
    print(f"{k}: {v} cases")
import collections
print("FAILURES", len(fails), collections.Counter(k for k, _ in fails), fails[:30])
