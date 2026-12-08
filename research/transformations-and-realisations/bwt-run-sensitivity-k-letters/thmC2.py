import sys,itertools
exec(open('ord.py').read().split('k=3')[0])
O={0:0,1:1,2:2}
def prefixes(phi,L):
    out=set(); 
    def rec(s):
        if len(s)>=L: out.add(s[:L]); return
        for im in phi: rec(s+im)
    rec(''); return out
def interior(phi):
    return {(phi[c][j:],phi[c][j-1]) for c in range(3) for j in range(1,len(phi[c]))}
def hyp(phi):
    IS=interior(phi)
    preds={}
    for s,p in IS:
        if preds.setdefault(s,p)!=p: return None
    for s in preds:
        if s in prefixes(phi,len(s)): return None   # H_A
    for s in preds:
        for t in preds:
            if s!=t and preds[s]!=preds[t] and (s.startswith(t) or t.startswith(s)): return None  # H_B
    for c in range(3):
        for d in range(c+1,3):
            x,y=phi[c],phi[d]
            if y.startswith(x):
                t=y[len(x):]
                if not all(t>q for q in prefixes(phi,len(t))): return None
            elif x.startswith(y):
                t=x[len(y):]
                if not all(t<q for q in prefixes(phi,len(t))): return None
            elif not x<y: return None
    return preds
rho=lambda phi: tuple(''.join(str(2-int(ch)) for ch in s) for s in phi)
N=int(sys.argv[2]); W=[list(w) for n in range(1,N+1) for w in gen(3,n)]
rw=[r(bwt(w,O)) for w in W]
cov=[];bad=0
for line in open(sys.argv[1]):
    phi=tuple(line.split()[:3]); h=hyp(phi); via='+'
    if h is None: h=hyp(rho(phi)); via='rho'
    if h is None: continue
    bound=2*len(set(h.values()) and h)  # 2 * number of distinct interior suffixes
    mx=0
    for w,r0 in zip(W,rw):
        img=[int(ch) for c in w for ch in phi[c]]
        d=r(bwt(img,O))-r0; mx=max(mx,d)
        if d>bound: bad+=1; print('FAIL',phi,w,d,bound); break
    cov.append(' '.join(phi))
print('covered',len(cov),'failures',bad)
open('thmC2_set.txt','w').write('\n'.join(sorted(cov))+'\n')
