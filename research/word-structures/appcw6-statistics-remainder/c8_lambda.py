"""C8: Tables 6.1-6.2 (p. 310) recomputed on NCBI NC_001416.1. Usage: c8_lambda.py FASTA. See LOG.md.
The genome file is not vendored; its sha256 is printed and recorded in runs/c8.txt."""
import sys, hashlib, math
from asym import Asym, sigma_l2_printed

TABLE61 = {  # w: (N, N^1, sigma1, score1, rank1, N^2, sigma2, score2, rank2) as printed, p. 310
    'ctag': (14, 101.8, 9.5, -9.21, 2, 28.7, 4.7, -3.10, 27), 'tagt': (71, 104.0, 9.6, -3.42, 57, 47.3, 5.8, 4.07, 246),
    'ccat': (218, 191.1, 12.6, 2.12, 180, 168.6, 10.0, 4.94, 253), 'gctg': (406, 255.2, 14.3, 10.52, 254, 394.6, 11.9, 0.96, 170),
    'ccgg': (328, 169.7, 12.0, 13.16, 256, 273.5, 11.6, 4.68, 252)}
TABLE62 = {'tag': (217, 481.2, 17.6, -15.04, 1), 'cat': (803, 869.4, 21.6, -3.07, 18), 'cca': (675, 706.5, 19.9, -1.58, 25),
           'agt': (595, 590.2, 19.1, 0.25, 34), 'gct': (856, 806.6, 20.7, 2.39, 46), 'cgg': (963, 772.1, 21.0, 9.10, 60),
           'ccg': (884, 684.3, 19.7, 10.15, 61), 'ctg': (1169, 802.4, 20.8, 17.63, 63)}

def main(path):
    raw = open(path, 'rb').read()
    print('genome file sha256', hashlib.sha256(raw).hexdigest())
    s = ''.join(l.strip() for l in raw.decode().splitlines() if not l.startswith('>')).lower()
    n = len(s)
    print('length', n)
    cnt = {}
    for k in range(1, 5):
        for i in range(n - k + 1):
            cnt[s[i:i + k]] = cnt.get(s[i:i + k], 0) + 1
    N = lambda w: cnt.get(w, 0)
    A = 'acgt'
    # fitted M1 chain: pi(a, b) = N(ab)/N(a.) with N(a.) = sum_b N(ab); mu = N(a)/n
    Na = {a: sum(N(a + b) for b in A) for a in A}
    P = {a: {b: N(a + b) / Na[a] for b in A} for a in A}
    mu1 = {a: N(a) / n for a in A}
    As = Asym(A, P, mu1, 1.0, 0.0)
    def nhat(w, m):
        num = math.prod(N(w[j:j + m + 1]) for j in range(len(w) - m))
        den = math.prod(N(w[j:j + m]) for j in range(1, len(w) - m))
        return num / den
    def scores(w):
        out = []
        for m in (1, 2):
            if m > len(w) - 2:
                continue
            nh = nhat(w, m)
            if m == len(w) - 2:
                # plug-in: the word itself at its model value N^_m(w)/n, its proper factors at their frequencies
                prob = lambda x, w=w, nh=nh: nh / n if x == w else N(x) / n
                sig = math.sqrt(n * sigma_l2_printed(prob, w, w))
                sig_ind = math.sqrt(n * As.Sigma(w, w, m)) if m == 1 else None
            else:
                sig = sig_ind = math.sqrt(n * As.Sigma(w, w, m))
            out.append((m, nh, sig, sig_ind, (N(w) - nh) / sig))
        return out
    print('Table 6.1 (printed | recomputed: N, N^m, sigma_m [printed-formula plug-in; independent fitted-chain route], score)')
    for w, t in TABLE61.items():
        print(' ', w, 'printed', t)
        for m, nh, sig, si, sc in scores(w):
            print(f'    M{m}: N={N(w)} N^={nh:.1f} sigma={sig:.2f}' + (f' [{si:.2f}]' if si else '') + f' score={sc:.2f}')
    print('Table 6.2 (M1, maximal model for 3-letter words)')
    for w, t in TABLE62.items():
        m, nh, sig, si, sc = scores(w)[0]
        print(f'  {w} printed {t} | N={N(w)} N^1={nh:.1f} sigma1={sig:.2f} [{si:.2f}] score={sc:.2f}')
    # ranks among all 4^l words under each model
    for l, ms in ((3, (1,)), (4, (1, 2))):
        import itertools
        ws = [''.join(t) for t in itertools.product(A, repeat=l)]
        for m in ms:
            sc = {w: [x for x in scores(w) if x[0] == m][0][4] for w in ws}
            order = sorted(ws, key=lambda w: sc[w])
            tab = TABLE62 if l == 3 else TABLE61
            print(f'  ranks l={l} M{m}:', {w: order.index(w) + 1 for w in tab})

if __name__ == '__main__':
    main(sys.argv[1])
