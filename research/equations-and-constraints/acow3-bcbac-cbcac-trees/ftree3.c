/* ftree3.c = ftree2.c (acow3-four-variable-index-3-or-4, master 94c25d2) with three driver
   modes added; the matcher (append_ok, enc_t, tables) is byte-for-byte unchanged.
     SPLIT=d    : stop the DFS at depth d and print every surviving depth-d word as "PREFIX w";
                  the final line's node count then counts only nodes of depth < d.
     PREFIX=w   : append w letter by letter (each must survive), then run the same DFS below it;
                  the node count includes the node w itself.
     EST=s      : Knuth's (1975) random-path estimator of the node count, s independent paths;
                  prints mean, and the min and max per-path estimates (evidence, never a verdict).
   Exactness of the split: tree nodes = (SPLIT nodes) + sum over printed prefixes of (PREFIX nodes).
   Original header follows.

   Exact exhaustive search of K-letter words avoiding a two-fragment formula F1.F2
   whose variables satisfy vars(F1) subset of vars(F2) (variables a..c, at most 3).
   Written independently of ftree.c (#129) for speed; same definition:
   w encounters F1.F2 iff one non-erasing h makes h(F1) and h(F2) both factors of w.

   Incremental invariant, after each appended letter (word w of length n):
     T = set of all factors of w, indexed by (length, hash) -> a start position;
     P = set of h|vars(F1) for every occurrence h of F2 in w (as a factor).
   When letter n is appended:
     (1) add the n new factors (the suffixes) to T;
     (2) for every occurrence h of F2 ending at n: if h(F1) is in T, encounter;
         else add h|vars(F1) to P;
     (3) for every occurrence g of F1 ending at n: if g is in P, encounter.
   Every new encounter has its F2 occurrence or its F1 occurrence ending at n, so
   (2) and (3) find it. Every hash hit is verified letter by letter (memcmp) before it
   counts, so hash collisions can only cost time, never prune a word wrongly.
   Undo on backtrack restores T and P exactly (insertion logs).

   usage: ftree2 F1.F2 K NODECAP DEPTHCAP [SEED]
     SEED 0 (default): letters in order 0..K-1 (exhaustive DFS); SEED > 0 shuffles
     the order at every node (still exhaustive: every child is visited unless a cap stops).
   output: FORMULA K status nodes maxlen witness
     status: terminated (tree finite: every K-letter word longer than maxlen encounters
     the formula), nodecap, depthcap (a word of length DEPTHCAP avoiding the formula). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXD 4096
typedef unsigned long long u64;
static const u64 MOD = (1ULL << 61) - 1;
static u64 mulmod(u64 a, u64 b) { __uint128_t r = (__uint128_t)a * b; u64 lo = (u64)(r & MOD), hi = (u64)(r >> 61); u64 s = lo + hi; if (s >= MOD) s -= MOD; return s; }
static u64 B = 1000003ULL, PW[MAXD + 1], HP[MAXD + 1];
static int w[MAXD], n, K;
static u64 sub(int s, int l) { u64 x = HP[s + l] + MOD - mulmod(HP[s], PW[l]); if (x >= MOD) x -= MOD; return x; }
static u64 cat(u64 h1, u64 h2, int l2) { u64 x = mulmod(h1, PW[l2]) + h2; if (x >= MOD) x -= MOD; return x; }

/* open-addressing hash tables with insertion logs */
typedef struct { u64 key; int a, b, c; int used; } Ent;   /* a,b,c: payload (positions) */
typedef struct { Ent *t; u64 mask; int *log; int nlog, caplog; } Tab;
static void tinit(Tab *T, int bits) { if (T->t) free(T->t); T->t = calloc(1ULL << bits, sizeof(Ent)); T->mask = (1ULL << bits) - 1; T->caplog = 1 << 26; T->log = malloc(sizeof(int) * T->caplog); T->nlog = 0; }
static u64 mix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
/* find first slot with key; returns index or -1. Iterates over all equal keys via callback-free probe */
static long tfind(Tab *T, u64 key, long from) {
    u64 i = from < 0 ? (mix(key) & T->mask) : (((u64)from + 1) & T->mask);
    while (T->t[i].used) { if (T->t[i].key == key) return (long)i; i = (i + 1) & T->mask; }
    return -1;
}
static void tins(Tab *T, u64 key, int a, int b, int c) {
    u64 i = mix(key) & T->mask; while (T->t[i].used) i = (i + 1) & T->mask;
    T->t[i].used = 1; T->t[i].key = key; T->t[i].a = a; T->t[i].b = b; T->t[i].c = c;
    if (T->nlog >= T->caplog) { fprintf(stderr, "log overflow\n"); exit(3); }
    T->log[T->nlog++] = (int)i;
}
/* undo: entries are removed in reverse insertion order; linear probing with LIFO removal
   is exact because a later insert never sits before an earlier one in its probe chain
   unless the earlier one was already present when it was inserted. */
static void tundo(Tab *T, int to) { while (T->nlog > to) { int i = T->log[--T->nlog]; T->t[i].used = 0; } }

static Tab T, P, PB;   /* PB: images of the last variable of F1 over the recorded P entries (a filter only) */
static char F1[32], F2[32]; static int L1, L2;
static int inF1[3];
static int st[3], ln[3], bound[3];

static u64 keyT(int l, u64 h) { return h * 1315423911ULL ^ (u64)l * 0x9e3779b97f4a7c15ULL; }
/* is the image of F1 under the current binding a factor of w? verified. */
static int f1_image_is_factor(void) {
    u64 h = 0; int L = 0;
    for (int i = 0; i < L1; i++) { int v = F1[i] - 'a'; h = cat(h, sub(st[v], ln[v]), ln[v]); L += ln[v]; }
    u64 key = keyT(L, h);
    for (long i = tfind(&T, key, -1); i >= 0; i = tfind(&T, key, i)) {
        int s = T.t[i].a, ok = 1, p = s;
        for (int j = 0; j < L1 && ok; j++) { int v = F1[j] - 'a'; if (memcmp(&w[p], &w[st[v]], ln[v] * sizeof(int))) ok = 0; p += ln[v]; }
        if (ok) return 1;
    }
    return 0;
}
static u64 keyP(void) {
    u64 k = 0x12345;
    for (int v = 0; v < 3; v++) if (inF1[v]) k = mix(k ^ keyT(ln[v], sub(st[v], ln[v])) ^ (u64)v);
    return k;
}
static int inP(void) {
    u64 key = keyP();
    for (long i = tfind(&P, key, -1); i >= 0; i = tfind(&P, key, i)) {
        int pos[3] = {P.t[i].a, P.t[i].b, P.t[i].c}, ok = 1;
        /* payload per variable: start * MAXD + length; verified letter by letter */
        for (int v = 0; v < 3 && ok; v++) if (inF1[v]) {
            int s = pos[v] / MAXD, l = pos[v] % MAXD;
            if (l != ln[v] || memcmp(&w[s], &w[st[v]], l * sizeof(int))) ok = 0;
        }
        if (ok) return 1;
    }
    return 0;
}
static int lastv;
static int inPB(int v) {
    u64 key = keyT(ln[v], sub(st[v], ln[v]));
    for (long i = tfind(&PB, key, -1); i >= 0; i = tfind(&PB, key, i)) { int s = PB.t[i].a; if (PB.t[i].b == ln[v] && !memcmp(&w[s], &w[st[v]], ln[v] * sizeof(int))) return 1; }
    return 0;
}
static void addP(void) {
    if (inP()) return;
    if (!inPB(lastv)) tins(&PB, keyT(ln[lastv], sub(st[lastv], ln[lastv])), st[lastv], ln[lastv], 0);
    int pos[3] = {0, 0, 0};
    for (int v = 0; v < 3; v++) if (inF1[v]) pos[v] = st[v] * MAXD + ln[v];
    tins(&P, keyP(), pos[0], pos[1], pos[2]);
}
/* enumerate occurrences of fragment F (length LF) ending at 'end', matching right to left from index i;
   mode 2: F2 occurrence -> encounter test / record; mode 1: F1 occurrence -> P lookup.
   returns 1 on encounter */
static int JUMP = 1;   /* JUMP=0 restores plain enumeration of every split (same occurrences, slower) */
/* tj >= 0: F[tj] is a bound variable whose copy must end exactly at position tgt, and every
   position of F strictly between tj and the current index is consumed before reaching it.
   Candidate ends tgt are found by hash comparison and confirmed letter by letter at F[tj]. */
static int enc_t(const char *F, int i, int end, int mode, int tj, int tgt) {
    if (i == 0) {
        if (mode == 2) { if (f1_image_is_factor()) return 1; addP(); return 0; }
        return inP();
    }
    int v = F[i - 1] - 'a';
    if (tj >= 0 && i - 1 == tj && end != tgt) return 0;
    if (tj >= 0 && i - 1 > tj && end - tgt < i - 1 - tj) return 0;   /* each remaining variable needs a letter */
    if (bound[v]) {
        int l = ln[v]; if (l > end - (i - 1)) return 0;
        if (memcmp(&w[end - l], &w[st[v]], l * sizeof(int))) return 0;
        return enc_t(F, i - 1, end - l, mode, i - 1 == tj ? -1 : tj, tgt);
    }
    if (JUMP && tj < 0) {   /* nearest bound variable to the left, with only unbound variables between */
        int j = -1; for (int k = i - 2; k >= 0; k--) if (bound[F[k] - 'a']) { j = k; break; }
        if (j >= 0) {
            int u = F[j] - 'a', L = ln[u]; u64 hu = sub(st[u], L);
            for (int e = end - (i - 1 - j); e >= L + j; e--) {
                if (sub(e - L, L) != hu) continue;
                if (enc_t(F, i, end, mode, j, e)) return 1;
            }
            return 0;
        }
    }
    int lmax = end - (i - 1);
    if (tj >= 0) { lmax = end - tgt - (i - 2 - tj); if (i - 2 == tj) { int l = end - tgt; if (l < 1) return 0;
        bound[v] = 1; ln[v] = l; st[v] = end - l; int r = enc_t(F, i - 1, end - l, mode, tj, tgt); bound[v] = 0; return r; } }
    for (int l = 1; l <= lmax; l++) {
        bound[v] = 1; ln[v] = l; st[v] = end - l;
        if (mode == 1 && i == L1 && !inPB(v)) { bound[v] = 0; continue; }   /* no recorded F2 occurrence has this image of v */
        int r = enc_t(F, i - 1, end - l, mode, tj, tgt);
        bound[v] = 0;
        if (r) return 1;
    }
    return 0;
}
static int enc(const char *F, int i, int end, int mode) { return enc_t(F, i, end, mode, -1, 0); }
static int sym;   /* SYM=1: the first letter other than 0 is 1 (letter-renaming symmetry; maxlen and finiteness unchanged) */
static long long nodes, cap; static int dcap, maxlen, hitn, hitd, best[MAXD], seed;
static int append_ok(int c) {
    w[n] = c; HP[n + 1] = (mulmod(HP[n], B) + (u64)(c + 1)) % MOD; n++;
    for (int s = 0; s < n; s++) { int l = n - s; u64 key = keyT(l, sub(s, l)); int dup = 0;
        for (long i = tfind(&T, key, -1); i >= 0; i = tfind(&T, key, i)) if (!memcmp(&w[T.t[i].a], &w[s], l * sizeof(int))) { dup = 1; break; }
        if (!dup) tins(&T, key, s, 0, 0); }
    memset(bound, 0, sizeof bound);
    if (enc(F2, L2, n, 2)) return 0;
    memset(bound, 0, sizeof bound);
    if (enc(F1, L1, n, 1)) return 0;
    return 1;
}
static int splitd;
static void dfs(void) {
    if (splitd && n == splitd) { printf("PREFIX "); for (int i = 0; i < n; i++) putchar('0' + w[i]); putchar('\n'); return; }
    nodes++; if (!(nodes & ((1LL << 18) - 1))) { fprintf(stderr, "nodes %lld depth %d maxlen %d\n", nodes, n, maxlen); fflush(stderr); }
    if (n > maxlen && n % 50 == 0) { fprintf(stderr, "maxlen %d at node %lld\n", n, nodes); fflush(stderr); }
    if (n > maxlen) { maxlen = n; memcpy(best, w, n * sizeof(int)); }
    if (nodes >= cap) { hitn = 1; return; } if (n >= dcap) { hitd = 1; return; }
    int o[8]; for (int i = 0; i < K; i++) o[i] = i;
    if (seed) for (int i = K - 1; i > 0; i--) { int j = rand() % (i + 1), t = o[i]; o[i] = o[j]; o[j] = t; }
    int um = 0; if (sym) for (int i = 0; i < n; i++) if (w[i] > um) um = w[i];
    for (int ci = 0; ci < K && !hitn && !hitd; ci++) {
        if (sym && o[ci] > um + 1) continue;
        int tl = T.nlog, pl = P.nlog, pbl = PB.nlog;
        if (append_ok(o[ci])) dfs();
        n--; tundo(&T, tl); tundo(&P, pl); tundo(&PB, pbl);
    }
}
int main(int argc, char **argv) {
    if (argc < 5) return 2;
    char buf[128]; strncpy(buf, argv[1], 127); char *d = strchr(buf, '.'); if (!d) return 2; *d = 0;
    strcpy(F1, buf); strcpy(F2, d + 1); L1 = strlen(F1); L2 = strlen(F2);
    { char map[128] = {0}; int nv = 0; char *fs[2] = {F1, F2};   /* rename variables to a, b, c by first occurrence */
      for (int f = 0; f < 2; f++) for (char *p = fs[f]; *p; p++) { unsigned char ch = (unsigned char)*p; if (!map[ch]) { if (nv == 3) { fprintf(stderr, "at most 3 variables\n"); return 2; } map[ch] = 'a' + nv++; } *p = map[ch]; } }
    for (int i = 0; i < L1; i++) inF1[F1[i] - 'a'] = 1;
    lastv = F1[L1 - 1] - 'a';
    for (int v = 0; v < 3; v++) if (inF1[v] && !strchr(F2, 'a' + v)) { fprintf(stderr, "need vars(F1) in vars(F2)\n"); return 2; }
    K = atoi(argv[2]); cap = atoll(argv[3]); dcap = atoi(argv[4]); seed = argc > 5 ? atoi(argv[5]) : 0; if (seed) srand(seed);
    if (dcap > MAXD - 1) dcap = MAXD - 1;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B);
    { int bits = getenv("TBITS") ? atoi(getenv("TBITS")) : 24; tinit(&T, bits); tinit(&P, bits); tinit(&PB, bits); }   /* smaller tables stay in cache */
    sym = getenv("SYM") ? atoi(getenv("SYM")) : 0; if (getenv("JUMP")) JUMP = atoi(getenv("JUMP"));
    n = 0; HP[0] = 0;
    if (getenv("WORD")) {   /* check mode: length of the longest prefix of WORD avoiding the formula */
        const char *x = getenv("WORD"); int m = strlen(x); if (m > MAXD - 1) m = MAXD - 1;
        int i = 0; while (i < m && append_ok(x[i] - '0')) i++;
        printf("%s prefix %d of %d %s\n", argv[1], i, m, i == m ? "avoids" : "encounters");
        return 0;
    }
    splitd = getenv("SPLIT") ? atoi(getenv("SPLIT")) : 0;
    if (getenv("EST")) {   /* Knuth random-path estimator */
        int S = atoi(getenv("EST")); double sum = 0, mn = 1e300, mx = 0; srand(seed ? seed : 1);
        for (int s = 0; s < S; s++) {
            n = 0; T.nlog = P.nlog = PB.nlog = 0; memset(T.t, 0, (T.mask + 1) * sizeof(Ent)); memset(P.t, 0, (P.mask + 1) * sizeof(Ent)); memset(PB.t, 0, (PB.mask + 1) * sizeof(Ent));
            append_ok(0); double prod = 1, est = 0;
            for (;;) {
                est += prod; if (n >= dcap) break;
                int um = 0; if (sym) for (int i = 0; i < n; i++) if (w[i] > um) um = w[i];
                int ch[8], d = 0;
                for (int c = 0; c < K; c++) { if (sym && c > um + 1) continue; int tl = T.nlog, pl = P.nlog, pbl = PB.nlog;
                    if (append_ok(c)) ch[d++] = c; n--; tundo(&T, tl); tundo(&P, pl); tundo(&PB, pbl); }
                if (!d) break; prod *= d; append_ok(ch[rand() % d]);
            }
            sum += est; if (est < mn) mn = est; if (est > mx) mx = est;
        }
        printf("%s %d EST paths %d mean %.4g min %.4g max %.4g\n", argv[1], K, S, sum / S, mn, mx); return 0;
    }
    if (getenv("PREFIX")) {
        const char *x = getenv("PREFIX"); int m = strlen(x);
        for (int i = 0; i < m; i++) if (!append_ok(x[i] - '0')) { printf("%s %d deadprefix %s\n", argv[1], K, x); return 0; }
        dfs();
        printf("%s %d %s %s %lld %d ", argv[1], K, x, hitn ? "nodecap" : (hitd ? "depthcap" : "terminated"), nodes, maxlen);
        for (int i = 0; i < maxlen; i++) putchar('0' + best[i]);
        putchar('\n'); return 0;
    }
    if (append_ok(0)) dfs();   /* first letter fixed by symmetry of letter renaming */
    printf("%s %d %s %lld %d ", argv[1], K, hitn ? "nodecap" : (hitd ? "depthcap" : "terminated"), nodes, maxlen);
    for (int i = 0; i < maxlen; i++) putchar('0' + best[i]);
    putchar('\n');
    return 0;
}
