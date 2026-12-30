# TK-2476 · Revisa un recorrido: cada caso hecho debe traer tantas hojas como rejillas dice la cuenta exacta. Uso: python3 -I revisa_agota.py casos.txt parte_*.txt
import sys
esp = {int(x.split()[1]): int(x.split('|')[-1]) for x in open(sys.argv[1]) if x[:5] == 'CASO '}
h = {}; sol = []
for f in sys.argv[2:]:
    for x in open(f):
        if x[:5] == 'CASO ': h[int(x.split()[1])] = int(x.split('hojas=')[1].split()[0])
        if x[:4] == 'SOL ': sol.append(x.strip())
mal = [k for k in h if h[k] != esp[k]]
print('casos hechos', len(h), 'de', len(esp), '· rejillas recorridas %.4e de %.4e' % (sum(h.values()), sum(esp.values())), '· casos con cuenta distinta:', len(mal), '· soluciones:', len(sol))
for s in sol[:10]: print(s[:60])
