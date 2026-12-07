"""S4: Sturmian morphisms, presentation, conjugates, free-group automorphisms, Sturm numbers (frozen rule S4)."""
import itertools, functools
from fractions import Fraction as Fr
from sturm import *
from s2_slopes import SLOPES

fails, cnt = [], {}
def note(k, ok, info=""):
    cnt[k] = cnt.get(k, 0) + 1
    if not ok:
        fails.append((k, info))

def is_proper_prefix(u, v):
    return len(u) < len(v) and v.startswith(u)
def is_proper_suffix(u, v):
    return len(u) < len(v) and v.endswith(u)

def alg(f):
    """Prop 2.3.10 as printed (render p. 78-79). Returns (verdict, h) where h is a decomposition word."""
    g = list(f)
    h = []   # list of generator names, leftmost first: h = h[0] o h[1] o ...
    while (is_proper_prefix(g[0], g[1]) or is_proper_suffix(g[0], g[1]) or
           is_proper_prefix(g[1], g[0]) or is_proper_suffix(g[1], g[0])):
        if g[1].startswith(g[0]) and len(g[1]) > len(g[0]):
            g[1] = g[1][len(g[0]):]; h = ["phi", "E"] + h
        elif g[1].endswith(g[0]) and len(g[1]) > len(g[0]):
            g[1] = g[1][:-len(g[0])]; h = ["phit", "E"] + h
        elif g[0].startswith(g[1]) and len(g[0]) > len(g[1]):
            g[0] = g[0][len(g[1]):]; h = ["E", "phi"] + h
        else:
            g[0] = g[0][:-len(g[1])]; h = ["E", "phit"] + h
    if tuple(g) == E:
        h = ["E"] + h
    return tuple(g) in (ID, E), h

GEN = {"E": E, "phi": PHI, "phit": PHIT, "G": G, "Gt": GT}
def compose(names):
    m = ID
    for nm in names:
        m = comp(m, GEN[nm])
    return m

# test words: prefixes of characteristic words, several slopes, plus shifted Sturmian words
TESTS = []
for name, a in SLOPES.items():
    TESTS.append(characteristic(a, 1500))
    TESTS.append(lower(a, Fr(1, 3), 1500))
def w_mr(m, r):
    # render of p. 94: w_{m,r} = 0^{m-1} 1 (0^{m+1} 1)^{r+1} 0^m 1 (0^{m+1} 1)^r 0^m 1
    return "0" * (m - 1) + "1" + ("0" * (m + 1) + "1") * (r + 1) + "0" * m + "1" + ("0" * (m + 1) + "1") * r + "0" * m + "1"
note("Problem 2.3.1 w_{1,1} = 10^2 10^2 1 0 1 0^2 1 0 1, length 14", w_mr(1, 1) == "10010010100101", w_mr(1, 1))

def stallings_basis(u, v):
    """Do positive words u, v generate the free group F(0,1)? Stallings folding of the bouquet."""
    # graph: vertex 0 base; petals for u and v; edges labelled with letters, directed
    edges = set()
    nv = [1]
    def petal(w):
        prev = 0
        for i, c in enumerate(w):
            nxt = 0 if i == len(w) - 1 else nv[0]
            if i != len(w) - 1:
                nv[0] += 1
            edges.add((prev, c, nxt))
            prev = nxt
    petal(u); petal(v)
    parent = list(range(nv[0]))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    changed = True
    E_ = set(edges)
    while changed:
        changed = False
        E_ = {(find(a), c, find(b)) for a, c, b in E_}
        out, inn = {}, {}
        for a, c, b in E_:
            if (a, c) in out and find(out[(a, c)]) != find(b):
                parent[find(b)] = find(out[(a, c)]); changed = True; break
            out[(a, c)] = b
            if (b, c) in inn and find(inn[(b, c)]) != find(a):
                parent[find(a)] = find(inn[(b, c)]); changed = True; break
            inn[(b, c)] = a
    E_ = {(find(a), c, find(b)) for a, c, b in E_}
    verts = {find(x) for x in range(nv[0])}
    return len(verts) == 1 and E_ == {(find(0), "0", find(0)), (find(0), "1", find(0))}

def all_morphisms(maxlen):
    for L in range(2, maxlen + 1):
        for l0 in range(1, L):
            for x in words(l0):
                for y in words(L - l0):
                    yield (x, y)

nst = 0
std_morph = set()
for f in all_morphisms(12):
    v, hdec = alg(f)
    # decomposition reproduces f
    if v:
        nst += 1
        note("Prop 2.3.10 output h is a decomposition of f", compose(hdec) == f, (f, hdec))
        imgs_bal = all(balanced_fast(apply(f, t)[:400]) for t in TESTS)
        note("Prop 2.3.10 Sturmian verdict => images of Sturmian prefixes balanced", imgs_bal, f)
        if not any(n == "phit" for n in hdec):
            std_morph.add(f)
    else:
        aper = apply(f, "01") != apply(f, "10")
        witness = (not aper) or any(not balanced_fast(apply(f, t)[:400]) for t in TESTS)
        note("Prop 2.3.10 non-Sturmian verdict has an unbalanced image or f(01)=f(10) (test)", witness, f)
    # Problem 2.3.1 criterion
    crit = apply(f, "01") != apply(f, "10") and balanced(apply(f, w_mr(1, 1)))
    note("Problem 2.3.1 f Sturmian iff acyclic and f(w_{1,1}) balanced", crit == v, f)
    # Thm 2.3.23: positive automorphism iff Sturmian
    note("Thm 2.3.23 positive automorphisms of F2 = Sturmian morphisms (Stallings)", stallings_basis(f[0], f[1]) == v, f)
    # Lemma 2.3.8
    if v and f not in (ID, E):
        note("Lemma 2.3.8 f(0), f(1) share first or last letter", f[0][0] == f[1][0] or f[0][-1] == f[1][-1], f)
print("Sturmian morphisms with ||f|| <= 12:", nst, flush=True)

# standard morphisms: generate from {E, phi} compositions, ||f|| <= 14
stdgen = {ID, E}
front = [ID, E]
while front:
    f = front.pop()
    for g in (E, PHI):
        k = comp(f, g)
        if len(k[0]) + len(k[1]) <= 14 and k not in stdgen:
            stdgen.add(k); front.append(k)
note("standard morphisms found by algorithm (||f||<=12) = <E,phi> (||f||<=12)", std_morph | {ID, E} == {f for f in stdgen if len(f[0]) + len(f[1]) <= 12}, len(std_morph))
# Prop 2.3.11 and Problem 2.3.3: standard iff {f(0), f(1)} unordered standard pair iff f(0), f(1), f(01) standard words
LIM = 30
pairs, fr = {("0", "1")}, [("0", "1")]
while fr:
    x, y = fr.pop()
    for nx, ny in ((x, x + y), (y + x, y)):
        if len(nx) + len(ny) <= LIM and (nx, ny) not in pairs:
            pairs.add((nx, ny)); fr.append((nx, ny))
stdw = {w for p in pairs for w in p}
for f in all_morphisms(12):
    isstd = f in stdgen
    note("Prop 2.3.11 standard iff unordered standard pair", isstd == ((f[0], f[1]) in pairs or (f[1], f[0]) in pairs), f)
    note("Problem 2.3.3 standard iff f(0), f(1), f(01) standard words", isstd == (f[0] in stdw and f[1] in stdw and (f[0] + f[1]) in stdw), f)
# Example 2.3.20 and Prop 2.3.21
def conj_family(f):
    w = f[0] + f[1]
    n = len(f[0])
    out = []
    for i in range(len(w)):
        r = w[i:] + w[:i]
        out.append((r[:n], r[n:]))
    return out
fam = conj_family(("01010", "01"))
note("Example 2.3.20 the seven f_i", fam == [("01010", "01"), ("10100", "10"), ("01001", "01"), ("10010", "10"), ("00101", "01"), ("01010", "10"), ("10101", "00")], fam)
note("Example 2.3.20 all but f6 Sturmian", [alg(g)[0] for g in fam] == [True] * 6 + [False])
def right_conj(f, g):
    # exists w with f(a) w = w g(a), a in {0,1}; |w| < ||f|| suffices to search? search |w| <= 2||f||
    for L in range(0, 2 * (len(f[0]) + len(f[1])) + 1):
        for w in ([""] if L == 0 else words(L)):
            if f[0] + w == w + g[0] and f[1] + w == w + g[1]:
                return True
    return False
for f in stdgen:
    if f in (ID, E) or len(f[0]) + len(f[1]) > 11:
        continue
    fam = conj_family(f)
    n = len(fam)
    for i, g in enumerate(fam):
        note("Prop 2.3.21 f_i Sturmian iff i <= ||f||-2", alg(g)[0] == (i <= n - 2), (f, i))
        if i <= n - 2:
            note("Prop 2.3.21 f |> f_i", right_conj(f, g), (f, i))
# Prop 2.3.22: for every Sturmian g (||g|| <= 10), exactly one standard f with f |> g, obtained by replacing phit by phi
for g in all_morphisms(10):
    v, hdec = alg(g)
    if not v:
        continue
    fstd = compose(["phi" if n == "phit" else n for n in hdec])
    cands = [f for f in stdgen if len(f[0]) == len(g[0]) and len(f[1]) == len(g[1]) and right_conj(f, g)]
    note("Prop 2.3.22 unique standard right conjugate = phit->phi", cands == [fstd], (g, cands, fstd))
# Prop 2.3.19: right conjugate standard morphisms are equal
sl = [f for f in stdgen if len(f[0]) + len(f[1]) <= 9]
for f in sl:
    for g in sl:
        if f != g and len(f[0]) == len(g[0]) and len(f[1]) == len(g[1]):
            note("Prop 2.3.19", not right_conj(f, g), (f, g))
print("conjugates done", flush=True)

# Thm 2.3.14 presentation: reduced words over {E, G, Gt} (no EE), length <= 9
GM = {"E": E, "G": G, "T": GT}
def mor(word):
    m = ID
    for c in word:
        m = comp(m, GM[c])
    return m
for L in range(1, 10):
    ws = ["".join(t) for t in itertools.product("EGT", repeat=L) if "EE" not in "".join(t)]
    classes = {}
    for w in ws:
        classes.setdefault(mor(w), []).append(w)
    # rewriting graph
    rules = [("GT", "TG"), ("TG", "GT")]
    for k in range(1, L):
        lhs, rhs = "GE" + "G" * k + "ET", "TE" + "T" * k + "EG"
        rules += [(lhs, rhs), (rhs, lhs)]
    comp_of = {}
    for w in ws:
        if w in comp_of:
            continue
        stack, seen = [w], {w}
        while stack:
            u = stack.pop()
            for l, r in rules:
                i = u.find(l)
                while i >= 0:
                    v = u[:i] + r + u[i + len(l):]
                    if v not in seen:
                        seen.add(v); stack.append(v)
                    i = u.find(l, i + 1)
        for u in seen:
            comp_of[u] = w
    for m, cl in classes.items():
        note("Thm 2.3.14 equivalent reduced words are congruent (length-preserving rewrites)", len({comp_of[w] for w in cl}) == 1, (L, cl[:4]))
    # and rewriting preserves the morphism (soundness of (2.3.2))
    for w in ws:
        note("Thm 2.3.14 congruent words are equivalent", mor(comp_of[w]) == mor(w), w)
    # Cor 2.3.15: words over {E, G} without EE: distinct words, distinct morphisms
    eg = ["".join(t) for t in itertools.product("EG", repeat=L) if "EE" not in "".join(t)]
    note("Cor 2.3.15 only E^2 = Id among {E, G}", len({mor(w) for w in eg}) == len(eg), L)
print("presentation done", flush=True)

# Sturm numbers, Thm 2.3.25, 2.3.26, Problem 2.3.4
def is_sturm_def(pre, per):
    """pre, per: continued fraction [0; pre..., overline(per)] with pre[0] = 0 omitted; decide the definition.
    Try every way of writing the expansion in the shapes (i) [0;1,a0,overline(a1..ak)], ak >= a0,
    (ii) [0;1+a0, overline(a1..ak)], ak >= a0 >= 1, using equal-valued rewritings (unrolling the period)."""
    seq = pre + per * 6
    for k in range(1, 4 * len(per) + 1):
        # type (i)
        if seq[0] == 1 and len(seq) > 2 + 2 * k:
            a0 = seq[1]
            perk = seq[2:2 + k]
            if all(seq[2 + j] == perk[j % k] for j in range(len(seq) - 2)) and perk[-1] >= a0:
                return True
        # type (ii)
        if seq[0] >= 2 and len(seq) > 1 + 2 * k:
            a0 = seq[0] - 1
            perk = seq[1:1 + k]
            if all(seq[1 + j] == perk[j % k] for j in range(len(seq) - 1)) and perk[-1] >= a0 >= 1:
                return True
    return False

def norm_cf(pre, per):
    return [0] + pre, per

cases = 0
for plen in range(0, 3):
    for pre in itertools.product(range(1, 5), repeat=plen):
        for klen in range(1, 4):
            for per in itertools.product(range(1, 5), repeat=klen):
                pre, per = list(pre), list(per)
                try:
                    a = from_cf([0] + pre, per)
                except Exception:
                    continue
                if not (Q(0) < a < Q(1)):
                    continue
                cases += 1
                sd = is_sturm_def(pre, per)
                ac = a.conj()
                crit = (ac < Q(0)) or (ac > Q(1))
                note("Thm 2.3.26 Sturm iff conj not in [0,1]", sd == crit, (pre, per))
                # Problem 2.3.4: delta = 0^{d1} 1^{d2} 0^{d3} ... with a = [0; 1+d1, d2, ...]; purely periodic?
                full = pre + per * 8
                d = [full[0] - 1] + full[1:]
                delta = "".join(("0" if i % 2 == 0 else "1") * d[i] for i in range(len(d)))
                # purely periodic test on a long prefix: smallest period p with p dividing structure
                pp = any(all(delta[i] == delta[i + p] for i in range(len(delta) - p)) and len(delta) > 3 * p
                         for p in range(1, len(delta) // 3))
                note("Problem 2.3.4 Sturm iff delta_a purely periodic", sd == pp, (pre, per, delta[:30]))
print("Sturm-number cases", cases, flush=True)

# Thm 2.3.25 forward direction on morphisms: every standard morphism (||f||<=14) fixing a characteristic word
# fixes c_a with a a Sturm number; and each Sturm number found has a fixing morphism
found = set()
for f in stdgen:
    if f in (ID, E):
        continue
    # candidate fixpoint: iterate from 0 if f(0) starts with 0 and |f(0)| >= 2
    for a0 in "01":
        if f[int(a0)][0] == a0 and len(f[int(a0)]) >= 2:
            x = a0
            while len(x) < 3000:
                x = apply(f, x)
            x = x[:3000]
            # is x characteristic? estimate slope by exact cf recognition: compare with mechanical prefix
            hh = h(x)
            # check against characteristic words of Sturm numbers from the enumerated list
            for plen in range(0, 3):
                for pre in itertools.product(range(1, 5), repeat=plen):
                    for klen in range(1, 4):
                        for per in itertools.product(range(1, 5), repeat=klen):
                            try:
                                a = from_cf([0] + list(pre), list(per))
                            except Exception:
                                continue
                            if not (Q(0) < a < Q(1)):
                                continue
                            if abs(Fr(hh, 3000) - Fr(fl(a * 10**6), 10**6)) > Fr(1, 100):
                                continue
                            if characteristic(a, 3000) == x:
                                found.add((tuple(pre), tuple(per)))
                                note("Thm 2.3.25 fixed characteristic word has Sturm slope", is_sturm_def(list(pre), list(per)), (f, pre, per))
print("characteristic fixpoints matched:", len(found))

for k, v in cnt.items():
    print(f"{k}: {v} cases")
import collections
print("FAILURES", len(fails), collections.Counter(k for k, _ in fails), fails[:30])
