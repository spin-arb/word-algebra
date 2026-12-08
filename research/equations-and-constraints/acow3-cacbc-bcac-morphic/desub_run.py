#!/usr/bin/env python3
"""Run the merged desubstitution prover (research/equations-and-constraints/
acow3-bacbc-desubstitution/desub.py, unchanged, imported read-only) on two more
levels, the candidate avoiders found here:
  hb4c: y = h_c(b4), h_c = 0->00110, 1->02102, 2->01220, 3->22112  (for ab.cacbc)
  hb4a: y = h_a(b4), h_a = 0->0011, 1->0022, 2->0121, 3->0212      (for aba.bcac)
usage: desub_run.py LEVEL FORMULA [--states FILE] [--long]  (as desub.py)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'acow3-bacbc-desubstitution'))
import desub
desub.LEVELS['hb4c'] = ({'0': '00110', '1': '02102', '2': '01220', '3': '22112'}, 'b4', 'b4')
desub.LEVELS['hb4a'] = ({'0': '0011', '1': '0022', '2': '0121', '3': '0212'}, 'b4', 'b4')
if __name__ == '__main__':
    desub.main()
