/* Independent witness for the second reading of law.sturmian-copy-factorisations.
   Suffix automaton of a binary word w[0..n) with first-end positions.
   Overlapping s-factorisation: at x, the longest L with w[x,x+L) occurring at
   some start s < x (first start = firstend - L + 1 < x); L = 0 means a fresh letter.
   Non-overlapping: the longest L with an occurrence ending at index <= x-1.
   Forced: an overlapping copy phrase with firstend > x-1 (no occurrence inside w[0,x)).
   Modes:
     sam full  < word      : "O x len forced dist" per overlapping phrase, "N x len" per
                             non-overlapping phrase (dist = least copy distance, 0 for letters)
     sam forced k N < word : forced phrases "x len dist" of the prefix w[k, k+N)
     sam shifts K N < word : for k < K, the prefix w[k, k+N): "k nforced lastforcedend zs zno"
   Letters are the bytes 'a' and 'b'. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int *nx0, *nx1, *lnk, *len, *fe;
static int sz, last;

static void sam_init(int n) {
    int cap = 2 * n + 2;
    nx0 = realloc(nx0, cap * sizeof(int)); nx1 = realloc(nx1, cap * sizeof(int));
    lnk = realloc(lnk, cap * sizeof(int)); len = realloc(len, cap * sizeof(int));
    fe = realloc(fe, cap * sizeof(int));
    sz = 1; last = 0; nx0[0] = nx1[0] = -1; lnk[0] = -1; len[0] = 0; fe[0] = -1;
}
static inline int *tr(int s, int c) { return c ? &nx1[s] : &nx0[s]; }
static void sam_add(int c, int pos) {
    int cur = sz++; len[cur] = len[last] + 1; fe[cur] = pos; nx0[cur] = nx1[cur] = -1;
    int p = last;
    while (p != -1 && *tr(p, c) == -1) { *tr(p, c) = cur; p = lnk[p]; }
    if (p == -1) lnk[cur] = 0;
    else {
        int q = *tr(p, c);
        if (len[p] + 1 == len[q]) lnk[cur] = q;
        else {
            int cl = sz++; len[cl] = len[p] + 1; nx0[cl] = nx0[q]; nx1[cl] = nx1[q];
            lnk[cl] = lnk[q]; fe[cl] = fe[q];
            while (p != -1 && *tr(p, c) == q) { *tr(p, c) = cl; p = lnk[p]; }
            lnk[q] = lnk[cur] = cl;
        }
    }
    last = cur;
}
/* overlapping phrase length at x (0 = fresh letter); *st = state of w[x,x+L) */
static int phr_over(const int *w, int n, int x, int *st) {
    int s = 0, L = 0;
    while (x + L < n) {
        int t = *tr(s, w[x + L]);
        if (t == -1 || fe[t] - L >= x) break;   /* first start = fe - L */
        s = t; L++;
    }
    *st = s; return L;
}
static int phr_no(const int *w, int n, int x) {
    int s = 0, L = 0;
    while (x + L < n) {
        int t = *tr(s, w[x + L]);
        if (t == -1 || fe[t] > x - 1) break;
        s = t; L++;
    }
    return L;
}
/* least d >= 1 with w[x-d, x-d+L) = w[x, x+L), via KMP of the phrase over w[0, x+L-1) */
static int *pf;
static int least_dist(const int *w, int x, int L) {
    pf = realloc(pf, (L + 1) * sizeof(int));
    const int *f = w + x;
    pf[0] = 0;
    for (int i = 1; i < L; i++) { int k = pf[i - 1]; while (k && f[i] != f[k]) k = pf[k - 1]; if (f[i] == f[k]) k++; pf[i] = k; }
    int lo = 0;   /* the least distance may exceed L for unforced phrases */
    int best = -1, k = 0;
    for (int i = lo; i < x + L - 1; i++) {        /* scan text, record last match start < x */
        while (k && w[i] != f[k]) k = pf[k - 1];
        if (w[i] == f[k]) k++;
        if (k == L) { int s = i - L + 1; if (s < x) best = s; k = pf[k - 1]; }
    }
    return best < 0 ? -1 : x - best;
}
static int *readword(int *n) {
    size_t cap = 1 << 20, m = 0; char *buf = malloc(cap); int ch;
    while ((ch = getchar()) != EOF) { if (ch != 'a' && ch != 'b') continue; if (m == cap) buf = realloc(buf, cap *= 2); buf[m++] = (char)ch; }
    int *w = malloc((m + 1) * sizeof(int)); for (size_t i = 0; i < m; i++) w[i] = buf[i] == 'b';
    free(buf); *n = (int)m; return w;
}
int main(int argc, char **argv) {
    int n; int *w = readword(&n);
    if (argc >= 2 && !strcmp(argv[1], "full")) {
        sam_init(n); for (int i = 0; i < n; i++) sam_add(w[i], i);
        for (int x = 0; x < n;) {
            int st, L = phr_over(w, n, x, &st);
            if (L == 0) { printf("O %d 1 0 0\n", x); x++; continue; }
            int forced = fe[st] > x - 1;
            printf("O %d %d %d %d\n", x, L, forced, least_dist(w, x, L));
            x += L;
        }
        for (int x = 0; x < n;) { int L = phr_no(w, n, x); if (L == 0) L = 1; printf("N %d %d\n", x, L); x += L; }
    } else if (argc >= 4 && !strcmp(argv[1], "shifts")) {
        int K = atoi(argv[2]), N = atoi(argv[3]);
        if (K + N > n) { fprintf(stderr, "word too short\n"); return 1; }
        for (int k = 0; k < K; k++) {
            const int *v = w + k; sam_init(N); for (int i = 0; i < N; i++) sam_add(v[i], i);
            int nf = 0, lastend = -1, zs = 0, zno = 0;
            for (int x = 0; x < N;) {
                int st, L = phr_over(v, N, x, &st); zs++;
                if (L == 0) { x++; continue; }
                if (fe[st] > x - 1 && x + L < N) { nf++; lastend = x + L; } /* complete phrases only */
                x += L;
            }
            for (int x = 0; x < N;) { int L = phr_no(v, N, x); x += L ? L : 1; zno++; }
            printf("%d %d %d %d %d\n", k, nf, lastend, zs, zno);
        }
    } else if (argc >= 4 && !strcmp(argv[1], "forced")) {
        int k = atoi(argv[2]), N = atoi(argv[3]);
        const int *v = w + k; sam_init(N); for (int i = 0; i < N; i++) sam_add(v[i], i);
        for (int x = 0; x < N;) {
            int st, L = phr_over(v, N, x, &st);
            if (L == 0) { x++; continue; }
            if (fe[st] > x - 1 && x + L < N) printf("%d %d %d\n", x, L, least_dist(v, x, L));
            x += L;
        }
    } else { fprintf(stderr, "usage\n"); return 2; }
    return 0;
}
