"""Finite checks for appcw ch. 1, secs. 1.3-1.4 and 1.7.1 (automata, minimisation, Thompson's
construction, shuffle and Gilbreath's formula, counting) and Problems 1.3.1, 1.8.5.
Bounds are fixed below before running. Output: automata.out. Exit 0 iff no unexpected failure.
"""
import itertools, math, os, random, sys
from collections import deque

random.seed(20261207)
N_RANDOM_DFA = 3000        # random complete DFAs, 1..7 states, 2 letters
N_RANDOM_ACYCLIC = 1500    # random finite languages for AcyclicMinimization
N_RANDOM_EXPR = 3000       # random regular expressions for Thompson's construction
LEN = 9                    # language comparisons on all words up to this length
out, failures = [], []

def say(s):
    out.append(s); print(s)

def check(name, ok, detail="", expect_refute=False):
    tag = "PASS" if ok else ("REFUTED" if expect_refute else "FAIL")
    say(f"{tag} {name}" + (f": {detail}" if detail else ""))
    if not ok and not expect_refute:
        failures.append(name)
    if ok and expect_refute:
        failures.append(name + " (expected a counterexample)")

def words(alpha, n):
    for k in range(n + 1):
        for t in itertools.product(alpha, repeat=k):
            yield "".join(t)

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# ---------- NFA with epsilon (literal) ----------
class NFA:
    def __init__(self):
        self.E = []; self.I = set(); self.T = set(); self.Q = set()
    def add(self, p, a, q):
        self.E.append((p, a, q)); self.Q |= {p, q}
    def closure(self, S):
        S = set(S); st = list(S)
        while st:
            p = st.pop()
            for (x, a, q) in self.E:
                if x == p and a == "" and q not in S:
                    S.add(q); st.append(q)
        return frozenset(S)
    def nxt(self, S, a):  # Next(S, a) of p. 22
        return self.closure({q for (p, b, q) in self.E if p in S and b == a})
    def accepts(self, w):
        S = self.closure(self.I)
        for c in w:
            S = self.nxt(S, c)
        return bool(S & self.T)

def lang(acc, alpha, n=LEN):
    return {w for w in words(alpha, n) if acc(w)}

def nfa_to_dfa(A, alpha):  # NFAtoDFA + Explore of pp. 23-24 (depth-first)
    I = A.closure(A.I); T = {I}; delta = {}
    def explore(S):
        for c in alpha:
            U = A.nxt(S, c)
            delta[(S, c)] = U
            if U and U not in T:
                T.add(U); explore(U)
    explore(I)
    term = {U for U in T if U & A.T}
    return T, I, term, delta

def dfa_accepts(delta, i, term, w):
    s = i
    for c in w:
        s = delta.get((s, c))
        if not s:
            return False
    return s in term

# ---------- minimisation ----------
def nerode_classes(Q, alpha, delta, term):
    """oracle (table filling, independent of Moore): p ~ q iff no word leads exactly one of them
    to a terminal state; missing transitions go to an implicit non-terminal sink."""
    SINK = ("sink",)
    QQ = list(Q) + [SINK]
    step = lambda p, c: SINK if p == SINK else delta.get((p, c), SINK)
    isT = lambda p: p != SINK and p in term
    dist = set()
    pairs = [(p, q) for p in QQ for q in QQ]
    for (p, q) in pairs:
        if isT(p) != isT(q): dist.add((p, q))
    changed = True
    while changed:
        changed = False
        for (p, q) in pairs:
            if (p, q) not in dist and any((step(p, c), step(q, c)) in dist for c in alpha):
                dist.add((p, q)); changed = True
    rep = {}
    for p in Q:
        rep[p] = min((repr(q) for q in Q if (p, q) not in dist))
    return rep

def partition_of(Q, key):
    blocks = {}
    for p in Q:
        blocks.setdefault(key[p], set()).add(p)
    return sorted(sorted(b) for b in blocks.values())

def moore(Q, alpha, delta, term):  # MooreMinimization + Refine, p. 28
    f = {p: int(p in term) for p in Q}; rounds = 0
    while True:
        e = f; rounds += 1
        g = dict(e)
        for a in alpha:  # e <- Intersection(e, a^{-1} e)
            g = {p: (g[p], e.get(delta.get((p, a)), None) if delta.get((p, a)) is not None else None) for p in Q}
        # renumber
        keys = {}
        f = {p: keys.setdefault(g[p], len(keys)) for p in Q}
        if len(set(f.values())) == len(set(e.values())):
            return e, rounds

def hopcroft(Q, alpha, delta, term):  # HopcroftMinimization + Update, pp. 29-30 (complete DFA)
    T = frozenset(p for p in Q if p in term); Tc = frozenset(Q) - T
    e = [B for B in (T, Tc) if B]
    S = []
    if len(e) == 2:
        C = min(T, Tc, key=len)
        S = [(C, a) for a in alpha]
    steps = 0
    while S:
        P, a = S.pop(0)  # First(S), removed (the printed line 6 does not say "remove"; see LOG)
        steps += 1
        pre = frozenset(q for q in Q if delta[(q, a)] in P)
        for B in list(e):
            B1 = B & pre; B2 = B - B1
            if B1 and B2:
                e.remove(B); e += [B1, B2]
                C = min(B1, B2, key=len)
                for b in alpha:
                    if (B, b) in S:
                        k = S.index((B, b)); S[k:k + 1] = [(B1, b), (B2, b)]
                    else:
                        S.append((C, b))
    return sorted(sorted(B) for B in e)

def random_complete_dfa(n, alpha="ab"):
    Q = list(range(n)); delta = {(p, a): random.randrange(n) for p in Q for a in alpha}
    term = {p for p in Q if random.random() < 0.5}
    return Q, delta, term

def acyclic_minimization(Q, alpha, delta, term, k0=1):  # AcyclicMinimization, p. 33
    h = {}
    def height(p):
        if p in h: return h[p]
        outs = [delta[(p, a)] for a in alpha if (p, a) in delta]
        h[p] = 0 if not outs else 1 + max(height(q) for q in outs)
        return h[p]
    for p in Q: height(p)
    H = max(h.values()); nu = {}
    for p in Q:
        if h[p] == 0: nu[p] = 0
    k = k0  # the printed line 5 sets k <- 0, although class 0 is already used for height 0
    for hh in range(1, H + 1):
        Qh = [p for p in Q if h[p] == hh]
        sig = {p: (int(p in term),) + tuple(x for a in alpha if (p, a) in delta for x in (a, nu[delta[(p, a)]])) for p in Qh}
        P = sorted(Qh, key=lambda p: sig[p])
        p = P[0]; nu[p] = k; k += 1
        for q in P[1:]:
            if sig[q] == sig[p]:
                nu[q] = nu[p]
            else:
                nu[q] = k; k, p = k + 1, q
    return nu

def trie_dfa(X, alpha):
    delta = {}; term = set(); Q = {""}
    for w in X:
        for i in range(len(w)):
            delta[(w[:i], w[i])] = w[:i + 1]; Q.add(w[:i + 1])
        term.add(w)
    return sorted(Q), delta, term

# ---------- Thompson's construction, p. 36-38 ----------
class Thompson:
    def __init__(self):
        self.n = 0; self.E = []
    def new(self):
        self.n += 1; return self.n - 1
    def letter(self, a):
        i, t = self.new(), self.new(); self.E.append((i, a, t)); return (i, t)
    def union(self, A, B):
        i, t = self.new(), self.new()
        self.E += [(i, "", A[0]), (i, "", B[0]), (A[1], "", t), (B[1], "", t)]
        return (i, t)
    def product(self, A, B):  # Merge(TerminalA, InitialB)
        self.E = [(A[1] if p == B[0] else p, a, A[1] if q == B[0] else q) for (p, a, q) in self.E]
        self.merged = getattr(self, "merged", 0) + 1
        return (A[0], B[1])
    def star(self, A, printed=False):
        i, t = self.new(), self.new()
        self.E += [(i, "", A[0]), (i, "", t)]
        if printed:
            # lines 4-5 both assign Next1(TerminalA); the second overwrites the first
            self.E.append((A[1], "", t))
        else:
            self.E += [(A[1], "", A[0]), (A[1], "", t)]
        return (i, t)

def build(e, T, printed_star=False):
    op = e[0]
    if op == "sym": return T.letter(e[1])
    if op == "+": return T.union(build(e[1], T, printed_star), build(e[2], T, printed_star))
    if op == ".": return T.product(build(e[1], T, printed_star), build(e[2], T, printed_star))
    if op == "*": return T.star(build(e[1], T, printed_star), printed_star)

def n_rec(e):
    op = e[0]
    if op == "sym": return 2
    if op == "+": return n_rec(e[1]) + n_rec(e[2]) + 2
    if op == ".": return n_rec(e[1]) + n_rec(e[2]) - 1
    return n_rec(e[1]) + 2

def size(e):  # |e| discarding parentheses: symbols, +, *, and (implicit) concatenation not counted
    op = e[0]
    if op == "sym": return 1
    if op == "+": return size(e[1]) + size(e[2]) + 1
    if op == ".": return size(e[1]) + size(e[2])
    return size(e[1]) + 1

def matches(e, w):  # independent regex semantics by dynamic programming
    from functools import lru_cache
    @lru_cache(None)
    def m(e, w):
        op = e[0]
        if op == "sym": return w == e[1]
        if op == "+": return m(e[1], w) or m(e[2], w)
        if op == ".": return any(m(e[1], w[:k]) and m(e[2], w[k:]) for k in range(len(w) + 1))
        if w == "": return True
        return any(m(e[1], w[:k]) and m(e, w[k:]) for k in range(1, len(w) + 1))
    return m(e, w)

def rand_expr(d):
    if d == 0 or random.random() < 0.3:
        return ("sym", random.choice(["a", "b", ""]))
    op = random.choice(["+", ".", "*"])
    if op == "*": return ("*", rand_expr(d - 1))
    return (op, rand_expr(d - 1), rand_expr(d - 1))

def thompson_nfa(e, printed_star=False):
    T = Thompson(); i, t = build(e, T, printed_star)
    A = NFA(); A.I = {i}; A.T = {t}
    for (p, a, q) in T.E: A.add(p, a, q)
    A.Q |= {i, t}
    return A, T

def shuffle_true(u, v):
    if not u: return {v}
    if not v: return {u}
    return {x + u[-1] for x in shuffle_true(u[:-1], v)} | {x + v[-1] for x in shuffle_true(u, v[:-1])}

def shuffle_printed(u, v):  # p. 24 as printed
    if not u: return {v}
    if not v: return {u}
    a, b = u[-1], v[-1]
    if a == b:
        return {x + a for x in shuffle_printed(u[:-1], v[:-1])}
    return {x + b for x in shuffle_printed(u, v[:-1])} | {x + a for x in shuffle_printed(u[:-1], v)}

def main():
    say("== sec 1.3 ==")
    gm = lambda w: "aa" not in w
    counts = [sum(1 for t in itertools.product("ab", repeat=n) if gm("".join(t))) for n in range(13)]
    check("Golden mean automaton recognises F_n words of length n (p. 21)", counts == [fib(n) for n in range(13)],
          f"counts {counts[:8]}..., F_n {[fib(n) for n in range(8)]}..., F_(n+2) {[fib(n + 2) for n in range(8)]}...", expect_refute=True)
    check("repair: the count is F_(n+2), n <= 12 (as Example 1.7.1 states, p. 67)", counts == [fib(n + 2) for n in range(13)])
    # Example 1.3.7
    A = NFA(); A.add(1, "b", 1); A.add(1, "b", 2); A.add(2, "a", 1); A.I = {1, 2}; A.T = {1}
    T, I, term, delta = nfa_to_dfa(A, "ab")
    check("Example 1.3.7: NFAtoDFA gives T = {{1,2},{1}} recognising the golden mean set (p. 24)",
          T == {frozenset({1, 2}), frozenset({1})} and lang(lambda w: dfa_accepts(delta, I, term, w), "ab") == lang(gm, "ab"))
    # Example 1.3.8
    A = NFA(); A.add(1, "a", 1); A.add(1, "", 2); A.add(2, "b", 2); A.I = {1}; A.T = {2}
    T, I, term, delta = nfa_to_dfa(A, "ab")
    check("Example 1.3.8: Closure(Initial) = {1,2}; two-state DFA for a*b* (p. 24)",
          I == frozenset({1, 2}) and len(T) == 2 and lang(lambda w: dfa_accepts(delta, I, term, w), "ab") == lang(lambda w: "ba" not in w, "ab"))
    # shuffle
    cex = [(u, v) for u in words("ab", 3) for v in words("ab", 3) if shuffle_printed(u, v) != shuffle_true(u, v)]
    check("shuffle recursion as printed, case a = b: ua sh vb = (u sh v)a (p. 24)", not cex,
          f"{len(cex)} of 225 pairs disagree, e.g. a sh ba: printed {sorted(shuffle_printed('a', 'ba'))}, true {sorted(shuffle_true('a', 'ba'))}", expect_refute=True)
    # Gilbreath (1.3.1)
    NB = 12
    Fab = {w for w in words("ab", NB) if all(w[i] != w[i + 1] for i in range(len(w) - 1))}
    lhs = set()
    for u in Fab:
        for v in Fab:
            if len(u) + len(v) <= NB:
                lhs |= shuffle_true(u, v)
    blocks = [""]
    for _ in range((NB + 2) // 2 + 1):
        blocks = blocks + [x + y for x in blocks for y in ("ab", "ba") if len(x) + 2 <= NB + 4]
        blocks = list(set(blocks))
    rhs = {x[i:j] for x in blocks for i in range(len(x) + 1) for j in range(i, len(x) + 1) if j - i <= NB}
    check(f"Gilbreath formula (1.3.1) F((ab)*) sh F((ab)*) = F((ab+ba)*) on all words of length <= {NB} (p. 25)", lhs == rhs,
          f"|lhs|={len(lhs)}, |rhs|={len(rhs)}")
    # Example 1.3.10
    sizes = []
    for n in range(0, 7):
        A = NFA(); A.add(0, "a", 0); A.add(0, "b", 0); A.add(0, "a", 1)
        for k in range(1, n + 1):
            A.add(k, "a", k + 1); A.add(k, "b", k + 1)
        A.I = {0}; A.T = {n + 1}
        T, I, term, delta = nfa_to_dfa(A, "ab")
        Q = sorted(T, key=sorted)
        cls = nerode_classes(Q, "ab", delta, term)
        sizes.append(len(set(cls.values())))
    check("Example 1.3.10: minimal automaton of A*aA^n has 2^(n+1) states, n <= 6 (p. 27)", sizes == [2 ** (n + 1) for n in range(7)], str(sizes))
    # Example 1.3.11
    def in_S(w):
        ok = [True] + [False] * len(w)
        for i in range(1, len(w) + 1):
            ok[i] = any(ok[i - len(f)] and w[i - len(f):i] == f for f in ("a", "bc", "ab", "c") if len(f) <= i)
        return ok[len(w)]
    A = NFA(); A.add(1, "a", 1); A.add(1, "c", 1); A.add(1, "b", 2); A.add(2, "c", 1); A.add(1, "a", 3); A.add(3, "b", 1)
    A.I = {1}; A.T = {1}
    T, I, term, delta = nfa_to_dfa(A, "abc")
    cls = nerode_classes(sorted(T, key=sorted), "abc", delta, term)
    check("Example 1.3.11: (a+bc+ab+c)* has a 3-state minimal automaton; determinisation gives 4 states (pp. 28-29)",
          len(set(cls.values())) == 3 and len(T) == 4 and lang(lambda w: dfa_accepts(delta, I, term, w), "abc", 7) == lang(in_S, "abc", 7),
          f"determinised {len(T)}, minimal {len(set(cls.values()))}")
    # Moore and Hopcroft against the Nerode oracle
    ok_m = ok_h = ok_r = True; bad = None; maxr = 0
    for _ in range(N_RANDOM_DFA):
        n = random.randint(1, 7)
        Q, delta, term = random_complete_dfa(n)
        key = nerode_classes(Q, "ab", delta, term)
        truth = partition_of(Q, key)
        e, rounds = moore(Q, "ab", delta, term)
        ok_m &= partition_of(Q, e) == truth
        ok_r &= rounds <= n + 1
        maxr = max(maxr, rounds - 1)
        if hopcroft(Q, "ab", delta, term) != truth:
            ok_h = False; bad = (Q, delta, term)
    check(f"Moore's algorithm returns the Nerode partition ({N_RANDOM_DFA} random complete DFAs, <= 7 states) (p. 28)", ok_m)
    check("Moore's loop refines at most n times (p. 28)", ok_r, f"max refining rounds observed {maxr}")
    check("Hopcroft's algorithm (with (P,a) removed from S when taken) returns the Nerode partition (pp. 29-30)", ok_h, str(bad) if bad else "")
    # AcyclicMinimization
    ok = True; bad = None
    for _ in range(N_RANDOM_ACYCLIC):
        X = {"".join(random.choice("ab") for _ in range(random.randint(0, 6))) for _ in range(random.randint(1, 8))}
        Q, delta, term = trie_dfa(X, "ab")
        nu = acyclic_minimization(Q, "ab", delta, term)
        key = nerode_classes(Q, "ab", delta, term)
        if partition_of(Q, nu) != partition_of(Q, key):
            ok = False; bad = X; break
    check(f"AcyclicMinimization returns the Nerode partition on tries of {N_RANDOM_ACYCLIC} random finite sets (p. 33)", ok, str(bad) if bad else "")
    X = {"a", "ab"}
    Q, delta, term = trie_dfa(X, "ab")
    nu0 = acyclic_minimization(Q, "ab", delta, term, k0=0)
    check("AcyclicMinimization with line 5 as printed (k <- 0) returns the Nerode partition (p. 33)",
          partition_of(Q, nu0) == partition_of(Q, nerode_classes(Q, "ab", delta, term)),
          f"X = {{a, ab}}: classes {partition_of(Q, nu0)}, Nerode {partition_of(Q, nerode_classes(Q, 'ab', delta, term))}", expect_refute=True)

    say("== sec 1.4 Thompson ==")
    e = (".", (".", (".", ("*", ("+", ("sym", "a"), ("sym", "b"))), ("sym", "b")), ("+", ("sym", "a"), ("sym", ""))), ("*", ("+", ("sym", "a"), ("sym", "b"))))
    A, T = thompson_nfa(e)
    nst = len({x for (p, a, q) in T.E for x in (p, q)})
    check("Figure 1.26: (a+b)*b(a+1)(a+b)* gives 21 states and 27 edges (p. 38)", (nst, len(T.E)) == (21, 27), f"{nst} states, {len(T.E)} edges")
    ok_n = ok_b = ok_l = ok_deg = True; badl = None
    for _ in range(N_RANDOM_EXPR):
        e = rand_expr(4)
        A, T = thompson_nfa(e)
        nst = len({x for (p, a, q) in T.E for x in (p, q)})
        ok_n &= nst == n_rec(e)
        ok_b &= nst <= 2 * size(e) and len(T.E) <= 2 * nst
        outdeg = {}
        for (p, a, q) in T.E: outdeg.setdefault(p, []).append(a)
        ok_deg &= all(len(v) <= 2 and (len(v) < 2 or all(x == "" for x in v)) for v in outdeg.values())
        if lang(A.accepts, "ab", 6) != lang(lambda w: matches(e, w), "ab", 6):
            ok_l = False; badl = e
    check(f"state counts follow n(a)=n(eps)=2, n(e+f)=n(e)+n(f)+2, n(ef)=n(e)+n(f)-1, n(e*)=n(e)+2 ({N_RANDOM_EXPR} random expressions) (p. 38)", ok_n)
    check("n(e) <= 2|e| and edges <= 2 * states (p. 38)", ok_b)
    check("out-degree <= 2, and two out-edges are both epsilon (p. 37)", ok_deg)
    check("Thompson automata (star repaired) recognise W(e) on words <= 6", ok_l, str(badl) if badl else "")
    A, T = thompson_nfa(("*", ("sym", "a")), printed_star=True)
    check("AutomatonStar as printed (Next1(TerminalA) assigned twice) recognises W(e)* (p. 38)",
          lang(A.accepts, "ab", 5) == lang(lambda w: set(w) <= {"a"}, "ab", 5),
          f"for e = a it recognises {sorted(lang(A.accepts, 'ab', 5))}", expect_refute=True)

    say("== sec 1.7.1 and Problem 1.8.5 ==")
    S = set(); prev = None
    for _ in range(12):  # least solution of the printed equation S = S(b+ab) + eps, iterated, words <= 9
        S = {""} | {x + y for x in S for y in ("b", "ab") if len(x + y) <= 9}
    target = lang(gm, "ab")
    check("Example 1.7.1: S = S(b+ab) + eps describes the words without aa (p. 67)", S == target,
          f"least solution misses e.g. {sorted(target - S, key=lambda w: (len(w), w))[:4]}", expect_refute=True)
    S = set()
    for _ in range(12):
        S = {"", "a"} | {x + y for x in S for y in ("b", "ba") if len(x + y) <= 9}
    check("repair: S = S(b+ba) + a + eps (derived from the printed S1, S2 equations)", S == target)
    ok = True
    for n in range(1, 6):
        num = [1] + [0] * (n - 1) + [-1]  # 1 - z^n
        den = [1, -2] + [0] * (n - 1) + [1]  # 1 - 2z + z^(n+1)
        coef = []
        for k in range(15):
            c = (num[k] if k < len(num) else 0) - sum(den[j] * coef[k - j] for j in range(1, min(k, len(den) - 1) + 1))
            coef.append(c)
        cnt = [sum(1 for t in itertools.product("ab", repeat=k) if "a" * n not in "".join(t)) for k in range(15)]
        ok &= coef == cnt
    check("Problem 1.8.5 u_F(z) = (1-z^n)/(1-2z+z^(n+1)) for words without a^n, n <= 5, lengths <= 14 (p. 95)", ok)

    say("== Problem 1.3.1 Viterbi ==")
    ok = True
    for _ in range(400):
        n = random.randint(1, 4)
        E = [(p, a, q) for p in range(n) for a in "ab" for q in range(n) if random.random() < 0.35]
        Tm = {q for q in range(n) if random.random() < 0.5} or {0}
        w = "".join(random.choice("ab") for _ in range(random.randint(1, 7)))
        INF = 10 ** 9
        d = {(p, -1): (0 if p == 0 else INF) for p in range(n)}
        for i in range(len(w)):
            for p in range(n): d[(p, i)] = INF
            for (p, a, q) in E:  # printed lines 2-4
                c = 0 if a == w[i] else 1
                if d[(p, i - 1)] + c < d[(q, i)]:
                    d[(q, i)] = d[(p, i - 1)] + c
        got = min(d[(t, len(w) - 1)] for t in Tm)
        best = INF
        for t in itertools.product("ab", repeat=len(w)):
            S = {0}
            for c in t:
                S = {q for (p, a, q) in E if p in S and a == c}
            if S & Tm:
                best = min(best, sum(x != y for x, y in zip(t, w)))
        ok &= got == best
    check("Problem 1.3.1 Viterbi, read with d(p,i) for words of length i+1 and d(p,-1) = [p initial], returns the minimal Hamming distance (pp. 92-93)", ok)

    say(f"== {len(failures)} unexpected failures ==")
    for f in failures: say("  " + f)
    return 0 if not failures else 1

if __name__ == "__main__":
    rc = main()
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "automata.out"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    sys.exit(rc)
