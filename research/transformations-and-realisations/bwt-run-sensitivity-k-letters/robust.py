import random,sys,itertools
random.seed(1)
exec(open('ord.py').read().split('k=3')[0])
O={0:0,1:1,2:2}
def rb(s): return r(bwt(s,O))
tests=[]
for n in (16,24,32,48):
    for _ in range(150):
        tests.append([random.randrange(3) for _ in range(n)])
# structured: products of runs, standard episturmian words
L=[0,1,2]
def mu(x,w): return [c2 for c in w for c2 in ([x] if c==x else [x,c])]
for m in range(1,8):
    for d in itertools.product(L,repeat=m):
        for z in L:
            w=[z]
            for x in reversed(d): w=mu(x,w)
            if len(w)<=80: tests.append(w)
for j in range(2,7):
    for p in itertools.permutations(L):
        tests.append([p[0]]*j+[p[1]]*j+[p[2]]*j+[p[1]]); tests.append(([p[0],p[1]]*j)+[p[2]]*j)
tests=[t for t in tests if len(set(t))>=1]
rt=[rb(t) for t in tests]
def D(phi):
    m=-99;wit=None
    for t,r0 in zip(tests,rt):
        img=[int(c) for x in t for c in phi[x]]
        d=rb(img)-r0
        if d>m:m=d;wit=t
    return m,wit
for line in open(sys.argv[1]):
    a,b,c,ds=line.split(); dl=list(map(int,ds.split(',')))
    if dl[6]!=dl[-1]: continue
    m,wit=D((a,b,c))
    print(a,b,c,dl[-1],m,'OK' if m<=dl[-1] else 'GROW',''.join('abc'[x] for x in wit) if m>dl[-1] else '')
