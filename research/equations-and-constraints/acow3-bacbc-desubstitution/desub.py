#!/usr/bin/env python3
"""Desubstitution closure for formulas in uniform morphic words (see LOG.md, Method).

Usage:
  desub.py WORD FORMULA          WORD in {hb4, b4, tm}; FORMULA like ab.bacbc
  desub.py WORD FORMULA --states FILE   also write the closure
  desub.py WORD FORMULA --long   (test option) at the start state every image is long

A level is (y, g, pre): the word y = g(x) with g q-uniform and injective, x the
fixed point of the base morphism, and pre the level of x.  Levels used:
  b4:  y = b4, g = phi (0->01,1->21,2->03,3->23), pre = b4
  hb4: y = h(b4), g = h (0->00112,1->10122,2->00221,3->20211), pre = b4
  tm:  y = Thue-Morse, g = mu (0->01,1->10), pre = tm

A state is a frozenset of fragments; a fragment is a tuple of items, an int
for a variable and a one-character str for a constant letter.  Output: either
PROVED (finite closure, no terminal state passes) or a list of terminal
states that passed the factor test (each a candidate occurrence).
"""
import sys
from functools import lru_cache
from itertools import permutations, product

PHI = {'0': '01', '1': '21', '2': '03', '3': '23'}
H = {'0': '00112', '1': '10122', '2': '00221', '3': '20211'}
MU = {'0': '01', '1': '10'}

# base fixed points: name -> (morphism, first letter)
BASES = {'b4': (PHI, '0'), 'tm': (MU, '0')}
# levels: name -> (outer morphism g, base name of the preimage, preimage level)
LEVELS = {'b4': (PHI, 'b4', 'b4'), 'hb4': (H, 'b4', 'b4'), 'tm': (MU, 'tm', 'tm')}


def apply(m, v):
    return ''.join(m[c] for c in v)


@lru_cache(maxsize=None)
def base_factors(base, n):
    """Exact set of length-n factors of the fixed point of BASES[base]."""
    m, a = BASES[base]
    q = len(m[a])
    if n == 0:
        return frozenset([''])
    if n == 1:
        return frozenset(c for f in base_factors(base, 2) for c in f)
    if n == 2:
        u = apply(m, a)
        s = {u[i:i + 2] for i in range(len(u) - 1)}
        while True:
            new = set(s)
            for f in s:
                im = apply(m, f)
                new |= {im[i:i + 2] for i in range(len(im) - 1)}
            if new == s:
                return frozenset(s)
            s = new
    k = -(-(n - 1) // q) + 1
    assert k < n
    out = set()
    for v in base_factors(base, k):
        im = apply(m, v)
        out |= {im[i:i + n] for i in range(len(im) - n + 1)}
    return frozenset(out)


@lru_cache(maxsize=None)
def level_factors_with_phase(level, n):
    """dict: factor of length n of the level word -> set of residues mod q at which it occurs."""
    g, base, _ = LEVELS[level]
    q = len(next(iter(g.values())))
    k = -(-(n - 1) // q) + 1
    out = {}
    for v in base_factors(base, k):
        im = apply(g, v)
        for i in range(len(im) - n + 1):
            out.setdefault(im[i:i + n], set()).add(i % q)
    return out


def is_factor(level, u):
    return u in level_factors_with_phase(level, len(u))


@lru_cache(maxsize=None)
def sync_length(level):
    L = 1
    while True:
        if all(len(p) == 1 for p in level_factors_with_phase(level, L).values()):
            return L
        L += 1


def normalise(level, frags):
    frags = set(frags)
    # constant fragments: test and drop
    keep = set()
    for f in frags:
        if all(isinstance(t, str) for t in f):
            if not is_factor(level, ''.join(f)):
                return None
        else:
            keep.add(f)
    # maximal constant runs inside fragments must be factors
    for f in keep:
        run = ''
        for t in f + (0,):
            if isinstance(t, str):
                run += t
            else:
                if run and not is_factor(level, run):
                    return None
                run = ''
    # remove fragments that are contiguous pieces of another
    def contains(big, small):
        n, m = len(big), len(small)
        return any(big[i:i + m] == small for i in range(n - m + 1))
    keep = sorted(keep, key=len, reverse=True)
    red = []
    for f in keep:
        if not any(contains(g, f) for g in red):
            red.append(f)
    # canonical renaming of variables
    vs = sorted({t for f in red for t in f if isinstance(t, int)})
    best = None
    for perm in permutations(range(len(vs))):
        ren = dict(zip(vs, perm))
        k2 = tuple(sorted((tuple(ren[t] if isinstance(t, int) else t for t in f) for f in red), key=repr))
        if best is None or repr(k2) < repr(best):
            best = k2
    return (level, best)


def show(state):
    level, frags = state
    names = 'ABCDEFGH'
    return level + ':' + '.'.join(''.join(names[t] if isinstance(t, int) else t for t in f) for f in frags)


def substitute(frags, var, word):
    return tuple(tuple(c for t in f for c in ((list(word)) if t == var else [t])) for f in frags)


def runs_ok(level, frags):
    for f in frags:
        run = ''
        for t in f + (0,):
            if isinstance(t, str):
                run += t
            else:
                if run and not is_factor(level, run):
                    return False
                run = ''
    return True


def successors(state, stats, top_long=False):
    """Yield successor states; set stats['terminal'] list for passing terminal states."""
    level, frags = state
    g, base, pre = LEVELS[level]
    q = len(next(iter(g.values())))
    L = max(sync_length(level), 2 * q - 1)
    vs = sorted({t for f in frags for t in f if isinstance(t, int)})
    shortwords = [w for n in range(1, L) for w in sorted(level_factors_with_phase(level, n))]
    out = set()

    def assign(i, fr, longs):
        if i == len(vs):
            if not longs:
                st = normalise(level, fr)
                if st is not None:
                    stats['terminal'].append(st)
                return
            pullback(fr, longs)
            return
        v = vs[i]
        assign(i + 1, fr, longs + [v])
        for w in ([] if top_long else shortwords):
            fr2 = substitute(fr, v, w)
            if runs_ok(level, fr2):
                assign(i + 1, fr2, longs)

    inv = {b: a for a, b in g.items()}
    blocks = list(g.values())

    def pullback(fr, longs):
        # constant-only fragments: test, drop
        fr2 = []
        for f in fr:
            if all(isinstance(t, str) for t in f):
                if not is_factor(level, ''.join(f)):
                    return
            else:
                fr2.append(f)
        fr = fr2
        # enumerate residues (s_V, e_V)
        for res in product(range(q), repeat=2 * len(longs)):
            s = {v: res[2 * j] for j, v in enumerate(longs)}
            e = {v: res[2 * j + 1] for j, v in enumerate(longs)}
            ok = True
            starts = []
            for f in fr:
                # starting residue from first variable
                k = next(j for j, t in enumerate(f) if isinstance(t, int))
                p = (s[f[k]] - k) % q  # items before k are single letters
                p0 = p
                for t in f:
                    if isinstance(t, int):
                        if p != s[t]:
                            ok = False
                            break
                        p = e[t]
                    else:
                        p = (p + 1) % q
                if not ok:
                    break
                starts.append(p0)
            if not ok:
                continue
            # choices of sigma, tau
            sig_choices = [sorted({b[s[v]:] for b in blocks}) if s[v] else [''] for v in longs]
            tau_choices = [sorted({b[:e[v]] for b in blocks}) if e[v] else [''] for v in longs]
            for sig in product(*sig_choices):
                for tau in product(*tau_choices):
                    sg = dict(zip(longs, sig))
                    ta = dict(zip(longs, tau))
                    build(fr, starts, sg, ta, q)

    def decode(text):
        assert len(text) % q == 0
        outl = []
        for i in range(0, len(text), q):
            b = text[i:i + q]
            if b not in inv:
                return None
            outl.append(inv[b])
        return outl

    def build(fr, starts, sg, ta, q):
        per_frag = []
        for f, p0 in zip(fr, starts):
            # stream: list of tokens, text chars and ('core', v)
            toks = []
            for t in f:
                if isinstance(t, int):
                    toks.extend(sg[t])
                    toks.append(('core', t))
                    toks.extend(ta[t])
                else:
                    toks.append(t)
            # split into texts and cores
            texts, cores, cur = [], [], ''
            for t in toks:
                if isinstance(t, tuple):
                    texts.append(cur)
                    cores.append(t[1])
                    cur = ''
                else:
                    cur += t
            texts.append(cur)
            # leading: starts at residue p0; complete with block prefixes
            lead = texts[0]
            assert (p0 + len(lead)) % q == 0
            leads = [lead] if p0 == 0 else [b[:p0] + lead for b in blocks if b[p0:] == lead[:q - p0]]
            # len(lead) >= q - p0 when p0 != 0, since the first core starts at residue 0
            trail = texts[-1]
            r = len(trail) % q
            trails = [trail] if r == 0 else [trail + b[r:] for b in blocks if b[:r] == trail[len(trail) - r:]]
            options = []
            mids = []
            for tx in texts[1:-1]:
                d = decode(tx)
                if d is None:
                    return
                mids.append(d)
            for ld in leads:
                dl = decode(ld)
                if dl is None:
                    continue
                for tr in trails:
                    dt = decode(tr)
                    if dt is None:
                        continue
                    items = list(dl)
                    for j, c in enumerate(cores):
                        items.append(c)
                        if j < len(mids):
                            items.extend(mids[j])
                    items.extend(dt)
                    options.append(tuple(items))
            if not options:
                return
            per_frag.append(options)
        for combo in product(*per_frag):
            st = normalise(pre, combo)
            if st is not None:
                out.add(st)

    assign(0, tuple(frags), [])
    return out


def parse(formula):
    names = {}
    frags = []
    for part in formula.split('.'):
        frags.append(tuple(names.setdefault(c.lower(), len(names)) for c in part))
    return frags


def main():
    level, formula = sys.argv[1], sys.argv[2]
    start = normalise(level, parse(formula))
    edges = {}
    stats = {'terminal': []}
    if '--long' in sys.argv:
        # test option: the start state is expanded once with every variable long;
        # if it recurs as a successor it is expanded normally
        first = successors(start, stats, top_long=True)
        seen = set(first)
        todo = list(first)
    else:
        seen = {start}
        todo = [start]
    while todo:
        st = todo.pop()
        succ = successors(st, stats)
        edges[st] = succ
        for s2 in succ:
            if s2 not in seen:
                seen.add(s2)
                todo.append(s2)
        if len(seen) % 1000 == 0:
            print('states', len(seen), 'todo', len(todo), file=sys.stderr)
    print('formula', formula, 'level', level)
    for lv in sorted({s[0] for s in seen}):
        g = LEVELS[lv][0]
        q = len(next(iter(g.values())))
        print('level', lv, 'q', q, 'sync length', sync_length(lv), 'L', max(sync_length(lv), 2 * q - 1))
    print('closure states', len(seen), 'edges', sum(len(v) for v in edges.values()))
    term = sorted(set(stats['terminal']), key=repr)
    if term:
        print('TERMINAL states passing the factor test:', len(term))
        for t in term[:20]:
            print('  ', show(t))
    else:
        print('PROVED: no terminal state passes; the formula is avoided')
    if '--states' in sys.argv:
        with open(sys.argv[sys.argv.index('--states') + 1], 'w') as fh:
            for st in sorted(seen, key=repr):
                fh.write(show(st) + ' -> ' + ' | '.join(sorted(show(x) for x in edges[st])) + '\n')


if __name__ == '__main__':
    main()
