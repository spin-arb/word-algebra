import sys
w=open(sys.argv[1]).read().strip()
w=w[int(sys.argv[2]):]
def canon(s):
    d={};o=[]
    for ch in s:
        if ch not in d: d[ch]=len(d)
        o.append(d[ch])
    return tuple(o)
def derived(w,L):
    u=w[:L]; pos=[i for i in range(len(w)-L+1) if w[i:i+L]==u]
    rets=[w[pos[i]:pos[i+1]] for i in range(len(pos)-1)]
    d={};seq=[]
    for r in rets:
        if r not in d: d[r]=len(d)
        seq.append(d[r])
    return d,seq
res=[]
for L in range(1,200):
    d,seq=derived(w,L)
    if len(seq)<30: break
    res.append((L,len(d),canon(seq)))
    print(L,len(d),len(seq),''.join(chr(97+x) for x in seq[:60]))
# compare derived sequences pairwise on common prefix
seen={}
for L,k,c in res:
    for L2,k2,c2 in res:
        if L2<L and k==k2:
            m=min(len(c),len(c2))
            if m>=30 and c[:m]==c2[:m]:
                print('same derived (prefix %d): L=%d and L=%d, %d return words'%(m,L2,L,k)); break
