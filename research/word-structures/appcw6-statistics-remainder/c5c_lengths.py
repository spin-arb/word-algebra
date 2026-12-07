"""C5 follow-up (added after runs/c4c5.txt, before reading anything new): do the failures of the delta-only variant all have unequal lengths, and does it always hold for equal lengths?"""
from chains import CHAINS
from pat import families
from c4c5_clumps_renewals import lambdaK, renewal_rates

eq = [0, 0]; neq = [0, 0]
for ch in CHAINS:
    lmax = 4 if len(ch.alpha) == 2 else 3
    for q in (2, 3):
        for fam in families(ch.alpha, 2, lmax, q):
            if q == 3 and max(map(len, fam)) > 3:
                continue
            ok = lambdaK(ch, fam, offdiag_one=False) == renewal_rates(ch, fam)
            t = eq if len(set(map(len, fam))) == 1 else neq
            t[0] += 1; t[1] += (not ok)
print(f'delta-only variant: equal lengths {eq[0]} families, {eq[1]} failures; unequal lengths {neq[0]} families, {neq[1]} failures')
