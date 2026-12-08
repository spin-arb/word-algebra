"""Post-freeze observation (not a frozen check): least copy distances of forced s-phrases
on shifts T^k c. Are they return lengths of bispecial factors (B + 2, L3 of #133), and are
they standard lengths (E + 2 = {p_k}, P1 of #138)?"""
import check
SL = {"fib": [1] * 60, "2^w": [2] * 60, "3^w": [3] * 60, "(1,2)^w": [1, 2] * 30, "(2,1,3,1,2,2..)": [2, 1, 3, 1] + [2] * 60}
LEN, KMAX = 2500, 120
for name, dirs in SL.items():
    c = check.char_word(dirs, 60000)
    B = check.brute_B(c); E = check.brute_E(B)
    Bp2 = {b + 2 for b in B} | {1}
    Ep2 = {e + 2 for e in E} | {1}
    nf = inB = inE = 0
    notE = {}
    for k in range(KMAX):
        w = c[k:k + LEN]
        _, ph = check.sfact(w, True)
        for (x, ln, fresh) in ph:
            if fresh or x + ln >= LEN - 1:
                continue
            if w.find(w[x:x + ln], 0, x) >= 0:
                continue
            dist = min(x - j for j in range(x) if w[j:j + ln] == w[x:x + ln])
            nf += 1
            inB += dist in Bp2
            inE += dist in Ep2
            if dist not in Ep2:
                notE[dist] = notE.get(dist, 0) + 1
    print(f"{name}: shifts k<{KMAX}, prefix {LEN}: forced phrases {nf}; distance in B+2 or 1: {inB}; in E+2 or 1: {inE}; distances outside E+2: {dict(sorted(notE.items())[:8])}")
