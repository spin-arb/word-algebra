exec(open('ord.py').read().split('k=3')[0])
k=3
for n in range(4,13):
    best=-1;wits=[]
    for w in gen(3,n):
        d=r(bwt(list(w),{0:0,2:1,1:2}))-r(bwt(list(w),{0:0,1:1,2:2}))
        if d>best: best=d;wits=[w]
        elif d==best: wits.append(w)
    print(n,best,len(wits),[''.join('abc'[c] for c in x) for x in wits[:6]])
