"""C6 (appended after the frozen rules): does w(1), the 4-letter fixed point of phi_1 from
research/equations-and-constraints/acow3-universal-avoider (a_i -> a_0 b_i, b_i -> a_1 b_i,
indices mod 2), avoid the Problem 3.3.4 pattern ab z1 bc z2 ca z3 ba z4 ac on a prefix?"""
import subprocess, sys
FP = sys.argv[1] if len(sys.argv) > 1 else "/tmp/findpat"
m = {"0": "02", "1": "03", "2": "12", "3": "13"}
w = "0"
while len(w) < 4000:
    w = "".join(m[c] for c in w)
for L in (500,):  # 1000 did not finish within 10 minutes
    W = w[:L].translate(str.maketrans("0123", "wxyz"))
    r = subprocess.run([FP, "abdbcecafbagac"], input=W, capture_output=True, text=True).stdout.strip()
    print(f"w(1) prefix {L}: pattern ab.z1.bc.z2.ca.z3.ba.z4.ac -> {r}")
