import sys
w=open(sys.argv[1]).read().strip()
LM=int(sys.argv[2])
def tryfp(x,ls):
    # x should equal sigma(x); sigma(a) defined by parsing
    sig={}; pos=0; i=0
    while pos<len(x)-60 and i<len(x):
        a=x[i]
        if a not in sig:
            L=ls[int(a)]
            sig[a]=x[pos:pos+L]
        s=sig[a]
        if x[pos:pos+len(s)]!=s[:max(0,min(len(s),len(x)-pos))]: return None
        pos+=len(s); i+=1
    if pos>=len(x)-60 and len(sig)==3: return sig
    return None
found=0
for sh in range(0,40):
    x=w[sh:]
    for l0 in range(1,LM+1):
        for l1 in range(1,LM+1):
            for l2 in range(1,LM+1):
                if l0+l1+l2<=3: continue
                r=tryfp(x,(l0,l1,l2))
                if r: print('shift',sh,r); found+=1
print('found',found)
