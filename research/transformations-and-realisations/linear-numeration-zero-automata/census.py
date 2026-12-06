"""Census of canonical (Bertrand) numeration systems U_beta with eventually periodic
quasi-greedy expansion d*_beta(1).  Requires sympy.  Run: python3 census.py

For each admissible d*_beta(1) = pre (per)^omega (digits <= DMAX, |pre| + |per| <= LMAX):
  * U from the book's recurrence u_n = d_1 u_{n-1} + ... + d_n u_0 + 1 (acow-ms Thm 7.3.8);
  * P_U computed twice: exact Berlekamp-Massey over Q on the sequence, and the closed form
    P_U = B / gcd(B, 1 + X + ... + X^{p-1})  with B the extended beta polynomial for (pre, per)
    (finite d_beta(1) = t_1..t_m is the case pre = t_1..t_{m-1}(t_m - 1)... see log A3/A4);
  * factorisation P_U = M_beta * (extra), Pisot test, and the verdict of the dichotomy
    in library/laws/zero-automaton-recognisability.md.
"""
from fractions import Fraction
from itertools import product
import sys

import sympy as sp

X = sp.symbols("X")
DMAX, LMAX = 3, 7


def shifts_ok(pre, per):
    """Quasi-greedy Parry condition sigma^n(s) <= s for all n >= 1, s = pre per^omega, s not
    ending in 0^omega (acow-ms Cor 7.2.10 states the strict form for d_beta(1); equality occurs
    exactly for purely periodic s, i.e. finite d_beta(1))."""
    N, p = len(pre), len(per)
    L = 2 * (N + p) + 6
    s = [(pre[i] if i < N else per[(i - N) % p]) for i in range(L + N + p)]
    for n in range(1, N + p + 1):
        a, b = s[n:n + L], s[:L]
        if not a <= b:
            return False
    return True


def canonical_sequence(pre, per, n):
    N, p = len(pre), len(per)
    d = lambda i: pre[i - 1] if i <= N else per[(i - 1 - N) % p]
    u = []
    for k in range(n):
        u.append(sum(d(i) * u[k - i] for i in range(1, k + 1)) + 1)
    return u


def berlekamp_massey(seq):
    """Minimal connection polynomial over Q; returns monic P (sympy) of the recurrence."""
    s = [Fraction(x) for x in seq]
    C, B = [Fraction(1)], [Fraction(1)]
    L, m, b = 0, 1, Fraction(1)
    for n in range(len(s)):
        d = s[n] + sum(C[i] * s[n - i] for i in range(1, L + 1))
        if d == 0:
            m += 1
            continue
        T = C[:]
        coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for i, Bi in enumerate(B):
            C[i + m] -= coef * Bi
        if 2 * L <= n:
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            m += 1
    C = C + [Fraction(0)] * (L + 1 - len(C))
    # sequence satisfies sum_{i} C_i s_{n-i} = 0  ->  P(X) = sum C_i X^{L-i}
    return sp.Poly(sum(sp.Rational(C[i].numerator, C[i].denominator) * X ** (L - i)
                       for i in range(L + 1)), X)


def extended_beta_poly(pre, per):
    """Reciprocal of Q(X) = (1 - X^p)(1 - T_pre(X)) - X^N T_per(X), so U(X) = [p]_X / Q(X)."""
    N, p = len(pre), len(per)
    Tpre = sum(c * X ** (i + 1) for i, c in enumerate(pre))
    Tper = sum(c * X ** (i + 1) for i, c in enumerate(per))
    Q = sp.expand((1 - X ** p) * (1 - Tpre) - X ** N * Tper)
    deg = sp.degree(Q, X)
    return sp.Poly(sp.expand(X ** deg * Q.subs(X, 1 / X)), X), p


def cyclotomic_index(f):
    f = sp.Poly(f, X)
    if not f.is_cyclotomic:
        return None
    for k in range(1, 400):
        if sp.Poly(sp.cyclotomic_poly(k, X), X) == f:
            return k
    raise AssertionError(f)


def analyse(pre, per):
    B, p = extended_beta_poly(pre, per)
    rep = sp.Poly(sum(X ** i for i in range(p)), X)
    g = sp.gcd(B, rep)
    PU = sp.quo(B, g)
    u = canonical_sequence(pre, per, 4 * B.degree() + 12)
    PU_bm = berlekamp_massey(u)
    assert PU_bm.monic() == PU.monic(), (pre, per, PU, PU_bm)
    factors = [f for f, mult in sp.factor_list(PU)[1] for _ in range(mult)]
    froots = {}
    for f in set(factors):
        froots[f] = [complex(r) for r in f.nroots(n=20, maxsteps=500)]
    roots = [r for f in factors for r in froots[f]]
    beta = max(r.real for r in roots if abs(r.imag) < 1e-12)
    Mb = next(f for f in factors if any(abs(r - beta) < 1e-9 for r in froots[f]))
    others = [abs(r) for r in froots[Mb] if abs(r - beta) > 1e-9]
    pisot = all(a < 1 - 1e-9 for a in others)
    extra = list(factors)
    extra.remove(Mb)
    dominant = all(abs(r) < beta - 1e-9 for r in roots if abs(r - beta) > 1e-9) and \
        sum(1 for r in roots if abs(r - beta) < 1e-7) == 1
    cyc = [cyclotomic_index(f) for f in extra]
    K = pre[0] if pre else per[0]
    gam0 = None
    if extra:
        gam0 = min(max(K, max(abs(c) for c in sp.quo(PU, f).all_coeffs())) for f in extra
                   if cyclotomic_index(f) or dominant)
    return dict(B=B, g=g, PU=PU, Mb=Mb, pisot=pisot, extra=extra, cyc=cyc, dominant=dominant,
                beta=beta, gam0=gam0, u=u[:10], cancelled=[cyclotomic_index(f) for f, _ in
                                                         sp.factor_list(g)[1]])


def enumerate_expansions():
    seen = set()
    for total in range(1, LMAX + 1):
        for N in range(0, total):
            p = total - N
            for pre in product(range(DMAX + 1), repeat=N):
                for per in product(range(DMAX + 1), repeat=p):
                    s0 = (pre + per)[0]
                    if s0 == 0 or per == (0,) * p:
                        continue
                    # canonical form: shortest pre then shortest primitive per
                    if N and pre[-1] == per[-1]:
                        continue
                    if any(p % q == 0 and per == per[:q] * (p // q) for q in range(1, p)):
                        continue
                    if not shifts_ok(pre, per):
                        continue
                    key = (pre, per)
                    if key not in seen:
                        seen.add(key)
                        yield pre, per


def fmt(f):
    return str(f.as_expr()).replace("**", "^").replace(" ", "")


if __name__ == "__main__":
    rows, tally = [], {}
    for pre, per in enumerate_expansions():
        r = analyse(pre, per)
        if not r["pisot"] and not r["extra"]:
            verdict = "P_U=M_beta, beta not Pisot (open here; source-reported negative for some alphabet)"
        elif not r["extra"]:
            verdict = "recognisable for all gamma (P_U=M_beta, Pisot)"
        elif any(r["cyc"]):
            verdict = f"NOT recognisable for gamma>={r['gam0']} (cyclotomic factor)"
        elif r["dominant"]:
            verdict = f"NOT recognisable for gamma>={r['gam0']} (non-cyclotomic extra factor)"
        else:
            verdict = "extra factor, dominance fails: outside the dichotomy"
        lit = (r["B"] != r["PU"]) and not r["extra"]
        key = verdict.split(" (")[0] if "NOT" not in verdict else "NOT recognisable (" + verdict.split("(")[1]
        tally[key] = tally.get(key, 0) + 1
        if lit:
            tally["  of which: book hypothesis fails literally but cancellation gives P_U=M_beta"] = \
                tally.get("  of which: book hypothesis fails literally but cancellation gives P_U=M_beta", 0) + 1
        s = "".join(map(str, pre)) + "(" + "".join(map(str, per)) + ")^w"
        rows.append(f"{s}\tbeta={r['beta']:.6f}\tpisot={r['pisot']}\tB={fmt(r['B'])}\tP_U={fmt(r['PU'])}"
                    f"\textra={[fmt(f) for f in r['extra']]}\tcancelled_Phi={r['cancelled']}\t{verdict}")
    print(f"census: d*_beta(1) = pre (per)^omega, digits <= {DMAX}, |pre|+|per| <= {LMAX}; "
          f"{len(rows)} admissible expansions; Berlekamp-Massey agrees with the closed form on all")
    for k, v in tally.items():
        print(f"  {v:4d}  {k}")
    with open(sys.argv[1] if len(sys.argv) > 1 else "census.tsv", "w") as fh:
        fh.write("dstar\tbeta\tpisot\tB\tP_U\textra\tcancelled\tverdict\n")
        fh.write("\n".join(rows) + "\n")
