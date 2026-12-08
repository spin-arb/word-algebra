"""H4/H5 census of three-word bases over {a,b}, total length <= 10; plus H1/H2 in a free group.
Usage: python3 run_census.py > runs/census.txt"""
import time
from itertools import combinations, product
from collections import defaultdict
from ratsys import *

t0 = time.time()
TOTAL = 10
W = list(words("ab", 1, TOTAL - 2))
B = [list(c) for c in combinations(W, 3) if sum(map(len, c)) <= TOTAL and is_base(list(c))]
print(f"H5: {len(B)} three-word bases over {{a,b}} with total length <= {TOTAL}")

def invariant(X, L=7):
    by = defaultdict(list)
    for k in range(1, L + 1):
        for w in product(range(3), repeat=k):
            by["".join(X[i] for i in w)].append(w)
    cnt = defaultdict(int)
    for g in by.values():
        for u in g:
            for v in g:
                if u != v: cnt[len(u) + len(v)] += 1
    return tuple(sorted(cnt.items()))

aut = {}
bucket = defaultdict(list)
for X in B:
    aut[tuple(X)] = kernel_automaton(X)
    bucket[invariant(X)].append(X)
classes = []  # list of lists
checks = pos = neg = 0
for inv_, grp in bucket.items():
    reps = []
    for X in grp:
        placed = False
        for cl in reps:
            R = cl[0]
            ok, info = isomorphic(R, X, aut[tuple(R)], aut[tuple(X)])
            checks += 1
            if ok:
                phi, hR, hX = info
                sigX = {i: X[phi[i]] for i in range(3)}
                phinv = [0] * 3
                for i in range(3): phinv[phi[i]] = i
                sigR = {j: R[phinv[j]] for j in range(3)}
                assert check_potentials(aut[tuple(R)], sigX, hR)
                assert check_potentials(aut[tuple(X)], sigR, hX)
                cl.append(X); placed = True; pos += 1
                break
            else:
                for phi, d, pair in info:
                    src, tgt = (R, X) if d == "X->Y" else (X, R)
                    if d == "X->Y":
                        sig = {i: X[phi[i]] for i in range(3)}
                    else:
                        phinv = [0] * 3
                        for i in range(3): phinv[phi[i]] = i
                        sig = {j: R[phinv[j]] for j in range(3)}
                    assert "".join(src[i] for i in pair[0]) == "".join(src[i] for i in pair[1])
                    assert not solves_pair(sig, pair)
                neg += 1
        if not placed:
            reps.append([X])
    classes.extend(reps)
codes = [X for X in B if len(aut[tuple(X)].edges) and all(
    p[0] == p[1] for p in finite_subsystem(aut[tuple(X)]))]
code_class = [cl for cl in classes if all(all(p[0] == p[1] for p in finite_subsystem(aut[tuple(Y)])) for Y in cl)]
print(f"H4: {checks} isomorphism tests ({pos} certified isomorphic, {neg} certified non-isomorphic with a witness for every bijection)")
print(f"H5: {len(classes)} isomorphism classes; codes {len(codes)} in {len(code_class)} class(es)")
print(f"H5: invariant buckets {len(bucket)}; buckets holding more than one class: {sum(1 for g in bucket.values() if len({id(c) for c in classes for X in g if X in c}) > 1)}")

def shortest_relations(X, L=9, maxn=3):
    a = aut[tuple(X)]
    fwd = defaultdict(list)
    for e in a.edges: fwd[e[0]].append(e)
    out = []
    st = [(a.initial, (), ())]
    while st:
        p, u, v = st.pop()
        if p in a.finals and u and v:
            if u != v: out.append((u, v))
            continue  # minimal (no intermediate return to E)
        for _, (al, be), q in fwd[p]:
            if len(u) + len(al) + len(v) + len(be) <= L:
                st.append((q, u + al, v + be))
    out = sorted(set(out), key=lambda p: (len(p[0]) + len(p[1]), p))
    return out[:maxn]

def fmt(p):
    return "".join("xyz"[i] for i in p[0]) + "=" + "".join("xyz"[i] for i in p[1])

classes.sort(key=lambda cl: (-len(cl), cl[0]))
sizes = defaultdict(int)
for cl in classes: sizes[len(cl)] += 1
print("H5 class-size distribution (size: number of classes):", dict(sorted(sizes.items())))
with open("runs/census-classes.tsv", "w") as f:
    f.write("class\tsize\trepresentative\tminimal_relations_upto_total_length_9\tmembers\n")
    for k, cl in enumerate(classes):
        rel = shortest_relations(cl[0])
        f.write(f"{k}\t{len(cl)}\t{','.join(cl[0])}\t{'; '.join(fmt(p) for p in rel) or 'none (code)'}\t{' '.join(','.join(X) for X in cl)}\n")
# nontrivial isomorphisms: classes containing two sets not related by letter swap
swap = lambda X: sorted(x.translate(str.maketrans("ab", "ba")) for x in X)
nontriv = [cl for cl in classes if len(cl) > 1 and any(sorted(Y) not in (sorted(cl[0]), swap(cl[0])) for Y in cl)]
print(f"H5: classes with members not related by the letter swap: {len(nontriv)} (excluding the code class: {len([c for c in nontriv if c not in code_class])})")
rev = lambda X: sorted(x[::-1] for x in X)
where = {tuple(sorted(X)): k for k, cl in enumerate(classes) for X in cl}
selfrev = sum(1 for X in B if where[tuple(sorted(X))] == where.get(tuple(rev(X)), -1))
print(f"H5: bases with X+ isomorphic to (reversed X)+: {selfrev} of {len(B)}")
non_rev = [X for X in B if tuple(rev(X)) in where and where[tuple(sorted(X))] != where[tuple(rev(X))]]
print("H5: example with X+ not isomorphic to reversed X+:", non_rev[:2])

# H1/H2 in the free group F(a,b): unknowns to reduced words of length <= 2 with inverses
G2 = [g for n in range(1, 3) for g in ("".join(t) for t in product("abAB", repeat=n)) if mul(g) == g]
F1 = [X for X in B if sum(map(len, X)) <= 7]
st = defaultdict(int)
def fg_image(sig, w): return mul(*[sig[i] for i in w])
for X in F1:
    a = aut[tuple(X)]
    R0 = finite_subsystem(a)
    K = []
    by = defaultdict(list)
    for k in range(1, 6):
        for w in product(range(3), repeat=k):
            by["".join(X[i] for i in w)].append(w)
    K = [(u, v) for g in by.values() for u in g for v in g]
    for img in product(G2, repeat=3):
        sig = dict(enumerate(img))
        # potentials in the group: reuse potentials() with free-group images (image() concatenates; reduce)
        acc, order = a.access()
        h = {p: mul(inv(fg_image(sig, acc[p][1])), fg_image(sig, acc[p][0])) for p in order}
        okP = all(mul(inv(fg_image(sig, b)), h[p], fg_image(sig, al)) == h[q] for p, (al, b), q in a.edges) and all(h[f] == "" for f in a.finals)
        okR0 = all(fg_image(sig, u) == fg_image(sig, v) for u, v in R0)
        okK = all(fg_image(sig, u) == fg_image(sig, v) for u, v in K)
        st["cases"] += 1
        st["agree P=R0"] += okP == okR0
        st["P => brute5"] += (not okP) or okK
        st["solutions"] += okP
print(f"H1/H2 in F(a,b): {len(F1)} bases of total length <= 7:", dict(st))
print(f"elapsed {time.time() - t0:.1f}s")
