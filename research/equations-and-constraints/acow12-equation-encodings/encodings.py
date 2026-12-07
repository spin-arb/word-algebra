"""Executable witnesses for acow ch. 12, sections 12.1.6-12.1.7 (frozen rules R1-R8 in LOG.md).

Equations are strings: lowercase letters are constants, uppercase letters are variables.
An assignment maps each variable to a word over the constants.
Run: python3 -I encodings.py [seed]   (deterministic for a given seed)
"""
import itertools
import random
import sys


def words(alph, maxlen, minlen=0):
    for n in range(minlen, maxlen + 1):
        for t in itertools.product(alph, repeat=n):
            yield "".join(t)


def apply(phi, s):
    return "".join(phi[c] if c.isupper() else c for c in s)


def variables(*sides):
    return sorted({c for s in sides for c in s if c.isupper()})


def assignments(vs, alph, maxlen, minlen=0):
    pool = list(words(alph, maxlen, minlen))
    for t in itertools.product(pool, repeat=len(vs)):
        yield dict(zip(vs, t))


def rand_side(rng, consts, vs, maxlen, minlen=0):
    n = rng.randint(minlen, maxlen)
    return "".join(rng.choice(list(consts) + list(vs)) for _ in range(n))


def primitive_root(w):
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w[:d] * (n // d) == w:
            return w[:d]
    raise ValueError("empty word has no primitive root")


def is_primitive(w):
    return len(w) > 0 and primitive_root(w) == w


# ---------------------------------------------------------------- R1: Prop 12.1.7
def neq_formula(u, v, alph):
    """Exists x,y,z over alph with  OR_a (u = v a x or v = u a x)  OR  OR_{a!=b} (u = x a y and v = x b z)."""
    for a in alph:
        if len(u) > len(v) and u.startswith(v + a):
            return True
        if len(v) > len(u) and v.startswith(u + a):
            return True
    # the second family: x is a common prefix, then distinct letters
    for i in range(min(len(u), len(v))):
        if u[:i] == v[:i] and u[i] != v[i]:
            return True
    return False


def neq_formula_bruteforce(u, v, alph):
    """Literal search over x, y, z of bounded length (cross-check of neq_formula)."""
    m = max(len(u), len(v))
    for a in alph:
        for x in words(alph, m):
            if u == v + a + x or v == u + a + x:
                return True
    for a in alph:
        for b in alph:
            if a == b:
                continue
            for x in words(alph, m):
                if u.startswith(x + a) and v.startswith(x + b):
                    return True  # y, z are then the remaining suffixes
    return False


def r1():
    bad = 0
    count = 0
    for alph, n in (("ab", 5), ("abc", 5)):
        for u in words(alph, n):
            for v in words(alph, n):
                f = neq_formula(u, v, alph)
                if alph == "ab" and n == 5:
                    if f != neq_formula_bruteforce(u, v, alph):
                        bad += 1
                count += 1
                if f != (u != v):
                    bad += 1
    return count, bad


# ---------------------------------------------------------------- R2: Prop 12.1.8
def combine(system, a, b):
    L = "".join(l + a for l, _ in system) + "".join(l + b for l, _ in system)
    R = "".join(r + a for _, r in system) + "".join(r + b for _, r in system)
    return L, R


def r2(rng, trials=300):
    vs = ["X", "Y"]
    mism = 0
    mism_same_letter = 0
    checked = 0
    for _ in range(trials):
        k = rng.choice([2, 3])
        system = [(rand_side(rng, "ab", vs, 4), rand_side(rng, "ab", vs, 4)) for _ in range(k)]
        L, R = combine(system, "a", "b")
        L1, R1 = combine(system, "a", "a")
        for phi in assignments(vs, "ab", 3):
            sys_ok = all(apply(phi, l) == apply(phi, r) for l, r in system)
            checked += 1
            if sys_ok != (apply(phi, L) == apply(phi, R)):
                mism += 1
            if sys_ok != (apply(phi, L1) == apply(phi, R1)):
                mism_same_letter += 1
    return checked, mism, mism_same_letter


def r2_same_letter_example():
    # system {X = "", Y = a}  vs  {X = a, Y = ""}: with one separator these collide.
    system = [("X", ""), ("Y", "a")]
    L, R = combine(system, "a", "a")
    phi = {"X": "a", "Y": ""}
    return system, (L, R), phi, apply(phi, L) == apply(phi, R), all(
        apply(phi, l) == apply(phi, r) for l, r in system)


# ---------------------------------------------------------------- R3: Prop 12.1.9
def split(eq_left, eq_right):
    """x_1..x_g = x_{g+1}..x_d  ->  list of (lhs-symbols, rhs-symbol) equations over fresh y_i."""
    xs = list(eq_left) + list(eq_right)
    g, d = len(eq_left), len(xs)
    eqs = []
    for start, stop in ((0, g), (g, d)):
        eqs.append(([xs[start]], ("y", start)))
        for i in range(start + 1, stop):
            eqs.append(([("y", i - 1), xs[i]], ("y", i)))
    eqs.append(([("y", g - 1)], ("y", d - 1)))
    return eqs


def r3(rng, trials=200):
    vs = ["X", "Y"]
    bad = 0
    checked = 0
    for _ in range(trials):
        g = rng.randint(1, 3)
        d = rng.randint(g + 1, 6)
        sides = "".join(rng.choice("ab" + "XY") for _ in range(d))
        Lhs, Rhs = sides[:g], sides[g:]
        eqs = split(Lhs, Rhs)
        for phi in assignments(vs, "ab", 3):
            sol = apply(phi, Lhs) == apply(phi, Rhs)
            # forced extension: y_i = image of the prefix of its side up to i
            ys = {}
            for i in range(d):
                start = 0 if i < g else g
                ys[("y", i)] = apply(phi, sides[start:i + 1])

            def val(s):
                if isinstance(s, tuple):
                    return ys[s]
                return phi[s] if s.isupper() else s

            ext_sol = all("".join(val(s) for s in l) == val(r) for l, r in eqs)
            checked += 1
            if sol != ext_sol:
                bad += 1
            # uniqueness: the chain equations force every y_i, so any solution extension equals ys
            # (each y_i is written as a function of earlier ones and of x_i)
    return checked, bad


# ---------------------------------------------------------------- R4: Prop 12.1.10
def has_period(w, q):
    return all(w[i] == w[i + q] for i in range(len(w) - q))


def r4a():
    bad = []
    count = 0
    for alph, n in (("ab", 12), ("abc", 7)):
        for U in words(alph, n):
            P = U + "a" + U + "b"
            count += 1
            for q in range(1, len(U) + 2):
                if has_period(P, q):
                    bad.append((U, q))
    return count, bad


def disj_single(L1, L2, R):
    P = L1 + L2 + R + "a" + L1 + L2 + R + "b"
    return P + P + L1 + P + P + L2 + P + P, P + P + R + P + P


def r4b(rng, trials=300):
    vs = ["X", "Y"]
    bad = 0
    checked = 0
    pos = 0
    for _ in range(trials):
        L1, L2, R = (rand_side(rng, "ab", vs, 3) for _ in range(3))
        lhs, core = disj_single(L1, L2, R)
        for phi in assignments(vs, "ab", 3):
            disj = apply(phi, L1) == apply(phi, R) or apply(phi, L2) == apply(phi, R)
            exists_xy = apply(phi, core) in apply(phi, lhs)
            checked += 1
            pos += disj
            if disj != exists_xy:
                bad += 1
    return checked, pos, bad


# ---------------------------------------------------------------- R5: Prop 12.1.11
def psi_word(s, consts):
    """Encode: constant a_i -> a b^i a ; variable X -> a X a."""
    out = []
    for c in s:
        if c.isupper():
            out.append("a" + c + "a")
        else:
            out.append("a" + "b" * (consts.index(c) + 1) + "a")
    return "".join(out)


def factor_basis(w):
    """Factor w in {eps} ∪ (aB* ∩ B*a) into atoms of {a} ∪ (aB+a without factor aa). Unique."""
    assert w == "" or (w[0] == "a" and w[-1] == "a")
    atoms = []
    i = 0
    while i < len(w):
        # atom starts at i with 'a'; it ends at the next position j > i with w[j] = 'a' that is
        # followed by 'a' or by the end; the atom 'a' alone if w[i+1] == 'a' or i is last.
        if i + 1 == len(w) or w[i + 1] == "a":
            atoms.append("a")
            i += 1
            continue
        j = i + 1
        while True:
            if w[j] == "a" and (j + 1 == len(w) or w[j + 1] == "a"):
                break
            j += 1
        atoms.append(w[i:j + 1])
        i = j + 1
    assert "".join(atoms) == w
    return atoms


def decode(sigma, consts):
    """sigma: solution of psi(L) = psi(R) over {a, b}. Returns a non-singular assignment over consts."""
    codes = {"a" + "b" * (i + 1) + "a": c for i, c in enumerate(consts)}
    out = {}
    for x, v in sigma.items():
        atoms = factor_basis("a" + v + "a")
        # foreign atoms (the single letter a, or a b^i a with i beyond the alphabet, or longer
        # aba..a words) are sent by an arbitrary map beta into codes; here all go to consts[0].
        out[x] = "".join(codes.get(t, consts[0]) for t in atoms)
    return out


def r5(rng, trials=60):
    consts = "pqr"  # three constants a1, a2, a3 renamed to avoid clashing with the target alphabet
    fwd_checked = fwd_bad = conv_checked = conv_bad = 0
    foreign_seen = 0
    for _ in range(trials):
        vs = ["X"] if rng.random() < 0.5 else ["X", "Y"]
        L = rand_side(rng, consts, vs, 4, 1)
        R = rand_side(rng, consts, vs, 4, 1)
        eL, eR = psi_word(L, consts), psi_word(R, consts)
        # forward
        for phi in assignments(vs, consts, 3, 1):
            if apply(phi, L) == apply(phi, R):
                sigma = {x: psi_word(phi[x], consts)[1:-1] for x in vs}
                fwd_checked += 1
                if apply(sigma, eL) != apply(sigma, eR):
                    fwd_bad += 1
        # converse
        maxlen = 7 if len(vs) == 1 else 5
        for sigma in assignments(vs, "ab", maxlen):
            if apply(sigma, eL) == apply(sigma, eR):
                conv_checked += 1
                phi = decode(sigma, consts)
                codes = {"a" + "b" * (i + 1) + "a" for i in range(len(consts))}
                if any(t not in codes for x in vs for t in factor_basis("a" + sigma[x] + "a")):
                    foreign_seen += 1
                if not all(phi[x] for x in vs) or apply(phi, L) != apply(phi, R):
                    conv_bad += 1
    return fwd_checked, fwd_bad, conv_checked, conv_bad, foreign_seen


# ---------------------------------------------------------------- R6: section 12.1.7
def cancel_prefix(L, R):
    i = 0
    while i < min(len(L), len(R)) and L[i] == R[i]:
        i += 1
    return L[i:], R[i:]


def single_variable_list(L, R):
    """Naive complete list of (p, r): after cancelling, sides are u X ... and X v ...; p = root(u)."""
    L, R = cancel_prefix(L, R)
    if not L or not R:
        return None
    if L[0].isupper() and R[0].isupper():
        return None  # identical first symbol already cancelled; both variables cannot differ (one variable)
    if R[0].islower():
        L, R = R, L
    # now L starts with a constant, R with the variable X
    i = 0
    while i < len(L) and L[i].islower():
        i += 1
    u = L[:i]
    if i == len(L):
        return ("ground-left", u)
    p = primitive_root(u)
    return [(p, p[:j]) for j in range(len(p))]


def r6(rng, trials=400, N=14, amax=12):
    counterex = []
    stats = {"equations": 0, "solutions": 0, "pairs_empty": 0, "pairs_one": 0, "pairs_all": 0}
    for _ in range(trials):
        while True:
            L = rand_side(rng, "ab", ["X"], 7, 1)
            R = rand_side(rng, "ab", ["X"], 7, 1)
            if "X" in L + R and L != R:
                break
        lst = single_variable_list(L, R)
        stats["equations"] += 1
        sols = [w for w in words("ab", N, 1) if apply({"X": w}, L) == apply({"X": w}, R)]
        stats["solutions"] += len(sols)
        if not isinstance(lst, list):
            # degenerate shapes: a side with no variable after cancelling, or empty side
            continue
        for w in sols:
            if not any(len(w) >= len(r) and (len(w) - len(r)) % len(p) == 0
                       and p * ((len(w) - len(r)) // len(p)) + r == w for p, r in lst):
                counterex.append(("incomplete", L, R, w))
        for p, r in lst:
            hits = [al for al in range(2, amax + 1) if apply({"X": p * al + r}, L) == apply({"X": p * al + r}, R)]
            if not hits:
                stats["pairs_empty"] += 1
            elif len(hits) == 1:
                stats["pairs_one"] += 1
            elif len(hits) == amax - 1:
                stats["pairs_all"] += 1
            else:
                counterex.append(("trichotomy", L, R, p, r, hits))
    return stats, counterex


# ---------------------------------------------------------------- R7: three prefix squares
def r7():
    viol = []
    count = 0
    for alph, n in (("ab", 22), ("abc", 13)):
        for w in words(alph, n, n):  # every prefix of a longest word is covered by its extensions
            count += 1
            sq = [k for k in range(1, n // 2 + 1) if w[:k] == w[k:2 * k] and is_primitive(w[:k])]
            for i, j, l in itertools.combinations(sq, 3):
                if i + j > l:
                    viol.append((w, i, j, l))
    return count, viol


# ---------------------------------------------------------------- R8: worked examples
def r8():
    ex1 = apply({"X": "abb", "Y": "ab", "Z": "ba", "U": "bab"}, "XaUZaU") == \
        apply({"X": "abb", "Y": "ab", "Z": "ba", "U": "bab"}, "YZbXaabY")
    L, R = "abXcY", "YcXba"
    phi = {"X": "a", "Y": "aba"}
    fig_ok = apply(phi, L) == apply(phi, R)
    best = None
    for psi in assignments(["X", "Y"], "abc", 5):
        if apply(psi, L) == apply(psi, R):
            t = len(psi["X"]) + len(psi["Y"])
            if best is None or t < best[0]:
                best = (t, [psi])
            elif t == best[0]:
                best[1].append(psi)
    return ex1, fig_ok, best


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261207
    rng = random.Random(seed)
    print("seed", seed)
    print("R1 pairs, disagreements:", r1())
    print("R2 assignments checked, mismatches (a!=b), mismatches (a=a control):", r2(rng))
    print("R2 single-letter collision example:", r2_same_letter_example())
    print("R3 assignments checked, mismatches:", r3(rng))
    c, bad = r4a()
    print("R4a words U checked, U a U b with a period <= |U|+1:", c, bad[:5])
    print("R4b assignments checked, disjunction true, mismatches:", r4b(rng))
    print("R5 forward checked/bad, converse checked/bad, converse with foreign atoms:", r5(rng))
    stats, cx = r6(rng)
    print("R6 stats:", stats, "counterexamples:", cx[:5], len(cx))
    c, viol = r7()
    print("R7 words checked, violations:", c, viol[:5])
    print("R8 Example 12.1.1 ok, Figure 12.1 solution ok, least-total-length solutions:", r8())


if __name__ == "__main__" and len(sys.argv) <= 2:
    main()


# ---------------------------------------------------------------- R6 supplement (added after the frozen run)
def planted_equation(rng, w):
    """A random one-variable equation with the planted non-singular solution X = w."""
    while True:
        L = rand_side(rng, "ab", ["X"], 5, 1)
        if "X" in L:
            break
    img = apply({"X": w}, L)
    out, i = [], 0
    while i < len(img):
        if img.startswith(w, i) and rng.random() < 0.6:
            out.append("X")
            i += len(w)
        else:
            out.append(img[i])
            i += 1
    return L, "".join(out)


def r6_planted(rng, trials=600, N=14, amax=12):
    counterex = []
    stats = {"equations": 0, "solutions": 0, "pairs_empty": 0, "pairs_one": 0, "pairs_all": 0,
             "nontrivial": 0}
    for _ in range(trials):
        w = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
        L, R = planted_equation(rng, w)
        if L == R or "X" not in R:
            continue
        lst = single_variable_list(L, R)
        if not isinstance(lst, list):
            continue
        stats["equations"] += 1
        sols = [v for v in words("ab", N, 1) if apply({"X": v}, L) == apply({"X": v}, R)]
        stats["solutions"] += len(sols)
        for v in sols:
            if not any(len(v) >= len(r) and (len(v) - len(r)) % len(p) == 0
                       and p * ((len(v) - len(r)) // len(p)) + r == v for p, r in lst):
                counterex.append(("incomplete", L, R, v))
        for p, r in lst:
            hits = [al for al in range(2, amax + 1) if apply({"X": p * al + r}, L) == apply({"X": p * al + r}, R)]
            if not hits:
                stats["pairs_empty"] += 1
            elif len(hits) == 1:
                stats["pairs_one"] += 1
            elif len(hits) == amax - 1:
                stats["pairs_all"] += 1
            else:
                counterex.append(("trichotomy", L, R, p, r, hits))
        if len(sols) not in (0, N) and any(len(v) > 2 for v in sols):
            stats["nontrivial"] += 1
    return stats, counterex


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "planted":
    st, cx = r6_planted(random.Random(int(sys.argv[1])))
    print("R6 planted stats:", st, "counterexamples:", cx[:5], len(cx))
    ex = [(L, R) for L, R in [planted_equation(random.Random(s), "ab") for s in range(3)]]
    print("sample planted equations:", ex)
