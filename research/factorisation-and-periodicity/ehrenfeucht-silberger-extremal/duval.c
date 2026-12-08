/* H5: nontrivial Duval extensions uv (u unbordered, every unbordered factor of uv
   of length <= |u|, pi(uv) > |u|). For each |u| = m: max |v| over all u, number of
   (u,v) attaining |v| = m-2, and structural checks on those maximum extensions:
   u = u' a b^i (a != b, i >= 1, i = length of the last letter run of u),
   b^i occurs exactly once in uv, and 3i < m (abstract reading; fails, see LOG),
   with 3i == m and 3i > m counted separately (Theorem 4 / 20 reading 3i <= m).  usage: duval k m        */
#include <stdio.h>
#include <stdlib.h>
#define MAXN 128
static int k, m, cap;
static int w[MAXN];
static int maxv; static long long nmax, fail_once, fail_third, fail_le, eq_third, nu;
static char firstfail_once[MAXN+1], firstfail_third[MAXN+1], witmax[MAXN+1];

static int period(int n) {
    static int f[MAXN+1]; f[0] = -1; int kk = -1;
    for (int i = 0; i < n; i++) { while (kk >= 0 && w[kk] != w[i]) kk = f[kk]; kk++; f[i+1] = kk; }
    return n - f[n];
}
static int lus_ok(int n) { /* longest unbordered suffix of w[0..n) is <= m ? */
    static int g[MAXN+1]; g[0] = -1; int kk = -1, lus = 0;
    for (int i = 0; i < n; i++) { int ch = w[n-1-i];
        while (kk >= 0 && w[n-1-kk] != ch) kk = g[kk]; kk++; g[i+1] = kk; if (kk == 0) lus = i+1; }
    return lus <= m;
}
static void tostr(char *s, int n) { for (int i = 0; i < n; i++) s[i] = 'a' + w[i]; s[n] = 0; }

static void ext(int n) {
    int vlen = n - m;
    if (vlen > 0 && period(n) > m) {
        if (vlen > maxv) { maxv = vlen; tostr(witmax, n); }
        if (vlen == m - 2) {
            nmax++;
            int i = 0; while (i < m && w[m-1-i] == w[m-1]) i++;
            /* count occurrences of b^i in uv */
            int occ = 0, b = w[m-1];
            for (int s = 0; s + i <= n; s++) { int ok = 1; for (int j = 0; j < i; j++) if (w[s+j] != b) { ok = 0; break; } occ += ok; }
            if (occ != 1) { if (!fail_once) tostr(firstfail_once, n); fail_once++; }
            if (3*i > m) fail_le++;
            if (3*i == m) eq_third++;
            if (!(3*i < m)) { if (!fail_third) tostr(firstfail_third, n); fail_third++; }
        }
    }
    if (n == m + cap) return;
    for (int c = 0; c < k; c++) { w[n] = c; if (lus_ok(n+1)) ext(n+1); }
}

static void genu(int n, int maxl) {
    if (n == m) {
        /* u unbordered? */
        static int f[MAXN+1]; f[0] = -1; int kk = -1;
        for (int i = 0; i < n; i++) { while (kk >= 0 && w[kk] != w[i]) kk = f[kk]; kk++; f[i+1] = kk; }
        if (f[m] != 0) return;
        nu++; ext(m); return;
    }
    int lim = maxl + 1 < k ? maxl + 1 : k - 1;
    for (int c = 0; c <= lim; c++) { w[n] = c; genu(n+1, c > maxl ? c : maxl); }
}

int main(int argc, char **argv) {
    k = atoi(argv[1]); m = atoi(argv[2]); cap = 2*m;
    maxv = 0; genu(0, -1);
    printf("%d\t%d\t%lld\t%d\t%lld\t%lld\t%lld\t%lld\t%lld\t%s\t%s\t%s\n", k, m, nu, maxv, nmax, fail_once, fail_third, eq_third, fail_le,
           maxv ? witmax : "-", fail_once ? firstfail_once : "-", fail_third ? firstfail_third : "-");
    return 0;
}
