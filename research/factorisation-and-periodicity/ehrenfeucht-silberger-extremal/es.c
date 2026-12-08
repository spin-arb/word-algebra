/* Exhaustive search for E_k(tau): the maximum length of a word w over k letters
   with tau(w) < pi(w), where tau(w) is the longest unbordered factor and pi(w)
   the least period. DFS over the factorial language L_t = {w : tau(w) <= t}
   up to a length cap. Words are in first-occurrence normal form (letter renaming
   is a symmetry of tau and pi).
   usage: es k t cap
   output per tau' <= t: E (max length found with tau = tau' < pi), count of
   normal-form words of that length, lexicographically least witness.        */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 128
static int k, t, cap;
static int w[MAXN];
static int best[MAXN];          /* best length per tau */
static long long cnt[MAXN];
static char wit[MAXN][MAXN+1];
static long long nodes = 0;

/* tauv[n] = tau of prefix of length n; computed incrementally */
static int tauv[MAXN+1];

static void dfs(int n, int maxletter) {
    /* w[0..n-1] is in L_t; tauv[n] set */
    nodes++;
    if (n >= 1) {
        /* period of w via failure function of w */
        static int f[MAXN+1];
        f[0] = -1; int kk = -1;
        for (int i = 0; i < n; i++) {
            while (kk >= 0 && w[kk] != w[i]) kk = f[kk];
            kk++; f[i+1] = kk;
        }
        int per = n - f[n];
        int ta = tauv[n];
        if (per > ta) {
            if (n > best[ta]) { best[ta] = n; cnt[ta] = 0;
                for (int i = 0; i < n; i++) wit[ta][i] = 'a' + w[i]; wit[ta][n] = 0; }
            if (n == best[ta]) cnt[ta]++;
        }
    }
    if (n == cap) return;
    int lim = maxletter + 1 < k ? maxletter + 1 : k - 1;
    for (int c = 0; c <= lim; c++) {
        w[n] = c;
        int m = n + 1;
        /* reversed word r[i] = w[m-1-i]; failure of r gives borders of suffixes of w */
        static int g[MAXN+1];
        g[0] = -1; int kk = -1; int lus = 0;
        for (int i = 0; i < m; i++) {
            int ch = w[m-1-i];
            while (kk >= 0 && w[m-1-kk] != ch) kk = g[kk];
            kk++; g[i+1] = kk;
            if (kk == 0) lus = i + 1; /* suffix of length i+1 is unbordered */
        }
        if (lus > t) continue;
        tauv[m] = tauv[n] > lus ? tauv[n] : lus;
        dfs(m, c > maxletter ? c : maxletter);
    }
}

int main(int argc, char **argv) {
    k = atoi(argv[1]); t = atoi(argv[2]); cap = atoi(argv[3]);
    if (cap >= MAXN) return 1;
    memset(best, 0, sizeof best);
    tauv[0] = 0;
    dfs(0, -1);
    printf("# k=%d t=%d cap=%d nodes=%lld\n", k, t, cap, nodes);
    printf("tau\tE\tcount_nf\twitness\n");
    for (int ta = 1; ta <= t; ta++)
        printf("%d\t%d\t%lld\t%s\n", ta, best[ta], best[ta] ? cnt[ta] : 0, best[ta] ? wit[ta] : "-");
    return 0;
}
