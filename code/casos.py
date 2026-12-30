# TK-2476 · Casos de un largo l = d1*d2 con dos compresiones. Uso: python3 casos.py l h u d1 d2 > casos.txt
# Requiere: h = 1 (mod d1) (las filas de la rejilla son los restos mod d1) y numero par de columnas.
# Cada linea: CASO n | signos de los d1 puntos fijos | mas por fila | mas por columna | rejillas (cuenta exacta)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprimidas as cp
from casos_185 import rejillas
def clases(l, h, u, d):
    O, G, claves, sal = cp.candidatas(l, h, u, d); v = set()
    for t in sal:
        C = cp.comprime(cp.fila_un_modulo(l, O, G, claves, t), d)
        v.add(min(tuple(C[m * r % d] for r in range(d)) for m in range(1, d) if math.gcd(m, d) == 1))
    return sorted(v)
if __name__ == '__main__':
    l, h, u, d1, d2 = map(int, sys.argv[1:6]); assert h % d1 == 1 and l == d1 * d2
    vis = set(); reps = []
    for r in range(1, d2):
        if r not in vis:
            x = r
            while x not in vis: vis.add(x); x = x * h % d2
            reps.append(r)
    nc = len(reps); assert nc % 2 == 0
    n = 0; tot = 0; C2 = clases(l, h, u, d2)
    for F in clases(l, h, u, d1):
        f = [1 if F[j] % 6 == 1 else -1 for j in range(d1)]; fil = [((F[j] - f[j]) // 3 + nc) // 2 for j in range(d1)]
        for C in C2:
            col = [(C[r] + d1) // 2 for r in reps]
            if sum(f) != C[0] or sum(fil) != sum(col): continue
            k = rejillas(tuple(sorted(fil)), tuple(sorted(col))); tot += k
            print('CASO', n, '|', *f, '|', *fil, '|', *col, '|', k); n += 1
    print('# l', l, 'h', h, 'u', u, 'casos', n, 'rejillas', tot)
