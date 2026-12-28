"""Compara la segunda copia a ciegas (v2) con la primera (v1) y lee las dos con la tabla de 1607.
Uso: python3 -I analisis/comparar_copias_v1.py .   Escribe resultados/comparar_copias_v1.txt"""
import re, sys, difflib, collections
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis"))
from tabla_1607 import VALOR
def carga(f):
    d = {}
    for l in open(R / "resultados" / f, encoding="utf-8"):
        if l.startswith("#") or not l.strip(): continue
        k, _, t = l.rstrip("\n").partition(" "); d[k] = t
    return d
v1 = {**carga("transcripcion_v1_trabajo.txt"), **carga("transcripcion_v1_reserva.txt")}
v2 = carga("transcripcion_v2_ciega.txt")
# La copia ciega da otros nombres a signos que la primera junta: se traducen antes de leer.
NOMBRES = {"S": "5", "$": "5", "T": "+", "9": "q", "(": "n", "=": "+"}
def signos(t, nombres=False):
    t = re.sub(r"\[[^\]]*\]", "", t); t = re.sub(r"\{[^}]*\}", "", t); t = re.sub(r"[?\s^]", "", t)
    return "".join(NOMBRES.get(c, c) for c in t) if nombres else t
lee = lambda s: "".join(VALOR.get(c, "·") for c in s)
pares = [(f"{i:02d}", f"r{i+1:02d}") for i in range(25)] + [(f"v{i:02d}", f"v{i:02d}") for i in range(1, 15)]
def acuerdo(a, b):
    m = sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return m, len(a), len(b)
out = []; T = collections.Counter(); cambios = collections.Counter()
for k1, k2 in pares:
    a, b = signos(v1.get(k1, "")), signos(v2.get(k2, ""))
    bn = signos(v2.get(k2, ""), True)
    for nombre, x, y in (("signos", a, b), ("signos_nombres", a, bn), ("letras", lee(a), lee(bn))):
        m, la, lb = acuerdo(x, y); T[nombre, 0] += m; T[nombre, 1] += la; T[nombre, 2] += lb
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, bn, autojunk=False).get_opcodes():
        if op != "equal": cambios[a[i1:i2] or "-", bn[j1:j2] or "-"] += 1
    out.append(f"{k1}  v1 {lee(a)}\n     v2 {lee(bn)}")
f = lambda n: 2 * T[n, 0] / (T[n, 1] + T[n, 2])
cab = [f"# Segunda copia a ciegas frente a la primera (Saboya 1607, ff. 299r-299v). Nombres traducidos: {sorted(NOMBRES.items())}",
       f"signos v1 {T['signos',1]}, v2 {T['signos',2]}",
       f"acuerdo en signos, nombres tal cual: {f('signos'):.3f}",
       f"acuerdo en signos, nombres traducidos: {f('signos_nombres'):.3f}",
       f"acuerdo en letras leídas con la tabla de 1607: {f('letras'):.3f}",
       "cambios más frecuentes (v1 -> v2, nombres traducidos):"]
cab += [f"  {p!r} -> {q!r}: {n}" for (p, q), n in sorted(cambios.items(), key=lambda t: (-t[1], t[0]))[:25]]
(R / "resultados" / "comparar_copias_v1.txt").write_text("\n".join(cab + [""] + out) + "\n", encoding="utf-8")
print("\n".join(cab))
