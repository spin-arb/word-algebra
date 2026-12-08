"""Checks of the stated theorem on box output: usage python3 -I check.py box20.out"""
import sys, collections
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
bad=0; c=collections.Counter()
for x,y,z,L,t,p in rows:
    assert L==4*x+2*y+z+6
    if x<y<z:
        bad+= (t,p)!=(x+y+z+3,2*x+y+z+4)
    c[(x<y<z, t<p)]+=1
    if x!=y and y!=z: bad+= p!=2*x+y+z+4
print('rows',len(rows),'(x<y<z, tau<pi) counts',dict(c),'formula failures',bad)
# best seven-block word per tau among tau<pi
best={}
for x,y,z,L,t,p in rows:
    if t<p and (t not in best or L>best[t][0]): best[t]=(L,[(x,y,z)])
    elif t<p and L==best[t][0]: best[t][1].append((x,y,z))
N=max(r[0] for r in rows)
for t in sorted(best):
    if t-3>N+2: break   # box only complete while x+y+z=t-3 fits: z<=N needs t-3<=... report all with caveat
    n,r=divmod(t-6,3)
    exp={0:(7*n+10,[(n,n+1,n+2)]),1:(7*n+11,[(n,n+1,n+3)]),2:(7*n+13,[(n,n+2,n+3)])}[r]
    print(t,best[t],'expected',exp,'ok' if best[t]==exp else 'FAIL')
