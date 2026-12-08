# Exact check of Theorem C's structure on every covered morphism:
# (1) the preceding letters of block-start rows, read in sorted order, equal lambda(BWT(w));
# (2) Delta(w) = r(BWT(phi w)) - r(BWT w) <= 2 * (#interior classes (s,q), q in P_K) for the covering conjugate/rho-form f;
# both against naive sorting, all ternary Lyndon words of length <= N.
import sys
sys.argv=[sys.argv[0],'/dev/null','3','6']+sys.argv[1:]
exec(open('thmC4.py').read().split("if __name__")[0])
N=int(sys.argv[4]); W=[list(w) for n in range(1,N+1) for w in gen(3,n)]
def minK(f):
    global K
    for k in range(1,7):
        K=k
        if hyp(f) is not None: return k
cnt=0;fails=0;maxratio=0
for line in open('criterionC-covered.txt'):
    global_K=None
    phi=tuple(line.split()); K=6; f,h=covered(phi); k=minK(f)
    ncls=len({(s,q) for s,p in interior(f) for q in prefixes(f,k)})
    lam=[int(s[-1]) for s in f]
    for w in W:
        n=len(w); rows=[]
        img=[]; 
        for i,c in enumerate(w):
            for j,ch in enumerate(f[c]): rows.append((len(img)+j, j==0, i)); 
            img+= [int(ch) for ch in f[c]]
        L=len(img); dbl=img+img
        order=sorted(rows,key=lambda t: dbl[t[0]:t[0]+L])
        blockpreds=[img[t[0]-1] for t in order if t[1]]
        B=bwt(w,O)
        if blockpreds!=[lam[c] for c in B]: fails+=1; print('STRUCT FAIL',phi,f,w); break
        imgphi=[int(ch) for c in w for ch in phi[c]]
        d=r(bwt(imgphi,O))-r(B)
        if d>2*ncls: fails+=1; print('BOUND FAIL',phi,w,d,ncls); break
    cnt+=1
print('verified',cnt,'covered morphisms on Lyndon words |w|<=',N,'failures',fails)
