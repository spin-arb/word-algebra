"""R4: residual patterns of R3 against Ochem (2006), RAIRO ITA 40, Table 1 (2-avoidable ternary
patterns; Theorem 3.2). Only pattern words are taken from the paper. A residual q gets
literature mu = 2 when q is divisible by a Table 1 pattern or its reversal (mu non-increasing
for divisibility, acow-ms p. 108; mu invariant under reversal)."""
import sys
from classify_lib import divides, normal
OCHEM = ('AABAACBAAB AABACCB AABBA AABBCABBA AABBCAC AABBCBC AABBCC AABCBC AABCCAB AABCCBA ABAAB '
         'ABAACBC ABAACCB ABACACB ABACBC ABACCAB ABACCBA ABBACCA ABBACCB ABBCACB ABBCBAC ABBCBCA '
         'ABBCCCAB ABCAACB ABCACAB ABCACB ABCBBAC').lower().split()
assert len(OCHEM) == 27
table = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if not l.startswith(('#', 'pattern'))]
res = [r for r in table if 'residual' in r[9]]
print('pattern\tR3_verdict\tochem_divisor\tliterature')
for r in res:
    q = r[0]
    hit = next((P + ('' if divides(P, q) else ' (reversed)') for P in OCHEM
                if divides(P, q) or divides(P[::-1], q)), '')
    lit = 'mu=2 (Ochem 2006, Table 1, via divisibility)' if hit else 'not settled here'
    print(f'{q}\t{r[9]}\t{hit or "-"}\t{lit}')
