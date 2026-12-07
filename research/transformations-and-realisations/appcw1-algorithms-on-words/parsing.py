"""Finite checks for appcw ch. 1, sec. 1.6 (Lukasiewicz and Dyck languages, LL(1) and SLR(1)
tables) and Example 1.7.2. Bounds fixed before running. Output: parsing.out.
"""
import itertools, math, os, sys

N = 15
out, failures = [], []

def say(s):
    out.append(s); print(s)

def check(name, ok, detail="", expect_refute=False):
    tag = "PASS" if ok else ("REFUTED" if expect_refute else "FAIL")
    say(f"{tag} {name}" + (f": {detail}" if detail else ""))
    if (not ok) != expect_refute:
        failures.append(name)

def words(alpha, n):
    for k in range(n + 1):
        for t in itertools.product(alpha, repeat=k):
            yield "".join(t)

def gen(prods, axiom, maxlen):
    """language of a grammar, words up to maxlen, by leftmost derivation with length pruning
    (every production here has a terminal or is erasing, so sentential forms are bounded)."""
    res = set(); seen = set(); stack = [axiom]
    while stack:
        f = stack.pop()
        if f in seen: continue
        seen.add(f)
        term = sum(1 for c in f if c.islower())
        if term > maxlen or len(f) > 2 * maxlen + 2: continue
        k = next((i for i, c in enumerate(f) if c.isupper()), None)
        if k is None:
            res.add(f); continue
        for (v, w) in prods:
            if v == f[k]:
                stack.append(f[:k] + w + f[k + 1:])
    return res

def delta(x):
    return x.count("a") - x.count("b")

def main():
    say("== Examples 1.6.1, 1.6.2 ==")
    Luk = gen([("V", "aVV"), ("V", "b")], "V", N)
    radix = sorted(Luk, key=lambda w: (len(w), w))
    printed = ["b", "abb", "aabbb", "ababb", "aaabbbb", "aababbb", "aabbabb", "abaabbb"]
    check("Lukasiewicz words in radix order begin b, abb, aabbb, ababb, aaabbbb, aababbb, aabbabb, abaabbb (p. 51)", radix[:8] == printed, str(radix[:8]))
    check("Lukasiewicz: the last words in alphabetic order are ..., abb, b (p. 51)", sorted(Luk)[-2:] == ["abb", "b"], str(sorted(Luk)[-3:]))
    M = gen([("V", "aVbV"), ("V", "")], "V", N)
    D = {w for w in M if w and not any(w[:k] in M and w[k:] in M for k in range(1, len(w)))}
    rD = sorted(D, key=lambda w: (len(w), w)); rM = sorted(M, key=lambda w: (len(w), w))
    check("first words of D in radix order are ab, aabb, aababb (p. 52)", rD[:3] == ["ab", "aabb", "aababb"],
          f"radix order gives {rD[:4]}", expect_refute=True)
    check("first words of D* in radix order are eps, ab, aabb, abab, aabbab (p. 52)", rM[:5] == ["", "ab", "aabb", "abab", "aabbab"],
          f"radix order gives {rM[:7]}", expect_refute=True)
    check("D = aD*b (p. 52)", D == {"a" + w + "b" for w in M if len(w) + 2 <= N})
    check("L = Mb (p. 52), words <= 15", Luk == {w + "b" for w in M if len(w) + 1 <= N})
    check("x in M iff delta(x) = 0 and delta(p) >= 0 for every prefix p (p. 52)",
          M == {x for x in words("ab", N) if delta(x) == 0 and all(delta(x[:k]) >= 0 for k in range(len(x) + 1))})
    check("x in L iff delta(x) = -1 and delta(p) >= 0 for every proper prefix p (p. 52)",
          Luk == {x for x in words("ab", N) if delta(x) == -1 and all(delta(x[:k]) >= 0 for k in range(len(x)))})

    say("== Example 1.7.2 ==")
    ok_conj = True
    for n in range(0, 7):
        for t in itertools.product("ab", repeat=2 * n + 1):
            x = "".join(t)
            if delta(x) != -1: continue
            prim = all(x != x[:d] * ((2 * n + 1) // d) for d in range(1, 2 * n + 1) if (2 * n + 1) % d == 0)
            conj = {x[k:] + x[:k] for k in range(len(x))}
            ok_conj &= prim and len(conj & Luk) == 1
    check("every word of length 2n+1 with delta = -1 is primitive with exactly one conjugate in L, n <= 6 (p. 67)", ok_conj)
    u = [sum(1 for w in M if len(w) == 2 * n) for n in range(8)]
    f = [sum(1 for w in D if len(w) == 2 * n) for n in range(1, 8)]
    check("u_2n = C(2n+1,n)/(2n+1) = C(2n,n)/(n+1), n <= 7 (p. 67)",
          u == [math.comb(2 * n + 1, n) // (2 * n + 1) for n in range(8)] == [math.comb(2 * n, n) // (n + 1) for n in range(8)], str(u))
    check("f_2n = C(2n-2,n-1)/n, 1 <= n <= 7 (p. 67)", f == [math.comb(2 * n - 2, n - 1) // n for n in range(1, 8)], str(f))
    # D^2 - D + z^2 = 0 on coefficients up to z^14
    d = [0] * 15
    for n in range(1, 8): d[2 * n] = f[n - 1]
    sq = [sum(d[i] * d[k - i] for i in range(k + 1)) for k in range(15)]
    check("D(z)^2 - D(z) + z^2 = 0 up to z^14 (p. 67)", all(sq[k] - d[k] + (1 if k == 2 else 0) == 0 for k in range(15)))

    say("== LL(1): grammar (1.6.5) and Table 1.1 ==")
    G = [("E", ["T", "E'"]), ("E'", ["+", "T", "E'"]), ("E'", []), ("T", ["F", "T'"]), ("T'", ["*", "F", "T'"]), ("T'", []), ("F", ["(", "E", ")"]), ("F", ["c"])]
    V = {"E", "E'", "T", "T'", "F"}; A = {"+", "*", "(", ")", "c", "$"}
    eps = {x: False for x in V | A}
    for v, w in G:
        if not w: eps[v] = True
    for _ in range(len(V)):  # Epsilon(), p. 56
        for v, w in G:
            eps[v] = eps[v] or all(eps[x] for x in w)
    def first_sym(x, seen=None):
        if x in A: return {x}
        seen = seen or set()
        if x in seen: return set()
        seen = seen | {x}; S = set()
        for v, w in G:
            if v == x:
                for y in w:  # FirstChild, p. 56
                    S |= first_sym(y, seen)
                    if not eps[y]: break
        return S
    def first(w):
        S = set()
        for y in w:
            S |= first_sym(y)
            if not eps[y]: break
        return S
    follow = {v: set() for v in V}; follow["E"].add("$")
    changed = True
    while changed:
        changed = False
        for z, w in G:
            for k, x in enumerate(w):
                if x in V:
                    rest = w[k + 1:]
                    new = first(rest) | (follow[z] if all(eps[y] for y in rest) else set())
                    if not new <= follow[x]:
                        follow[x] |= new; changed = True
    table = {}
    conflicts = 0
    for v, w in G:  # LLTable(), p. 60
        cs = first(w) | (follow[v] if all(eps[y] for y in w) else set())
        for c in cs:
            if (v, c) in table: conflicts += 1
            table[(v, c)] = (v, tuple(w))
    printed = {("E", "c"): ("E", ("T", "E'")), ("E", "("): ("E", ("T", "E'")),
               ("E'", "+"): ("E'", ("+", "T", "E'")), ("E'", ")"): ("E'", ()), ("E'", "$"): ("E'", ()),
               ("T", "c"): ("T", ("F", "T'")), ("T", "("): ("T", ("F", "T'")),
               ("T'", "+"): ("T'", ()), ("T'", "*"): ("T'", ("*", "F", "T'")), ("T'", ")"): ("T'", ()), ("T'", "$"): ("T'", ()),
               ("F", "c"): ("F", ("c",)), ("F", "("): ("F", ("(", "E", ")"))}
    check("Table 1.1 equals the LL(1) table computed by LLTable from First and Follow, with no conflict (p. 59)", table == printed and conflicts == 0,
          f"First(E)={sorted(first_sym('E'))}, Follow(E')={sorted(follow[chr(69) + chr(39)])}, Follow(T')={sorted(follow['T' + chr(39)])}")

    say("== SLR(1): grammar (1.6.6) ==")
    P = [("S", ("E", "$")), ("E", ("E", "+", "T")), ("E", ("T",)), ("T", ("T", "*", "F")), ("T", ("F",)), ("F", ("(", "E", ")")), ("F", ("c",))]
    NT = {"S", "E", "T", "F"}
    def clos(I):
        I = set(I); ch = True
        while ch:
            ch = False
            for (k, d) in list(I):
                rhs = P[k][1]
                if d < len(rhs) and rhs[d] in NT:
                    for j, (v, w) in enumerate(P):
                        if v == rhs[d] and (j, 0) not in I:
                            I.add((j, 0)); ch = True
        return frozenset(I)
    I0 = clos({(0, 0)}); states = [I0]; goto = {}
    k = 0
    while k < len(states):
        I = states[k]
        for X in sorted({P[j][1][d] for (j, d) in I if d < len(P[j][1])}):
            J = clos({(j, d + 1) for (j, d) in I if d < len(P[j][1]) and P[j][1][d] == X})
            if J not in states: states.append(J)
            goto[(k, X)] = states.index(J)
        k += 1
    accept_state = goto[(goto[(0, "E")], "$")]
    nstates = len(states) - 1  # the state after E$ is the Accept marker
    fol = {"E": {"+", ")", "$"}, "T": {"+", "*", ")", "$"}, "F": {"+", "*", ")", "$"}}
    R = {}; confl = 0
    for k, I in enumerate(states):
        for (j, d) in I:
            if j > 0 and d == len(P[j][1]):
                for c in fol[P[j][0]]:
                    if (k, c) in goto or (k, c) in R: confl += 1
                    R[(k, c)] = j
    check("the LR automaton of (1.6.6) has 12 states plus Accept and the S and R tables are disjoint (SLR(1)) (pp. 62-66)",
          nstates == 12 and confl == 0, f"{nstates} states, {confl} conflicts")
    text = list("(c+c)*c") + ["$"]; stack = [0]; pos = 0; reds = []; steps = 1
    while True:
        p = stack[-1]; c = text[pos]
        if (p, c) in goto:
            if goto[(p, c)] == accept_state: break  # Acc
            stack.append(goto[(p, c)]); pos += 1; steps += 1
        elif (p, c) in R:
            j = R[(p, c)]; v, w = P[j]
            del stack[len(stack) - len(w):]
            stack.append(goto[(stack[-1], v)]); reds.append(j); steps += 1
        else:
            break
    check("LRParse on (1+2)*3 performs the reductions 6,4,2,6,4,1,5,4,6,3,2 of Fig. 1.43 in 19 configurations (pp. 61-63)",
          reds == [6, 4, 2, 6, 4, 1, 5, 4, 6, 3, 2] and steps == 19, f"reductions {reds}, configurations before Accept {steps}")

    say(f"== {len(failures)} unexpected failures ==")
    for f_ in failures: say("  " + f_)
    return 0 if not failures else 1

if __name__ == "__main__":
    rc = main()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parsing.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    sys.exit(rc)
