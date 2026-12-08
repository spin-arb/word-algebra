import sys, itertools
def rho(w,i):
    n=len(w);q=1
    while True:
        lo=max(0,i-q);hi=min(n-q,i)
        if all(w[t]==w[t+q] for t in range(lo,hi)): return q
        q+=1
def lp(w):
    n=len(w)
    for q in range(1,n+1):
        if all(w[t]==w[t+q] for t in range(n-q)): return q
def crit(w):
    p=lp(w); return p,[i for i in range(1,len(w)) if rho(w,i)==p]
k=int(sys.argv[1]);N=int(sys.argv[2])
for n in range(3,N+1):
    cnt=0;ex=[]
    for t in itertools.product('abcd'[:k],repeat=n):
        w=''.join(t)
        if len(set(w))<3: continue
        p,C=crit(w)
        if p<3: continue
        if any(b-a==p-1 for a,b in zip(C,C[1:])):
            cnt+=1; ex.append((w,p,C))
    print(n,cnt,ex[:3],flush=True)
