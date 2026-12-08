"""R1d (evidence, post-hoc conjecture test, written after reading r1b/r1c output).
H2: a word w with p = p(w) >= 3 has an interior run of p - 2 non-critical points iff
some letter c occurs exactly once in the root a_1..a_p and at least twice in w.
Tested on every binary word of length <= 18, every ternary word of length <= 11 and
every binary central word of length <= 60."""
from multiprocessing import Pool
from rp import words, r1_word, interior_gap, central_words


def h2(w, p):
    root = w[:p]
    return any(root.count(c) == 1 and w.count(c) >= 2 for c in set(w))


def chunk(args):
    k, n = args
    agree = 0
    dis = []
    for w in words(k, n):
        p, g, C = r1_word(w)
        if p < 3:
            continue
        t = interior_gap(n, C) == p - 2
        if t == h2(w, p):
            agree += 1
        else:
            dis.append((w, p, C, t))
    return k, n, agree, dis


if __name__ == "__main__":
    jobs = [(2, n) for n in range(3, 19)] + [(3, n) for n in range(3, 12)]
    with Pool(4) as pool:
        res = pool.map(chunk, jobs, chunksize=1)
    tot = 0
    for k, n, agree, dis in sorted(res):
        tot += len(dis)
        print(f"k={k} n={n}: agree {agree} disagree {len(dis)}", dis[:4])
    cw = central_words(60)
    cd = 0
    ca = 0
    for w in cw:
        p, g, C = r1_word(w)
        if p < 3:
            continue
        t = interior_gap(len(w), C) == p - 2
        if t == h2(w, p):
            ca += 1
        else:
            cd += 1
            print("central disagree", w, p, C, t)
    print("total disagreements (all words):", tot, "; central words: agree", ca, "disagree", cd)
