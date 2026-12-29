"""Predicción 7: ¿qué signo gana más si puede valer además h, j o p? Uso: python3 -I analisis/medir_letras_que_faltan.py .   -> resultados/medida_letras_que_faltan.json
Los demás valores, los de tabla_1607.py con lo medido antes: § = a; b con forma de v = i (ya va como v); ♀ y Ω con raya, dobles; Z = t y 0 = n (inferidos)."""
import json, math, re, sys, unicodedata
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); import tabla_1607 as T
def lim(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('v', 'u').replace('x', 'j').replace('y', 'i').replace('z', 'c')
q = lim((R / 'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8')); G = Counter(q[i:i+4] for i in range(len(q) - 3)); G3 = Counter(q[i:i+3] for i in range(len(q) - 2))
lp = lambda a, c: math.log10((G[a + c] + .1) / (G3[a] + 3)); V = {**T.VALOR, "$": "a", "F": "ll", "W": "ss", "O": "nn", "Z": "t", "0": "n"}
def haz(J, extra, ancho=300):
    H = {'': 0.0}
    for c in J:
        M = {}
        for o in {V.get(c, ''), *extra.get(c, ())}:
            o = lim(o)
            for a, p in H.items():
                for x in o: p += lp(a, x) if len(a) == 3 else 0; a = (a + x)[-3:]
                if M.get(a, -1e9) < p: M[a] = p
        H = dict(sorted(M.items(), key=lambda t: (-t[1], t[0]))[:ancho])
    return max(H.values())
def uno(a): return a[0], a[1], sum(haz(j, a[3]) for j in a[2])


def main():
    L = {}
    for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8"):
        if l[0] != "#": k, _, t = l.rstrip("\n").partition(" "); L[k] = re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s]", "", t)
    J = ["".join(L[k] for k in sorted(L) if k[0] == f) for f in "rv"]; S = sorted(set("".join(J))); base = {"5": ("p",)}
    tareas = [("-", "base", J, {})] + [(X, s, J, {**({} if X == "p" else base), s: (X,)}) for X in "hjp" for s in S] + [("-", "base con p", J, base)]
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(uno, tareas, chunksize=4))
    b = {s: v for X, s, v in r if X == "-"}; res = {}
    for X in "hjp": o = sorted(((round(v - b["base" if X == "p" else "base con p"], 2), s) for Y, s, v in r if Y == X), reverse=True); res[X] = [[s, v] for v, s in o]; print(X, o[:6])
    (R / "resultados/medida_letras_que_faltan.json").write_text(json.dumps(dict(nota="ganancia en log10 de probabilidad al dejar que el signo valga además esa letra", **res), ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__": main()
