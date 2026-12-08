"""Discriminating mutations for check.py: each must make at least one frozen check fail.
Run: python3 mutate.py"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for mut, expect in (("top-row", "K2"), ("f-first", "K5"), ("reverse-only", "K7")):
    env = dict(os.environ, MUTATE=mut)
    out = subprocess.run([sys.executable, os.path.join(HERE, "check.py")], env=env,
                         capture_output=True, text=True).stdout
    fails = [l.split()[1] for l in out.splitlines() if l.startswith("FAIL ")]
    hit = any(f.startswith(expect) for f in fails)
    print(f"{'DISCRIMINATES' if hit else 'MISSED'} mutation {mut}: failing {sorted(set(fails))}")
