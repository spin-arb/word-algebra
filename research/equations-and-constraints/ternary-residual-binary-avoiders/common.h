/* Shared routines for gen.c and cert.c (written for this investigation).
   Words are char arrays of '0','1','2'. A pattern is a word over 'a','b','c'. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---- alpha+-freeness of the source words (S letters, alpha = AN/AD; default
   S = 3, alpha = 7/4): no repetition with exponent > alpha.
   A repetition of period p ending at the last letter with r letters agreeing at
   distance p has length p + r; exponent > alpha iff (p + r) AD > AN p.
   Checks only repetitions ending at position l-1 (call after each append). */
static int S = 3, AN = 7, AD = 4;
static int dej_suffix_ok(const char *w, int l) {
    for (int p = 1; p < l; p++) {
        int r = 0;
        while (l - 1 - r - p >= 0 && w[l - 1 - r] == w[l - 1 - r - p]) {
            r++;
            if ((long)(p + r) * AD > (long)AN * p) return 0;
        }
    }
    return 1;
}

/* ---- (beta+, n)-freeness, beta = NUM/DEN ----
   A repetition of period p >= n and length p + r has exponent > beta iff
   (p + r) DEN > NUM p. */
static int NUM, DEN, NN;
static void set_beta(int num, int den, int n) { NUM = num; DEN = den; NN = n; }
static int free_suffix_ok(const char *x, int N) {
    for (int p = NN; p < N; p++) {
        int r = 0;
        while (N - 1 - r - p >= 0 && x[N - 1 - r] == x[N - 1 - r - p]) {
            r++;
            if ((long)(p + r) * DEN > (long)NUM * p) return 0;
        }
    }
    return 1;
}
static int free_full_ok(const char *x, int N) {
    for (int e = 1; e <= N; e++) if (!free_suffix_ok(x, e)) return 0;
    return 1;
}

/* ---- pattern and the variable-length bounds ---- */
static char PAT[32]; static int PL, NV;
static int VI[32];                 /* variable index of each pattern position */
static void set_pattern(const char *p) {
    strcpy(PAT, p); PL = strlen(p); NV = 0;
    for (int i = 0; i < PL; i++) { VI[i] = p[i] - 'a'; if (VI[i] + 1 > NV) NV = VI[i] + 1; }
}
static int plen(int i, int j, const int *L) { int s = 0; for (int t = i; t < j; t++) s += L[VI[t]]; return s; }
/* Feasible length vectors under: (1) every pattern factor XX gives |X| <= n-1;
   (2) every pattern factor u v u (u, v nonempty) gives |u| <= n-1-|v| or
   |u| (DEN*2-NUM) <= (NUM-DEN) |v|  (Lemma 3.1 of Ochem 2006). */
static int feasible(const int *L) {
    for (int i = 0; i < PL; i++) for (int j = i + 2; j <= PL; j++) {
        int m = j - i;
        if (m % 2 == 0 && memcmp(PAT + i, PAT + i + m / 2, m / 2) == 0)
            if (plen(i, i + m / 2, L) > NN - 1) return 0;
        for (int u = 1; 2 * u < m; u++) {
            if (memcmp(PAT + i, PAT + j - u, u) != 0) continue;
            int U = plen(i, i + u, L), V = plen(i + u, j - u, L);
            if (!(U <= NN - 1 - V || (long)U * (2 * DEN - NUM) <= (long)(NUM - DEN) * V)) return 0;
        }
    }
    return 1;
}
static int (*FEAS)[3]; static int NFEAS, MAXOCC, BND[3];
/* enumerate [1,R]^NV; returns 0 when some feasible vector reaches R/2 (treated as unbounded) */
static int compute_bounds(int R) {
    FEAS = malloc(sizeof(int[3]) * 4000000); NFEAS = 0; MAXOCC = 0; BND[0] = BND[1] = BND[2] = 0;
    int L[3] = {1, 1, 1};
    for (L[0] = 1; L[0] <= R; L[0]++) for (L[1] = 1; L[1] <= (NV > 1 ? R : 1); L[1]++)
        for (L[2] = 1; L[2] <= (NV > 2 ? R : 1); L[2]++) {
            if (!feasible(L)) continue;
            for (int v = 0; v < NV; v++) { if (L[v] >= R / 2) return 0; if (L[v] > BND[v]) BND[v] = L[v]; }
            if (NFEAS >= 4000000) return 0;
            memcpy(FEAS[NFEAS++], L, sizeof L);
            int o = plen(0, PL, L); if (o > MAXOCC) MAXOCC = o;
        }
    return 1;
}
/* does an occurrence with feasible lengths end exactly at N? */
static int pat_suffix_occurs(const char *x, int N) {
    for (int f = 0; f < NFEAS; f++) {
        const int *L = FEAS[f]; int tot = plen(0, PL, L);
        if (tot > N) continue;
        int pos[3] = {-1, -1, -1}, s = N - tot, ok = 1;
        for (int i = 0; i < PL && ok; i++) {
            int v = VI[i];
            if (pos[v] < 0) pos[v] = s; else if (memcmp(x + pos[v], x + s, L[v]) != 0) ok = 0;
            s += L[v];
        }
        if (ok) return 1;
    }
    return 0;
}
/* unrestricted occurrence test (all nonempty lengths), for the certificate's step (d) */
static int occ_rec(const char *x, int N, int i, int s, int *L, int *pos) {
    if (i == PL) return 1;
    int v = VI[i];
    if (L[v]) {
        if (s + L[v] > N || memcmp(x + pos[v], x + s, L[v]) != 0) return 0;
        return occ_rec(x, N, i + 1, s + L[v], L, pos);
    }
    for (int l = 1; s + l <= N; l++) {
        L[v] = l; pos[v] = s;
        if (occ_rec(x, N, i + 1, s + l, L, pos)) { L[v] = 0; return 1; }
    }
    L[v] = 0; return 0;
}
static int pat_occurs_any(const char *x, int N) {
    int L[3] = {0, 0, 0}, pos[3];
    for (int s = 0; s < N; s++) if (occ_rec(x, N, 0, s, L, pos)) return 1;
    return 0;
}

/* ---- synchronizing: h(ab) = v h(c) w implies (v empty and a = c) or (w empty and b = c) ---- */
static int synchronizing(const char *H, int q) {
    char ab[4096];
    for (int a = 0; a < S; a++) for (int b = 0; b < S; b++) {
        memcpy(ab, H + a * q, q); memcpy(ab + q, H + b * q, q);
        for (int c = 0; c < S; c++) for (int o = 0; o <= q; o++)
            if (memcmp(ab + o, H + c * q, q) == 0) {
                if (o == 0 && a == c) continue;
                if (o == q && b == c) continue;
                return 0;
            }
    }
    return 1;
}
