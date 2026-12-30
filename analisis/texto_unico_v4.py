"""Texto único v4: el v3 con los cambios que ven los dos lectores a ciegas (sexto añadido de protocolo_texto_unico.md).
Uso: python3 -I analisis/texto_unico_v4.py .   -> resultados/transcripcion_v4_unica.txt, juicio_huecos_decisiones.tsv y juicio_huecos_medidas.json"""
import csv, json, math, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from juicio_huecos import V; from tabla_1607_v2 import VALOR
tsv = lambda f: list(csv.DictReader(open(R / "resultados" / f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)); jso = lambda f: json.load(open(R / "resultados" / f, encoding="utf-8"))
RAYA = {"w": "W", "f": "F", "o": "O"}


def formas(lec):
    """(renglón, puesto) -> signo que ve el lector, o None."""
    c = jso(f"juicio_huecos_formas_clave_lector{lec}.json"); m = {"almohadilla": {"a": "#", "b": "t"}, "cinco": {"a": "5", "b": "y"}, "omega": {"si": "W", "no": "w"}, "venus": {"si": "F", "no": "f"}}; o = {}
    for r in tsv(f"juicio_huecos_formas_respuestas_lector{lec}.tsv"):
        k, i = c[r["serie"]][int(r["n"]) - 1].split(":"); o[(k, int(i))] = m[r["serie"]].get(r["respuesta"].strip().lower().replace("í", "i"))
    return o


def alinea(a, b):
    """Alineación más barata entre lo que hay (a) y lo que ve el lector (b): lista de (i, signo visto o ''), y (i-.5, signo) para los añadidos."""
    m, n = len(a), len(b); C = [[None] * (n + 1) for _ in range(m + 1)]; C[0][0] = (0, None)
    for i in range(m + 1):
        for j in range(n + 1):
            op = []
            if i and j: op.append((C[i - 1][j - 1][0] + (0 if a[i - 1] == b[j - 1] else 1), (i - 1, j - 1)))
            if i: op.append((C[i - 1][j][0] + 1.01, (i - 1, j)))
            if j: op.append((C[i][j - 1][0] + 1.01, (i, j - 1)))
            if op: C[i][j] = min(op)
    o = []; i, j = m, n
    while i or j:
        p, q = C[i][j][1]; o.append((p, b[q]) if p < i and q < j else (p, "") if p < i else (i - .5, b[q])); i, j = p, q
    return o[::-1]


def ventanas(lec):
    """(renglón, puesto) -> conjunto de lo visto (una ventana puede solaparse con otra)."""
    c = jso(f"juicio_huecos_ventanas_clave_lector{lec}.json"); r = {int(x["n"]): x["signos"] for x in tsv(f"juicio_huecos_ventanas_respuestas_lector{lec}.tsv")}; o = {}
    for v in c["ventanas"]:
        k, a, b = v["renglon"], v["a"], v["b"]; s = []
        for t in re.sub(r"\[[^\]]*\]", " @ ", r[v["n"]]).split():
            t = t.lstrip("~"); y = t.endswith("^"); t = t.rstrip("^"); g = "[" if t == "@" else c["signos"].get(t, t if t in "?*" else "?"); s.append(RAYA.get(g, g) if y else g)
        base = ["[" if len(g) > 1 else g for g in V[k][a:b + 1]]
        al = alinea(base, s)
        for i, g in al:
            if i % 1 and (i < 0 or i > b - a): continue          # en los extremos no se añade nada
            if not g and not (any(x for j, x in al if j < i) and any(x for j, x in al if j > i)): continue    # ni se quita: si falta el primero o el último, es que el recorte no lo cogió (corregido tras abrir las respuestas: v04)
            o.setdefault((k, a + i), set()).add(g)
    return o, {(v["renglon"], i): v["tipo"] for v in c["ventanas"] for i in range(v["a"], v["b"] + 1)}


def decide():
    F5, F6 = formas(5), formas(6); (W7, tipo), (W8, _) = ventanas(7), ventanas(8); D = {}; filas = []
    for q in sorted(set(F5) | set(W7) | set(W8)):
        k, i = q; hay = "" if i % 1 else V[k][i]; hay = "[" if len(hay) > 1 else hay
        fo = F5.get(q) if q in F5 and F5[q] == F6.get(q) else None; w7, w8 = W7.get(q, {""} if i % 1 else set()), W8.get(q, {""} if i % 1 else set()); co = sorted((w7 & w8) - {"?", "["}); ve = co[0] if len(co) == 1 else None; ventana = q in W7 or q in W8
        if ve == "*": ve = "?"
        queda = hay; por = ""
        if fo and fo != hay and not (hay in w7 and hay in w8): queda, por = fo, "forma"
        if ventana and ve is not None and ve != hay and not (fo == hay and fo): queda, por = (ve, por + "+ventana" if ve == queda else "ventana") if por != "forma" or ve == queda else (hay, "")
        if queda != hay and hay != "[": D[q] = queda
        if queda != hay or (q in F5 and (F5[q] != hay or F6.get(q) != hay)) or w7 | w8 - {hay, ""}: filas.append([k, i, hay or "-", F5.get(q) or "-", F6.get(q) or "-", "/".join(x or "nada" for x in sorted(w7)) or "-", "/".join(x or "nada" for x in sorted(w8)) or "-", queda or "nada", por if queda != hay else "", tipo.get((k, math.ceil(i)), "")])
    return D, filas, tipo


def lim(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha()).replace("v", "u").replace("x", "j").replace("y", "i").replace("z", "c")


def naturalidad(TX):
    q = lim((R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf8")); G = Counter(q[i:i + 4] for i in range(len(q) - 3)); G3 = Counter(q[i:i + 3] for i in range(len(q) - 2)); lp = lambda a, c: math.log10((G[a + c] + .1) / (G3[a] + 3)); T = N = 0; res = {}
    for f in "rv":
        J = [c for k in sorted(TX) if k[0] == f for c in TX[k] if len(c) == 1 and c != "?"]; H = {"": (0.0, 0)}
        for c in J:
            M = {}
            for a, (p, n) in H.items():
                for o in VALOR.get(c, ("",)):
                    b, p2, n2 = a, p, n
                    for x in o:
                        if len(b) == 3: p2 += lp(b, x); n2 += 1
                        b = (b + x)[-3:]
                    if b not in M or M[b][0] < p2: M[b] = (p2, n2)
            H = dict(sorted(M.items(), key=lambda t: -t[1][0])[:300])
        p, n = max(H.values()); T += p; N += n; res["299" + f] = round(p / n, 4)
    return {**res, "los_dos": round(T / N, 4)}


def main():
    D, filas, tipo = decide(); TX = {}
    for k in V:
        s = []
        for i, g in enumerate(V[k]):
            if (k, i - .5) in D: s.append(D[(k, i - .5)])
            s.append(D.get((k, i), g))
        TX[k] = [x for x in s if x]
    cab = ["# Mss/1492, ff. 299r-299v (BNE): texto único v4. La v3 con los cambios que ven dos lectores a ciegas (sexto añadido de analisis/protocolo_texto_unico.md; analisis/texto_unico_v4.py) · 2026-12-30", "# Mismos caracteres que la v3."]
    (R / "resultados/transcripcion_v4_unica.txt").write_text("\n".join(cab + [k + " " + "".join(TX[k]) for k in sorted(TX)]) + "\n", encoding="utf-8")
    (R / "resultados/juicio_huecos_decisiones.tsv").write_text("\n".join("\t".join(map(str, f)) for f in [["renglon", "puesto", "v3", "lector5", "lector6", "lector7", "lector8", "queda", "por", "ventana"]] + filas) + "\n", encoding="utf-8")
    az = [q for q in tipo if tipo[q] == "azar"]; caz = [q for q in D if tipo.get((q[0], math.ceil(q[1]))) == "azar"]; om = [q for q in D if D[q] == "W" and V[q[0]][int(q[1])] == "w"]; cu = [("r05", 12), ("r14", 3), ("v01", 17), ("v03", 16)]; al = [(k, i) for k in V for i, g in enumerate(V[k]) if g == "#" and (k, i) not in cu]
    m = dict(cambios=len(D), previsión_9=dict(signos_en_ventanas_al_azar=len(az), cambian=len(caz), sitios=[f"{k}:{i}" for k, i in caz]), previsión_10=[f"{k}:{i}" for k, i in om], previsión_11=dict(de_las_cuatro=sum(D.get(q) == "t" for q in cu), otras=len(al), otras_que_pasan_a_t=[f"{k}:{i}" for k, i in al if D.get((k, i)) == "t"]), previsión_12=dict(antes=naturalidad(V), después=naturalidad(TX)))
    (R / "resultados/juicio_huecos_medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(json.dumps(m, ensure_ascii=False, indent=1)); print(*("\t".join(map(str, f)) for f in filas if f[8]), sep="\n")


if __name__ == "__main__": main()
