/* fdeep.c: exact exhaustive search of ternary (K-letter) words avoiding one of the two
   formulas ab.cacbc or aba.bcac, with a per-node cost far below ftree2.c at depth.
   Same definition as ftree2.c: w encounters F1.F2 iff one non-erasing h makes h(F1) and
   h(F2) both factors of w.

   Stored state after each appended letter (word w of length n):
     T = all factors of w, keyed by (length, hash) -> first start position;
     E = all occurrences of C A C (|C| = k >= 1, |A| = p >= 1) as factors of w, keyed by
         (p, hash of A) -> (s1 = start of the first C, k).
   E has O(n^2) entries in all, against O(n^3) image pairs recorded by ftree2.c.

   FORMULA 1, ab.cacbc (F1 = ab, F2 = cacbc). When letter n is appended:
   (2) every occurrence of F2 ending at n: the third C is the suffix of length k; the second
       C starts at s2, an earlier occurrence of C, B = w[s2+k, n-k) nonempty; the first C
       starts at s1 with s1 + k < s2.  Encounter iff A B is a factor for some such s1.
       For fixed (k, s2), the candidate A's for smaller s1 have the A of the largest s1 as a
       suffix, and A'B a factor implies AB a factor; so testing the largest s1 alone is
       exact.  Every new C A C ending at n is inserted into E.
   (3) every occurrence of F1 = A B ending at n with F2 occurring in w: B = w[n-q, n),
       A = w[n-q-p, n-q).  The F2 occurrence ends at most at n, its B ends at most at n-k
       and its A at most at n-q-2k, so B is a suffix with an earlier-ending occurrence
       (q <= R) and A is a suffix of w[0, n-q) with an earlier-ending occurrence
       (p <= R'(q)).  For each such (q, p), every E entry for A is tested for B C after its
       second C, ending at most at n.
   FORMULA 2, aba.bcac (F1 = aba, F2 = bcac):
   (2) every occurrence of F2 ending at n: C suffix of length k, first C at s1 an earlier
       occurrence with A = w[s1+k, n-k) nonempty, B = w[s1-q, s1) with q >= 1.  Encounter iff
       A B A is a factor for some q.  If w[s1-q, s1) A is not a factor, no larger q gives
       one (it is a suffix of the larger word), so q runs up while B A is a factor.
       Every new C A C ending at n is inserted into E.
   (3) every occurrence of F1 = A B A ending at n: A = w[n-p, n) and B = w[n-p-q, n-p)
       with A at n-2p-q.  For every E entry (s1, k) for A: q runs over 1..lcs, the longest
       common suffix of w[0, s1) and w[0, n-p), and A at n-2p-q is tested.
   Every encounter has its F2 occurrence or its F1 occurrence ending at n, so (2) or (3)
   finds it.  Every hash hit is verified letter by letter before it counts, so a collision
   costs time but cannot prune a word wrongly.  Undo on backtrack is exact (insertion logs).

   usage: fdeep FORMULA K NODECAP DEPTHCAP [SEED]   (FORMULA: ab.cacbc or aba.bcac)
   env: SYM=1 letter-renaming symmetry as in ftree2.c; TBITS table bits; WORD=digits check
   mode; DUMP=file writes the current word at each new maxlen multiple of 50; COUNT=1
   prints the number of nodes at each depth (and does not stop at the depth cap). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXD 8192
typedef unsigned long long u64;
static const u64 MOD = (1ULL << 61) - 1;
static u64 mulmod(u64 a, u64 b) { __uint128_t r = (__uint128_t)a * b; u64 lo = (u64)(r & MOD), hi = (u64)(r >> 61); u64 s = lo + hi; if (s >= MOD) s -= MOD; return s; }
static u64 B0 = 1000003ULL, PW[MAXD + 1], HP[MAXD + 1];
static int w[MAXD], n, K, FORM;
static u64 sub(int s, int l) { u64 x = HP[s + l] + MOD - mulmod(HP[s], PW[l]); if (x >= MOD) x -= MOD; return x; }
static u64 cat(u64 h1, u64 h2, int l2) { u64 x = mulmod(h1, PW[l2]) + h2; if (x >= MOD) x -= MOD; return x; }
static int eq(int a, int b, int l) { return !memcmp(&w[a], &w[b], l * sizeof(int)); }

typedef struct { u64 key; int a, b; int used; } Ent;
typedef struct { Ent *t; u64 mask; int *log; int nlog, caplog; } Tab;
static void tinit(Tab *T, int bits) { T->t = calloc(1ULL << bits, sizeof(Ent)); T->mask = (1ULL << bits) - 1; T->caplog = (int)(T->mask / 2 + 2); T->log = malloc(sizeof(int) * T->caplog); T->nlog = 0; }
static u64 mix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static long tfind(Tab *T, u64 key, long from) {
    u64 i = from < 0 ? (mix(key) & T->mask) : (((u64)from + 1) & T->mask);
    while (T->t[i].used) { if (T->t[i].key == key) return (long)i; i = (i + 1) & T->mask; }
    return -1;
}
static void tins(Tab *T, u64 key, int a, int b) {
    u64 i = mix(key) & T->mask; while (T->t[i].used) i = (i + 1) & T->mask;
    T->t[i].used = 1; T->t[i].key = key; T->t[i].a = a; T->t[i].b = b;
    if (T->nlog >= T->caplog) { fprintf(stderr, "log overflow\n"); exit(3); }
    if ((u64)T->nlog > T->mask / 2) { fprintf(stderr, "table over half full\n"); exit(3); }
    T->log[T->nlog++] = (int)i;
}
static void tundo(Tab *T, int to) { while (T->nlog > to) { int i = T->log[--T->nlog]; T->t[i].used = 0; } }
static Tab T, E;
static u64 keyL(int l, u64 h) { return h * 0x9E3779B97F4A7C15ULL + (u64)l; }

/* is the concatenation of up to three pieces (start, len) a factor of w? exact. */
static int isfac(int np, const int *st, const int *ln) {
    u64 h = 0; int L = 0;
    for (int i = 0; i < np; i++) { h = cat(h, sub(st[i], ln[i]), ln[i]); L += ln[i]; }
    if (L > n) return 0;
    u64 key = keyL(L, h);
    for (long i = tfind(&T, key, -1); i >= 0; i = tfind(&T, key, i)) {
        int s = T.t[i].a, off = 0, ok = 1;
        for (int j = 0; j < np && ok; j++) { if (!eq(s + off, st[j], ln[j])) ok = 0; off += ln[j]; }
        if (ok) return 1;
    }
    return 0;
}
/* first start of factor w[s, s+l) (always present) */
static int firstocc(int s, int l) {
    u64 key = keyL(l, sub(s, l));
    for (long i = tfind(&T, key, -1); i >= 0; i = tfind(&T, key, i)) if (eq(T.t[i].a, s, l)) return T.t[i].a;
    return -1;
}
/* longest suffix of w[0, e) that also ends strictly before e (monotone in length) */
static int longest_rep_suffix(int e) {
    int lo = 0, hi = e - 1;   /* answer in [0, e-1] */
    while (lo < hi) { int mid = (lo + hi + 1) / 2; if (firstocc(e - mid, mid) < e - mid) lo = mid; else hi = mid - 1; }
    return lo;
}
static void addE(int s1, int k, int p) { tins(&E, keyL(p, sub(s1 + k, p)), s1, k); }
static int occs[MAXD];
static int append_ok(int c) {
    w[n] = c; HP[n + 1] = (mulmod(HP[n], B0) + (u64)(c + 1)) % MOD; n++;
    for (int s = 0; s < n; s++) { int l = n - s; if (firstocc(s, l) < 0) tins(&T, keyL(l, sub(s, l)), s, 0); }
    /* step (2) and E insertion: C = w[n-k, n) must occur earlier, so k <= R */
    int R = longest_rep_suffix(n);
    for (int k = 1; k <= R && 2 * k + 1 <= n; k++) {
        u64 hc = sub(n - k, k); int no = 0;
        for (int s = n - 2 * k - 1; s >= 0; s--) if (sub(s, k) == hc && eq(s, n - k, k)) occs[no++] = s;   /* descending */
        if (!no) continue;
        for (int i = 0; i < no; i++) addE(occs[i], k, n - k - occs[i] - k);
        if (FORM == 1) {
            /* second C at s2 = occs[i] with s2 + k + 1 <= n - k; first C: the largest occs[j] < s2 - k */
            for (int i = 0; i < no; i++) { int s2 = occs[i]; if (s2 + k + 1 > n - k) continue;
                int j = i + 1; while (j < no && occs[j] + k + 1 > s2) j++;
                if (j >= no) continue;
                int s1 = occs[j];
                int st[2] = {s1 + k, s2 + k}, ln[2] = {s2 - s1 - k, n - k - s2 - k};
                if (isfac(2, st, ln)) return 0;
            }
        } else {
            for (int i = 0; i < no; i++) { int s1 = occs[i], p = n - k - s1 - k;
                for (int q = 1; q <= s1; q++) {
                    int st2[2] = {s1 - q, s1 + k}, ln2[2] = {q, p};
                    if (!isfac(2, st2, ln2)) break;
                    int st3[3] = {s1 + k, s1 - q, s1 + k}, ln3[3] = {p, q, p};
                    if (isfac(3, st3, ln3)) return 0;
                }
            }
        }
    }
    /* step (3) */
    if (FORM == 1) {
        for (int q = 1; q <= R && q < n; q++) {
            int R2 = longest_rep_suffix(n - q);
            for (int p = 1; p <= R2; p++) {
                int a0 = n - q - p; u64 key = keyL(p, sub(a0, p));
                for (long i = tfind(&E, key, -1); i >= 0; i = tfind(&E, key, i)) {
                    int s1 = E.t[i].a, k = E.t[i].b; if (!eq(s1 + k, a0, p)) continue;
                    int s2 = s1 + k + p; if (s2 + 2 * k + q > n) continue;
                    if (eq(s2 + k, n - q, q) && eq(s2 + k + q, s1, k)) return 0;
                }
            }
        }
    } else {
        for (int p = 1; 2 * p + 1 <= n; p++) {
            if (firstocc(n - p, p) >= n - p) break;   /* A must occur earlier; monotone in p */
            u64 key = keyL(p, sub(n - p, p));
            for (long i = tfind(&E, key, -1); i >= 0; i = tfind(&E, key, i)) {
                int s1 = E.t[i].a, k = E.t[i].b; if (!eq(s1 + k, n - p, p)) continue;
                for (int q = 1; q <= s1 && n - 2 * p - q >= 0; q++) {
                    if (w[s1 - q] != w[n - p - q]) break;   /* B = w[s1-q, s1) = w[n-p-q, n-p) */
                    if (eq(n - 2 * p - q, n - p, p)) return 0;
                }
            }
        }
    }
    return 1;
}
static int sym, dcap, maxlen, best[MAXD], seed, count;
static long long nodes, cap, cnt[MAXD + 1]; static int hitn, hitd;
static void dfs(void) {
    nodes++; cnt[n]++;
    if (!(nodes & ((1LL << 16) - 1))) { fprintf(stderr, "nodes %lld depth %d maxlen %d\n", nodes, n, maxlen); fflush(stderr); }
    if (n > maxlen && n % 50 == 0) { fprintf(stderr, "maxlen %d at node %lld\n", n, nodes); fflush(stderr);
        if (getenv("DUMP")) { FILE *fp = fopen(getenv("DUMP"), "w"); for (int i = 0; i < n; i++) fputc('0' + w[i], fp); fputc('\n', fp); fclose(fp); } }
    if (n > maxlen) { maxlen = n; memcpy(best, w, n * sizeof(int)); }
    if (nodes >= cap) { hitn = 1; return; }
    if (n >= dcap) { if (!count) hitd = 1; return; }
    int o[8]; for (int i = 0; i < K; i++) o[i] = i;
    if (seed) for (int i = K - 1; i > 0; i--) { int j = rand() % (i + 1), t = o[i]; o[i] = o[j]; o[j] = t; }
    int um = 0; if (sym) for (int i = 0; i < n; i++) if (w[i] > um) um = w[i];
    for (int ci = 0; ci < K && !hitn && !hitd; ci++) {
        if (sym && o[ci] > um + 1) continue;
        int tl = T.nlog, el = E.nlog;
        if (append_ok(o[ci])) dfs();
        n--; tundo(&T, tl); tundo(&E, el);
    }
}
int main(int argc, char **argv) {
    if (argc < 5) return 2;
    if (!strcmp(argv[1], "ab.cacbc")) FORM = 1; else if (!strcmp(argv[1], "aba.bcac")) FORM = 2; else { fprintf(stderr, "formula must be ab.cacbc or aba.bcac\n"); return 2; }
    K = atoi(argv[2]); cap = atoll(argv[3]); dcap = atoi(argv[4]); seed = argc > 5 ? atoi(argv[5]) : 0; if (seed) srand(seed);
    if (dcap > MAXD - 1) dcap = MAXD - 1;
    PW[0] = 1; for (int i = 1; i <= MAXD; i++) PW[i] = mulmod(PW[i - 1], B0);
    { int bits = getenv("TBITS") ? atoi(getenv("TBITS")) : 24; tinit(&T, bits); tinit(&E, getenv("EBITS") ? atoi(getenv("EBITS")) : bits); }
    sym = getenv("SYM") ? atoi(getenv("SYM")) : 0; count = getenv("COUNT") ? atoi(getenv("COUNT")) : 0;
    n = 0; HP[0] = 0;
    if (getenv("WORD")) {
        const char *x = getenv("WORD"); int m = strlen(x); if (m > MAXD - 1) m = MAXD - 1;
        int i = 0; while (i < m && append_ok(x[i] - '0')) i++;
        printf("%s prefix %d of %d %s\n", argv[1], i, m, i == m ? "avoids" : "encounters");
        return 0;
    }
    if (append_ok(0)) dfs();
    if (count) { for (int i = 1; i <= dcap; i++) fprintf(stderr, "%d:%lld ", i, cnt[i]); fprintf(stderr, "\n"); }
    printf("%s %d %s %lld %d ", argv[1], K, hitn ? "nodecap" : (hitd ? "depthcap" : "terminated"), nodes, maxlen);
    for (int i = 0; i < maxlen; i++) putchar('0' + best[i]);
    putchar('\n');
    return 0;
}
