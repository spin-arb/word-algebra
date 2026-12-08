"""Exhaustive tau/pi of W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x over a box.
tau via failure function of every suffix; pi via failure function. usage: python3 -I box.py N"""
import sys
def failure(s):
    f=[-1]+[0]*len(s); k=-1
    for i,c in enumerate(s):
        while k>=0 and s[k]!=c: k=f[k]
        k+=1; f[i+1]=k
    return f
def tau(w):
    best=0
    for i in range(len(w)):
        if len(w)-i<=best: break
        f=failure(w[i:])
        for j in range(len(f)-1,best,-1):
            if f[j]==0: best=j; break
    return best
def period(w): return len(w)-failure(w)[len(w)]
def W(x,y,z): return 'a'*x+'b'+'a'*y+'b'+'a'*x+'b'+'a'*z+'b'+'a'*x+'b'+'a'*y+'b'+'a'*x
N=int(sys.argv[1])
for x in range(N+1):
  for y in range(N+1):
    for z in range(N+1):
      w=W(x,y,z); print(x,y,z,len(w),tau(w),period(w))
