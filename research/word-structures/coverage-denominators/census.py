"""Regenerated census (7 December 2026): cite.py's frozen attribution rule, unchanged, against the
current tree, intersected with the section denominators of denominators.tsv (unit n.m, 1 <= m <= count).
Run from the repository root: python3 -I research/word-structures/coverage-denominators/census.py"""
import csv, json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, "-I", os.path.join(here, "cite.py")], capture_output=True, text=True, check=True).stdout.splitlines()
cited, unattributed = json.loads(out[0]), out[1]
print("target\tunit\tdenominator\tcited\tcited_sections\toutside_denominator")
for row in csv.DictReader(open(os.path.join(here, "denominators.tsv")), delimiter="\t"):
    work, ch = row["target"].rsplit("-", 1)
    secs = set(cited.get(work, {}).get(ch, []))
    if row["unit"] != "sections":
        print(f"{row['target']}\t{row['unit']}\t{row['denominator']}\tunknown\t-\t{','.join(map(str, sorted(secs))) or '-'}")
        continue
    n = int(row["denominator"])
    inside = sorted(s for s in secs if 1 <= s <= n)
    outside = sorted(s for s in secs if not 1 <= s <= n)
    print(f"{row['target']}\tsections\t{n}\t{len(inside)}\t{','.join(f'{ch}.{s}' for s in inside) or '-'}\t{','.join(f'{ch}.{s}' for s in outside) or '-'}")
print(f"# {unattributed}")
