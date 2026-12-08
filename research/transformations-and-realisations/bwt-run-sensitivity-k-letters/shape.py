import sys,itertools
exec(open('ord.py').read().split('k=3')[0])
def lyn(N):
    for n in range(1,N+1):
        for w in gen(3,n): yield list(w)
W=list(lyn(8))
def opres(phi):
    # +1 if order-preserving on rotations (block starts sorted as rotations of w), -1 if reversing, 0 neither
    sgn=set()
    for w in W:
        n=len(w)
        if n<2: continue
        rots=[w[i:]+w[:i] for i in range(n)]
        imgs=[[int(c) for x in (rt*3) for c in phi[x]] for rt in rots]
        for i in range(n):
            for j in range(n):
                if rots[i]<rots[j]:
                    sgn.add(imgs[i]<imgs[j])
    return '+' if sgn=={True} else '-' if sgn=={False} else '0'
for line in open('rob6.txt'):
    p=line.split()
    if p[5]!='OK': continue
    phi=p[:3]
    print(*phi,p[3],opres(phi),'last:'+''.join(s[-1] for s in phi),'first:'+''.join(s[0] for s in phi))
