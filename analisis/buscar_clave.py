"""Búsqueda de la clave: sustitución con homófonos, ajustada a castellano (letras seguidas, sin espacios). Uso: python3 -I analisis/buscar_clave.py . [fusiones]"""
import sys, re, random, math, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); fus = dict(p.split('=') for p in sys.argv[2:])
q = ''.join(c for c in unicodedata.normalize('NFD', (R/'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8').lower()) if 'a' <= c <= 'z'); AL = sorted(set(q)-set('kw'))
C = {k: Counter(q[i:i+k] for i in range(len(q)-k+1)) for k in (3, 4)}
def lg(g, M={}):
    if g not in M: M[g] = math.log10((C[4].get(g, 0)+.3)/(C[3].get(g[:3], 0)+8))
    return M[g]
T = []
for l in (R/'resultados/transcripcion_v1_trabajo.txt').read_text(encoding='utf8').splitlines():
    if l[0] == '#': continue
    s = re.sub(r'\{[^}]*\}', '', l[3:]); s = re.sub(r'\[[^\]]*\]', '|', s).replace('?', '|').replace(' ', ''); T.append(''.join(fus.get(c, c) for c in s))
seg = ''.join(T).split('|'); S = sorted(set(''.join(seg))); print(len(''.join(seg)), len(S), Counter(''.join(seg)).most_common())
occ = {s: set() for s in S}; G = []
for x in seg:
    for i in range(len(x)-3):
        for c in x[i:i+4]: occ[c].add(len(G))
        G.append(x[i:i+4])
def corre(sd):
    r = random.Random(sd); f = Counter(q); K = {s: r.choices(AL, [f[a] for a in AL])[0] for s in S}
    NS = Counter(''.join(seg)); tl = sum(NS.values()); fr = {a: f[a]/len(q) for a in AL}
    def pen():
        h = Counter()
        for s in S: h[K[s]] += NS[s]
        return -sum(n*math.log10(n/tl/fr[a]) for a, n in h.items())  # castiga repartos de letras impropios del castellano
    v = [lg(''.join(K[c] for c in g)) for g in G]; P0 = pen(); tot = sum(v)+P0; best = (tot, dict(K)); N = 12000
    for it in range(N):
        t = 6*(1-it/N)+.05; a = r.choice(S); old = {a: K[a]}
        if r.random() < .4: b = r.choice(S); old[b] = K[b]; K[a], K[b] = K[b], K[a]
        else: K[a] = r.choice(AL)
        ix = set().union(*(occ[c] for c in old)); nv = {i: lg(''.join(K[c] for c in G[i])) for i in ix}; P1 = pen(); d = sum(nv[i]-v[i] for i in ix)+P1-P0
        if d >= 0 or r.random() < math.exp(d/t*2.3):
            for i in ix: v[i] = nv[i]
            tot += d; P0 = P1
            if tot > best[0]: best = (tot, dict(K))
        else: K.update(old)
    return best
from concurrent.futures import ProcessPoolExecutor
if __name__ == '__main__':
    import multiprocessing as mp; mp.set_start_method('fork')
    with ProcessPoolExecutor() as ex: B = sorted(ex.map(corre, range(20390000, 20390024)), key=lambda t: -t[0])
    for v, K in B[:3]:
        print(round(v/len(G), 3), ' '.join(s+K[s] for s in S)); print('\n'.join(''.join(K.get(c, ' ') for c in t) for t in T[:25]) if v == B[0][0] else '')
