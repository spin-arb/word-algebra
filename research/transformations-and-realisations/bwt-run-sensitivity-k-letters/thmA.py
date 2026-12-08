# Theorem A family: w_q = sigma_{(xz)^q}(y), q >= 2: r = 3 when y is the middle of {x,y,z} in the order, else 2q+2.
# Naive BWT (sorted rotations), every ordered triple of distinct letters and every order, k = 3, 4.
import itertools
def mu(x,w): return [c2 for c in w for c2 in ([x] if c==x else [x,c])]
def word(q,x,y,z):
    w=[y]
    for t in reversed([x,z]*q): w=mu(t,w)
    return w
def rbwt(w,o):
    s=''.join(chr(97+o.index(c)) for c in w); n=len(s); d=s+s
    idx=sorted(range(n),key=lambda i:d[i:i+n])
    L=[s[i-1] for i in idx]; return 1+sum(L[i]!=L[i-1] for i in range(1,n))
ok=tot=0
for k in (3,4):
  for x,y,z in itertools.permutations(range(k),3):
    for q in range(2,8):
        w=word(q,x,y,z)
        for o in itertools.permutations(range(k)):
            mid=sorted([x,y,z],key=o.index)[1]
            exp=3 if mid==y else 2*q+2
            rr=rbwt(w,o); tot+=1; ok+=(rr==exp)
            if rr!=exp: print('FAIL',k,(x,y,z),q,o,rr,exp)
print('theorem A family checks',ok,'/',tot,'; longest word',len(word(7,0,1,2)))
