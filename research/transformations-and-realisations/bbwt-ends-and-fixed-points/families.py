"""Integer fixed-point families of BBWT per weak-order cone, r = 1..4 occurrences of b (side b) or a (side a).
Uses the exact affine maps of ends.py (affinity: library/laws/bbwt-ends-and-fixed-points.md, Q3);
enumerates the free parameters of each cone's rational solution set up to FREE_MAX and reports the
integer points satisfying the cone constraints (v1 >= 0, dk >= 1), with the gap vectors they give.
Run: python3 families.py > families.out"""
import os, sys, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ends import *  # noqa
FREE_MAX = 60
for side in 'ba':
    F = F_b if side == 'b' else F_a; tgt = target_b if side == 'b' else target_a
    for r in range(1, 5):
        fams = 0
        print(f'== side {side}, r = {r}: gap vectors g (fixed word: ' + ('a^g1 b ... a^gr b a^g1' if side == 'b' else 'b^gr a b^g1 ... a b^gr') + ')')
        for wo in weak_orders(r):
            A = affine_fit(F, wo, r); M, rhs, G = fixed_system(A, wo, r, tgt)
            sol = solve_affine(M, rhs)
            if sol is None: continue
            part, basis = sol; pts = []
            for lam in itertools.product(range(-FREE_MAX, FREE_MAX + 1), repeat=len(basis)):
                p = [part[k] + sum(l * b[k] for l, b in zip(lam, basis)) for k in range(len(part))]
                if any(x.denominator != 1 for x in p): continue
                p = [int(x) for x in p]
                if p[0] < 0 or any(x < 1 for x in p[1:]): continue
                assert G(p) == [0] * r
                pts.append(gaps_from(p, wo, r))
            if pts:
                fams += 1; pts.sort(key=sum)
                print(f'  cone {[[t + 1 for t in cl] for cl in wo]} dim {len(basis)}: ' + ' '.join(str(tuple(g)) for g in pts[:6]) + (' ...' if len(pts) > 6 else ''))
        print(f'  nonempty cones: {fams}')
