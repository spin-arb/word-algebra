import sys,random
def fix(m,n,s='0'):
    w=s
    while len(w)<n: w=''.join(m[c] for c in w)
    return w[:n]
N=3000
src={}
src['b3']=fix({'0':'012','1':'02','2':'1'},N)
src['b4']=fix({'0':'01','1':'21','2':'03','3':'23'},N)
src['tm']=fix({'0':'01','1':'10'},N)
src['fib']=fix({'0':'01','1':'0'},N)
src['pd']=fix({'0':'01','1':'00'},N)
# dejean-type backtracking: no factor of exponent > num/den
def rep_ok(w,num,den):
    n=len(w)
    for p in range(1,n):
        # longest suffix with period p
        L=p
        while L<n and w[n-1-L]==w[n-1-L+p]: L+=1
        if L*den>num*p: return False
    return True
def bt(k,num,den,N,seed):
    random.seed(seed); w=[]; st=[]
    sys.setrecursionlimit(10000)
    choices=[]
    while len(w)<N:
        if len(choices)<=len(w):
            c=list(range(k)); random.shuffle(c); choices.append(c)
        if not choices[len(w)]:
            choices.pop(); w.pop(); continue
        x=choices[len(w)].pop()
        w.append(x)
        if not rep_ok(w,num,den): w.pop()
        else: pass
    return ''.join(map(str,w))
src['d4']=bt(4,7,5,N,1)
src['d5']=bt(5,5,4,N,1)
for k,v in src.items(): open('src.'+k,'w').write(v); print(k,v[:40])
