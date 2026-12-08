"""Independent re-implementation (does not import hd0l.py) of the Problem 13.2.5 instance:
letters are named strings, alpha a dict, terms computed directly. Checks agreement length
p1 p2 p3 p4 - 1 for the instances (2,3,5,7), (3,4,5,7) and (1,1,1,2)."""
import math
R = "ababa"; LAY = ["ab", "a", "ba"]
def instance(p):
    P = math.prod(p); t = [(P - 1) % q for q in p]
    alpha, g1, g2 = {}, {}, {}
    def cyc(name, q, coord, v1, v2):
        for j in range(q):
            L = f"{name}#{j}"
            alpha[L] = f"{name}#{(j + 1) % q}"
            on = j == t[coord]
            g1[L] = v1 if on else ""; g2[L] = v2 if on else ""
        return f"{name}#0"
    w = [cyc("c", p[3], 3, R, "")]
    for l, v in enumerate(LAY):
        for i in range(3):
            w.append(cyc(f"x{l}{i}", p[i], i, v, v))
    w.append(cyc("d", p[3], 3, "", R))
    return alpha, g1, g2, w, P
for p in [(2, 3, 5, 7), (3, 4, 5, 7), (1, 1, 1, 2)]:
    alpha, g1, g2, w, P = instance(p)
    i = 0
    while "".join(map(g1.get, w)) == "".join(map(g2.get, w)):
        w = [alpha[x] for x in w]; i += 1
        assert i <= P
    print(f"p={p}: letters {len(alpha)}, first disagreement at i = {i}, expected {P - 1}: {'ok' if i == P - 1 else 'MISMATCH'}")
