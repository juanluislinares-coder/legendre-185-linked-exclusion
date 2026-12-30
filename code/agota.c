/* TK-2476 · Recorrido COMPLETO de las rejillas de cada caso (dos compresiones) para un par de Legendre enlazado.
   l = d1*d2, fila a fija por H = <h> con h = 1 (mod d1); b_i = a_{u i}. Rejilla: fila = resto mod d1, columna = orbita de restos mod d2.
   Uso: agota l h d1 d2 u1 [u2]     Entorno: CASOS=archivo de casos.py, PARTE=k, DE=n (toma los casos con n%DE == PARTE), SALIDA=archivo (se agrega;
   los casos ya escritos ahi no se repiten: se puede cortar y relanzar). Por caso escribe: CASO n hojas=.. pasan=.. soluciones=..  y cada SOL. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define ML 400
static int l, h, d1, d2, nu, us[2], nc;
static int8_t a[ML], a2[2 * ML];
static int cel[16][64][8], tam, fijo[16], need[16], cols[64], colde[ML];
static long hojas, pasan, sols; static int casoact; static FILE *sal;
static int masks[9][256], nmask[9];
static inline void pon(int p, int v){ a[p] = v; a2[p] = v; a2[p + l] = v; }
static inline int P(int s){ int t = 0; const int8_t *q = a2 + s; for (int i = 0; i < l; i++) t += a[i] * q[i]; return t; }
static void hoja(void){
  hojas++; int p1 = P(1);
  for (int k = 0; k < nu; k++){ int u = us[k];
    if (p1 + P(u) + 2) continue;
    pasan++; int ok = 1;
    for (int s = 2; s < l && ok; s++) if (P(s) + P((int)((long)u * s % l)) + 2) ok = 0;
    if (ok){ sols++; fprintf(sal, "SOL %d u=%d ", casoact, u); for (int i = 0; i < l; i++) fputc(a[i] > 0 ? '+' : '-', sal); fputc('\n', sal); fflush(sal); } }
}
static void baja(int c){
  if (c == nc){ hoja(); return; }
  int k = cols[c], rest = nc - c - 1;
  for (int q = 0; q < nmask[k]; q++){ int m = masks[k][q], ok = 1;
    for (int j = 0; j < d1; j++){ int n = need[j] - (m >> j & 1); if (n < 0 || n > rest){ ok = 0; break; } }
    if (!ok) continue;
    for (int j = 0; j < d1; j++) if (m >> j & 1){ need[j]--; for (int t = 0; t < tam; t++) pon(cel[j][c][t], 1); }
    baja(c + 1);
    for (int j = 0; j < d1; j++) if (m >> j & 1){ need[j]++; for (int t = 0; t < tam; t++) pon(cel[j][c][t], -1); } }
}
int main(int n, char **v){
  if (n < 6){ fprintf(stderr, "uso: l h d1 d2 u1 [u2]\n"); return 2; }
  l = atoi(v[1]); h = atoi(v[2]); d1 = atoi(v[3]); d2 = atoi(v[4]); for (int k = 5; k < n && nu < 2; k++) us[nu++] = atoi(v[k]);
  if (l != d1 * d2 || h % d1 != 1 || d1 > 8 || l >= ML){ fprintf(stderr, "parametros fuera de lo previsto\n"); return 2; }
  for (int k = 0; k < nu; k++) if ((long)us[k] * us[k] % l != l - 1){ fprintf(stderr, "u*u != -1\n"); return 2; }
  for (int r = 0; r < d2; r++) colde[r] = -1;
  for (int r = 1; r < d2; r++) if (colde[r] < 0){ int x = r; tam = 0; do { colde[x] = nc; x = (int)((long)x * h % d2); tam++; } while (x != r); nc++; }
  for (int i = 0; i < l; i++){ int r = i % d2, j = i % d1; if (!r){ fijo[j] = i; continue; } }
  { int cnt[16][64]; memset(cnt, 0, sizeof cnt); for (int i = 0; i < l; i++) if (i % d2){ int j = i % d1, c = colde[i % d2]; cel[j][c][cnt[j][c]++] = i; }
    for (int j = 0; j < d1; j++) for (int c = 0; c < nc; c++) if (cnt[j][c] != tam){ fprintf(stderr, "rejilla mal formada\n"); return 2; } }
  for (int m = 0; m < 1 << d1; m++){ int k = __builtin_popcount(m); masks[k][nmask[k]++] = m; }
  char *fc = getenv("CASOS"), *fs = getenv("SALIDA"); int parte = getenv("PARTE") ? atoi(getenv("PARTE")) : 0, de = getenv("DE") ? atoi(getenv("DE")) : 1;
  if (!fc || !fs){ fprintf(stderr, "faltan CASOS o SALIDA\n"); return 2; }
  static char hecho[1 << 20]; static char lin[4096]; FILE *f = fopen(fs, "r");
  if (f){ while (fgets(lin, sizeof lin, f)) if (!strncmp(lin, "CASO ", 5)){ int id = atoi(lin + 5); if (id >= 0 && id < 1 << 20) hecho[id] = 1; } fclose(f); }
  sal = fopen(fs, "a"); f = fopen(fc, "r"); if (!f || !sal){ fprintf(stderr, "no abre archivos\n"); return 2; }
  while (fgets(lin, sizeof lin, f)){ if (strncmp(lin, "CASO ", 5)) continue;
    int id = atoi(lin + 5); if (id % de != parte || hecho[id]) continue;
    char *p = strchr(lin, '|') + 1; int fj[16];
    for (int j = 0; j < d1; j++) fj[j] = (int)strtol(p, &p, 10);
    p = strchr(p, '|') + 1; for (int j = 0; j < d1; j++) need[j] = (int)strtol(p, &p, 10);
    p = strchr(p, '|') + 1; for (int c = 0; c < nc; c++) cols[c] = (int)strtol(p, &p, 10);
    for (int i = 0; i < l; i++) pon(i, -1);
    for (int j = 0; j < d1; j++) pon(fijo[j], fj[j]);
    hojas = pasan = sols = 0; casoact = id; baja(0);
    fprintf(sal, "CASO %d hojas=%ld pasan=%ld soluciones=%ld\n", id, hojas, pasan, sols); fflush(sal); }
  return 0;
}
