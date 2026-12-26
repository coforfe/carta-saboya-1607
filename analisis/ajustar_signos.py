"""Para cada signo, qué letra da el castellano más natural con el resto de la tabla fija. Uso: python3 -I analisis/ajustar_signos.py ."""
import sys, re, math, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R/'analisis')); import tabla_1607 as T
q = ''.join(c for c in unicodedata.normalize('NFD', (R/'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8').lower()) if 'a' <= c <= 'z')
C = {k: Counter(q[i:i+k] for i in range(len(q)-k+1)) for k in (3, 4)}
lg = lambda g: math.log10((C[4].get(g, 0)+.3)/(C[3].get(g[:3], 0)+8))
seg = []
for l in (R/'resultados/transcripcion_v1_trabajo.txt').read_text(encoding='utf8').splitlines():
    if l[0] != '#': seg += re.sub(r'\[[^\]]*\]|\?', '|', re.sub(r'\{[^}]*\}', '', l[3:]).replace(' ', '')).split('|')
def sc(V): return sum(lg(''.join(V.get(c, 'x') for c in x[i:i+4])) for x in seg for i in range(len(x)-3))
N = Counter(''.join(seg)); base = sc(T.VALOR)
for s in sorted(N, key=lambda s: -N[s]):
    r = sorted(((sc({**T.VALOR, s: a}), a) for a in 'abcdefghilmnopqrstuvxyz'), reverse=True)
    print(f"{s} x{N[s]:3} tabla={T.VALOR.get(s,'?')}  mejor={r[0][1]} ({r[0][0]-base:+.1f})  2.ª={r[1][1]} ({r[1][0]-base:+.1f})")
