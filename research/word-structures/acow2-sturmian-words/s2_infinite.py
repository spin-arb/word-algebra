"""S2: statements about infinite Sturmian words via long exact prefixes (frozen rule S2)."""
from fractions import Fraction as Fr
from sturm import *

SLOPES = {
    "(sqrt5-1)/2": from_cf([0], [1]),
    "(3-sqrt5)/2": from_cf([0, 2], [1]),
    "(sqrt3-1)/2": from_cf([0], [2, 1]),
    "sqrt2-1": from_cf([0], [2]),
    "(sqrt13-3)/2": from_cf([0], [3]),
    "[0;1,4,overline(1,2)]": from_cf([0, 1, 4], [1, 2]),
    "[0;5,overline(2,1,3)]": from_cf([0, 5], [2, 1, 3]),
}
RHOS = [Fr(0), Fr(1, 7), Fr(2, 5), Fr(1, 2), Fr(5, 6)]
N, NMAXF = 20000, 40
fails, cnt = [], {}

def note(k, ok, info=""):
    cnt[k] = cnt.get(k, 0) + 1
    if not ok:
        fails.append((k, info))

def fset(w, n):
    return {w[i:i + n] for i in range(len(w) - NMAXF)}

for name, a in SLOPES.items():
    assert Q(0) < a < Q(1)
    c = characteristic(a, N)
    note("c_a = s'_{a,a}", c == upper(a, a, N), name)
    note("s_{a,0} = 0c_a, s'_{a,0} = 1c_a", lower(a, 0, N) == "0" + c[:N - 1] and upper(a, 0, N) == "1" + c[:N - 1], name)
    words_by_rho = {r: lower(a, r, N) for r in RHOS}
    words_by_rho.update({("u", r): upper(a, r if r > 0 else Fr(1), N) for r in RHOS})
    # Prop 2.1.22: 0c and 1c balanced (prefixes)
    note("Prop 2.1.22 (0c, 1c balanced prefixes)", balanced("0" + c[:300]) and balanced("1" + c[:300]), name)
    for n in range(1, NMAXF + 1):
        Fc = fset(c, n)
        for key, s in words_by_rho.items():
            Fs = fset(s, n)
            note("complexity n+1", len(Fs) == n + 1, (name, key, n, len(Fs)))
            note("Prop 2.1.18(1) same slope same factors", Fs == Fc, (name, key, n))
            note("Prop 2.1.19 closed under reversal", {rev(u) for u in Fs} == Fs, (name, key, n))
            rs = [u for u in fset(s, n) if (u + "0") in fset(s, n + 1) and (u + "1") in fset(s, n + 1)] if n < NMAXF else None
            if rs is not None:
                note("Prop 2.1.23 right special = reversed prefix of c_a", rs == [rev(c[:n])], (name, key, n, rs))
    # Prop 2.1.20 lexicographic order vs intercept (lower words, 0 <= rho < 1)
    rs_sorted = sorted(RHOS)
    for i in range(len(rs_sorted) - 1):
        note("Prop 2.1.20 lex order = intercept order", words_by_rho[rs_sorted[i]] < words_by_rho[rs_sorted[i + 1]], (name, rs_sorted[i]))
    # cutting sequence (2.1.9): K_{b,r} = s_{b/(1+b), r/(1+b)}, built geometrically from grid crossings
    # b = a/(1-a) so that b/(1+b) = a; construct crossings of y = b x + r with the integer grid, x >= 0
    b = a / (1 - a)
    for r in [Fr(1, 3), Fr(1, 2)]:
        # points: vertical crossings at x = 0,1,2,... ; horizontal crossings at y = 1,2,... with x = (y - r)/b >= 0
        ev = []
        X = 3000
        for x in range(0, X):
            ev.append((Q(x), 0))          # vertical point -> letter 0
        y = 1
        while True:
            x = (Q(y) - r) / b
            if x > Q(X - 1):
                break
            if x >= Q(0):
                ev.append((x, 1))
            y += 1
        # order by x; a tie (integral point) cannot occur for irrational b and rational r unless r is special
        ev.sort(key=lambda t: (Fr(0), 0) if False else t[1])
        ev = sorted(ev, key=lambda t: t[1])
        import functools
        def cmp(s, t):
            if s[0] < t[0]:
                return -1
            if s[0] > t[0]:
                return 1
            return s[1] - t[1]
        ev.sort(key=functools.cmp_to_key(cmp))
        K = "".join(str(t[1]) for t in ev)
        target = lower(a, r / (1 + b), len(K))
        L = min(len(K), 2500)
        note("(2.1.9) cutting sequence = s_{b/(1+b), r/(1+b)}", K[:L] == target[:L], (name, r))
    print(name, "done", flush=True)

# Example 2.1.1, relation (2.1.1): f_{-1}=1, f_0=0, f_n = f_{n-1} f_{n-2}
f = {-1: "1", 0: "0"}
for n in range(1, 25):
    f[n] = f[n - 1] + f[n - 2]
for n in range(2, 20):
    g = "" if n == 2 else "".join(f[k] for k in range(n - 3, -1, -1))
    t = "01" if n % 2 == 1 else "10"
    note("(2.1.1) f_{n+2} = g_n ~f_n ~f_n t_n", f[n + 2] == g + rev(f[n]) + rev(f[n]) + t, n)
note("Example 2.1.1: f = c_{(3-sqrt5)/2}", characteristic(SLOPES["(3-sqrt5)/2"], 5000) == f[22][:5000])
# (2.1.2): phi(~u) 0 = 0 ~(phi(u)) for all words u, |u| <= 12
for n in range(0, 13):
    for u in words(n):
        note("(2.1.2)", apply(PHI, rev(u)) + "0" == "0" + rev(apply(PHI, u)), u)
# Lemma 2.1.14 rational slopes: s_{p/q, r} purely periodic with period q; balanced
for q in range(1, 25):
    for p in range(0, q + 1):
        if gcd(p, q) != 1:
            continue
        for j in range(0, 3 * q):
            r = Fr(j, 3 * q)
            s = lower(Fr(p, q), r, 6 * q)
            note("Lemma 2.1.14 rational: purely periodic, period q", all(s[i] == s[i + q] for i in range(5 * q)), (p, q, r))
            note("Lemma 2.1.14: balanced", balanced(s[:4 * q]), (p, q, r))
# Christoffel words t_{p,q} = 0 z 1, t'_{p,q} = 1 z 0, z palindrome; primitive
for q in range(2, 40):
    for p in range(1, q):
        if gcd(p, q) != 1:
            continue
        t, tp = lower(Fr(p, q), 0, q), upper(Fr(p, q), 0, q)
        z = t[1:-1]
        note("(2.1.14) Christoffel t=0z1, t'=1z0, z palindrome", t == "0" + z + "1" and tp == "1" + z + "0" and is_pal(z), (p, q))
        note("Christoffel primitive", is_primitive(t), (p, q))
# Example 2.1.16: 01^omega balanced but not mechanical (only s_{1,r} = 1^omega of slope 1)
note("Example 2.1.16", balanced("0" + "1" * 50) and all(lower(Fr(1), Fr(j, 7), 51) == "1" * 51 for j in range(7)))

for k, v in cnt.items():
    print(f"{k}: {v} cases")
print("FAILURES", len(fails), fails[:20])
