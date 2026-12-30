# TK-2476 · Control del recorrido por casos: en l = 65 (h = 16, u = 8) se recorren TODAS las filas fijas por h (2^25) por fuerza bruta
# y se comparan las clases de soluciones (bajo multiplicadores) con las que dio agota.c. Uso: python3 control_65.py salida_de_agota
import sys, math, numpy as np
l, h, u = 65, 16, 8
O = []; v = [-1] * l
for i in range(l):
    if v[i] < 0:
        o = []; x = i
        while v[x] < 0: v[x] = len(O); o.append(x); x = x * h % l
        O.append(o)
K = len(O); idx = np.array(v); s = np.arange(1, l); us = (u * s) % l; sols = []
for ini in range(0, 1 << K, 1 << 19):
    m = np.arange(ini, min(ini + (1 << 19), 1 << K), dtype=np.int64); X = (((m[:, None] >> np.arange(K)) & 1) * 2 - 1).astype(np.int8)
    A = X[:, idx]; A = A[A.sum(1) == 1]
    if not len(A): continue
    P = np.rint(np.fft.ifft(np.abs(np.fft.fft(A, axis=1)) ** 2, axis=1).real).astype(np.int64)
    sols += [tuple(r) for r in A[(P[:, s] + P[:, us] == -2).all(1)].tolist()]
def canon(a): return min(tuple(a[t * i % l] for i in range(l)) for t in range(1, l) if math.gcd(t, l) == 1)
B = {canon(a) for a in sols}
G = {canon(tuple(1 if c == '+' else -1 for c in x.split()[3])) for x in open(sys.argv[1]) if x[:3] == 'SOL'}
print('fuerza bruta: filas', 1 << K, '· soluciones', len(sols), '· clases', len(B), '| recorrido por casos: clases', len(G), '| iguales:', B == G)
