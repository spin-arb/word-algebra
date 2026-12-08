"""Second-freeze checks K7-K8 of LOG.md. Run: python3 check2.py > check2.out; --mutant m5 for the mutant."""
import sys
from collections import Counter, defaultdict
from common import *

MUT = sys.argv[sys.argv.index("--mutant") + 1] if "--mutant" in sys.argv else None
FAIL = Counter()


def fail(tag, d):
    if FAIL[tag] < 3:
        print("  FAIL", tag, d)
    FAIL[tag] += 1


rearr, biword, bb = lib()
stdR = (lambda w: std(w)) if MUT == "m5" else (lambda w: std(w, "right"))
den_w = lambda w: biword.den_via_circuit(w, max(w) if w else 1)
den_p = lambda s: biword.den_via_circuit(s, len(s) if s else 1)

# K7 invariance
nw = 0
for w in W():
    s = stdR(w)
    if exc(w) != exc(s):
        fail("K7.exc-invariance", (w, s))
    if den_w(w) != den_p(s):
        fail("K7.den-invariance", (w, s))
    nw += 1
# K7 fibres
for n in range(0, 9):
    P = perms(n)
    for c in (compositions(n) if n else [()]):
        S = partial_sums(c) if c else frozenset()
        R = rearrangements(c) if c else [()]
        img = {stdR(w) for w in R}
        full = frozenset(range(1, n))
        target = {s for s in P if (full - iDes(s)) <= S}
        if len(img) != len(R) or img != target:
            fail("K7.fibre", c)
# K7 refined distributions
nS = 0
for n in range(1, 9):
    full = frozenset(range(1, n))
    A = defaultdict(Counter); B = defaultdict(Counter); A1 = defaultdict(Counter); B1 = defaultdict(Counter)
    for s in perms(n):
        D = iDes(s)
        A[D][(exc(s), den_p(s))] += 1
        A1[D][exc(s)] += 1
        B[D][(des(s), maj(s))] += 1
        B1[D][des(s)] += 1
    for k in range(n):
        for S in itertools.combinations(range(1, n), k):
            S = frozenset(S)
            if A[full - S] != B[S]:
                fail("K7.refined(exc,den)", (n, sorted(S)))
            if A1[full - S] != B1[S]:
                fail("K7.refined-exc", (n, sorted(S)))
            nS += 1
# K7 consequence on words, brute: (exc,den) ~ (des,maj) on R(c)
ncl = 0
for n in range(1, 8):
    for c in compositions(n, maxparts=4):
        R = rearrangements(c)
        if Counter((exc(w), den_w(w)) for w in R) != Counter((des(w), maj(w)) for w in R):
            fail("K7.words", c)
        ncl += 1
print(f"K7: {nw} words invariance; fibres n<=8; {nS} refined sets S; {ncl} word classes; failures {sum(v for k, v in FAIL.items() if k.startswith('K7'))}")

# K8 intertwining (reported)
for name, T in {"fft_word": rearr.fft_word, "phi": biword.phi, "Psi": biword.Psi}.items():
    bad = 0; ex = None
    for w in W():
        t = tuple(T(w))
        if Counter(t) != Counter(w) or std(t) != tuple(T(stdR(w))):
            bad += 1; ex = ex or (w, t, stdR(w), tuple(T(stdR(w))))
    print(f"K8: std(T w) = T(std_R w) for {name}: {bad == 0}" + ("" if not bad else f" [{bad} failures; first {ex}]"))
print("TOTAL FAILURES (K7 gated)", sum(FAIL.values()), dict(FAIL))
