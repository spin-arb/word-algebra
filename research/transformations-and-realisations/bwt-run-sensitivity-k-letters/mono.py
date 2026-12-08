import itertools,sys
MAXT=int(sys.argv[1]); fn=sys.argv[2]
L='012'
def mu(x): return tuple(x if y==x else x+y for y in L)
def tau(x): return tuple(x if y==x else y+x for y in L)
perms=[tuple(p) for p in itertools.permutations(L)]
rho=('2','1','0')
def comp(f,g): return tuple(''.join(f[int(c)] for c in g[i]) for i in range(3))
def closure(gens):
    idm=('0','1','2'); seen={idm}; fr=[idm]
    while fr:
        nf=[]
        for m in fr:
            for g in gens:
                h=comp(m,g)
                if sum(map(len,h))<=MAXT and h not in seen: seen.add(h); nf.append(h)
        fr=nf
    return seen
elem=[mu(x) for x in L]+[tau(x) for x in L]
M=closure(elem+[rho]); E=closure(elem+perms)
flat=set();grow=set();rows={}
for line in open(fn):
    a,b,c,d=line.split(); ds=list(map(int,d.split(',')))
    key=(a,b,c); rows[key]=ds
    (flat if ds[6]==ds[-1] else grow).add(key)
print('M',len(M),'E',len(E),'flat',len(flat))
print('M subset flat:',M<=flat|{('0','1','2')}, 'missing', sorted(M-flat)[:10])
print('E-M in flat:', sorted((E-M)&flat)[:10])
extra=flat-M
print('flat not in M:',len(extra))
for k in sorted(extra,key=lambda k:(sum(map(len,k)),k)): print(k,rows[k], 'inE' if k in E else '')
