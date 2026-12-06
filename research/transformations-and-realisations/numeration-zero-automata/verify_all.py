"""Verification suite for the numeration zero-automata investigation.  Run: python3 verify_all.py
Standard library only; prints results recorded in results.txt."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zero_automata import *
from itertools import product

B, Bc = PHI, PHIC
T0 = time.time()

def section(t):
    print("\n== " + t)

section("1. carry automaton C(F,d) equals Z(F,d) on all words (brute force)")
for d, Lmax in ((1, 10), (2, 7), (3, 6)):
    C = carry_automaton(FIB, d, fibonacci_prune_factory(d))
    Cg = carry_automaton(FIB, d, generic_prune_factory(FIB, d))
    assert set(C.states) == set(Cg.states)
    tot = 0
    for L in range(Lmax + 1):
        Bz = brute_zero_words(FIB, d, L)
        Az = {w for w in product(range(-d, d + 1), repeat=L) if C.accepts(w)}
        assert Az == Bz, (d, L)
        tot += len(Bz)
    print(f"d={d}: lengths 0..{Lmax}, {tot} zero words, all agree; generic prune gives same state set")

section("2. state set = window S_d; minimality (Moore); accepting states")
rows = []
for d in range(1, 31):
    C = carry_automaton(FIB, d, fibonacci_prune_factory(d))
    S = set(C.states)
    W = fib_window(d)
    assert S == W, d
    acc = sorted(s for s in C.accept)
    assert acc == [(0, y) for y in range(-(d - 1), d)], d
    if d <= 20:
        k, sink, _ = minimise(C)
        assert k == len(S) and not sink
    rows.append((d, len(S)))
print("d |C(F,d)| (= |S_d|; minimal trim DFA checked for d<=20; accepting = {(0,y): |y|<d})")
print(" ".join(f"{d}:{n}" for d, n in rows))
const = 4 * B ** 3 / 5 ** 0.5
print("asymptotic constant 4 beta^3/sqrt5 =", round(const, 6), "; |S_d|/d^2 at d=30:", round(rows[-1][1] / 900, 6))

section("3. finite lemmas used in the window proof (independent of d)")
# accessible set with digits {-1,0,1}, explored inside a generous box
def reach_d1(box=12):
    s0 = (0, 0); seen = {s0}; st = [s0]
    while st:
        s = st.pop()
        for a in (-1, 0, 1):
            t = step(FIB, s, a)
            if max(abs(t[0]), abs(t[1])) <= box and t not in seen:
                seen.add(t); st.append(t)
    return seen
R1 = reach_d1()
def coacc_d1(s, depth=12):
    frontier = {s}
    for _ in range(depth + 1):
        if any(t[0] == 0 for t in frontier):
            return True
        frontier = {step(FIB, t, a) for t in frontier for a in (-1, 0, 1)}
    return False
Eacc = [(x, y) for x in range(-8, 9) for y in range(-12, 13)
        if abs((y - Bc * x) / B ** 2) <= B + 1e-12 and abs((y - B * x) / Bc ** 2) <= B / 2 + 1e-12]
Eco = [(x, y) for x in range(-8, 9) for y in range(-12, 13)
       if abs((y - Bc * x) / B ** 2) <= 0.5 + 1e-12 and abs((y - B * x) / Bc ** 2) <= B ** 2 + 1e-12]
assert all(p in R1 for p in Eacc)
assert all(coacc_d1(p) for p in Eco)
print(f"E_acc (|z|<=beta, |z'|<=beta/2): {len(Eacc)} points, all accessible with digits in {{-1,0,1}}: {sorted(Eacc)}")
print(f"E_co (|z|<=1/2, |z'|<=beta^2): {len(Eco)} points, all co-accessible with digits in {{-1,0,1}}: {sorted(Eco)}")
# greedy walks of the proof, run on every window point for d <= 12
for d in range(1, 13):
    W = fib_window(d)
    for p in W:
        # backward walk stays in W and ends in a cycle inside E_acc
        x, y = p; seen = []
        while (x, y) not in seen:
            seen.append((x, y)); assert (x, y) in W
            zc = (y - B * x) / Bc ** 2
            a = round(zc) if abs(zc) <= d + 0.5 else (d if zc > 0 else -d)
            nx, ny = y - x - a, x - a
            assert step(FIB, (nx, ny), a) == (x, y)
            x, y = nx, ny
        cyc = seen[seen.index((x, y)):]
        assert all(q in Eacc for q in cyc)
        # forward walk stays in W, hits x=0 or ends in a cycle inside E_co
        x, y = p; seen = []
        while (x, y) not in seen and x != 0:
            seen.append((x, y)); assert (x, y) in W
            z = (y - Bc * x) / B ** 2
            a = -round(B * z) if abs(B * z) <= d + 0.5 else (-d if z > 0 else d)
            x, y = step(FIB, (x, y), a)
        if x != 0:
            cyc = seen[seen.index((x, y)):]
            assert all(q in Eco for q in cyc)
print("greedy backward/forward walks of the proof checked on every window point for d<=12")

section("4. representation counts r_c(N) as a linear representation on <N>_F")
for c, Nmax in ((1, 3000), (2, 400), (3, 120)):
    C = carry_automaton(FIB, c, fibonacci_prune_factory(c))
    idx, init, mats, fin = count_matrices(FIB, C, c, (0, 1))
    br = brute_rep_counts(FIB, c, Nmax)
    assert all(eval_series(init, mats, fin, FIB.greedy(N)) == br[N] for N in range(Nmax + 1))
    # leading zeros on the input do not change the value
    assert all(eval_series(init, mats, fin, (0, 0) + FIB.greedy(N)) == br[N] for N in range(min(Nmax, 300)))
    mind = reduce_representation(init, mats, fin, (0, 1))
    print(f"c={c}: dim {len(init)}, agrees with brute force for N<={Nmax}; minimal dim over {{0,1}}*: {mind[0]}")
    if c == 1:
        order = sorted(idx, key=idx.get)
        print("  state order", order)
        print("  M_0 =", mats[0]); print("  M_1 =", mats[1])
        print("  r_1(0..39) =", [br[N] for N in range(40)])

section("5. normalisation on {0..c}* via the product with the no-11 automaton")
for c, Lmax in ((1, 12), (2, 8), (3, 6)):
    C = carry_automaton(FIB, c, fibonacci_prune_factory(c))
    n = 0
    for L in range(Lmax + 1):
        for w in product(range(c + 1), repeat=L):
            g, t = normalise_fib(w, c, C)
            assert g == FIB.greedy(FIB.value(w)) and FIB.value(g) == FIB.value(w)
            n += 1
    print(f"c={c}: all {n} words of length <= {Lmax} normalised correctly (unique accepted output)")

section("6. counterexamples outside the hypothesis")
LINN = LinearSystem((2, -1), (1, 2), "n+1")
LIN2 = LinearSystem((2, 0, -1), (1, 3, 5), "2F-1")
assert [LIN2.term(i) for i in range(12)] == [2 * FIB.term(i) - 1 for i in range(12)]
# witnesses for u_n = n+1: f_k with +1 at weights 4^i, 2*4^i and -1 at 3*4^i (i<k)
for k in range(1, 4):
    L = 3 * 4 ** (k - 1)
    f = [0] * L
    for i in range(k):
        for wgt, dig in ((4 ** i, 1), (2 * 4 ** i, 1), (3 * 4 ** i, -1)):
            f[L - wgt] = dig        # weight u_j = j+1 sits at position j = wgt-1 from the right
    f = tuple(f)
    assert LINN.value(f) == 0 and sum(f) == k
    for n in range(0, 6):
        assert LINN.value(f + (0,) * n) == n * k
print("u_n=n+1: witnesses f_k (k<=3) have value 0, digit sum k and U(f_k 0^n) = nk")
for k in range(1, 6):
    f = (1, -1, -1) * k
    assert LIN2.value(f) == k  # f_k is a prefix, not itself in Z
    for n in range(0, 8):
        assert LIN2.value(f + (0,) * n) == k
    # completion exists: some h over {-1,0,1} with value -k
    L = 1
    while not any(LIN2.value(h) == -k for h in product((-1, 0, 1), repeat=L)):
        L += 1
print("u_n=2F_n-1: f_k=(1,-1,-1)^k has U(f_k 0^n)=k for all n, and each is co-accessible (k<=5)")
# signed completeness hypothesis u_i <= 2 S_{i-1} + 1
for i in range(1, 40):
    assert LIN2.term(i) <= 2 * sum(LIN2.term(j) for j in range(i)) + 1
print("u_i <= 2(u_0+...+u_{i-1}) + 1 for 1<=i<40 (all integers are signed {-1,0,1} values)")

def coacc_states(U, d, L):
    layers = [{initial_state(U)}]
    for i in range(L):
        layers.append({step(U, s, a) for s in layers[-1] for a in range(-d, d + 1)})
    good = [None] * (L + 1); good[L] = {s for s in layers[L] if s[0] == 0}
    for i in range(L - 1, -1, -1):
        good[i] = {s for s in layers[i] if any(step(U, s, a) in good[i + 1] for a in range(-d, d + 1))}
    return set().union(*good)
print("co-accessible carry states within total length L (F | 2F-1 | n+1):")
print(" ".join(f"L={L}:{len(coacc_states(FIB,1,L))}|{len(coacc_states(LIN2,1,L))}|{len(coacc_states(LINN,1,L))}" for L in range(2, 12)))

section("7. a second Pisot system (Tribonacci, characteristic = minimal polynomial)")
TRI = LinearSystem((1, 1, 1), (1, 2, 4), "Tribonacci")
for d, Lmax in ((1, 9), (2, 6)):
    C = carry_automaton(TRI, d, generic_prune_factory(TRI, d))
    for L in range(Lmax + 1):
        Bz = brute_zero_words(TRI, d, L)
        Az = {w for w in product(range(-d, d + 1), repeat=L) if C.accepts(w)}
        assert Az == Bz, (d, L)
    k, sink, _ = minimise(C)
    print(f"Tribonacci d={d}: {len(C.states)} trim states, Moore classes {k}, agrees with brute force to length {Lmax}")

print(f"\nall checks passed in {time.time()-T0:.1f}s")
