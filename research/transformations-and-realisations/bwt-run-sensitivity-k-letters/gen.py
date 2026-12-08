import itertools,sys
MAXT=int(sys.argv[1])
def words(l): return [''.join(p) for p in itertools.product('012',repeat=l)]
def is_code(X):
    X=set(X)
    if len(X)<3: return False
    def quot(A,B):
        return {b[len(a):] for a in A for b in B if b.startswith(a) and len(b)>len(a)}
    S=quot(X,X); seen=set()
    while S:
        if '' in S or S&X: return False
        key=frozenset(S)
        if key in seen: return True
        seen.add(key)
        S=quot(S,X)|quot(X,S)
    return True
out=open('morph%d.txt'%MAXT,'w');n=0
for la in range(1,MAXT-1):
  for lb in range(1,MAXT-la):
    for lc in range(1,MAXT-la-lb+1):
      for A in words(la):
        for B in words(lb):
          for C in words(lc):
            if is_code([A,B,C]): out.write(f"{A} {B} {C}\n");n+=1
print(n)
