# TK-2476 · Controles pedidos por GPT (29-12): (1) en 65, u = 8 y u = 18 juntos: deben salir 20 y 5 clases (cuenta independiente de GPT);
# (2) la rama de dos mitades de comprimidas.py, forzada, da las mismas comprimidas que el producto completo (65 a largo 13).
# Uso: python3 control_65_dos.py salida_de_agota_con_u_8_y_18
import sys, os, math, inspect
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprimidas as cp
l = 65
def canon(a): return min(tuple(a[t * i % l] for i in range(l)) for t in range(1, l) if math.gcd(t, l) == 1)
cl = {}
for x in open(sys.argv[1]):
    if x[:3] == 'SOL':
        p = x.split(); cl.setdefault(p[2], set()).add(canon(tuple(1 if c == '+' else -1 for c in p[3])))
print('clases por u:', {k: len(v) for k, v in sorted(cl.items())}, '· esperado: u=8 -> 20, u=18 -> 5')
src = inspect.getsource(cp.candidatas).replace('total <= 50_000_000', 'total <= 0'); ns = dict(cp.__dict__); exec(src, ns)
for u in (8, 18):
    A = sorted(tuple(int(v) for v in t) for t in cp.candidatas(65, 16, u, 13)[3]); B = sorted(tuple(int(v) for v in t) for t in ns['candidatas'](65, 16, u, 13)[3])
    print('u', u, '· comprimidas a 13: producto completo', len(A), '· dos mitades', len(B), '· iguales:', A == B)
