"""Exact checks for the zero-automaton investigation.  Run: python3 verify.py
Pure Python, integers only.  Prints a transcript; any failure raises."""
import sys
from itertools import product

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from zero_automata import (System, canonical, trim_minimal_size, bounded_zero_graph,
                           brute_zero_words, accepts, greedy_padded,
                           lu_automaton_from_quasi_greedy, normaliser)

FIB = System((1, 1), (1, 2), "Fibonacci")
TRIB = System((1, 1, 1), (1, 2, 4), "Tribonacci")
ROOT1 = System((2, 0, -1), (1, 2, 4), "u_n=F_{n+1}-1, P_U=(X^2-X-1)(X-1)")
PLASTIC = canonical((1, 0, 0, 0, 1), "canonical U_beta, d_beta(1)=10001")
SQRT2 = System((1, 3, -2, -2), (1, 2, 3, 4), "u_n=G_n+2^floor(n/2), P_U=(X^2-X-1)(X^2-2)")


def section(t):
    print("\n== " + t)


# ------------------------------------------------------------------ 1
section("1. stable carry-vector zero automata (decision rule: same minimal size for 3 doublings)")
STABLE = {}
for S in (FIB, TRIB):
    for g in (1, 2, 3):
        sizes = []
        for B in (8, 16, 32, 64, 128):
            n, good, tt = trim_minimal_size(S, g, B)
            sizes.append(n)
        stable = sizes[-1] == sizes[-2] == sizes[-3] == sizes[-4]
        assert stable, (S.name, g, sizes)
        STABLE[(S.name, g)] = bounded_zero_graph(S, g, 128)
        assert len(STABLE[(S.name, g)][1]) == sizes[-1]  # trim carry vectors already minimal
        print(f"{S.name:12s} gamma={g}: minimal trim sizes for B=8..128 {sizes} -> {sizes[-1]} states (= trim carry vectors), "
              f"max |carry| = {max(max(abs(x) for x in v) for v in STABLE[(S.name, g)][1])}")

section("2. automaton language = brute-force zero words (all lengths <= Lmax)")
for (name, g), (start, good, tt) in STABLE.items():
    S = FIB if name == "Fibonacci" else TRIB
    Lmax = {1: 11, 2: 8, 3: 6}[g]
    total = 0
    for L in range(Lmax + 1):
        brute = brute_zero_words(S, g, L)
        for w in product(range(-g, g + 1), repeat=L):
            assert accepts(S, tt, start, w) == (w in brute), (name, g, w)
        total += len(brute)
    print(f"{name:12s} gamma={g}: agree on all {sum((2*g+1)**L for L in range(Lmax+1))} words of length <= {Lmax}; {total} zero words")

# ------------------------------------------------------------------ 3
section("3. letter-to-letter normaliser = greedy representation (padded), product Z x L(U)")
for S, pre, per, K in ((FIB, (), (1, 0), 1), (TRIB, (), (1, 1, 0), 1)):
    delta, l0 = lu_automaton_from_quasi_greedy(pre, per)
    # L(U) automaton check against Lemma 7.3.3 (greedy) for all words <= 12
    for L in range(13):
        for w in product(range(K + 1), repeat=L):
            s, ok = l0, True
            for a in w:
                s = delta(s, a)
                if s is None:
                    ok = False
                    break
            rep = S.greedy(S.value(w))
            gr = len(rep) <= L and (0,) * (L - len(rep)) + rep == w
            assert ok == gr, (S.name, w)
    for Cmax in (2, 3):
        C, A = range(Cmax + 1), range(K + 1)
        g = Cmax
        Zg = bounded_zero_graph(S, g, 128)
        run = normaliser(S, Zg, delta, l0, C, A)
        cnt = maxneed = 0
        for L in range(1, 8 if Cmax == 2 else 6):
            for w in product(C, repeat=L):
                need = max(0, len(S.greedy(S.value(w))) - L)
                maxneed = max(maxneed, need)
                for p in range(need + 2):
                    x = (0,) * p + w  # leading zeros give room for carries
                    out = run(x)
                    if p < need:
                        assert out is None, (S.name, x, out)
                    else:
                        assert out == greedy_padded(S, S.value(x), len(x)), (S.name, x, out)
                    cnt += 1
        print(f"{S.name:12s} C={{0..{Cmax}}}: on {cnt} padded inputs the normaliser outputs the padded greedy rep "
              f"exactly when it fits, else nothing (max extra length {maxneed})")

# ------------------------------------------------------------------ 4
section("4. growth when P_U carries an extra factor (supporting evidence only)")
for S in (ROOT1,):
    res = [trim_minimal_size(S, 1, B) for B in (4, 8, 16, 32, 64)]
    sizes, trims = [r[0] for r in res], [len(r[1]) for r in res]
    assert all(a < b for a, b in zip(sizes, sizes[1:]))
    print(f"{S.name}: gamma=1 minimal trim sizes B=4..64: {sizes} (strictly increasing); trim vectors {trims}")


# ------------------------------------------------------------------ 5
def neg(w):
    return tuple(-d for d in w)


def pad_to(w, L):
    assert len(w) <= L
    return (0,) * (L - len(w)) + tuple(w)


section("5. cyclotomic separating words: z^j has residual {h : pi(h) = -j c(|h|)}")
for S, z, k in ((ROOT1, (1, -1, -1), 1), (PLASTIC, (1, 0, -1, -1, 0, 0), 6)):
    c = [S.value(z + (0,) * n) for n in range(60)]
    assert all(c[n] == c[n + k] for n in range(60 - k)) and any(c)
    n0 = next(n for n in range(k) if c[n])
    for j in range(0, 25):
        for n in range(40):
            assert S.value(z * j + (0,) * n) == j * c[n]
    # distinct residuals for j = 0..24: h_j has value -j c(n0) and length = n0 mod k
    H = {}
    for j in range(25):
        N = -j * c[n0]
        rep = S.greedy(abs(N))
        rep = rep if N > 0 else neg(rep)
        L = len(rep)
        while L % k != n0 % k:
            L += 1
        H[j] = pad_to(rep, L)
        assert max((abs(d) for d in H[j]), default=0) <= 1
    for j in range(25):
        for jj in range(25):
            assert (S.value(z * jj + H[j]) == 0) == (j == jj)
    print(f"{S.name}: z={z}, period {k}, c(0..{k-1})={c[:k]}; pi(z^j 0^n)=j c(n) for j<25,n<40; "
          f"25x25 separation matrix is the identity (all digits in {{-1,0,1}})")

section("6. non-cyclotomic separating words: z 0^t, z = P_U/(X^2-2) = X^2-X-1")
S = SQRT2
assert [S.u(i) for i in range(10)] == [1, 2, 3, 4, 7, 9, 16, 21, 37, 50]
assert all(S.u(i) < S.u(i + 1) for i in range(60))
K = max(S.greedy(N)[0] if S.greedy(N) else 0 for N in range(1, 3000))
K = max(max(S.greedy(N)) for N in range(1, 3000))
z = (1, -1, -1)
c = [S.value(z + (0,) * n) for n in range(80)]
assert all(c[n + 2] == 2 * c[n] for n in range(78)) and any(c)
T = 12
witness = {}
for t in range(T):
    for tt_ in range(t + 1, T):
        L = next(L for L in range(1, 70)
                 if c[t + L] != c[tt_ + L] and abs(c[t + L]) < S.u(L))
        N = -c[t + L]
        rep = S.greedy(abs(N))
        rep = rep if N > 0 else neg(rep)
        h = pad_to(rep, L)
        assert max(abs(d) for d in h) <= K
        assert S.value(z + (0,) * t + h) == 0
        assert S.value(z + (0,) * tt_ + h) != 0
        witness[(t, tt_)] = L
print(f"{S.name}: canonical digit bound K={K}; c(n+2)=2c(n), c(0..5)={c[:6]}; "
      f"all {len(witness)} pairs t<t'<{T} separated by an explicit h (max |h| = {max(witness.values())})")

section("7. closed form P_{U_beta} = B_t / gcd(B_t, 1+X+...+X^{m-1}) on the plastic example")
# B_t = X^5 - X^4 - 1 = (X^3 - X - 1)(X^2 - X + 1); m = 5 and Phi_6 does not divide 1+...+X^4.
u = [PLASTIC.u(i) for i in range(40)]
assert any(u[n] != u[n - 2] + u[n - 3] for n in range(3, 40))       # not annihilated by X^3-X-1
w = [u[n + 2] - u[n + 1] + u[n] for n in range(38)]                   # (X^2-X+1)(E) u
assert all(w[n + 3] == w[n + 1] + w[n] for n in range(35))            # annihilated by X^3-X-1
print("U_beta(10001) satisfies X^5-X^4-1 but not X^3-X-1; its Phi_6-part is non-zero -> P_U = (X^3-X-1)Phi_6")
section("8. cancellation rescue: d_beta(1)=1101, B=(X^3-2X^2+X-1)(X+1) but P_U = M_beta")
RESC = canonical((1, 1, 0, 1), "canonical U_beta, d_beta(1)=1101")
RESC3 = System((2, -1, 1), (1, 2, 4), "same sequence, minimal recurrence")
assert [RESC.u(i) for i in range(40)] == [RESC3.u(i) for i in range(40)]
for g in (1, 2):
    sizes = [trim_minimal_size(RESC3, g, B)[0] for B in (8, 16, 32, 64, 128)]
    assert sizes[-1] == sizes[-2] == sizes[-3] == sizes[-4], sizes
    start, good, tt = bounded_zero_graph(RESC3, g, 128)
    assert len(good) == sizes[-1]  # trim carry vectors already minimal
    Lmax = 10 if g == 1 else 7
    for L in range(Lmax + 1):
        brute = brute_zero_words(RESC3, g, L)
        for w in product(range(-g, g + 1), repeat=L):
            assert accepts(RESC3, tt, start, w) == (w in brute)
    print(f"{RESC3.name}: gamma={g} minimal trim sizes B=8..128 {sizes} (stable); "
          f"language = brute force up to length {Lmax}")

print("\nALL CHECKS PASSED")
