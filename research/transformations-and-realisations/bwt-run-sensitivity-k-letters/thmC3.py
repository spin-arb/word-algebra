import sys
exec(open('thmC2.py').read().split('def hyp')[0])
from functools import lru_cache
K=int(sys.argv[3])
def hyp(phi):
    phi=tuple(phi)
    P=lambda L: prefixes(phi,L)
    IS=interior(phi)
    # H3: strictly order-preserving on infinite words, decided within lookahead: test via prefixes of phi(c)phi(A^w)
    for c in range(3):
        for d in range(c+1,3):
            L=max(len(phi[c]),len(phi[d]))+K
            A={ (phi[c]+q)[:L] for q in P(L)}; B={(phi[d]+q)[:L] for q in P(L)}
            if not max(A)<min(B): return None
    # interior vs block rows, different preds always (block preds vary) -> must be decided within |s|+K
    for s,p in IS:
        L=len(s)+K
        if {s+q for q in P(K)} & P(L): return None
    # interior vs interior with different preds
    for s,p in IS:
        for t,pp in IS:
            if p==pp: continue
            L=max(len(s),len(t))+K
            if {(s+q)[:L] for q in P(L)} & {(t+q)[:L] for q in P(L)}: return None
    return IS
rho=lambda phi: tuple(''.join(str(2-int(ch)) for ch in s) for s in phi)
N=int(sys.argv[2]); W=[list(w) for n in range(1,N+1) for w in gen(3,n)]
rw=[r(bwt(w,O)) for w in W]
cov=[];bad=0
for line in open(sys.argv[1]):
    phi=tuple(line.split()[:3]); h=hyp(phi)
    if h is None: h=hyp(rho(phi))
    if h is None: continue
    cov.append(' '.join(phi))
print('K',K,'covered',len(cov))
open('thmC3_set.txt','w').write('\n'.join(sorted(cov))+'\n')
