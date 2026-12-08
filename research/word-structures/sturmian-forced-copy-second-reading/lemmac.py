"""Lemma C check: every binary word w with a prefix of period p and length >= 4p - 1 has a forced
s-phrase starting before 2p (exhaustive over p <= 6 and all continuations of 6 letters), and the
length 4p - 1 cannot be lowered to 4p - 2 (a witness for each p <= 6). Run: python3 lemmac.py /path/to/sam"""
import itertools, subprocess, sys
SAM = sys.argv[1]
def forced_starts(word):
    out = subprocess.run([SAM, "full"], input=word.encode(), capture_output=True, check=True).stdout.decode()
    return [int(t.split()[1]) for t in out.split("\n") if t.startswith("O") and t.split()[3] == "1"]
cases = fails = 0
for p in range(1, 7):
    for u in itertools.product("ab", repeat=p):
        u = "".join(u); pre = (u * 5)[:4 * p - 1]
        for tail in itertools.product("ab", repeat=6):
            w = pre + "".join(tail); cases += 1
            if not any(x < 2 * p for x in forced_starts(w)): fails += 1
print(f"Lemma C: {cases} words (p <= 6, every period word, prefix length 4p-1, every 6-letter tail): failures {fails}")
for p in range(1, 7):
    wit = None
    for u in itertools.product("ab", repeat=p):
        u = "".join(u); pre = (u * 5)[:4 * p - 2]
        for tail in itertools.product("ab", repeat=6):
            w = pre + "".join(tail)
            if not any(x < 2 * p for x in forced_starts(w)): wit = w; break
        if wit: break
    print(f"  p = {p}: word with prefix of period p and length 4p-2 and no forced phrase before 2p: {wit}")
