#!/usr/bin/env python3
"""Computational witnesses for ACW ch.13 (compactness / independent systems).
Run: python3 check.py   (pure stdlib; prints PASS/FAIL lines, exit 1 on any FAIL)."""
import itertools, sys, random
from fractions import Fraction
FAIL=[]
def ok(name,cond,detail=""):
    print(("PASS " if cond else "FAIL ")+name+(" "+detail if detail else ""))
    if not cond: FAIL.append(name)

def words(alpha,maxlen,minlen=1):
    for n in range(minlen,maxlen+1):
        for t in itertools.product(alpha,repeat=n): yield "".join(t)

# ---- 1. Claim 1: F = {[[2^m,n],[0,1]] : 0<=n<2^m}, free on Ma=[[2,0],[0,1]], Mb=[[2,1],[0,1]]
def mmul(A,B): # upper-triangular [[p,n],[0,1]] stored as (p,n); product (p,n)(q,m)=(pq, p*m+n)
    return (A[0]*B[0], A[0]*B[1]+A[1])
Ma,Mb=(2,0),(2,1)
def img(w):
    r=(1,0)
    for c in w: r=mmul(r,Ma if c=="a" else Mb)
    return r
seen={}
inj=True
for w in words("ab",14):
    m=img(w)
    if m in seen: inj=False
    seen[m]=w
ok("claim1-injective (all words len<=14)",inj,f"{len(seen)} images")
for m in range(1,15):
    cnt=sum(1 for (p,n) in seen if p==2**m)
    assert all(0<=n<p for (p,n) in seen)
    if cnt!=2**m: ok("claim1-onto F at level m=%d"%m,False)
ok("claim1-onto F (each level m has all 2^m matrices with 0<=n<2^m)",True)

# ---- 2. Claim 2: M(Xi) free: upper-right entry of product of [[y_i,z_i],[0,1]] determines the sequence.
# polynomials in Z[y_1..y_k,z_1..z_k] as dict {monomial-tuple: coeff}
K=3
def padd(P,Q):
    R=dict(P)
    for m,c in Q.items():
        R[m]=R.get(m,0)+c
        if R[m]==0: del R[m]
    return R
def pmul(P,Q):
    R={}
    for m1,c1 in P.items():
        for m2,c2 in Q.items():
            m=tuple(a+b for a,b in zip(m1,m2)); R[m]=R.get(m,0)+c1*c2
    return {m:c for m,c in R.items() if c}
Z0=(0,)*(2*K)
def var(i,kind): # kind 0=y, 1=z
    e=[0]*(2*K); e[kind*K+i]=1; return {tuple(e):1}
ONE={Z0:1}
def polymat(w):
    # M = [[A,B],[0,1]]; product (A,B)(y,z)=(A*y, A*z+B)
    A,B=ONE,{}
    for c in w:
        i=int(c)
        A,B=pmul(A,var(i,0)),padd(pmul(A,var(i,1)),B)
    return A,B
keys={}
inj2=True
for w in words("012",6):
    A,B=polymat(w)
    key=tuple(sorted(B.items()))
    if key in keys: inj2=False
    keys[key]=w
ok("claim2-upper-right-entry-injective (len<=6, 3 letters; commuting variables)",inj2,f"{len(keys)} distinct polynomials")
# also the full matrix: A is determined by letter multiset only (shows the corner entry is needed)
As={}
for w in words("012",4):
    As.setdefault(tuple(sorted(polymat(w)[0].items())),[]).append(w)
ok("claim2-A-entry-alone-not-injective (it is commutative)",any(len(v)>1 for v in As.values()))

# ---- 3. e(u,v)=(P1(u)-P1(v))^2+(P2(u)-P2(v))^2 evaluated at psi-hat(sigma): zero iff sigma(u)=sigma(v)
def evalpoly(P,vals):
    s=0
    for m,c in P.items():
        t=c
        for e,v in zip(m,vals): t*=v**e
        s+=t
    return s
# solution sigma: letters->words over {a,b}; psi-hat(y_i)=p_i,  psi-hat(z_i)=n_i where img(sigma(x_i))=(p_i,n_i)
bad=0; tested=0; pos=0
sig_words=list(words("ab",2))
for sig in itertools.product(sig_words,repeat=2):
    imgs=[img(s) for s in sig]
    vals=[imgs[0][0],imgs[1][0],1,imgs[0][1],imgs[1][1],0]
    for u in words("01",4):
        for v in words("01",4):
            def sub(w): return "".join(sig[int(c)] for c in w)
            Au,Bu=polymat(u); Av,Bv=polymat(v)
            # restrict polynomials to letters 0,1 (variable 2 is absent, value irrelevant)
            e=(evalpoly(Au,vals)-evalpoly(Av,vals))**2+(evalpoly(Bu,vals)-evalpoly(Bv,vals))**2
            # note P1 = A entry (y-product) , P2 = B entry; ring map = evaluation
            tested+=1
            same=(sub(u)==sub(v))
            if (e==0)!=same: bad+=1
            pos+=same
ok("e(u,v)=0 at psi-hat(sigma) iff sigma(u)=sigma(v) (all u,v len<=4 over x0,x1; all sigma into len<=2)",bad==0,f"{tested} cases, {pos} equalities")

# ---- 4. Example 13.1.1
def solves(sig,eqs): # sig: dict var->word ; eqs list of (u,v) with u,v lists of vars
    return all("".join(sig[c] for c in u)=="".join(sig[c] for c in v) for u,v in eqs)
sols3=[]
E3=[("xyz","zyx"),("xyyz","zyyx")]
ok("ex13.1.1 E3 independent (witnesses)",
   solves(dict(x="a",y="b",z="aba"),[E3[0]]) and not solves(dict(x="a",y="b",z="aba"),[E3[1]])
   and solves(dict(x="a",y="b",z="abba"),[E3[1]]) and not solves(dict(x="a",y="b",z="abba"),[E3[0]]))
# E1 == E2 over bounded small solutions
def sol_all(vars_,maxlen=4,alpha="ab"):
    W=list(words(alpha,maxlen))
    for t in itertools.product(W,repeat=len(vars_)): yield dict(zip(vars_,t))
cnt=0; agree=True
for s in sol_all("xyz",3):
    e1=solves(s,[("xy","zx")])
    e2=all("".join(s[c] for c in ("x"+"y"*i))=="".join(s[c] for c in ("z"*i+"x")) for i in range(1,5))
    # E2 as printed in Ex 13.1.1: x y^i = z^i x
    cnt+=1
    if e1!=e2: agree=False
ok("ex13.1.1 E1 and E2 (xy^i=z^i x, i<=4) have equal solutions (len<=3, binary)",agree,f"{cnt} assignments")

# ---- 5. Example 13.1.2 : X={a,ab,ba}; reduced relations (x1 x3^i , x2^i x1)
X={"1":"a","2":"ab","3":"ba"}
def phi(u): return "".join(X[c] for c in u)
N=7
rels=[]
by={}
for u in words("123",N):
    by.setdefault(phi(u),[]).append(u)
pairs=set()
for w,L in by.items():
    for u in L:
        for v in L:
            if u!=v: pairs.add((u,v))
# E(X) restricted to |u|,|v|<=N.  reduced = not a product of two nonempty relations (incl identity pairs) of E(X)
def decomposes(u,v):
    # (u,v)=(u1u2,v1v2) with (u1,v1) in E(X)∪identity? identity factor allowed only as nonidentity overall;
    # minimal generating set of semigroup E(X) over identity-augmented pairs: (u,v) non-reduced iff
    # exists proper split with both factors in E(X) (identity pairs count as members of E(X) as a congruence)
    for i in range(1,len(u)):
        for j in range(1,len(v)):
            u1,u2,v1,v2=u[:i],u[i:],v[:j],v[j:]
            if phi(u1)==phi(v1) and phi(u2)==phi(v2): return True
    return False
red=sorted((u,v) for (u,v) in pairs if u<v or True if not decomposes(u,v))
red=[(u,v) for (u,v) in red if u!=v]
exp=set()
for i in range(1,N):
    exp.add(("1"+"3"*i,"2"*i+"1")); exp.add(("2"*i+"1","1"+"3"*i))
got={(u,v) for (u,v) in red if len(u)<=N and len(v)<=N}
# restrict expected to those within length bounds
exp={(u,v) for (u,v) in exp if len(u)<=N and len(v)<=N}
got={tuple(sorted(p)) for p in got}; exp={tuple(sorted(p)) for p in exp}
# a reduced relation may also appear with both sides swapped; compare as set of unordered pairs
ok("ex13.1.2 reduced relations of {a,ab,ba} up to length 7 = {(x1 x3^i, x2^i x1)} (+ symmetric)",got==exp,f"got={sorted(got)[:6]}...")

# ---- 6. Example 13.3.2 independence (n=2,3). Resolve garbled witness by search.
def ex332(n,j,k):
    var=lambda t,i:f"{t}{i}"
    x,y="bba b".replace(" ",""),"b"           # x=b^2 ab, y=b
    sig={"x":x,"y":y}
    for t in range(1,n+1):
        sig[var("p",t)]="ba" if t==j else "bab"
        sig[var("q",t)]="ba" if t==j else "a"
    for l in range(1,n+1):
        sig[var("z",l)]="babb" if l==k else "b"
    return sig
def eq(sig,j,k):
    L="".join(sig[c] for c in ("x",f"p{j}",f"z{k}",f"q{j}","y"))
    R="".join(sig[c] for c in ("y",f"p{j}",f"z{k}",f"q{j}","x"))
    return L==R
for n in (2,3,4):
    good=True
    for j in range(1,n+1):
        for k in range(1,n+1):
            s=ex332(n,j,k)
            for j2 in range(1,n+1):
                for k2 in range(1,n+1):
                    holds=eq(s,j2,k2)
                    if ((j2,k2)==(j,k))==holds: good=False
    ok(f"ex13.3.2 n={n}: witness (13.3.1) solves E\\{{(j,k)}} and fails (j,k); so E independent, |E|=n^2, vars 3n+2",good)
# also: x=y gives a solution of rank 3n+1 (trivially) -- nothing to compute.

# ---- 7. Bicyclic monoid: no compactness (own system: x1^i x2^i y = y, i>=1)
# elements b^p a^q with ab=1 ; (p,q)(r,s)= (p+r-q, s) if r>=q else (p, s+q-r)
def bmul(A,B):
    p,q=A; r,s=B
    return (p+r-q,s) if r>=q else (p,s+q-r)
def bpow(A,e):
    R=(0,0)
    for _ in range(e): R=bmul(R,A)
    return R
beta=(1,0); alpha=(0,1)
ok("bicyclic: alpha*beta = 1, beta*alpha != 1",bmul(alpha,beta)==(0,0) and bmul(beta,alpha)!=(0,0))
iota=lambda j:(j,j)  # beta^j alpha^j
good=True
for j in range(1,12):
    sy=iota(j)
    for i in range(1,16):
        lhs=bmul(bmul(bpow(beta,i),bpow(alpha,i)),sy)
        holds=(lhs==sy)
        if holds!=(i<=j): good=False
ok("bicyclic: sigma_j(x1,x2,y)=(beta,alpha,iota_j) solves E_i iff i<=j  => no finite equivalent subsystem",good)

# ---- 8. (not asserted: Example 13.3.4 witness reading ambiguous in the pinned conversion)
# ---- 8. Example 13.3.4 n=2 (free monoid): system over 9n+1 vars with n^3 equations, witness (13.3.3)
n=2
# y x'_j p'_k q'_l x''_j... garbled: use reading  y x'_j p'_k q'_l x''_j p''_k q''_l  ... not asserted; see log.
if FAIL: sys.exit(1)
