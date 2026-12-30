# TK-2476 · Filas comprimidas posibles (sumas por clase de resto) para un par enlazado, y una fila de partida por cada una.
# Uso: python3 comprimidas.py l h u d [d2]   -> imprime "CAND id | comprimida(s) | fila de + y -"
# Fila a fija por H = <h>; b_i = a_{u i}. La comprimida a largo d es C_r = suma de a_i con i = r (mod d).
# Condiciones exactas: suma C = 1; suma C^2 = ((d-1)(2l+2)+2)/(2d); PAF_C(s) + PAF_C(u s) = -2 l/d para s != 0.
import sys, itertools, numpy as np
def orbitas(l, h):
    v = [-1] * l; O = []
    for i in range(l):
        if v[i] < 0:
            o = []; x = i
            while v[x] < 0: v[x] = len(O); o.append(x); x = x * h % l
            O.append(o)
    return O
def grupos(l, h, d):
    O = orbitas(l, h); G = {}
    for k, o in enumerate(O): G.setdefault(tuple(sorted(i % d for i in o)), []).append(k)
    return O, G
def pasa(C, l, u, d):  # C: matriz (n, d) de enteros
    C = np.asarray(C, dtype=np.int64); m = l // d
    ok = (C.sum(1) == 1) & ((C * C).sum(1) * 2 * d == (d - 1) * (2 * l + 2) + 2)
    C = C[ok]; idx = np.flatnonzero(ok)
    if not len(C): return idx
    P = np.rint(np.fft.ifft(np.abs(np.fft.fft(C, axis=1)) ** 2, axis=1).real).astype(np.int64)
    s = np.arange(1, d); ok2 = (P[:, s] + P[:, (u * s) % d] == -2 * m).all(1)
    return idx[ok2]
def candidatas(l, h, u, d, tope=4_000_000):
    """Devuelve (O, claves de grupo, lista de vectores t: suma de signos por grupo)."""
    O, G = grupos(l, h, d); claves = sorted(G); M = np.zeros((len(claves), d), dtype=np.int64)
    for g, c in enumerate(claves):
        for r in c: M[g, r] += 1
    rangos = [np.arange(-len(G[c]), len(G[c]) + 1, 2) for c in claves]
    total = int(np.prod([len(r) for r in rangos], dtype=object)); sal = []
    if total <= 50_000_000:
        # producto completo, por tandas
        mitad = len(rangos) // 2
        A = np.array(list(itertools.product(*rangos[:mitad])), dtype=np.int64).reshape(-1, mitad)
        B = np.array(list(itertools.product(*rangos[mitad:])), dtype=np.int64).reshape(-1, len(rangos) - mitad)
        CA = A @ M[:mitad]; CB = B @ M[mitad:]; paso = max(1, tope // len(B))
        for i in range(0, len(A), paso):
            a = A[i:i + paso]; C = (CA[i:i + paso, None, :] + CB[None, :, :]).reshape(-1, d)
            for j in pasa(C, l, u, d): sal.append(np.concatenate([a[j // len(B)], B[j % len(B)]]))
    else:
        # dos mitades encontradas por (suma, norma): solo si los grupos no comparten restos
        assert (M.sum(0) <= M.max(0)).all() and ((M > 0).sum(0) <= 1).all(), "grupos que comparten restos: producto demasiado grande"
        mitad = len(rangos) // 2; w = M.sum(1)  # cuantos restos cubre cada grupo (cada uno con multiplicidad igual)
        mult = M.max(1)
        def lado(rs, ws, ms):
            X = np.array(list(itertools.product(*rs)), dtype=np.int64); s = X @ (ws); n = (X * X) @ (ws * ms)
            return X, s, n
        A, sa, na = lado(rangos[:mitad], w[:mitad], mult[:mitad]); B, sb, nb = lado(rangos[mitad:], w[mitad:], mult[mitad:])
        N = ((d - 1) * (2 * l + 2) + 2) // (2 * d); tabla = {}
        for j, k in enumerate(zip(sb.tolist(), nb.tolist())): tabla.setdefault(k, []).append(j)
        tabla = {k: np.array(v) for k, v in tabla.items()}
        lote_a, lote_b = [], []
        def vacia():
            if not lote_a: return
            ia = np.concatenate(lote_a); ib = np.concatenate(lote_b); C = A[ia] @ M[:mitad] + B[ib] @ M[mitad:]
            for j in pasa(C, l, u, d): sal.append(np.concatenate([A[ia[j]], B[ib[j]]]))
            lote_a.clear(); lote_b.clear()
        n = 0
        for i, k in enumerate(zip((1 - sa).tolist(), (N - na).tolist())):
            js = tabla.get(k)
            if js is None: continue
            lote_a.append(np.full(len(js), i)); lote_b.append(js); n += len(js)
            if n > tope: vacia(); n = 0
        vacia()
    return O, G, claves, sal
def fila_un_modulo(l, O, G, claves, t):
    a = [0] * l
    for c, tg in zip(claves, t):
        ks = G[c]; mas = (len(ks) + int(tg)) // 2
        for n, k in enumerate(ks):
            for i in O[k]: a[i] = 1 if n < mas else -1
    return ''.join('+' if x > 0 else '-' for x in a)
def comprime(fila, d):
    a = [1 if c == '+' else -1 for c in fila]; return [sum(a[i] for i in range(len(a)) if i % d == r) for r in range(d)]
if __name__ == '__main__':
    l, h, u = map(int, sys.argv[1:4]); ds = list(map(int, sys.argv[4:]))
    if len(ds) == 1:
        O, G, claves, sal = candidatas(l, h, u, ds[0])
        print('# l', l, 'h', h, 'u', u, 'd', ds[0], 'grupos', [(c[:1], len(G[c])) for c in claves], 'candidatas', len(sal))
        for n, t in enumerate(sal):
            f = fila_un_modulo(l, O, G, claves, t); print('CAND', n, '|', ' '.join(map(str, comprime(f, ds[0]))), '|', f)
