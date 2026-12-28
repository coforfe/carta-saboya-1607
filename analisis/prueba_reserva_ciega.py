"""Prueba 1 repetida con la segunda copia, hecha a ciegas (sin ver la clave ni la primera copia), del f. 299v.
Uso: python3 -I analisis/prueba_reserva_ciega.py .   Misma medida, semilla y tabla que prueba_reserva.py; no hay predicción nueva.
La copia ciega da otros nombres a signos que la primera junta: se traducen (NOMBRES) antes de leer.
Naturalidad por cuartetos de letras del Quijote contra 1.000 tablas barajadas, y letras dentro de palabras del Quijote."""
import sys, re, random, json, math, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); FASE = 'comprobar_ciega'; sys.path.insert(0, str(R/'analisis')); import tabla_1607 as T
def lim(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('z', 'c').replace('h', '')
Q = (R/'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8'); W = Counter(lim(w) for w in re.findall(r'\w+', Q)); W.pop('', None)
q = lim(Q); G = Counter(q[i:i+4] for i in range(len(q)-3)); G3 = Counter(q[i:i+3] for i in range(len(q)-2))
def nat(s): return sum(math.log10((G[s[i:i+4]]+.1)/(G3[s[i:i+3]]+3)) for i in range(len(s)-3))/max(1, len(s)-3)
NOMBRES = {'S': '5', '$': '5', 'T': '+', '9': 'q', '(': 'n', '=': '+', '^': ''}
L = [l.rstrip('\n').split(' ', 1)[1] for l in open(R/'resultados/transcripcion_v2_ciega.txt', encoding='utf8') if l.startswith('v')]
J = ''.join(NOMBRES.get(c, c) for c in ''.join(re.sub(r'\[[^\]]*\]|\{[^}]*\}|[?\s]', '', l) for l in L)); sin = Counter(c for c in J if c not in T.VALOR)
def leer(s, V): return ''.join(V.get(c, '') for c in s)
def parte(s, m=12):
    b = [0]*(len(s)+1)
    for i in range(1, len(s)+1): b[i] = max([b[i-1]]+[b[j]+i-j for j in range(max(0, i-m), i-3) if W[s[j:i]] >= 3])
    return b[-1]/len(s)
val = lim(leer(J, T.VALOR)); n, p = nat(val), parte(val); rng = random.Random(20360002); K = sorted(T.VALOR); B, P = [], []
for _ in range(1000):
    v = [T.VALOR[k] for k in K]; rng.shuffle(v); x = lim(leer(J, dict(zip(K, v)))); B.append(nat(x)); P.append(parte(x))
C = [q[i:i+len(val)] for i in (rng.randrange(len(q)-len(val)) for _ in range(200))]
res = dict(fase=FASE, signos=len(J), sin_valor=dict(sin), naturalidad=round(n, 3), barajadas_mejor=round(max(B), 3), control_quijote=[round(min(map(nat, C)), 3), round(max(map(nat, C)), 3)],
 letras_en_palabras=round(p, 3), barajadas_palabras_mejor=round(max(P), 3), control_palabras=[round(min(map(parte, C)), 3), round(max(map(parte, C)), 3)])
(R/f'resultados/prueba1_{FASE}.json').write_text(json.dumps(res, ensure_ascii=False, indent=1)+'\n', encoding='utf8'); print(res)
