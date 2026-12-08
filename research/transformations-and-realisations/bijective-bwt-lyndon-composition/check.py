"""Checks C1-C10 for the bijective BWT investigation. Run: python3 check.py > check.out"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bbwt import *

RANGES = [(2, 14), (3, 9), (4, 7)]   # frozen in LOG.md before the run
fails = Counter(); counts = Counter()

def inv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return q

def ok(tag, cond, witness=None):
    counts[tag] += 1
    if not cond:
        fails[tag] += 1
        if fails[tag] <= 3:
            print('FAIL', tag, witness)

for q, N in RANGES:
    for n in range(0, N + 1):
        image = set()
        for w in words(q, n):
            facs = lyndon_factorisation(w)
            # C0 factorisation is the CFL one
            ok('C0 Lyndon factorisation nonincreasing Lyndon, concatenates to w',
               all(is_lyndon(f) for f in facs) and all(facs[i] >= facs[i + 1] for i in range(len(facs) - 1))
               and tuple(x for f in facs for x in f) == w, w)
            L = bbwt(w)
            image.add(L)
            # C1 inverse
            ok('C1 ibbwt(bbwt(w)) = w', ibbwt(L) == w, w)
            # C2 Parikh vector and type
            ok('C2a Parikh vector preserved', Counter(L) == Counter(w), w)
            st = standard_permutation(L)
            ok('C2b cycle type of std(BBWT w) = type of w (Lyndon factor lengths)',
               cycle_type(st) == tuple(sorted((len(f) for f in facs), reverse=True)), w)
            # C3 Gessel identification: std(BBWT w) = r o sigma(w) o r
            if n:
                s = [x - 1 for x in gessel_sigma(w)]
                conj = [n - 1 - s[n - 1 - i] for i in range(n)]
                ok('C3 std(BBWT w) = r sigma(w) r (Gessel normalisation, acow 11.5)', list(st) == conj, w)
            # C4 Problem 1.8.3: T(w) = BBWT(min conjugate of w)
            if n:
                ok('C4 T(w) = BBWT(min conjugate(w))', T(w) == bbwt(min_conjugate(w)), w)
            # C5 peeling laws
            if n and q >= 2:
                k = 0
                while k < n and w[n - 1 - k] == 0:
                    k += 1
                u = w[:n - k]
                ok('C5a BBWT(u 0^k) = 0^k BBWT(u), u not ending in 0', L == (0,) * k + bbwt(u), w)
                z = q - 1; k = 0
                while k < n and w[k] == z:
                    k += 1
                u = w[k:]
                ok('C5b BBWT(z^k u) = BBWT(u) z^k, z max letter, u not starting with z', L == bbwt(u) + (z,) * k, w)
        # C1' surjectivity: image is all of A^n
        ok('C1b BBWT onto A^n', len(image) == q ** n, (q, n))

# C6 one-occurrence words over a two-letter alphabet: BBWT(a^i b a^j) = a^j b a^i and dual
for n in range(1, 60):
    for i in range(n):
        j = n - 1 - i
        w = (0,) * i + (1,) + (0,) * j
        ok('C6a BBWT(0^i 1 0^j) = 0^j 1 0^i', bbwt(w) == (0,) * j + (1,) + (0,) * i, w)
        w = (1,) * i + (0,) + (1,) * j
        ok('C6b BBWT(1^i 0 1^j) = 1^j 0 1^i', bbwt(w) == (1,) * j + (0,) + (1,) * i, w)

# C7 fixed-point families a b^m a and b a^m b
for m in range(1, 80):
    w = (0,) + (1,) * m + (0,)
    ok('C7a 0 1^m 0 fixed', bbwt(w) == w, m)
    w = (1,) + (0,) * m + (1,)
    ok('C7b 1 0^m 1 fixed', bbwt(w) == w, m)
    # generalisation over larger alphabets: a c^m a with a < c, both letters
    for c in (2, 3):
        w = (0,) + (c,) * m + (0,)
        ok('C7c 0 c^m 0 fixed (c > 0)', bbwt(w) == w, (c, m))

# C8 first letter of BBWT(w) is the last letter of w (w nonempty)
for q, N in RANGES:
    for n in range(1, N + 1):
        for w in words(q, n):
            ok('C8 BBWT(w)[0] = w[-1]', bbwt(w)[0] == w[-1], w)

# C9 closed forms on binary words with exactly two occurrences of the minority letter, n <= 60
def tw(x, y, i, j, k):
    return (x,) * i + (y,) + (x,) * j + (y,) + (x,) * k
for n in range(2, 61):
    for i in range(n - 1):
        for j in range(n - 1 - i):
            k = n - 2 - i - j
            g, f = ((i - j - 1, 2 * j + 1) if i > j else (j - i, 2 * i))
            ok('C9a BBWT(a^i b a^j b a^k) = a^k b a^g b a^f', bbwt(tw(0, 1, i, j, k)) == tw(0, 1, k, g, f), (i, j, k))
            # dual: b^k a b^j a b^i is rc of a^i b a^j b a^k
            ok('C9b BBWT(b^k a b^j a b^i) = b^f a b^g a b^k', bbwt(tw(1, 0, k, j, i)) == tw(1, 0, f, g, k), (i, j, k))
            fixed = bbwt(tw(0, 1, i, j, k)) == tw(0, 1, i, j, k)
            pred = (i == 0 and k == 0) or (i == k == 2 * j + 1)
            ok('C10a a^i b a^j b a^k fixed iff (i,k)=(0,0) or i=k=2j+1', fixed == pred, (i, j, k))
            fixed = bbwt(tw(1, 0, i, j, k)) == tw(1, 0, i, j, k)
            ok('C10b b^i a b^j a b^k fixed iff (i,k)=(0,0) or i=k=2j+1', fixed == pred, (i, j, k))

# C11 (observation) binary fixed points: leading run length = trailing run length
for n in range(1, 17):
    for w in words(2, n):
        if bbwt(w) == w:
            a = len(w) - len(tuple(itertools.dropwhile(lambda x: x == w[0], w)))
            b = len(w) - len(tuple(itertools.dropwhile(lambda x: x == w[-1], w[::-1])))
            ok('C11 binary fixed point: w[0] = w[-1] and equal end runs', w[0] == w[-1] and a == b, w)

print()
for tag in sorted(counts):
    print(f'{tag}: {counts[tag]} cases, {fails[tag]} failures')
print('TOTAL failures', sum(fails.values()))
