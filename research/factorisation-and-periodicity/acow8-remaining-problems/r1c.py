"""R1c (evidence, post-hoc observation test): for binary central words of length <= 60 with
periods p < q coprime and p >= 3, is interior-tightness equivalent to q >= 2p - 1?"""
from rp import central_words, r1_word, interior_gap
cw = central_words(60)
agree = disagree = 0
for w, (p, q) in sorted(cw.items(), key=lambda x: len(x[0])):
    pw, g, C = r1_word(w)
    if pw < 3:
        continue
    t = interior_gap(len(w), C) == pw - 2
    h = q >= 2 * pw - 1
    if t == h:
        agree += 1
    else:
        disagree += 1
        print("disagree", w, p, q, pw, C)
print("central words p>=3 length<=60:", agree + disagree, "agree", agree, "disagree", disagree)
