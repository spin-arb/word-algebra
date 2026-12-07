"""Finite and numerical checks for appcw ch. 1, secs. 1.7.2-1.9 (Perron-Frobenius, sources, entropy,
maximal-entropy chains, Thue-Morse frequencies, waiting times) and Problems 1.7.1, 1.8.1, 1.8.2.
Exact rational arithmetic where the statement is exact; numpy only for spectral statements, with
tolerances fixed below. Bounds fixed before running. Output: probability.out.
"""
import itertools, math, os, random, sys
from fractions import Fraction as Fr
import numpy as np

random.seed(7); rng = np.random.default_rng(7)
TOL = 1e-9
N_MAT = 4000
out, failures = [], []

def say(s):
    out.append(s); print(s)

def check(name, ok, detail="", expect_refute=False):
    tag = "PASS" if ok else ("REFUTED" if expect_refute else "FAIL")
    say(f"{tag} {name}" + (f": {detail}" if detail else ""))
    if (not ok) != expect_refute:
        failures.append(name)

def words(alpha, n, exact=False):
    rng_ = [n] if exact else range(n + 1)
    for k in rng_:
        for t in itertools.product(alpha, repeat=k):
            yield "".join(t)

def rho(M):
    return max(abs(np.linalg.eigvals(np.asarray(M, dtype=float)))) if len(M) else 0.0

def irreducible(M):
    n = len(M); A = (np.asarray(M) > 0).astype(int); R = np.eye(n, dtype=int)
    reach = np.eye(n, dtype=int)
    for _ in range(n):
        R = ((R @ A) > 0).astype(int); reach = ((reach + R) > 0).astype(int)
    return bool(((reach @ A) > 0).all()) if n > 1 else bool(A[0, 0] > 0)

def primitive(M):
    n = len(M); A = (np.asarray(M) > 0).astype(int); P = A.copy()
    for _ in range((n - 1) ** 2 + 1):
        if (P > 0).all(): return True
        P = ((P @ A) > 0).astype(int)
    return bool((P > 0).all())

def aperiodic(M):
    n = len(M); A = (np.asarray(M) > 0).astype(int); P = A.copy(); g = 0
    for k in range(1, 3 * n * n + 1):
        if any(P[i, i] for i in range(n)): g = math.gcd(g, k)
        P = ((P @ A) > 0).astype(int)
    return g in (0, 1)

def main():
    say("== Perron-Frobenius (pp. 68-70) ==")
    ok1 = ok2 = ok3 = ok4 = ok5 = okI = okP = True; nirr = 0
    for _ in range(N_MAT):
        n = random.randint(1, 4)
        M = rng.integers(0, 3, size=(n, n)) * (rng.random((n, n)) < 0.5)
        ev, V = np.linalg.eig(M.astype(float)); r = rho(M)
        if n >= 2: okI &= irreducible(M) == bool((np.linalg.matrix_power(np.eye(n, dtype=np.int64) + M, n) > 0).all())
        okP &= primitive(M) == (irreducible(M) and aperiodic(M))
        ok1 &= any(abs(l - r) < 1e-7 for l in ev)
        if irreducible(M):
            nirr += 1
            N = M.copy(); i, j = rng.integers(0, n, 2); N[i, j] += 1
            ok2 &= rho(N) > r + 1e-9
            k = int(np.argmin(abs(ev - r))); v = np.real(V[:, k]); v = v / v[np.argmax(abs(v))]
            ok4 &= (v > 1e-9).all() and sum(abs(l - r) < 1e-6 for l in ev) == 1
            for kk, l in enumerate(ev):  # assertion 3: only rho has a nonnegative eigenvector
                if abs(l - r) > 1e-6 and abs(np.imag(l)) < 1e-9:
                    w = np.real(V[:, kk]); w = w / w[np.argmax(abs(w))]
                    ok3 &= not (w > -1e-9).all()
            if primitive(M):
                ok5 &= all(abs(l) < r - 1e-9 for l in ev if abs(l - r) > 1e-6)
    check(f"assertion 1: rho is an eigenvalue ({N_MAT} random nonnegative integer matrices, n <= 4)", ok1)
    check(f"assertion 2 for irreducible M: M <= N, M != N implies rho_M < rho_N ({nirr} irreducible)", ok2)
    check("assertion 3 for irreducible M: rho is the only eigenvalue with a nonnegative eigenvector", ok3)
    check("assertion 4: irreducible M has a simple rho with a positive eigenvector", ok4)
    check("assertion 5: primitive M has all other eigenvalues of modulus < rho", ok5)
    check("M irreducible iff (I+M)^n > 0 for n >= 2 (p. 68)", okI)
    say("INFO n = 1: (I+M)^1 > 0 always, while [0] is irreducible only if k = 0 is admitted in the definition (M^0 = I); the definition on p. 68 does not say")
    check("M primitive iff irreducible and aperiodic (p. 68)", okP)
    Z = np.zeros((2, 2)); N1 = np.array([[0, 1], [0, 0]])
    check("assertion 2 stated for any nonnegative M (p. 68)", rho(N1) > rho(Z),
          f"M = 0 <= N = [[0,1],[0,0]], M != N, rho_M = rho_N = {rho(N1)}", expect_refute=True)
    Dg = np.diag([1.0, 2.0])
    check("assertion 3 stated for any nonnegative M: rho is the only eigenvalue with a nonnegative eigenvector (p. 68)", False,
          "M = diag(1,2): the eigenvalue 1 < rho = 2 has the nonnegative eigenvector (1,0)", expect_refute=True)
    # primitive convergence and DominantEigenvalue
    okc = okd = okd2 = True; dex = None
    for _ in range(300):
        n = random.randint(1, 4); M = rng.integers(0, 3, size=(n, n)).astype(float)
        if not primitive(M): continue
        r = rho(M); ev, V = np.linalg.eig(M); k = int(np.argmin(abs(ev - r)))
        v = np.real(V[:, k]); evl, W = np.linalg.eig(M.T); kl = int(np.argmin(abs(evl - r))); w = np.real(W[:, kl])
        w = w / (w @ v)
        okc &= np.allclose(np.linalg.matrix_power(M / r, 200), np.outer(v, w), atol=1e-6)
        x = np.ones(n); y = x.copy()
        for _ in range(2000):  # DominantEigenvalue, p. 70, with simultaneous assignment (y, x) <- (Mx, y)
            y, x = M @ x, y
            rr = min(y[i] / x[i] for i in range(n)); y = y / rr
            if np.allclose(y, x, rtol=1e-13, atol=0): break
        if abs(rr - r) > 1e-6:
            okd = False
            if dex is None: dex = (M.tolist(), rr, r)
        x = np.ones(n)
        for _ in range(5000):  # repair: x <- y; y <- M x
            y = M @ x; rr2 = min(y[i] / x[i] for i in range(n)); y = y / rr2
            if np.allclose(y, x, rtol=1e-14, atol=0): break
            x = y
        okd2 &= abs(rr2 - r) < 1e-6
    check("assertion 5: (M/rho)^n converges to v w with Mv = rho v, wM = rho w, wv = 1 (300 random primitive)", okc)
    check("DominantEigenvalue as printed, (y, x) <- (Mx, y) read as a simultaneous assignment, returns rho (p. 70)", okd,
          f"it stops after two passes with r = min_i (M x0)_i/(x0)_i, e.g. (M, returned, rho) {dex}", expect_refute=True)
    check("repair: iterate x <- y, y <- Mx / r with r = min_i (Mx)_i/x_i; converges to rho on random primitive M", okd2)
    phi = (1 + 5 ** 0.5) / 2; M = np.array([[1, 1], [1, 0]])
    check("Example 1.7.3: eigenvalues phi and 1 - phi; (phi,1) eigenvector; (1,1) approximate for r = 1; M(1,1) approximate for r = 3/2 (pp. 70-71)",
          np.allclose(sorted(np.linalg.eigvals(M)), sorted([phi, 1 - phi])) and np.allclose(M @ [phi, 1], phi * np.array([phi, 1]))
          and (M @ [1, 1] >= 1 * np.array([1, 1])).all() and (M @ (M @ [1, 1]) >= 1.5 * (M @ [1, 1])).all())
    okp = True
    for _ in range(300):
        n = random.randint(1, 4); M = rng.integers(0, 3, size=(n, n)).astype(float)
        if not irreducible(M): continue
        u, v, wv, N = M[0, 0], M[0, 1:], M[1:, 0], M[1:, 1:]
        for z in (0.01, 0.05, 0.9 / max(rho(M), 1) * 0.5):
            f = u * z + (v @ np.linalg.solve(np.eye(n - 1) - z * N, wv)) * z * z if n > 1 else u * z
            okp &= abs(1 / (1 - f) - np.linalg.inv(np.eye(n) - z * M)[0, 0]) < 1e-8
    check("Problem 1.7.1: 1/(1-f(z)) = (I - Mz)^{-1}_{1,1} (random irreducible M, z inside the disc) (p. 93)", okp)

    say("== sources and entropy (pp. 71-78) ==")
    P = {("a", "a"): Fr(1, 2), ("a", "b"): Fr(1, 2), ("b", "a"): Fr(1), ("b", "b"): Fr(0)}
    def mc(w, init):
        if not w: return Fr(1)
        p = init[w[0]]
        for x, y in zip(w, w[1:]): p *= P[(x, y)]
        return p
    half = {"a": Fr(1, 2), "b": Fr(1, 2)}; st = {"a": Fr(2, 3), "b": Fr(1, 3)}
    check("Example 1.8.1: pi(aab) = pi(aaba) = 1/8 (p. 72)", mc("aab", half) == mc("aaba", half) == Fr(1, 8))
    check("Example 1.8.2: (2/3, 1/3) is stationary: pi(x) = sum_a pi(ax), words <= 8 (p. 72)",
          all(mc(x, st) == sum(mc(a + x, st) for a in "ab") for x in words("ab", 8)))
    H = lambda ps: -sum(float(p) * math.log2(float(p)) for p in ps if p > 0)
    Hn = [H([mc(x, st) for x in words("ab", n, True)]) for n in range(1, 15)]
    check("Example 1.8.6: H^a = 1, H^b = 0, H = 2/3; H_n = H_1 + (n-1) * 2/3 exactly for the stationary chain (p. 77)",
          all(abs(Hn[n - 1] - (Hn[0] + (n - 1) * 2 / 3)) < 1e-9 for n in range(1, 15)), f"H_14/14 = {Hn[-1] / 14:.6f}")
    # Example 1.8.3: automaton 1 -a-> 2, 1 -b-> 3, 2 loops a,b (1/2 each), 3 loops b (prob 1)
    def p183(w):
        if not w: return Fr(1)
        if w[0] == "a": return Fr(1, 2) * Fr(1, 2) ** (len(w) - 1)
        return Fr(1, 2) if set(w) == {"b"} else Fr(0)
    nonstat = [(x, p183(x), sum(p183(a + x) for a in "ab")) for x in words("ab", 2) if p183(x) != sum(p183(a + x) for a in "ab")]
    check("Example 1.8.3: pi(b^n) = 1/2 for n >= 1 (p. 73)", all(p183("b" * n) == Fr(1, 2) for n in range(1, 20)))
    check("Example 1.8.5: mu(b^omega) = 1 - sum_i pi(b^i a) = 1/2 (p. 75)", 1 - sum(p183("b" * i + "a") for i in range(50)) == Fr(1, 2))
    check("Example 1.8.9: the distribution of Example 1.8.3 is stationary (p. 81)", not nonstat,
          f"pi(x) != pi(ax) + pi(bx) at (x, pi(x), sum) {nonstat[:3]}", expect_refute=True)
    mix = lambda w: Fr(1, 2) * Fr(1, 2) ** len(w) + (Fr(1, 2) if set(w) <= {"b"} else Fr(0))
    check("repair: the mixture pi = (Bernoulli(1/2,1/2) + Dirac(b^omega))/2 is stationary, with pi(b) = 3/4 but frequency of b in {1/2, 1}",
          all(mix(x) == sum(mix(a + x) for a in "ab") for x in words("ab", 10)))
    # topological entropy and the trim hypothesis
    gm = lambda w: "aa" not in w
    s = [sum(1 for w in words("ab", n, True) if gm(w)) for n in range(1, 25)]
    check("Example 1.8.7: h(S) = log phi for the golden mean set (p. 78)", abs(math.log2(s[-1] / s[-2]) - math.log2(phi)) < 1e-6)
    Mc = np.array([[1, 1], [0, 2]])  # completed DFA of a*: state 1 loops a, 1 -b-> sink, sink loops a, b
    check("h(S) = log lambda for the adjacency matrix of any deterministic automaton recognising S (p. 78)",
          abs(rho(Mc) - 1) < 1e-9, f"S = a*, complete DFA with a sink: lambda = {rho(Mc)}, h(S) = log 1 = 0", expect_refute=True)
    # maximal-entropy (Parry) chain, Example 1.8.8
    M = np.array([[1.0, 1.0], [1.0, 0.0]]); w = np.array([phi, 1.0]); v = np.array([phi, 1.0]) / (1 + phi ** 2)
    Pm = np.array([[v[j] * M[i, j] / (phi * v[i]) for j in range(2)] for i in range(2)]); pi = v * w
    Hchain = -sum(pi[i] * sum(Pm[i, j] * math.log2(Pm[i, j]) for j in range(2) if Pm[i, j] > 0) for i in range(2))
    check("Example 1.8.8: v.w = 1, P = [[1/phi,1/phi^2],[1,0]], pi = (phi^2,1)/(1+phi^2), pi P = pi, entropy log phi (pp. 79-80)",
          abs(v @ w - 1) < TOL and np.allclose(Pm, [[1 / phi, 1 / phi ** 2], [1, 0]]) and np.allclose(pi, [phi ** 2 / (1 + phi ** 2), 1 / (1 + phi ** 2)])
          and np.allclose(pi @ Pm, pi) and abs(Hchain - math.log2(phi)) < TOL)
    okpath = True
    for n in range(1, 8):
        for path in itertools.product(range(2), repeat=n + 1):
            if all(M[path[k], path[k + 1]] for k in range(n)):
                p = pi[path[0]] * np.prod([Pm[path[k], path[k + 1]] for k in range(n)])
                okpath &= abs(p - w[path[0]] * v[path[-1]] / phi ** n) < 1e-12
    check("every path of length n from i to j has probability w_i v_j / lambda^n (p. 79)", okpath)
    def from1(word):
        p, s_ = 1.0, 1
        for c in word:
            if c == "a":
                if s_ == 2: return 0.0
                p *= Pm[0, 1]; s_ = 2
            else:
                p *= Pm[0, 0] if s_ == 1 else Pm[1, 0]; s_ = 1
        return p
    fig = {"a": phi ** -2, "b": phi ** -1, "ab": phi ** -2, "ba": phi ** -2, "bb": phi ** -3,
           "aba": phi ** -4, "abb": phi ** -3, "bab": phi ** -2, "bba": phi ** -5, "bbb": phi ** -4}
    wrong = sorted(k for k in fig if abs(fig[k] - from1(k)) > 1e-12)
    check("Figure 1.52 shows the distribution of the chain of Example 1.8.8 started in state 1 (p. 80)", not wrong,
          f"labels disagree at {wrong}; the chain gives ba = 1/phi^3, bb = 1/phi^2, bab = 1/phi^3, bba = 1/phi^4, bbb = 1/phi^3"
          + f"; with the stationary pi, pi(a) = {pi[0] * Pm[0, 1]:.4f} != 1/phi^2", expect_refute=True)
    check("the figure's a-subtree agrees with the chain started in state 1", all(abs(fig[k] - from1(k)) < 1e-12 for k in ("a", "b", "ab", "aba", "abb")))
    # Entropy(n) as printed vs the n-gram entropy
    text = "aab"
    def entropy_printed(t, n):
        S = {}
        for i in range(len(t) - n + 1): S[t[i:i + n]] = S.get(t[i:i + n], 0) + 1
        return sum((f / len(S)) * math.log2(f / len(S)) for f in S.values()) / n
    def entropy_true(t, n):
        S = {}
        for i in range(len(t) - n + 1): S[t[i:i + n]] = S.get(t[i:i + n], 0) + 1
        tot = sum(S.values()); return -sum((f / tot) * math.log2(f / tot) for f in S.values()) / n
    check("Entropy(n) as printed (Prob(s) = Freq(s)/Card S, no minus sign) returns H_n/n (p. 86)",
          abs(entropy_printed(text, 1) - entropy_true(text, 1)) < TOL,
          f"text aab, n = 1: printed {entropy_printed(text, 1):.4f}, H_1 = {entropy_true(text, 1):.4f}", expect_refute=True)

    say("== Thue-Morse frequencies (Examples 1.8.4, 1.8.10, 1.8.11; Problems 1.8.1, 1.8.2) ==")
    mu = {"a": "ab", "b": "ba"}
    t = "a"
    while len(t) < 2 ** 20: t = "".join(mu[c] for c in t)
    def freq(wd):
        return Fr(sum(1 for i in range(len(t) - len(wd) + 1) if t.startswith(wd, i)), len(t) - len(wd) + 1)
    S = {n: sorted({t[i:i + n] for i in range(4096)}) for n in range(1, 13)}
    fig = {"aa": Fr(1, 6), "ab": Fr(1, 3), "ba": Fr(1, 3), "bb": Fr(1, 6), "aab": Fr(1, 6), "aba": Fr(1, 6), "abb": Fr(1, 6),
           "baa": Fr(1, 6), "bab": Fr(1, 6), "bba": Fr(1, 6), "aaba": Fr(1, 12), "aabb": Fr(1, 12), "abaa": Fr(1, 12), "abab": Fr(1, 12),
           "abba": Fr(1, 6), "baab": Fr(1, 6), "baba": Fr(1, 12), "babb": Fr(1, 12), "bbaa": Fr(1, 12), "bbab": Fr(1, 12)}
    tm_short = t[:2 ** 16]
    def freq_s(wd):
        return sum(1 for i in range(len(tm_short) - len(wd) + 1) if tm_short.startswith(wd, i)) / (len(tm_short) - len(wd) + 1)
    check("Figure 1.49 values agree with factor frequencies in t (prefix of length 2^16, |error| < 1e-3) (p. 74)",
          all(abs(freq_s(k) - float(v)) < 1e-3 for k, v in fig.items()) and set(fig) == set(S[2]) | set(S[3]) | set(S[4]))
    image = lambda vv: "".join(mu[c] for c in vv)
    undefined = []; okrep = True; okuniq = True
    for n in range(4, 13):
        for wd in S[n]:
            if n % 2 == 0:
                cands_pr = [vv for vv in S[n // 2] if image(vv) == wd] + [vv for vv in S[n // 2 + 1] for x in "ab" if image(vv) == x + wd + x]
                cands_rep = [vv for vv in S[n // 2] if image(vv) == wd] + [vv for vv in S[n // 2 + 1] for x in "ab" for y in "ab" if image(vv) == x + wd + y]
            else:
                cands_pr = cands_rep = [vv for vv in S[(n + 1) // 2] for x in "ab" if image(vv) in (wd + x, x + wd)]
            if not cands_pr: undefined.append(wd)
            okuniq &= len(set(cands_rep)) == 1
            if len(set(cands_rep)) == 1:
                okrep &= abs(freq_s(wd) - freq_s(cands_rep[0]) / 2) < 2e-3
    check("Example 1.8.4: delta(w) is defined by mu(v) in {w, xwx} for even |w| (p. 73), factors of length 4..12", not undefined,
          f"no v exists for {len(undefined)} factors, e.g. {undefined[:4]}", expect_refute=True)
    check("repair: mu(v) in {w, xwy} (x, y letters) for even |w|; v is unique for 4 <= |w| <= 12", okuniq)
    check("and pi(w) = pi(delta(w))/2 matches the factor frequencies (|error| < 2e-3)", okrep)
    pairs = {"aa": "x", "ab": "y", "ba": "z", "bb": "t"}
    t2 = "".join(pairs[t[i:i + 2]] for i in range(12))
    mu2 = {}
    for p_, c in pairs.items():
        im = image(p_)
        mu2[c] = "".join(pairs[im[i:i + 2]] for i in range(2))
    M2 = np.array([[mu2[r].count(c) for c in "xyzt"] for r in "xyzt"])
    evl, W = np.linalg.eig(M2.T.astype(float)); k = int(np.argmax(np.real(evl))); v2 = np.real(W[:, k]); v2 = v2 / v2.sum()
    check("Example 1.8.11: mu2 = x->yz, y->yt, z->zx, t->zy; t2 = ytzyzxytzxyz...; M(2) as printed; left eigenvector (1/6,1/3,1/3,1/6) (p. 84)",
          mu2 == {"x": "yz", "y": "yt", "z": "zx", "t": "zy"} and t2 == "ytzyzxytzxyz"
          and (M2 == np.array([[0, 1, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 1, 0]])).all() and np.allclose(v2, [1 / 6, 1 / 3, 1 / 3, 1 / 6]))
    F5 = S[5]; ell, p_ = 5, 3
    f3 = lambda wd: "".join(image(image(image(c))) for c in wd)
    U = np.array([[sum(1 for i in range(len(f3(ab[0]))) if f3(ab)[i:i + ell] == y) for y in F5] for ab in ["aa", "ab", "ba", "bb"]])
    Upr = np.array([[int(c) for c in row] for row in ["101101101101", "011011110110", "110101101101", "101101101101"]])
    check("Problem 1.8.2: U (l = 5, p = 3, the 12 factors in alphabetic order) as printed (p. 94)", len(F5) == 12 and (U == Upr).all(),
          f"rows 2 and 3 differ: computed rows {[''.join(map(str, r)) for r in U]}; the printed U gives v2 U = {np.array([1, 2, 2, 1]) @ Upr}, not all 4", expect_refute=True)
    check("Problem 1.8.2 with the computed U: v2 U = (4,...,4) for v2 = (1,2,2,1), so the 12 factors of length 5 are equifrequent", (np.array([1, 2, 2, 1]) @ U == 4).all(),
          str(np.array([1, 2, 2, 1]) @ U))
    Mell = np.array([[image(x).count(y) if False else sum(1 for i in range(len(image(x)) - ell + 1) if image(x)[i:i + ell] == y) for y in F5] for x in F5])
    Mtr = np.array([[sum(1 for i in range(2) if image(x)[i:i + ell] == y) for y in F5] for x in F5])
    M2pr = np.array([[sum(1 for i in range(3) if image(x)[i:i + 2] == y) for y in ["aa", "ab", "ba", "bb"]] for x in ["aa", "ab", "ba", "bb"]])
    check("Problem 1.8.1 with M(l)_{x,y} = |f(x)|_y read literally (all occurrences in f(x)): U M(5) = M(2) U and equal dominant eigenvalues (p. 94)",
          (U @ Mell == M2pr @ U).all() and abs(rho(Mell) - rho(M2pr)) < 1e-9,
          f"rho(M(5)) = {rho(Mell):.3f}, rho(M(2)) = {rho(M2pr):.3f}", expect_refute=True)
    check("repair: with the induced block substitution (the first |f(x_1)| blocks, as in Example 1.8.11), U M(5) = M(2) U and both have dominant eigenvalue 2",
          (U @ Mtr == M2 @ U).all() and abs(rho(Mtr) - 2) < 1e-9 and abs(rho(M2) - 2) < 1e-9)

    say("== statistics on words (pp. 86-89) ==")
    # generating functions of tails, on a random finite distribution
    okg = True
    for _ in range(200):
        ps = [Fr(random.randint(0, 5)) for _ in range(6)]; tot = sum(ps) or Fr(1); ps = [p / tot for p in ps]
        if sum(ps) != 1: continue
        qge = [sum(ps[m] for m in range(n, 6)) for n in range(8)]; qgt = [sum(ps[m] for m in range(n + 1, 6)) for n in range(8)]
        E = sum(n * ps[n] for n in range(6))
        # (1 - f(z))/(1 - z) has coefficients 1 - (p_0 + ... + p_n) = q_{>n}
        okg &= all(qgt[n] == 1 - sum(ps[:n + 1]) for n in range(8)) and sum(qgt) == E and sum(qge) - 1 == E
    check("(1 - f(z))/(1 - z) is the series of q_n = P(X > n) and E(X) = g(1); with q_n = P(X >= n) as printed, g(1) = E(X) + 1 (p. 86)", okg)
    # prefix codes under Bernoulli(1/3, 2/3)
    p = Fr(1, 3); q = 1 - p; pr = lambda w: p ** w.count("a") * q ** w.count("b")
    okl = okc = True; okpr = True
    for wd in [w_ for w_ in words("ab", 4) if w_]:
        # C = words ending with wd for the first time; truncate at length 40 (pi(C) -> 1)
        Lmax = 40
        Cn = [Fr(0)] * (Lmax + 1); Pn = [Fr(0)] * (Lmax + 1)
        # dynamic programming on the KMP automaton
        m = len(wd)
        def step(s, c):
            u = wd[:s] + c
            while u and not wd.startswith(u): u = u[1:]
            return len(u)
        dist = {0: Fr(1)}
        for n in range(Lmax + 1):
            Pn[n] = sum(dist.values())
            new = {}
            for s, pv in dist.items():
                for c in "ab":
                    s2 = step(s, c); pp = pv * (p if c == "a" else q)
                    if s2 == m:
                        if n + 1 <= Lmax: Cn[n + 1] += pp
                    else:
                        new[s2] = new.get(s2, 0) + pp
            dist = new
        okc &= all(Cn[n] - (1 if n == 0 else 0) == -(Pn[n] - (Pn[n - 1] if n else 0)) for n in range(Lmax + 1))
        okpr &= all(Cn[n] - (1 if n == 0 else 0) == (Pn[n] - (Pn[n - 1] if n else 0)) for n in range(Lmax + 1))
        Qset = [wd[m - k:] for k in range(m) if wd.endswith(wd[:k]) or k == 0]
        Qset = [wd[k:] for k in range(1, m + 1) if wd.startswith(wd[k:])]
        Q = [wd[m - j:] if j else "" for j in range(m)]
        Qw = sum(pr(wd[len(wd) - pp:]) if pp else 1 for pp in [0] + [pp for pp in range(1, m) if wd[pp:] == wd[:m - pp]] for _ in [0])
        corr = [0] + [pp for pp in range(1, m) if all(wd[i] == wd[i + pp] for i in range(m - pp))]
        piQ = sum(pr(wd[m - pp:]) if pp else Fr(1) for pp in corr)
        # exact expected hitting time of state m on the KMP automaton: E_s = 1 + sum_c P(c) E_step(s,c), E_m = 0
        A_ = [[Fr(0)] * (m + 1) for _ in range(m)]
        for s_ in range(m):
            A_[s_][s_] += 1; A_[s_][m] = Fr(1)
            for c_ in "ab":
                s2 = step(s_, c_)
                if s2 < m: A_[s_][s2] -= (p if c_ == "a" else q)
        for i in range(m):  # Gauss-Jordan over the rationals
            piv = next(r_ for r_ in range(i, m) if A_[r_][i] != 0); A_[i], A_[piv] = A_[piv], A_[i]
            A_[i] = [x_ / A_[i][i] for x_ in A_[i]]
            for r_ in range(m):
                if r_ != i and A_[r_][i] != 0:
                    A_[r_] = [x_ - A_[r_][i] * y_ for x_, y_ in zip(A_[r_], A_[i])]
        ET = A_[0][m]
        okl &= ET == piQ / pr(wd)
    check("C(z) - 1 = P(z)(1 - z) as printed (p. 87)", okpr,
          f"for every w of length <= 4 the coefficients satisfy instead 1 - C(z) = P(z)(1 - z) (as used on p. 88): {okc}", expect_refute=True)
    check("waiting time (1.9.1) T(w) = pi(Q)/pi(w) with Q from the periods of w, exactly (Bernoulli 1/3, 2/3; all w of length <= 4; hitting time solved over the rationals) (p. 87)", okl)
    okam = True
    for m in range(1, 6):
        for pp in (Fr(1, 2), Fr(1, 3)):
            qq = 1 - pp
            T_formula = (1 - pp ** m) / (qq * pp ** m)
            corr = list(range(m))
            piQ = sum(pp ** k for k in corr)
            okam &= T_formula == piQ / pp ** m
    check("Example 1.9.1: T(a^m) = (1 - p^m)/(q p^m); 2^(m+1) - 2 at p = 1/2; T(aa) = 6, T(ab) = 4 (p. 88)",
          okam and all((1 - Fr(1, 2) ** m) / (Fr(1, 2) * Fr(1, 2) ** m) == 2 ** (m + 1) - 2 for m in range(1, 8))
          and Fr(1 + Fr(1, 2), Fr(1, 4)) == 6 and Fr(1, Fr(1, 4)) == 4)
    # (1.9.3) and Example 1.9.1's C(z)
    okc3 = True
    for m in range(1, 5):
        pp = Fr(1, 3); qq = 1 - pp
        # series of (1 - pz) p^m z^m / (1 - z + q p^m z^(m+1)) vs first-occurrence probabilities of a^m
        num = [Fr(0)] * 30; num[m] = pp ** m; num[m + 1] = -pp ** (m + 1)
        den = [Fr(0)] * 30; den[0] = Fr(1); den[1] = Fr(-1); den[m + 1] += qq * pp ** m
        c = []
        for k in range(30):
            c.append(num[k] - sum(den[j] * c[k - j] for j in range(1, k + 1)))
        # direct
        run = {0: Fr(1)}; first = [Fr(0)] * 30
        for n in range(1, 30):
            new = {}
            for s, pv in run.items():
                if s + 1 == m: first[n] += pv * pp
                else: new[s + 1] = new.get(s + 1, 0) + pv * pp
                new[0] = new.get(0, 0) + pv * qq
            run = new
        okc3 &= c == first
    check("Example 1.9.1: C(z) = (1 - pz) p^m z^m / (1 - z + q p^m z^(m+1)) (the printed numerator has p^n for p^m), m <= 4, p = 1/3, z^29 (p. 88)", okc3)
    b = [-1, 0, 0, 1, 1, 2]; wd = "abaab"
    bb = [-1] + [max(k for k in range(j) if wd[:k] == wd[j - k:j]) for j in range(1, 6)]
    def kmp_step(st, c):
        u = wd[:st] + c
        while u and not wd.startswith(u): u = u[1:]
        return len(u)
    Qbf = sorted(qq for qq in words("ab", 4) if (wd + qq).endswith(wd))
    check("abaab: border array -1 0 0 1 1 2; state 3 goes to state 2 by b; R = {eps, aab} (p. 88)",
          bb == b and kmp_step(3, "b") == 2 and Qbf == ["", "aab"], f"{bb}, {kmp_step(3, 'b')}, {Qbf}")
    okrw = True
    for pp in (Fr(1, 2), Fr(1, 3)):
        qq = 1 - pp
        for n in range(1, 8):
            tot = Fr(0)
            for wd_ in words("ab", 2 * n, True):
                d = [0]
                for c_ in wd_: d.append(d[-1] + (1 if c_ == "a" else -1))
                if wd_[0] == "a" and d[-1] == 0 and all(x > 0 for x in d[1:-1]):
                    tot += pp ** n * qq ** n
            okrw &= tot == Fr(math.comb(2 * n - 2, n - 1), n) * pp ** n * qq ** n
    check("random walk: f_2n = C(2n-2,n-1)/n p^n q^n, p in {1/2, 1/3}, n <= 7; D(1) = (1 - |p-q|)/2 (p. 89)",
          okrw and abs((1 - math.sqrt(1 - 4 * (1 / 3) * (2 / 3))) / 2 - (1 - 1 / 3) / 2) < 1e-12)
    say("INFO exact E[LCS]/n for uniform binary words (Table 1.4 bounds c_2 in [0.76, 0.86]):")
    for n in range(1, 9):
        tot = 0
        ws = ["".join(t_) for t_ in itertools.product("ab", repeat=n)]
        for x in ws:
            for y in ws:
                Mx = [[0] * (n + 1) for _ in range(n + 1)]
                for i in range(n):
                    for j in range(n):
                        Mx[i + 1][j + 1] = Mx[i][j] + 1 if x[i] == y[j] else max(Mx[i + 1][j], Mx[i][j + 1])
                tot += Mx[n][n]
        say(f"INFO   n = {n}: E[LCS]/n = {tot / 4 ** n / n:.4f}")

    say(f"== {len(failures)} unexpected failures ==")
    for f_ in failures: say("  " + f_)
    return 0 if not failures else 1

if __name__ == "__main__":
    rc = main()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "probability.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    sys.exit(rc)
