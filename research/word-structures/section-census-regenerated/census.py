"""Regenerate the section-level census of PR #55 against the current tree.

Run from the repository root: python3 research/word-structures/section-census-regenerated/census.py
Reads denominators-pr55.tsv (frozen at PR #55 head 781c1ae) and the output of cite.py
(unchanged from PR #55) on the current tree; writes a TSV to stdout.
"""
import json
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, '-I', os.path.join(here, 'cite.py')],
                     capture_output=True, text=True, check=True).stdout.splitlines()
cited = json.loads(out[0])
unattributed = int(out[1].split()[1])
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(here, 'denominators-pr55.tsv'))]
hdr, rows = rows[0], rows[1:]
print('\t'.join(['target', 'unit', 'denominator', 'cited_pr55', 'cited_now', 'sections_now']))
tot = {}
for r in rows:
    d = dict(zip(hdr, r))
    work, ch = d['target'].rsplit('-', 1)
    if d['unit'] != 'sections':
        now, secs = 'n/a', 'no section denominator (printed pages only)'
    else:
        n = int(d['denominator'])
        s = [m for m in cited.get(work, {}).get(ch, []) if 1 <= m <= n]
        now, secs = str(len(s)), ','.join('%s.%d' % (ch, m) for m in s) or '-'
        t = tot.setdefault(work, [0, 0, 0])
        t[0] += len(s); t[1] += n; t[2] += int(d['cited'])
    print('\t'.join([d['target'], d['unit'], d['denominator'], d['cited'], now, secs]))
for w, (c, n, old) in tot.items():
    print('# total %s: %d of %d sections cited now (PR #55: %d)' % (w, c, n, old))
print('# unattributed section citations (no registry token within 400 characters): %d' % unattributed)
