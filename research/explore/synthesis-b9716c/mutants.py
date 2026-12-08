"""Run each frozen mutant of LOG.md against check.py; a mutant is caught iff its run reports nonzero failures."""
import subprocess, sys
runs = {"m1": "K1", "m2": "K3", "m3": "K4", "m4": "K5"}
for m, only in runs.items():
    out = subprocess.run([sys.executable, "check.py", "--mutant", m, "--only", only], capture_output=True, text=True).stdout
    last = [l for l in out.splitlines() if l.startswith("TOTAL FAILURES")][-1]
    n = int(last.split()[2])
    print(f"{m} ({only}): {'CAUGHT' if n else 'SURVIVED'} | {last}")
