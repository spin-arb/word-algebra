"""H6 (exploratory): block shape of the extremal witnesses, and the seven-block family
W(x,y,z) = a^x b a^y b a^x b a^z b a^x b a^y b a^x, which contains the Assous-Pouzet
words (x,y,z) = (n,n+1,n+2). For each tau, the longest family word with tau < pi,
compared with E_2(tau) from es_2_25_cap75.out.  usage: python3 -I shape.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from families import tau, period

def blocks(w):
    # run lengths of the majority letter between single minority letters, if that shape holds
    maj = max('ab', key=w.count)
    mino = 'b' if maj == 'a' else 'a'
    parts = w.split(mino)
    return parts and all(set(p) <= {maj} for p in parts), [len(p) for p in parts]

def W(x, y, z):
    return 'a'*x + 'b' + 'a'*y + 'b' + 'a'*x + 'b' + 'a'*z + 'b' + 'a'*x + 'b' + 'a'*y + 'b' + 'a'*x

E, wit = {}, {}
for line in open('es_2_25_cap75.out'):
    if line[0].isdigit():
        t, e, c, w = line.split('\t'); t = int(t); e = int(e)
        if e:
            E[t], wit[t] = e, w.strip()
print("# witness block structure (runs of the majority letter between single other letters)")
for t in sorted(wit):
    ok, bl = blocks(wit[t])
    print(t, E[t], wit[t], bl if ok else "not single-separator shape")

best = {}
for x in range(0, 12):
    for y in range(0, 16):
        for z in range(0, 18):
            w = W(x, y, z)
            if len(w) > 80:
                continue
            t, p = tau(w), period(w)
            if p > t and len(w) > best.get(t, (0,))[0]:
                best[t] = (len(w), (x, y, z), p)
print("# family W(x,y,z), x<=11, y<=15, z<=17, |w|<=80: longest with tau < pi")
print("tau\tE_2\tfamily_best\t(x,y,z)\tpi\tmatches")
for t in sorted(set(E) | set(best)):
    fb = best.get(t)
    print(t, E.get(t, '-'), fb[0] if fb else '-', fb[1] if fb else '-', fb[2] if fb else '-',
          (fb and t in E and fb[0] == E[t]), sep='\t')
