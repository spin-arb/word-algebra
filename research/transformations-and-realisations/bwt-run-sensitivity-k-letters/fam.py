exec(open('ord.py').read().split('k=3')[0])
O1={'a':0,'b':1,'c':2}; O2={'a':0,'c':1,'b':2}
def rr(s,O): return r(bwt(list(s),O))
fams={'a(bc)^j':lambda j:'a'+'bc'*j,'a b^j c^j':lambda j:'a'+'b'*j+'c'*j,'(ab)^j(ac)^j':lambda j:'ab'*j+'ac'*j,
'a^j b^j c^j b':lambda j:'a'*j+'b'*j+'c'*j+'b', '(acb)^j..':lambda j:'acb'*j+'a', 'prod_i a c^i b':lambda j:''.join('a'+'c'*i+'b' for i in range(1,j+1)),
'prod_i a b^i c':lambda j:''.join('a'+'b'*i+'c' for i in range(1,j+1)),'prod_i b a^i c':lambda j:''.join('b'+'a'*i+'c' for i in range(1,j+1)),
'prod_i c a^i b':lambda j:''.join('c'+'a'*i+'b' for i in range(1,j+1)),'prod ab^ic a':lambda j:''.join('ab'*i+'c' for i in range(1,j+1))}
for name,f in fams.items():
    print(name,[(len(f(j)),rr(f(j),O1),rr(f(j),O2)) for j in range(1,8)])
