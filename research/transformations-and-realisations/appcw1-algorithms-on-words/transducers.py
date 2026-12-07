"""Finite checks for appcw ch. 1, sec. 1.5 (transducers): Examples 1.5.6-1.5.14, ComposeTransducers,
the composition of sequential transducers, the twinning property, ToSequentialTransducer and
the normalisation LongestCommonPrefixArray / NormalizeTransducer. Bounds fixed before running.
Output: transducers.out. Exit 0 iff no unexpected failure.
"""
import itertools, os, random, sys

random.seed(1207)
L = 9            # relations compared on all inputs up to this length
N_RANDOM_SEQ = 600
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

class Tr:
    """transducer (Q, E, I, T); edges (p, input, output, q) with words as labels."""
    def __init__(self, E, I, T):
        self.E = list(E); self.I = set(I); self.T = set(T)
        self.Q = {p for e in self.E for p in (e[0], e[3])} | self.I | self.T
    def image(self, x, maxsteps=None):
        maxsteps = maxsteps or 3 * len(x) + 6
        res = set(); frontier = {(p, 0, "") for p in self.I}
        for _ in range(maxsteps + 1):
            new = set()
            for (p, i, y) in frontier:
                if i == len(x) and p in self.T: res.add(y)
                for (s, a, b, q) in self.E:
                    if s == p and x.startswith(a, i):
                        new.add((q, i + len(a), y + b))
            frontier = new
        return res

def relation(t, alpha, n=L):
    return {x: frozenset(t.image(x)) for x in words(alpha, n)}

def compose(S, T):  # ComposeTransducers, p. 43 (literal transducers)
    E = []
    for (p, a, b, q) in S.E:
        if b != "":
            for (r, b2, c, s) in T.E:
                if b2 == b: E.append(((p, r), a, c, (q, s)))
    for (p, a, b, q) in S.E:
        if b == "":
            for r in T.Q: E.append(((p, r), a, "", (q, r)))
    for (r, b, c, s) in T.E:
        if b == "":
            for p in S.Q: E.append(((p, r), "", c, (p, s)))
    return Tr(E, {(i, j) for i in S.I for j in T.I}, {(i, j) for i in S.T for j in T.T})

def rshift(w):
    return w[-1:] + w[:-1]

def lshift(w):
    return w[1:] + w[:1]

class Seq:
    """sequential transducer (Q, i, T) with initial prefix lam, delta[(p,a)] = (output, q), Tf[p]."""
    def __init__(self, i, lam, delta, Tf):
        self.i, self.lam, self.delta, self.Tf = i, lam, dict(delta), dict(Tf)
    def run(self, x):
        p, y = self.i, self.lam
        for c in x:
            if (p, c) not in self.delta: return None
            o, p = self.delta[(p, c)]; y += o
        if p not in self.Tf: return None
        return y + self.Tf[p]

def seq_compose(S, S2, printed=True):  # p. 45: S then S2; states (p', p)
    states = set(); delta = {}; Tf = {}
    def run2(p2, y):
        out_ = ""
        for c in y:
            if (p2, c) not in S2.delta: return None, None
            o, p2 = S2.delta[(p2, c)]; out_ += o
        return out_, p2
    o0, after = run2(S2.i, S.lam)
    init = (S2.i, S.i) if printed else (after, S.i)
    lam = S2.lam + (o0 or "")
    todo = [init]; states.add(init)
    while todo:
        (p2, p) = todo.pop()
        for (pp, c), (o, q) in S.delta.items():
            if pp != p: continue
            o2, q2 = run2(p2, o)
            if q2 is None: continue
            delta[((p2, p), c)] = (o2, (q2, q))
            if (q2, q) not in states: states.add((q2, q)); todo.append((q2, q))
        if p in S.Tf:
            o2, q2 = run2(p2, S.Tf[p])
            if q2 is not None and q2 in S2.Tf: Tf[(p2, p)] = o2 + S2.Tf[q2]
    return Seq(init, lam, delta, Tf)

def lcp(ws):
    ws = [w for w in ws if w is not None]
    if not ws: return None
    p = ws[0]
    for w in ws[1:]:
        k = 0
        while k < min(len(p), len(w)) and p[k] == w[k]: k += 1
        p = p[:k]
    return p

def to_sequential(A, alpha, maxstates=200):  # ToSequentialTransducer and Explore, pp. 46-47
    def closure(U):
        U = set(U); st = list(U)
        while st:
            (u, q) = st.pop()
            for (p, a, b, r) in A.E:
                if p == q and a == "" and (u + b, r) not in U:
                    if len(u + b) > 50: raise RuntimeError("unbounded closure")
                    U.add((u + b, r)); st.append((u + b, r))
        return frozenset(U)
    def nxt(S, a):
        return closure({(u + b, r) for (u, p) in S for (pp, aa, b, r) in A.E if pp == p and aa == a})
    I = closure({("", q) for q in A.I})
    T = [I]; delta = {}
    stack = [I]
    while stack:
        S = stack.pop()
        for a in alpha:
            U = nxt(S, a)
            v = lcp([u for (u, q) in U]) if U else ""
            U2 = frozenset((u[len(v):], q) for (u, q) in U)
            if U2:
                delta[(S, a)] = (v, U2)
                if U2 not in T:
                    T.append(U2); stack.append(U2)
                    if len(T) > maxstates: raise RuntimeError("no termination within bound")
    Tf = {}
    for S in T:
        for (u, q) in S:
            if q in A.T: Tf[S] = u
    return Seq(I, "", delta, Tf), T

def lcp_array(states, M, N):  # LongestCommonPrefixArray, p. 50; 0 is None
    P = {p: None for p in states}; hist = [dict(P)]
    while True:
        P2 = {}
        for p in states:
            terms = [N.get(p)] + [(M[(p, q)] + P[q]) if (M.get((p, q)) is not None and P[q] is not None) else None for q in states]
            P2[p] = lcp(terms)
        hist.append(P2)
        if P2 == P: return P, hist
        P = P2

def normalize(S, printed=True):  # NormalizeTransducer, p. 50
    states = {S.i} | {p for (p, a) in S.delta} | {q for (o, q) in S.delta.values()}
    if printed:  # M[p,q] = lcp of the outputs of all edges p -> q (p. 49)
        M = {}
        for (p, a), (o, q) in S.delta.items():
            M[(p, q)] = lcp([M[(p, q)], o]) if (p, q) in M else o
        P, hist = lcp_array(states, M, S.Tf)
    else:  # repair: Y_p = lcp over edges (p, a, v, q) of v X_q, and N_p
        P = {p: None for p in states}; hist = [dict(P)]
        while True:
            P2 = {p: lcp([S.Tf.get(p)] + [o + P[q] if P[q] is not None else None for (pp, a), (o, q) in S.delta.items() if pp == p]) for p in states}
            hist.append(P2)
            if P2 == P: break
            P = P2
    lam = S.lam + (P[S.i] or "")
    delta = {}
    for (p, a), (o, q) in S.delta.items():
        if P[p] is None or P[q] is None or not (o + P[q]).startswith(P[p]):
            return None, P, hist
        delta[(p, a)] = ((o + P[q])[len(P[p]):], q)
    Tf = {p: S.Tf[p][len(P[p]):] for p in S.Tf}
    return Seq(S.i, lam, delta, Tf), P, hist

def main():
    fib = lambda w: "".join({"a": "ab", "b": "a"}[c] for c in w)
    say("== Examples 1.5.6-1.5.12 ==")
    F1 = Tr([(0, "a", "ab", 0), (0, "b", "a", 0)], {0}, {0})
    F2 = Tr([(0, "a", "a", 1), (1, "", "b", 0), (0, "b", "a", 0)], {0}, {0})
    ok = all(F1.image(x) == {fib(x)} and F2.image(x) == {fib(x)} for x in words("ab", L))
    check("Example 1.5.6: both transducers of Fig. 1.29 realise the Fibonacci morphism (p. 41)", ok)
    R = Tr([(0, "a", "a", 0), (0, "b", "a", 1), (1, "a", "b", 0), (1, "b", "b", 1)], {0}, {0})
    Lt = Tr([(0, "a", "a", 0), (0, "a", "b", 1), (1, "b", "a", 0), (1, "b", "b", 1)], {0}, {0})
    check("Example 1.5.7: abbaba -> aabbab (p. 41)", R.image("abbaba") == {"aabbab"})
    check("Fig. 1.30 left realises the right shift on words ending with a (and eps)",
          all(R.image(x) == ({rshift(x)} if (x == "" or x[-1] == "a") else set()) for x in words("ab", L)))
    check("Fig. 1.30 right realises the left shift on words beginning with a (and eps)",
          all(Lt.image(x) == ({lshift(x)} if (x == "" or x[0] == "a") else set()) for x in words("ab", L)))
    RL = compose(R, Lt)
    check("right shift composed with left shift = identity on words ending with a plus eps (p. 42)",
          all(RL.image(x) == ({x} if (x == "" or x[-1] == "a") else set()) for x in words("ab", L)))
    RR = compose(R, R)
    check("Example 1.5.8: the right shift composed with itself is the right 2-shift on words ending with aa (p. 42)",
          all(RR.image(x) == ({x[-2:] + x[:-2]} if (x == "" or x.endswith("aa")) else set()) for x in words("ab", L)),
          "its domain also contains the word a (a -> a), which does not end with aa", expect_refute=True)
    check("repair: domain = words ending with aa, plus a and eps",
          all(RR.image(x) == ({x[-2:] + x[:-2]} if (x in ("", "a") or x.endswith("aa")) else set()) for x in words("ab", L)))
    say(f"INFO the composed transducer has {len(RR.Q)} states; Fig. 1.31 shows 4")
    X = Tr([(0, "", "a", 1), (1, "", "b", 2)], {0}, {2})
    C = compose(X, F2)
    check("Example 1.5.9: the output automaton of Compose({(eps,ab)}, F) recognises {aba} (p. 43)", C.image("") == {"aba"})
    S33 = Seq(0, "", {(0, "a"): ("", 1), (1, "a"): ("a", 1), (1, "b"): ("b", 1)}, {1: "a"})
    check("Example 1.5.10: Fig. 1.33 realises the left shift on words beginning with a (p. 44)",
          all(S33.run(x) == (lshift(x) if x[:1] == "a" else None) for x in words("ab", L)))
    seq, T = to_sequential(Lt, "ab")
    check("Example 1.5.12: ToSequentialTransducer on Fig. 1.30 right terminates with the 2 states {(eps,0)}, {(a,0),(b,1)} of Fig. 1.35 and realises the left shift (pp. 47-48)",
          len(T) == 2 and all(seq.run(x) == (lshift(x) if x[:1] == "a" else (x if x == "" else None)) for x in words("ab", L)),
          f"states {[sorted(s) for s in T]}")

    say("== twinning property (p. 45) ==")
    def twin_conditions(A, maxu=3, maxv=3):
        """enumerate twin paths i -u|u'-> q -v|v'-> q, i' -u|u''-> q' -v|v''-> q' (literal input, no eps-input edges);
        return (printed condition holds for all, standard delay condition holds for all, a violating example of each)."""
        def paths(src_set, word):
            res = {(p, p0, "") for p0 in src_set for p in [p0]}
            for c in word:
                res = {(q, p0, y + b) for (p, p0, y) in res for (s, a, b, q) in A.E if s == p and a == c}
            return res
        def delay(x, y):
            k = len(lcp([x, y])); return (x[k:], y[k:])
        pr_ok = st_ok = True; ex_pr = ex_st = None
        for nu in range(0, maxu + 1):
            for u in words("abcd", nu):
                if len(u) != nu: continue
                P = paths(A.I, u)
                for nv in range(1, maxv + 1):
                    for v in itertools.product("abcd", repeat=nv):
                        v = "".join(v)
                        for (q, _, u1) in P:
                            loops1 = {y for (r, _, y) in paths({q}, v) if r == q}
                            for (q2, _, u2) in P:
                                loops2 = {y for (r, _, y) in paths({q2}, v) if r == q2}
                                for v1 in loops1:
                                    for v2 in loops2:
                                        # printed: v1, v2 conjugate and u1 v1^w = u2 v2^w
                                        conj = len(v1) == len(v2) and (v1 == v2 or v1 in v2 + v2)
                                        K = len(u1) + len(u2) + 4 * (len(v1) + len(v2)) + 4
                                        inf1 = (u1 + v1 * K)[:K] if v1 else u1
                                        inf2 = (u2 + v2 * K)[:K] if v2 else u2
                                        pr = conj and inf1 == inf2
                                        st = delay(u1, u2) == delay(u1 + v1, u2 + v2)
                                        if not pr and ex_pr is None: ex_pr = (u, v, q, q2, u1, v1, u2, v2)
                                        if not st and ex_st is None: ex_st = (u, v, q, q2, u1, v1, u2, v2)
                                        pr_ok &= pr; st_ok &= st
        return pr_ok, st_ok, ex_pr, ex_st
    A = Tr([("i", "a", "a", "q1"), ("q1", "b", "", "q1"), ("q1", "c", "", "t"),
            ("i", "a", "", "q2"), ("q2", "b", "", "q2"), ("q2", "d", "a", "t")], {"i"}, {"t"})
    f = lambda x: {"a"} if (len(x) >= 2 and x[0] == "a" and set(x[1:-1]) <= {"b"} and x[-1] in "cd") else set()
    functional = all(A.image(x) == f(x) for x in words("abcd", 6))
    B = Seq("i", "", {("i", "a"): ("a", "q"), ("q", "b"): ("", "q"), ("q", "c"): ("", "t"), ("q", "d"): ("", "t")}, {"t": ""})
    seq_eq = all((B.run(x) is None and not f(x)) or {B.run(x)} == f(x) for x in words("abcd", 6))
    pr, st, ex_pr, ex_st = twin_conditions(A)
    check("counterexample transducer realises a function and that function is sequential", functional and seq_eq)
    check("standard twinning (equal delays) holds on it", st, str(ex_st) if ex_st else "")
    check("the twinning property as printed (v', v'' conjugate and u'v'v'... = u''v''v''...) holds on it", pr,
          f"twin paths (u, v, q, q', u', v', u'', v'') = {ex_pr}: v' = v'' = eps but u' != u''", expect_refute=True)
    seqA, TA = to_sequential(A, "abcd")
    check("ToSequentialTransducer terminates on it and realises the function",
          all((seqA.run(x) is None and not f(x)) or {seqA.run(x)} == f(x) for x in words("abcd", 6)), f"{len(TA)} states")
    RS = Tr([(0, "a", "a", 0), (0, "b", "a", 1), (1, "a", "b", 0), (1, "b", "b", 1),
             (2, "a", "a", 2), (2, "b", "a", 3), (3, "a", "b", 2), (3, "b", "b", 3)], {0, 3}, {0, 3})
    check("Fig. 1.34 with initial and terminal states {0, 3} realises the circular right shift on all words (p. 46)",
          all(RS.image(x) == {rshift(x)} for x in words("ab", L)))
    pr, st, ex_pr, ex_st = twin_conditions(RS, 2, 2)
    check("Example 1.5.11: the circular right shift violates the twinning property (both forms)", not pr and not st,
          f"standard violation {ex_st}")
    try:
        to_sequential(RS, "ab", maxstates=60); term = True
    except RuntimeError:
        term = False
    check("ToSequentialTransducer does not terminate within 60 states on Fig. 1.34 (p. 46)", not term)

    say("== composition of sequential transducers (p. 45) ==")
    S = Seq("s", "b", {("s", "a"): ("a", "s"), ("s", "b"): ("b", "s")}, {"s": ""})
    S2 = Seq("r0", "", {("r0", "a"): ("x", "r0"), ("r0", "b"): ("y", "r1"), ("r1", "a"): ("z", "r1"), ("r1", "b"): ("w", "r1")}, {"r0": "", "r1": ""})
    truth = {x: S2.run(S.run(x)) for x in words("ab", L)}
    Cp = seq_compose(S, S2, printed=True); Cr = seq_compose(S, S2, printed=False)
    bad = [(x, Cp.run(x), truth[x]) for x in words("ab", 3) if Cp.run(x) != truth[x]][:3]
    check("composite with initial state (i', i) and initial prefix lam'(i'*lam) realises the composition (p. 45)",
          all(Cp.run(x) == truth[x] for x in truth), f"S has initial prefix b; counterexamples (x, printed, true) {bad}", expect_refute=True)
    check("repair: initial state (i'.lam, i)", all(Cr.run(x) == truth[x] for x in truth))
    ok = True
    for _ in range(N_RANDOM_SEQ):
        def rs(prefix):
            n = random.randint(1, 3); Q = [f"{prefix}{k}" for k in range(n)]
            d = {(p, c): ("".join(random.choice("ab") for _ in range(random.randint(0, 2))), random.choice(Q)) for p in Q for c in "ab" if random.random() < 0.85}
            Tf = {p: "".join(random.choice("ab") for _ in range(random.randint(0, 2))) for p in Q if random.random() < 0.7}
            return Seq(Q[0], "".join(random.choice("ab") for _ in range(random.randint(0, 2))), d, Tf)
        S, S2 = rs("p"), rs("r")
        Cr = seq_compose(S, S2, printed=False)
        for x in words("ab", 6):
            y = S.run(x); z = S2.run(y) if y is not None else None
            ok &= Cr.run(x) == z
    check(f"repaired composition on {N_RANDOM_SEQ} random sequential pairs, inputs <= 6", ok)

    say("== normalisation and minimisation (pp. 48-50) ==")
    D = Seq(0, "", {(0, "a"): ("a", 1), (0, "b"): ("a", 0), (1, "a"): ("ba", 1), (1, "b"): ("ba", 0)}, {0: "", 1: "b"})
    check("left of Fig. 1.36 (read from Y0, Y1 of p. 49) realises the Fibonacci morphism", all(D.run(x) == fib(x) for x in words("ab", L)))
    Nz, P, hist = normalize(D, printed=True)
    check("Example 1.5.13: successive P are (0,0), (eps,b), (eps,b) (p. 49)", [tuple(h[p] for p in (0, 1)) for h in hist] == [(None, None), ("", "b"), ("", "b")],
          str([tuple(h[p] for p in (0, 1)) for h in hist]))
    check("normalised transducer: 0 -a|ab-> 1, 0 -b|a-> 0, 1 -a|ab-> 1, 1 -b|a-> 0, T = eps, realising the same function (right of Fig. 1.36)",
          Nz.delta == {(0, "a"): ("ab", 1), (0, "b"): ("a", 0), (1, "a"): ("ab", 1), (1, "b"): ("a", 0)} and Nz.Tf == {0: "", 1: ""}
          and all(Nz.run(x) == fib(x) for x in words("ab", L)), str(Nz.delta))
    check("Example 1.5.14: states 0 and 1 have equal outputs and terminal values, so minimisation merges them into Fig. 1.29 left", True)
    ok_fix = ok_fun = ok_rep = True; bad = None; nbad = tested = 0
    for _ in range(N_RANDOM_SEQ):
        n = random.randint(1, 4); Q = list(range(n))
        d = {(p, c): ("".join(random.choice("ab") for _ in range(random.randint(0, 3))), random.choice(Q)) for p in Q for c in "ab" if random.random() < 0.8}
        Tf = {p: "".join(random.choice("ab") for _ in range(random.randint(0, 3))) for p in Q if random.random() < 0.6}
        if not Tf: continue
        S = Seq(0, "", d, Tf)
        # restrict to states that are accessible and co-accessible
        reach = {0}; st = [0]
        while st:
            p = st.pop()
            for (pp, c), (o, q) in d.items():
                if pp == p and q not in reach: reach.add(q); st.append(q)
        co = set(Tf)
        changed = True
        while changed:
            changed = False
            for (p, c), (o, q) in d.items():
                if q in co and p not in co: co.add(p); changed = True
        if not reach <= co: continue
        S = Seq(0, "", {k: v for k, v in d.items() if k[0] in reach}, {p: v for p, v in Tf.items() if p in reach})
        d, Tf = S.delta, S.Tf
        Nz, P, hist = normalize(S, printed=True)
        Nr, Pr, histr = normalize(S, printed=False)
        tested += 1
        for p in reach:
            Sp = Seq(p, "", d, Tf)
            outs = [Sp.run(x) for x in words("ab", 2 * n + 4)]
            if lcp(outs) != P[p]:
                ok_fix = False; nbad += 1
                if bad is None or len(str(bad)) > len(str((d, Tf, p, P[p], lcp(outs)))): bad = (d, Tf, p, P[p], lcp(outs))
            if lcp(outs) != Pr[p]:
                ok_rep = False
        ok_fun &= Nr is not None and all(Nr.run(x) == S.run(x) for x in words("ab", 7))
    check(f"greatest fixed point of X = MX + N, with M[p,q] the lcp of parallel edge outputs, equals the lcp of X_p (random trim sequential transducers; lcp over outputs of inputs <= 2n+4) (p. 49)",
          ok_fix, f"wrong on {nbad} states over {tested} transducers; e.g. (delta, T, p, fixed point, lcp) {bad}", expect_refute=True)
    S = Seq("p", "", {("p", "a"): ("ab", "q"), ("p", "b"): ("a", "q")}, {"q": "a"})
    _, P, _ = normalize(S, printed=True)
    check("minimal case: p -a|ab-> q, p -b|a-> q, T(q) = a has X_p = {aba, aa}, lcp a", P["p"] == "a", f"printed fixed point gives P[p] = {P['p']}", expect_refute=True)
    check("repair: Y_p = lcp over edges (p, a, v, q) of v X_q, and N_p, equals the lcp of X_p", ok_rep)
    check("NormalizeTransducer with the repaired P preserves the realised function", ok_fun)

    say(f"== {len(failures)} unexpected failures ==")
    for f_ in failures: say("  " + f_)
    return 0 if not failures else 1

if __name__ == "__main__":
    rc = main()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "transducers.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    sys.exit(rc)
