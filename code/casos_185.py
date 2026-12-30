# TK-2476 · 185 con dos compresiones (largo 5 y largo 37): casos distintos y cuantas rejillas 5x12 tiene cada uno (cuenta exacta).
import sys, os, itertools, functools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprimidas as cp
l, h = 185, 26
def clases(u, d):
    O, G, claves, sal = cp.candidatas(l, h, u, d); v = {}
    for t in sal:
        C = cp.comprime(cp.fila_un_modulo(l, O, G, claves, t), d)
        k = min(tuple(C[m * r % d] for r in range(d)) for m in range(1, d) if math.gcd(m, d) == 1)
        v.setdefault(k, 0); v[k] += 1
    return v
@functools.lru_cache(None)
def rejillas(filas, cols):  # filas: mas que faltan por fila (ordenadas); cols: mas por columna
    if not cols: return 1 if not any(filas) else 0
    k = cols[0]; n = 0
    for S in itertools.combinations(range(len(filas)), k):
        f = list(filas)
        for i in S: f[i] -= 1
        if min(f) < 0: continue
        n += rejillas(tuple(sorted(f)), cols[1:])
    return n
if __name__ == '__main__':
    tot = {}
    for u in (43, 68):
        c5 = clases(u, 5); c37 = clases(u, 37); suma = 0; mayor = 0
        for C in c37:
            # orbitas de restos bajo 26 (mod 37): una columna por orbita
            vis = set(); cols = []
            for r in range(1, 37):
                if r not in vis: vis |= {r, r * 26 % 37, r * 10 % 37}; cols.append((C[r] + 5) // 2)
            for F in c5:
                fil = tuple(sorted((F[j] - (1 if F[j] % 6 == 1 else -1)) // 3 // 2 + 6 for j in range(5)))
                n = rejillas(fil, tuple(sorted(cols))); suma += n; mayor = max(mayor, n)
        print('u', u, '· comprimidas a 5:', len(c5), 'clases · a 37:', len(c37), 'clases · casos:', len(c5) * len(c37), '· rejillas en total: %.3e (2^%.1f)' % (suma, math.log2(suma)), '· caso mayor: %.2e' % mayor, flush=True)
