"""H4-H8 (H10 is in check_kappa.py): period probabilities, Lemma 7.6.4 constants, Lemma 7.6.6 decomposition,
Lemma 7.6.7 root and expansions, Lemma 7.6.3, Problem 7.6.3 (appcw pp. 386-395)."""
import cmath
import math
from fractions import Fraction as F
from itertools import product


def wprob(w, p):
    r = F(1)
    for ch in w:
        r *= p[ch]
    return r


def periods(w):
    k = len(w)
    return [i for i in range(1, k) if all(w[j] == w[j + i] for j in range(k - i))]


def S_poly(w, p):
    """Autocorrelation polynomial: coefficient of z^i is P(last i letters) if i is a period (i=0: 1)."""
    k = len(w)
    c = [F(0)] * k
    c[0] = F(1)
    for i in periods(w):
        c[i] = wprob(w[k - i:], p)
    return c


def peval(c, z):
    return sum(ck * z ** i for i, ck in enumerate(c))


def h4(alph, p, kmax):
    pmax = max(p.values())
    bad_formula = 0
    bad_bound = 0
    cases = 0
    for k in range(2, kmax + 1):
        words = ["".join(t) for t in product(alph, repeat=k)]
        probs = {w: wprob(w, p) for w in words}
        for i in range(1, k):
            lhs = sum(probs[w] for w in words if all(w[j] == w[j + i] for j in range(k - i)))
            q, r = divmod(k, i)
            rhs = sum(x ** (q + 1) for x in p.values()) ** r * sum(x ** q for x in p.values()) ** (i - r)
            cases += 1
            bad_formula += lhs != rhs
            bad_bound += lhs > pmax ** (k - i)
    return cases, bad_formula, bad_bound


def h5(p, kmax):
    pm = float(max(p.values()))
    out = []
    for k in range(2, kmax + 1):
        words = ["".join(t) for t in product("ab", repeat=k)]
        probs = {w: wprob(w, p) for w in words}
        short = sum(probs[w] for w in words if any(i <= k / 2 for i in periods(w)))
        bound_a = pm ** (k / 2) / (1 - pm)
        delta, theta = math.sqrt(pm), 1 / (1 - pm)
        res_b = []
        for rho in (1.0, (1 + pm ** -0.5) / 2):
            good = sum(float(probs[w]) for w in words
                       if abs(float(peval(S_poly(w, p), F(rho))) - 1) <= (rho * delta) ** k * theta)
            res_b.append((rho, good, 1 - theta * delta ** k))
        out.append((k, float(short), bound_a, res_b))
    return out


def h6(p, kmax):
    """i = smallest period, q = floor(k/i), w = u^q v.  Printed: sum_{m<q} x^m + x^q S_uv, x = P(u) z^i.
    Repair (post-freeze): sum_{m<q-1} x^m + x^(q-1) S_uv.  Also the border reading of i (printed exponents)."""
    counts = {"printed": 0, "repaired": 0, "border": 0}
    first = {}
    tot = 0
    for k in range(2, kmax + 1):
        for t in product("ab", repeat=k):
            w = "".join(t)
            S = S_poly(w, p)
            per = periods(w)
            tot += 1
            for reading in counts:
                if reading == "border":
                    borders = [k - j for j in per]
                    i = max(borders) if borders else k
                    e = 0
                else:
                    i = min(per) if per else k
                    e = 0 if reading == "printed" else 1
                q = k // i
                u, v = w[:i], w[q * i:]
                a = wprob(u, p)
                R = [F(0)] * (2 * k + 2)
                for m in range(q - e):
                    R[m * i] += a ** m
                Suv = S_poly(u + v, p)
                for j, cj in enumerate(Suv):
                    R[(q - e) * i + j] += a ** (q - e) * cj
                ok = R[:k] == S and all(x == 0 for x in R[k:])
                counts[reading] += ok
                if not ok and reading not in first:
                    first[reading] = w
    return tot, counts, first


def root_near_one(c, eps, k):
    """Newton for D(z) = (1-z)S(z) + eps z^k from z = 1."""
    def D(z):
        return (1 - z) * peval(c, z) + eps * z ** k

    def dD(z):
        dS = sum(i * ci * z ** (i - 1) for i, ci in enumerate(c) if i)
        return -peval(c, z) + (1 - z) * dS + k * eps * z ** (k - 1)

    z = 1.0
    for _ in range(80):
        z = z - D(z) / dD(z)
    return z


def h7(p, kmin, kmax, rho):
    fp = {a: float(x) for a, x in p.items()}
    maxratio = [0.0, 0.0, 0.0]
    unique_from = None
    nonunique = {}
    for k in range(kmin, kmax + 1):
        nbad = 0
        for t in product("ab", repeat=k):
            w = "".join(t)
            c = [float(x) for x in S_poly(w, p)]
            P = math.prod(fp[ch] for ch in w)
            S1 = sum(c)
            dS1 = sum(i * ci for i, ci in enumerate(c))
            d2S1 = sum(i * (i - 1) * ci for i, ci in enumerate(c))
            A = root_near_one(c, P, k)
            C = -sum(ci * A ** i for i, ci in enumerate(c)) + (1 - A) * sum(i * ci * A ** (i - 1) for i, ci in enumerate(c) if i) + k * P * A ** (k - 1)
            E = (-2 * sum(i * ci * A ** (i - 1) for i, ci in enumerate(c) if i)
                 + (1 - A) * sum(i * (i - 1) * ci * A ** (i - 2) for i, ci in enumerate(c) if i > 1)
                 + k * (k - 1) * P * A ** (k - 2))
            preds = (1 + P / S1, -S1 + (k - 2 * dS1 / S1) * P, -2 * dS1 + (k * (k - 1) - 3 * d2S1 / S1) * P)
            for j, (val, pr) in enumerate(zip((A, C, E), preds)):
                maxratio[j] = max(maxratio[j], abs(val - pr) / (P * P * max(1, k ** 3)))
            # winding number of D on |z| = rho
            M = 4096
            wind = 0.0
            prev = None
            for m in range(M + 1):
                z = rho * cmath.exp(2j * math.pi * m / M)
                val = (1 - z) * sum(ci * z ** i for i, ci in enumerate(c)) + P * z ** k
                ang = cmath.phase(val)
                if prev is not None:
                    dlt = ang - prev
                    while dlt > math.pi:
                        dlt -= 2 * math.pi
                    while dlt < -math.pi:
                        dlt += 2 * math.pi
                    wind += dlt
                prev = ang
            nroots = round(wind / (2 * math.pi))
            if nroots != 1:
                nbad += 1
        nonunique[k] = nbad
    for k in range(kmax, kmin - 1, -1):
        if nonunique[k]:
            unique_from = k + 1
            break
    else:
        unique_from = kmin
    return maxratio, nonunique, unique_from


def h8(p, nmax, kmax):
    res = []
    for n in range(2, nmax + 1):
        for k in range(1, kmax + 1):
            words = ["".join(t) for t in product("ab", repeat=k)]
            probs = {w: wprob(w, p) for w in words}
            lhs = F(0)
            for texts in product(words, repeat=n):
                if texts[0] not in texts[1:]:
                    lhs += math.prod((probs[x] for x in texts), start=F(1))
            rhs = sum(probs[w] * (1 - probs[w]) ** (n - 1) for w in words)
            res.append((n, k, lhs == rhs))
    return res


def h10(ps, us):
    """Roots of 1 = u sum p_i^{1-s}: kappa real root; search complex roots near Re s in [kappa-2, kappa]."""
    out = []
    for u in us:
        f = lambda s: u * sum(pi ** (1 - s) for pi in ps) - 1
        lo, hi = -50.0, 50.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) > 0:
                hi = mid
            else:
                lo = mid
        kappa = (lo + hi) / 2
        # grid search for |f| minima left of kappa
        found_left = 0
        for xr in [kappa - 3 + 0.05 * i for i in range(60)]:
            for yi in [0.25 * j for j in range(1, 161)]:
                s = complex(xr, yi)
                try:
                    for _ in range(30):
                        fs = u * sum(pi ** (1 - s) for pi in ps) - 1
                        dfs = -u * sum(pi ** (1 - s) * math.log(pi) for pi in ps)
                        s = s - fs / dfs
                except (ZeroDivisionError, OverflowError):
                    continue
                if abs(u * sum(pi ** (1 - s) for pi in ps) - 1) < 1e-12 and s.real < kappa - 1e-9:
                    found_left += 1
        out.append((u, kappa, found_left))
    return out


if __name__ == "__main__":
    print("# H4 (7.6.7): formula and bound p^(k-i)")
    for alph, p, kmax in (("ab", {"a": F(1, 2), "b": F(1, 2)}, 12), ("ab", {"a": F(1, 3), "b": F(2, 3)}, 12),
                          ("ab", {"a": F(1, 5), "b": F(4, 5)}, 12),
                          ("abc", {"a": F(1, 2), "b": F(1, 3), "c": F(1, 6)}, 8)):
        cases, bf, bb = h4(alph, p, kmax)
        print(f"{alph} {dict((a, str(x)) for a, x in p.items())} k<={kmax}: (k,i) cases {cases}, formula mismatches {bf}, bound violations {bb}")
    print()
    print("# H5: (a) P(shortest period <= k/2) vs p^(k/2)/(1-p); (b) (7.6.6) with delta=sqrt p, theta=1/(1-p)")
    for p in ({"a": F(1, 2), "b": F(1, 2)}, {"a": F(1, 3), "b": F(2, 3)}, {"a": F(1, 5), "b": F(4, 5)}):
        print("p_a =", p["a"])
        for k, short, ba, rb in h5(p, 14):
            s = f"  k={k:2d} (a) {short:.6g} <= {ba:.6g}: {short <= ba}"
            for rho, good, need in rb:
                s += f" | (b) rho={rho:.4f}: mass {good:.6g} >= {need:.6g}: {good >= need - 1e-15}"
            print(s)
    print()
    print("# H6: Lemma 7.6.6 decomposition S_w = sum_{m<q}(P(u)z^i)^m + (P(u)z^i)^q S_uv")
    for p in ({"a": F(1, 3), "b": F(2, 3)},):
        tot, counts, first = h6(p, 12)
        print(f"binary words 2<=k<=12: {tot}; holds for {counts}; first failures {first}")
    print()
    print("# H7: Lemma 7.6.7 expansions (max |error|/(P^2 k^3)) and number of roots of D_w in |z| <= 1.2, p_a = 1/3")
    mr, nonu, uf = h7({"a": F(1, 3), "b": F(2, 3)}, 2, 14, 1.2)
    print("max scaled errors A_w, C_w, E_w:", [f"{x:.3g}" for x in mr])
    print("words with != 1 root in |z|<=1.2, by k:", nonu, "; unique for all words from k =", uf)
    print()
    print("# H8: Lemma 7.6.3, P(D^T_n(1) < k) exact, p_a = 1/3")
    r = h8({"a": F(1, 3), "b": F(2, 3)}, 4, 4)
    print(f"{sum(x[2] for x in r)} of {len(r)} (n,k) pairs agree (n<=4, k<=4)")
    print()
    print("# H10: see check_kappa.py / runs/check_kappa.out")
