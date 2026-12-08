"""R5 (Problems 1.1.3, 1.3.4) and R6 (Problem 1.3.5): border and KMP-next algorithms."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from words import *

fails = 0
def check(c, m):
    global fails
    if not c:
        fails += 1
        if fails < 30:
            print('FAIL', m)


def phi_alg(w):
    """Problem 1.1.3a as printed, line 5 read a_{j+1}; 1-based phi[1..n]; also counts comparisons."""
    n = len(w); a = ' ' + w
    phi = [0] * (n + 1); comps = 0
    for i in range(2, n + 1):
        j = phi[i - 1]
        while j > 0:
            comps += 1
            if a[i] != a[j + 1]:
                j = phi[j]
            else:
                break
        if j == 0:
            comps += 1
            phi[i] = 0 if a[i] != a[1] else 1
        else:
            phi[i] = j + 1
    return phi, comps


def psi_def(w):
    n = len(w); a = ' ' + w
    psi = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(i - 1, 0, -1):
            if a[1:j] == a[i - j + 1:i] and a[i] != a[j]:
                psi[i] = j
                break
    return psi


def psi_alg(w, literal):
    """Problem 1.3.5a; line 1 read psi(1) <- 0; line 6 literal (both branches psi(j)) or repaired (else j).
    Returns psi and the maximum number of consecutive executions of line 4's body at one i."""
    n = len(w); a = ' ' + w
    psi = [0] * (n + 1)
    i, j = 1, 0
    maxrun = 0
    js_at_6 = {}
    while i < n:
        run = 0
        while j > 0 and a[i] != a[j]:
            j = psi[j]; run += 1
        maxrun = max(maxrun, run)
        i += 1; j += 1
        js_at_6[i] = j
        if a[i] == a[j]:
            psi[i] = psi[j]
        else:
            psi[i] = psi[j] if literal else j
    return psi, maxrun, js_at_6


def match_delay(u, alpha):
    """Max consecutive pattern shifts at one text position when matching u (psi repaired) against any text."""
    n = len(u); a = ' ' + u
    psi = psi_def(u)
    best = 0
    # the delay at one text letter c depends only on the current state j (1..n) and c
    for j0 in range(1, n + 1):
        for c in alpha:
            j, run = j0, 0
            while j > 0 and c != a[j]:
                j = psi[j]; run += 1
            best = max(best, run)
    return best


lam = {1: 1, 2: 1}
for r in range(3, 40):
    lam[r] = lam[r - 1] + lam[r - 2]
def r_of(n):
    for r in range(0, 37):
        if lam.get(r + 3, 0) <= n < lam[r + 4]:
            return r
    return None

# ---- 1.1.3a,b
maxcomp = {}
for alpha, N in (('ab', 16), ('abc', 10)):
    for n in range(1, N + 1):
        for w in words(alpha, n):
            phi, comps = phi_alg(w)
            check(all(phi[i] == border(w[:i]) for i in range(1, n + 1)), ('phi', w))
            check(comps <= 2 * n, ('2n', w))
            key = (alpha, n)
            if comps > maxcomp.get(key, (-1,))[0]:
                maxcomp[key] = (comps, w)
print('R5 1.1.3a: phi algorithm = brute-force border on all binary words <= 16, ternary <= 10; fails so far', fails)
print('R5 1.1.3b max comparisons (alphabet, n): max, witness:', {k: v for k, v in maxcomp.items() if k[1] in (1, 2, 3, 4, 5, 8, 10, 16)})
print('R5 1.1.3b max - 2n:', sorted({(k[0], k[1], v[0] - 2 * k[1]) for k, v in maxcomp.items()}))

# ---- 1.1.3c readings
res = {c: [0, None] for c in ('C1', 'C2', 'C3', 'C4')}
npairs = 0
for lu in range(1, 6):
    for u in words('ab', lu):
        for lv in range(1, 10):
            for v in words('ab', lv):
                truth = u in v
                w = u + v
                phi, _ = phi_alg(w)
                n = len(w)
                c1 = any(phi[i] >= lu for i in range(lu + 1, n + 1))
                c2 = any(phi[i] >= lu for i in range(2 * lu, n + 1))
                def chain(i):
                    b = phi[i]
                    while b > 0:
                        if b == lu:
                            return True
                        b = phi[b]
                    return False
                c3 = any(chain(i) for i in range(2 * lu, n + 1))
                phi4, _ = phi_alg(u + '#' + v)
                c4 = any(phi4[i] == lu for i in range(lu + 2, n + 2))
                for name, val in (('C1', c1), ('C2', c2), ('C3', c3), ('C4', c4)):
                    if val != truth:
                        res[name][0] += 1
                        if res[name][1] is None or len(u + v) < len(res[name][1][0] + res[name][1][1]):
                            res[name][1] = (u, v, truth)
                npairs += 1
print(f'R5 1.1.3c readings over {npairs} pairs (|u|<=5, |v|<=9): wrong answers and a shortest witness (u, v, truth):', res)

# ---- 1.3.4
lit_ok = rep_ok = 0; lit_bad = []; total = 0
for n in range(1, 13):
    for w in words('ab', n):
        total += 1
        b = border(w)
        # all representations w = (st)^{k+1} s, s, t in A*, k >= 0 ; u = (st)^k s
        reps = []
        for p in range(0, n + 1):          # p = |st|
            for ls in range(0, n + 1):
                if p == 0:
                    continue
                if (n - ls) % p != 0 or (n - ls) // p < 1 or ls > n:
                    continue
                k1 = (n - ls) // p
                st = w[:p]
                s = w[n - ls:]
                if ls > p:
                    # s must be a prefix of st for s,t to exist: st = s t
                    continue
                if st[:ls] != s:
                    continue
                if st * k1 + s != w:
                    continue
                reps.append((ls, p, (st * (k1 - 1)) + s))
        # literal: |s| minimal
        mins = min(r[0] for r in reps)
        lit_us = {r[2] for r in reps if r[0] == mins}
        if lit_us == {w[:b]}:
            lit_ok += 1
        elif len(lit_bad) < 3:
            lit_bad.append((w, w[:b], sorted(lit_us, key=len)))
        minp = min(r[1] for r in reps)
        rep_us = {r[2] for r in reps if r[1] == minp}
        # repaired: |st| minimal; u among those with that period, k maximal (s shortest)
        ok = w[:b] in rep_us and (n - b) == minp
        rep_ok += ok
        check(ok, ('1.3.4 repaired', w))
print(f'R5 1.3.4: {total} binary words <= 12; literal reading (|s| minimal) gives phi(w) uniquely in {lit_ok}; examples where it fails (w, phi(w), candidate u by literal reading): {lit_bad}; repaired reading (|st| minimal, i.e. n - phi(w) is the least period) holds in {rep_ok}')
# primitive root
proot = 0
for alpha, N in (('ab', 16), ('abc', 10)):
    for n in range(1, N + 1):
        for w in words(alpha, n):
            phi, _ = phi_alg(w)
            p = n - phi[n]
            root = w[:p] if n % p == 0 else w
            check(root == primitive_root(w), ('root', w)); proot += 1
print(f'R5 1.3.4 primitive root from phi(n): {proot} words; fails so far {fails}')

# ---- 1.3.5
lit_eq = rep_eq = tot = 0; lit_first_bad = None; hint_ok = 0
maxdelay = {}
for alpha, N in (('ab', 18), ('abc', 11)):
    for n in range(1, N + 1):
        md = (-1, None)
        for w in words(alpha, n):
            pd = psi_def(w)
            pl, _, _ = psi_alg(w, True)
            pr, run, js = psi_alg(w, False)
            tot += 1
            lit_eq += pl == pd
            if pl != pd and (lit_first_bad is None or len(w) < len(lit_first_bad[0])):
                lit_first_bad = (w, pl[1:], pd[1:])
            rep_eq += pr == pd
            check(pr == pd, ('psi repaired', w))
            phi, _ = phi_alg(w)
            okh = all(js[i] == phi[i - 1] + 1 for i in js)
            hint_ok += okh
            check(okh, ('hint', w))
            if run > md[0]:
                md = (run, w)
        maxdelay[(alpha, n)] = md
print(f'R6 1.3.5a: {tot} words; literal line 6 equals the definition on {lit_eq}, shortest failure (w, literal psi, defined psi): {lit_first_bad}; repaired line 6 equals it on {rep_eq}; hint j = phi(i-1)+1 at line 6 on {hint_ok}')
print('R6 1.3.5c preprocessing delay (alphabet, n): max, witness, r(n):')
for k, v in sorted(maxdelay.items()):
    print('   ', k, v, r_of(k[1]))
    check(v[0] <= r_of(k[1]) if r_of(k[1]) is not None else True, ('delay bound', k))
# matching delay
print('R6 1.3.5b/c matching delay over all patterns (alphabet, n): max, witness, r(n):')
for alpha, N in (('ab', 16), ('abc', 9)):
    for n in range(1, N + 1):
        best = (-1, None)
        for u in words(alpha, n):
            d = match_delay(u, alpha)
            if d > best[0]:
                best = (d, u)
        print('   ', (alpha, n), best, r_of(n))
# Fibonacci attainment
f = fib_words(16)
print('R6 Fibonacci-word prefixes: (n, delay in preprocessing of the prefix of f_m of length n, matching delay, r(n)):')
long = f[15]
for n in range(1, 22):
    u = long[:n]
    _, run, _ = psi_alg(u, False)
    print('   ', n, u, run, match_delay(u, 'ab'), r_of(n))
print('TOTAL FAILS', fails)
