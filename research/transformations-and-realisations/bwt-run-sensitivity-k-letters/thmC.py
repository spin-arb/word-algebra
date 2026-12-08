# Theorem C checker: H1 (F and I disjoint), H2 (each interior letter has a unique predecessor), H3 (letter-level order test);
# verifies BWT(phi w) = concat_y G_y exactly against naive BWT on all ternary Lyndon words |w|<=N.
import sys
exec(open('ord.py').read().split('k=3')[0])
O={0:0,1:1,2:2}
def hyp(phi):
    F={s[0] for s in phi}; I={s[j] for s in phi for j in range(1,len(s))}
    if F&I: return None
    p={}
    for s in phi:
        for j in range(1,len(s)):
            if p.setdefault(s[j],s[j-1])!=s[j-1]: return None
    for c in range(3):
        for d in range(c+1,3):
            x,y=phi[c],phi[d]
            if y.startswith(x): 
                if not max(F)<y[len(x)]: return None
            elif x.startswith(y):
                if not x[len(y)]<min(F): return None
            elif not x<y: return None
    return F,I,p
def predicted(phi,w,F,I,p):
    n=len(w); B=bwt(w,O)
    rots=sorted(range(n),key=lambda i:(w[i:]+w[:i]))
    lam=lambda c:int(phi[c][-1])
    out=[]
    for y in '012':
        if y in I:
            N=sum(w.count(c)*phi[c][1:].count(y) for c in range(3))
            out+= [int(p[y])]*N
        elif y in F:
            out+= [lam(w[i-1]) for i in rots if phi[w[i]][0]==y]
    return out
N=int(sys.argv[2]); W=[list(w) for n in range(1,N+1) for w in gen(3,n)]
cnt=0;bad=0;names=[]
for line in open(sys.argv[1]):
    phi=line.split()[:3]
    h=hyp(phi)
    if not h: continue
    cnt+=1; names.append(' '.join(phi))
    for w in W:
        img=[int(ch) for c in w for ch in phi[c]]
        if bwt(img,O)!=predicted(phi,w,*h): bad+=1; print('FAIL',phi,w); break
print('morphisms satisfying H1-H3:',cnt,'failures:',bad)
open('thmC_set.txt','w').write('\n'.join(sorted(names))+'\n')
