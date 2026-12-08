#!/usr/bin/env python3
"""Cross-check desub.py against bf.py on a battery of small formulas (evidence only)."""
import itertools, subprocess, sys
level = sys.argv[1]
N, M = int(sys.argv[2]), int(sys.argv[3])
forms = set()
for n in range(2, 6):
    for w in itertools.product('ab', repeat=n):
        forms.add(''.join(w))
pats = sorted(f for f in forms if f[0] == 'a' and 'b' in f)
cands = ['aa', 'aaa', 'aba', 'abab', 'ababa', 'abba', 'aabb'] + pats[:]
two = [p + '.' + r for p in ['ab', 'aba', 'abb'] for r in ['ba', 'bab', 'bba', 'baab', 'aab']]
three = ['ab.bc.ca', 'ab.ba.ac', 'ab.bacbc', 'ab.bcbac', 'ab.cacbc', 'aba.bcac', 'ab.acbca', 'ab.cbcac', 'abc.bca', 'abc.cab.bca', 'ab.ac.ba.ca.cb', 'abcab', 'abcba', 'abacbc']
for f in sorted(set(cands)) + two + three:
    d = subprocess.run(['timeout', '300', 'python3', 'desub.py', level, f], capture_output=True, text=True).stdout
    verdict = 'PROVED' if 'PROVED' in d else ('TERMINAL' if 'TERMINAL' in d else 'TIMEOUT')
    b = subprocess.run(['python3', 'bf.py', level, f, str(N), str(M)], capture_output=True, text=True).stdout.strip()
    found = not b.endswith('NONE')
    flag = 'CONTRADICTION' if (verdict == 'PROVED' and found) else ('unconfirmed' if verdict == 'TERMINAL' and not found else 'ok')
    print(f, verdict, 'bf:', b.split('->')[1].strip(), flag, flush=True)
