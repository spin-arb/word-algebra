import sys
src=open('thmC3.py').read().split('rho=lambda')[0]
exec(src)
rho=lambda phi: tuple(''.join(str(2-int(ch)) for ch in s) for s in phi)
def conjugates(phi):
    out=[tuple(phi)]; cur=tuple(phi)
    while len({s[-1] for s in cur})==1 and all(len(s)>=1 for s in cur):
        l=cur[0][-1]; cur=tuple(l+s[:-1] for s in cur)
        if cur in out: break
        out.append(cur)
    cur=tuple(phi)
    while len({s[0] for s in cur})==1:
        l=cur[0][0]; cur=tuple(s[1:]+l for s in cur)
        if cur in out: break
        out.append(cur)
    return out
def covered(phi):
    for c in conjugates(phi):
        for f in (c,rho(c)):
            h=hyp(f)
            if h is not None: return f,h
    return None
if __name__=='__main__':
    cov=[]
    for line in open(sys.argv[1]):
        phi=tuple(line.split()[:3]); 
        if covered(phi): cov.append(' '.join(phi))
    print('K',K,'covered',len(cov))
    open('criterionC-covered.txt','w').write('\n'.join(sorted(cov))+'\n')
