"""Canonical form of a formula under renaming, reversal, fragment order and deletion of a fragment that is a factor of another."""
import itertools,sys
def norm(frags):
    # rename letters by first occurrence over sorted-? try all orders of fragments
    best=None
    for perm in itertools.permutations(frags):
        m={};out=[]
        for f in perm:
            s=''
            for ch in f:
                if ch not in m: m[ch]=chr(97+len(m))
                s+=m[ch]
            out.append(s)
        k='.'.join(out)
        # sort fragments after renaming? keep perm order; choose min
        if best is None or (len(k),k)<(len(best),best): best=k
    return best
def canon(F):
    fr=F.split('.')
    # drop fragments that are factors of others
    fr=[f for f in fr if not any(f!=g and f in g for g in fr)]
    a=norm(fr); b=norm([f[::-1] for f in fr])
    return min(a,b)
rows="""abacadbc abaca.bc
abacadcb abaca.cb
abacbdad aba.bdad
abacbdbc abacb.bc
abacbdca abacb.ca
abacdadb aba.dadb
abacdbcb abac.bcb
abcacdba abcac.ba
abcacdcb abcac.cb
abcadbda ab.adbda
abcbadac abcba.ac
abcbadbd ab.badbd
abcbadca abcba.ca
abcbdadb ab.bdadb
abcbdbad ab.bdbad
abcbdcac abcb.cac
abcdadba ab.dadba
abcdadbd ab.dadbd
abcdbada ab.dbada
abcdbdad ab.dbdad"""
if __name__ == '__main__':
    from collections import defaultdict
    cl=defaultdict(list)
    for l in rows.splitlines():
        p,f=l.split(); cl[canon(f)].append(p)
    for k,v in cl.items(): print(k,v)
