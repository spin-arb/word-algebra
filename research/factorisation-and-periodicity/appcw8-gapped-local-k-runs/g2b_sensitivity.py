"""Sensitivity of the g2 checks (appended after g2.out, not a frozen rule): (1) the smallest word on
which the count of minimality checks for one period exceeds the p. 424-425 bound by one; (2)
mutation tests: Right-Local-Squares with line 13 dropping the clause [c'_q+q..l_j-1], or with the
caps of lines 7-8 removed, must be caught by the brute-force comparison."""
import g2_local as g
from words import words

def excess_witness():
    for a, N in (('01', 12),):
        for n in range(2, N + 1):
            for w in words(a, n):
                st = {'checks': 0, 'excess': -10**9}
                g.local_periods(w, 'printed', st)
                if st['excess'] > 0: return w
print('INFO smallest binary word whose per-period check count exceeds 3(p-q) (p < 2q) or 2(p-q) (p >= 2q):', excess_witness())

orig = g.right_local_squares
def mutant_drop_far(w, b, f, j, MLP, variant, stats):
    fj = f[j - 1]; lj = len(fj); bj1 = b[j - 1]
    lprev = len(f[j - 2]) if j >= 2 else 0; lprev2 = len(f[j - 3]) if j >= 3 else 0
    t = w[max(0, bj1 - (2 * lprev + max(2 * lprev2, lj))):bj1]
    q = 0; cq = None
    for p in range(1, lj + 1):
        LSh = min(g.LS_pair(t, fj, p), p); LPh = min(g.LP_of(fj, p + 1), p)
        if LSh + LPh >= p:
            I = set(range(p - LSh, LPh + 1))
            if p < 2 * q:
                cqp = cq - bj1
                I &= set(range(cqp - (p - q), cqp + (p - q) + 1))
            for x in I:
                c = bj1 + x
                if 1 <= c <= len(w) - 1 and MLP.get(c) is None: MLP[c] = p
            q = p; cq = bj1 + p - LSh
def mutant_nocap(w, b, f, j, MLP, variant, stats):
    fj = f[j - 1]; lj = len(fj); bj1 = b[j - 1]
    lprev = len(f[j - 2]) if j >= 2 else 0; lprev2 = len(f[j - 3]) if j >= 3 else 0
    t = w[max(0, bj1 - (2 * lprev + max(2 * lprev2, lj))):bj1]
    for p in range(1, lj + 1):
        LSh = g.LS_pair(t, fj, p); LPh = g.LP_of(fj, p + 1)
        if LSh + LPh >= p:
            for x in range(p - LSh, LPh + 1):
                c = bj1 + x
                if 1 <= c <= len(w) - 1 and MLP.get(c) is None: MLP[c] = p
for name, m in (('line 13 without [c\'_q+q..l_j-1]', mutant_drop_far), ('lines 7-8 without the caps at p', mutant_nocap)):
    g.right_local_squares = m
    caught = None
    for a, N in (('01', 12), ('012', 8)):
        for n in range(2, N + 1):
            for w in words(a, n):
                out, internal = g.local_periods(w)
                if out != {i: g.MLP_brute(w, i) for i in range(1, n)}:
                    caught = w; break
            if caught: break
        if caught: break
    print(('PASS ' if caught else 'FAIL ') + 'mutation (%s) is detected by the brute-force comparison' % name + (' :: first witness %s' % caught if caught else ''))
g.right_local_squares = orig
