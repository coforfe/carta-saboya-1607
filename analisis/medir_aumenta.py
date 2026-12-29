"""Predicción 8: ¿qué palabra encaja mejor donde la copia escribe «aumenta»? Semilla 20360008. Uso: python3 -I analisis/medir_aumenta.py .   -> resultados/medida_aumenta.json
Modelo: P(palabra | anterior) · P(siguiente | palabra), con las parejas de palabras del Quijote, mezcladas con la frecuencia de cada palabra suelta."""
import json, math, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path
R = Path(sys.argv[1]); W = re.findall(r"[a-záéíóúüñ]+", (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf8").lower())
U = Counter(W); B = Counter(zip(W, W[1:])); N = len(W); C = sorted(w for w, n in U.items() if n >= 50); L = .5
def p(a, b): return L * B[a, b] / U[a] + (1 - L) * (U[b] + .5) / N if U[a] else (U[b] + .5) / N
def orden(H): return sorted(((sum(math.log10(p(a, w)) + math.log10(p(w, b)) for a, b in H), w) for w in C), reverse=True)
H = {"v01": ("españa", "son"), "v03": ("vemos", "no"), "v07": ("facciones", "si"), "v08": ("poco", "fiar"), "v09": ("yo", "fuesen"), "v11": ("gallarda", "añadiéndose")}
o = orden(H.values()); print(len(C), "palabras;", [(w, round(s, 2)) for s, w in o[:8]]); uno = {k: [w for _, w in orden([h])[:5]] for k, h in H.items()}; print(uno); r22 = [w for _, w in orden([("cardenal", "ha")])[:5]]; print("r22", r22)
r = random.Random(20360008); D = defaultdict(list)
for i in range(1, N - 1): D[W[i]].append((W[i-1], W[i+1]))
pos = sum(orden(r.sample(D["que"], 6))[0][1] == "que" for _ in range(100)); F = [w for w, _ in U.most_common(40) if w != "que"]; bien = falso = 0
for _ in range(100): w = r.choice(F); g = orden(r.sample(D[w], 6))[0][1]; bien += g == w; falso += g == "que"
print("controles: «que» acertada", pos, "de 100; otra palabra: acertada", bien, "y «que» por error", falso, "de 100")
(R / "resultados/medida_aumenta.json").write_text(json.dumps(dict(palabras=len(C), orden=[[w, round(s, 3)] for s, w in o[:20]], por_hueco=uno, r22_acuenta=r22, control_que=pos, control_otra_acertada=bien, control_que_por_error=falso), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
