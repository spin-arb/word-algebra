"""S4b (added after S4, before any record was written): the two exercise statements that failed in S4.
Problem 2.3.3 printed: f standard iff f(0), f(1), f(01) standard words. Tested repair: add f(10).
Problem 2.3.4 printed: a Sturm number iff delta_a = 0^{d1} 1^{d2} 0^{d3} ... purely periodic."""
import itertools
from sturm import *
src = open("s4_morphisms.py").read()
ns = {}
exec(src.split("# test words")[0], ns)          # alg, compose
exec(src[src.index("def is_sturm_def"):src.index("def norm_cf")], ns)
alg, is_sturm_def = ns["alg"], ns["is_sturm_def"]
LIM = 40
pairs, fr = {("0", "1")}, [("0", "1")]
while fr:
    x, y = fr.pop()
    for nx, ny in ((x, x + y), (y + x, y)):
        if len(nx) + len(ny) <= LIM and (nx, ny) not in pairs:
            pairs.add((nx, ny)); fr.append((nx, ny))
stdw = {w for p in pairs for w in p}
stdgen = {ID, E}; front = [ID, E]
while front:
    f = front.pop()
    for g in (E, PHI):
        k = comp(f, g)
        if len(k[0]) + len(k[1]) <= 14 and k not in stdgen:
            stdgen.add(k); front.append(k)
bad_printed, bad_repair, n, ces = 0, 0, 0, []
for L in range(2, 13):
    for l0 in range(1, L):
        for x in words(l0):
            for y in words(L - l0):
                f = (x, y); n += 1
                isstd = f in stdgen
                pr = x in stdw and y in stdw and (x + y) in stdw
                rp = pr and (y + x) in stdw
                if pr != isstd:
                    bad_printed += 1
                    ces.append((f, isstd, alg(f)[0]))
                if rp != isstd:
                    bad_repair += 1
print("Problem 2.3.3 morphisms tested", n)
print("printed criterion disagreements", bad_printed, "(all: criterion true, f not standard)" if all(not c[1] for c in ces) else "")
print("  all counterexamples Sturmian (in St)?", all(c[2] for c in ces), "; smallest:", ces[:4])
print("repair (add f(10) standard) disagreements", bad_repair)
# Problem 2.3.4
dis = []
for plen in range(0, 3):
    for pre in itertools.product(range(1, 5), repeat=plen):
        for klen in range(1, 4):
            for per in itertools.product(range(1, 5), repeat=klen):
                pre_, per_ = list(pre), list(per)
                try:
                    a = from_cf([0] + pre_, per_)
                except Exception:
                    continue
                if not (Q(0) < a < Q(1)):
                    continue
                sd = is_sturm_def(pre_, per_)
                full = pre_ + per_ * 40   # S4 used * 8: too short a prefix for d = (0, 1, 1, ...), see LOG
                d = [full[0] - 1] + full[1:]
                delta = "".join(("0" if i % 2 == 0 else "1") * d[i] for i in range(len(d)))
                pp = any(all(delta[i] == delta[i + p] for i in range(len(delta) - p)) and len(delta) > 3 * p for p in range(1, len(delta) // 3))
                if sd != pp:
                    dis.append((pre_, per_, sd, pp, d[:8], delta[:24]))
print("Problem 2.3.4 disagreements", len(dis))
for x in dis: print("  ", x)
