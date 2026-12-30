"""¿Son descuidos sueltos o un valor que faltaba en la clave? (sexto añadido, punto 3, de protocolo_texto_unico.md)
Si cada fallo fuera un signo cualquiera, sacado al azar con la frecuencia de cada uno, ¿cuántas veces coincidirían tantos en el mismo signo, sea el que sea?
Uso: python3 -I analisis/medir_valores_que_faltaban.py .   -> resultados/medida_valores_que_faltaban.json"""
import json, re, sys
from collections import Counter
from math import comb
from pathlib import Path
R = Path(sys.argv[1]); C = Counter()
for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8"):
    if l[0] != "#": C.update(re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s]", "", l.rstrip("\n").partition(" ")[2]))
N = sum(C.values()); p = {g: n / N for g, n in C.items()}
def azar(n, k): return sum(sum(comb(n, j) * q ** j * (1 - q) ** (n - j) for j in range(k, n + 1)) for q in p.values())    # cota: suma para todos los signos
CASOS = {"x/j": (dict(dexo="w", dexado="w", viejo="w", mejor="w", congoxa="8"), "w"), "g": ({"gallarda": "+", "obligacion": "+", "gusto": "+"}, "+")}
res = {}
for x, (pal, g) in CASOS.items():
    k = sum(v == g for v in pal.values()); a = azar(len(pal), k); res[x] = dict(palabras=pal, signo=g, frecuencia_del_signo=round(p[g], 4), coinciden=f"{k} de {len(pal)}", probabilidad_por_azar=float(f"{a:.2g}"), se_admite=a < .01)
g3 = "".join(re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s]", "", l.rstrip("\n").partition(" ")[2]) for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8") if l[0] == "v" and l[1:3] >= "10")
res["g"]["el_3_sale_despues_del_v10"] = g3.count("3"); (R / "resultados/medida_valores_que_faltaban.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))
