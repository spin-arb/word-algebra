"""Checks K1-K7 frozen in LOG.md (synthesis pass b9716c, x-marked morphisms).

Letters are small ints. An order is a tuple `rank` with rank[a] the position of a.
Run: python3 -I check.py [K1 K2 ...]   (default: all). Output is deterministic.
"""
import itertools, random, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, '..', '..', 'transformations-and-realisations', 'bwt-run-sensitivity-k-letters')


def bwt(u, rank):
    """Naive BWT: sort all rotations of u (primitive) under rank, read last letters."""
    n = len(u)
    rots = [u[i:] + u[:i] for i in range(n)]
    rots.sort(key=lambda r: [rank[c] for c in r])
    return tuple(r[-1] for r in rots)


def runs(L):
    return sum(1 for i in range(len(L)) if i == 0 or L[i] != L[i - 1])


def lyndon(alpha, nmax):
    """All Lyndon words over sorted list alpha with length <= nmax (Duval)."""
    k = len(alpha)
    w = [-1]
    out = []
    while w:
        w[-1] += 1
        out.append(tuple(alpha[i] for i in w))
        m = len(w)
        while len(w) < nmax:
            w.append(w[len(w) - m])
        while w and w[-1] == k - 1:
            w.pop()
    return out


def is_primitive(u):
    n = len(u)
    return all(u != u[d:] + u[:d] for d in range(1, n) if n % d == 0)


def apply(phi, w):
    return tuple(c for b in w for c in phi[b])


class Keys:
    """Key data of an x-marked morphism phi (dict b -> image tuple) under order rank on A."""

    def __init__(self, phi, x, rank, B):
        self.phi, self.x, self.rank, self.B = phi, x, rank, B
        v = {b: phi[b][1:] for b in B}
        self.v = v
        self.lam = {b: phi[b][-1] for b in B}
        # <_phi on B
        keyB = sorted(B, key=lambda b: [rank[c] for c in phi[b] + (x,)])
        self.rank_phi = {b: i for i, b in enumerate(keyB)}
        suff = set()
        for b in B:
            for j in range(len(v[b])):
                suff.add(v[b][j:])
        self.inter = {}
        for s in suff:
            Bs = [b for b in B if len(v[b]) >= len(s) and v[b][len(v[b]) - len(s):] == s]
            rho = {b: phi[b][len(phi[b]) - len(s) - 1] for b in Bs}
            self.inter[s] = (Bs, rho)
        pad = max([len(s) for s in suff] + [0]) + 2
        self.order = sorted(suff, key=lambda s: [rank[c] for c in s + (x,) * pad])

    def predict(self, w):
        L = bwt(w, self.rank_phi)
        x, rank = self.x, self.rank
        out = []
        for s in self.order:
            if rank[s[0]] < rank[x]:
                Bs, rho = self.inter[s]
                out += [rho[b] for b in L if b in rho]
        out += [self.lam[b] for b in L]
        for s in self.order:
            if rank[s[0]] > rank[x]:
                Bs, rho = self.inter[s]
                out += [rho[b] for b in L if b in rho]
        return tuple(out), L

    def separators(self, b, c):
        seps = []
        if self.lam[b] != self.lam[c]:
            seps.append('block')
        for s, (Bs, rho) in self.inter.items():
            if b in rho and c in rho and rho[b] != rho[c]:
                seps.append(s)
        return seps

    def predicted_separator(self, b, c):
        if self.lam[b] != self.lam[c]:
            return 'block'
        vb, vc = self.v[b], self.v[c]
        t = 0
        while t < min(len(vb), len(vc)) and vb[-1 - t] == vc[-1 - t]:
            t += 1
        return vb[len(vb) - t:]

    def kstar(self):
        vs = [self.v[b] for b in self.B]
        t = 0
        while all(len(v) > t for v in vs) and len({v[-1 - t] for v in vs}) == 1:
            t += 1
        return 'block' if t == 0 else vs[0][len(vs[0]) - t:]

    def G(self):
        ks = self.kstar()
        rho = self.lam if ks == 'block' else self.inter[ks][1]
        return len(set(rho[b] for b in self.B)) == len(self.B)

    def all_keys(self):
        yield 'block', list(self.B), self.lam
        for s, (Bs, rho) in self.inter.items():
            yield s, Bs, rho


def words_over(alpha, lo, hi):
    for n in range(lo, hi + 1):
        yield from itertools.product(alpha, repeat=n)


def marked_morphisms(A, B, maxv):
    """All injective x-marked phi: B -> A^+ with sum |v_b| <= maxv."""
    for x in A:
        rest = [a for a in A if a != x]
        vwords = list(words_over(rest, 0, maxv))
        for vs in itertools.product(vwords, repeat=len(B)):
            if sum(map(len, vs)) > maxv or len(set(vs)) < len(vs):
                continue
            yield x, {b: (x,) + vs[i] for i, b in enumerate(B)}


def orders(A):
    for p in itertools.permutations(A):
        rank = {a: i for i, a in enumerate(p)}
        yield rank


def ranges():
    yield (0, 1), (0, 1), 4, 9
    yield (0, 1, 2), (0, 1, 2), 4, 7
    yield (0, 1, 2), (0, 1), 4, 9


def K1_to_K4():
    st = dict(K1=[0, 0], K2=[0, 0], K3i=[0, 0], K3ii=[0, 0], K4=[0, 0], K4d=[0, 0])
    nphi = 0
    for A, B, maxv, nmax in ranges():
        W = lyndon(list(B), nmax)
        for x, phi in marked_morphisms(A, B, maxv):
            nphi += 1
            for rank in orders(A):
                K = Keys(phi, x, rank, B)
                rankB = {b: rank[b] for b in B}
                # K2 separation lemma (depends on rank only through nothing; run per order anyway)
                for b, c in itertools.combinations(B, 2):
                    seps = K.separators(b, c)
                    st['K2'][0] += 1
                    if seps != [K.predicted_separator(b, c)]:
                        st['K2'][1] += 1
                        print('K2 FAIL', phi, x, rank, b, c, seps)
                lam_inj = len(set(K.lam.values())) == len(B)
                inter_const = all(len(set(rho.values())) <= 1 for (_, rho) in K.inter.values())
                st['K3i'][0] += 1
                if lam_inj != inter_const:
                    st['K3i'][1] += 1
                    print('K3i FAIL', phi, x)
                capK = sum(len(set(rho[b] for b in Bs)) for _, Bs, rho in K.all_keys())
                Gok = K.G()
                rphi = [K.rank_phi[b] for b in sorted(B, key=lambda b: rank[b])]
                order_ok = rphi == sorted(rphi) or rphi == sorted(rphi, reverse=True)
                if len(B) == 2:
                    st['K4d'][0] += 1
                    if not (Gok and order_ok):
                        st['K4d'][1] += 1
                        print('K4d FAIL', phi, x, rank)
                Nint = len(K.inter)
                for w in W:
                    img = apply(phi, w)
                    lhs = bwt(img, rank)
                    rhs, L = K.predict(w)
                    st['K1'][0] += 1
                    if lhs != rhs:
                        st['K1'][1] += 1
                        if st['K1'][1] <= 5:
                            print('K1 FAIL', phi, x, rank, w, lhs, rhs)
                    if list(L) == sorted(L, key=lambda b: -K.rank_phi[b]):
                        st['K3ii'][0] += 1
                        if runs(lhs) > capK:
                            st['K3ii'][1] += 1
                            print('K3ii FAIL', phi, x, rank, w)
                    if Gok and order_ok:
                        d = runs(lhs) - runs(bwt(w, rankB))
                        st['K4'][0] += 1
                        if not (0 <= d <= Nint):
                            st['K4'][1] += 1
                            print('K4 FAIL', phi, x, rank, w, d, Nint)
    print('morphisms (x-marked, injective) in range M:', nphi)
    for k, (n, f) in st.items():
        print(f'{k}: cases {n}, failures {f}')


def K3post():
    """Post-freeze (LOG: K3ii rule defect). For w perfectly clustering under <_phi:
    r(BWT phi w) <= sum_K r(rho_K(B_K listed in decreasing <_phi order)) <= sum_K |B_K| = ||phi||."""
    n = f1 = f2 = 0
    for A, B, maxv, nmax in ranges():
        W = lyndon(list(B), nmax)
        for x, phi in marked_morphisms(A, B, maxv):
            for rank in orders(A):
                K = Keys(phi, x, rank, B)
                dec = lambda Bs: sorted(Bs, key=lambda b: -K.rank_phi[b])
                tight = sum(runs(tuple(rho[b] for b in dec(Bs))) for _, Bs, rho in K.all_keys())
                tot = sum(len(phi[b]) for b in B)
                for w in W:
                    rhs, L = K.predict(w)
                    if list(L) != dec(L):
                        continue
                    n += 1
                    r = runs(bwt(apply(phi, w), rank))
                    f1 += r > tight
                    f2 += tight > tot
    print(f'K3post: clustering cases {n}, failures of r <= sum_K r(rho_K(decreasing B_K)) {f1}, of that sum <= ||phi|| {f2}')


def parse(img):
    return tuple(int(c) for c in img)


def K5():
    screen = [l.split() for l in open(os.path.join(CENSUS, 'screen-n10.out'))]
    rob = [l.split() for l in open(os.path.join(CENSUS, 'robust.out'))]
    ok = {tuple(p[:3]) for p in rob if p[5] == 'OK'}
    cov = {tuple(l.split()) for l in open(os.path.join(CENSUS, 'criterionC-covered.txt')) if l.strip()}
    bounded = ok | cov
    rank = {0: 0, 1: 1, 2: 2}
    B = (0, 1, 2)
    tally = {}
    disagree = []
    nmarked = 0
    for p in screen:
        m = tuple(p[:3])
        imgs = [parse(s) for s in m]
        cand = None
        for x in B:
            if all(im[0] == x and x not in im[1:] for im in imgs):
                cand = (x, {b: imgs[b] for b in B}, 'initial')
                break
            if all(im[-1] == x and x not in im[:-1] for im in imgs):
                cand = (x, {b: (x,) + imgs[b][:-1] for b in B}, 'final')
                break
        if cand is None:
            continue
        nmarked += 1
        x, phi, kind = cand
        K = Keys(phi, x, rank, B)
        rphi = [K.rank_phi[b] for b in B]
        order_ok = rphi == sorted(rphi) or rphi == sorted(rphi, reverse=True)
        pred = K.G() and order_ok
        obs = m in bounded
        key = (K.G(), order_ok, obs)
        tally[key] = tally.get(key, 0) + 1
        if pred != obs:
            disagree.append((m, kind, K.G(), order_ok, obs))
    print('census morphisms:', len(screen), ' marked (initial or final):', nmarked)
    print('tally (G, order in {<,>}, census bounded-looking): count')
    for k in sorted(tally):
        print('  ', k, tally[k])
    print('disagreements with prediction (bounded iff G and order):', len(disagree))
    for d in disagree:
        print('  ', d)


def K6():
    rank = {0: 0, 1: 1}
    phi = {0: (0, 1), 1: (0,)}
    E = {0: 1, 1: 0}
    n_pr = n_e = tot = 0
    first_fail = None
    for n in range(1, 13):
        for w in itertools.product((0, 1), repeat=n):
            if not is_primitive(w):
                continue
            tot += 1
            lhs = bwt(apply(phi, w), rank)
            Lr = bwt(w, rank)[::-1]
            a = (0,) * w.count(0)
            if lhs == Lr + a:
                n_pr += 1
            elif first_fail is None:
                first_fail = (w, lhs, Lr + a)
            if lhs == tuple(E[c] for c in Lr) + a:
                n_e += 1
    print('primitive binary words n<=12:', tot)
    print('printed form bwt(w)^R a^|w|_a holds:', n_pr, ' first failure (w, bwt(phi w), printed):', first_fail)
    print('E-corrected form E(bwt(w)^R) a^|w|_a holds:', n_e)


def K7():
    A = (0, 1, 2)
    rank = {0: 0, 1: 1, 2: 2}
    Wn = {n: [w for w in lyndon([0, 1, 2], n) if len(w) == n] for n in range(4, 11)}
    seen = 0
    grow = 0
    rows = []
    for x, phi in marked_morphisms(A, A, 5):
        if sum(len(phi[b]) - 1 for b in A) < 4:
            continue
        K = Keys(phi, x, rank, A)
        rphi = [K.rank_phi[b] for b in A]
        order_ok = rphi == sorted(rphi) or rphi == sorted(rphi, reverse=True)
        if K.G() or not order_ok:
            continue
        seen += 1
        mx = []
        for n in range(4, 11):
            m = max(runs(bwt(apply(phi, w), rank)) - runs(bwt(w, rank)) for w in Wn[n])
            mx.append(m)
        g = mx[-1] > mx[3]
        grow += g
        rows.append((''.join(map(str, phi[0])), ''.join(map(str, phi[1])), ''.join(map(str, phi[2])), mx, 'growing' if g else 'flat'))
    print('ternary x-marked endomorphisms, sum|v| in {4,5}, failing G, order in {<,>}:', seen, ' growing:', grow)
    for r in rows:
        if r[-1] == 'flat':
            print('  flat:', r)
    for r in rows[:5]:
        print('  sample:', r)


if __name__ == '__main__':
    todo = sys.argv[1:] or ['K1', 'K5', 'K6', 'K7']
    if 'K1' in todo:
        K1_to_K4()
    if 'K3post' in todo:
        K3post()
    if 'K5' in todo:
        K5()
    if 'K6' in todo:
        K6()
    if 'K7' in todo:
        K7()
