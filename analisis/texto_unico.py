"""Texto único a partir de las dos copias y del juicio a ciegas (protocolo_texto_unico.md).
Uso: python3 -I analisis/texto_unico.py . cotejo|escribir
cotejo: controles, acuerdo entre lectores y lista de lo que falta por desempatar (resultados/juicio_texto_unico_pendientes.txt).
escribir: resultados/transcripcion_v3_unica.txt y resultados/juicio_texto_unico_decisiones.tsv"""
import csv, json, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from juicio_texto_unico import alinear; from situar_signos import v1


def lector(n):
    """id -> (copia elegida: 'A', 'B' o 'ninguna'; seguridad; motivo; tipo)"""
    f = R / f"resultados/juicio_texto_unico_respuestas_lector{n}.tsv"
    if not f.exists(): return {}
    r = {int(x["n"]): x for x in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}; o = {}
    for p in json.load(open(R / f"resultados/juicio_texto_unico_clave_lector{n}.json", encoding="utf-8")):
        x = r[p["n"]]; a = x["respuesta"].strip().lower(); o[p["id"]] = (p.get(a, "ninguna"), x["seguridad"].strip(), (x.get("motivo") or "").strip(), p)
    return o


def dobles():
    """Sitios que los dos lectores ven de trazo doble, y los que ve solo uno."""
    v = Counter()
    for n in (1, 2):
        r = {int(x["n"]): x["clase"].strip() for x in csv.DictReader(open(R / f"resultados/juicio_dobles_respuestas_lector{n}.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
        for p in json.load(open(R / f"resultados/juicio_dobles_clave_lector{n}.json")): v[p["id"]] += r[p["n"]] == "doble"
    return {i for i in v if v[i] == 2}, {i for i in v if v[i] == 1}


def main():
    L = {n: lector(n) for n in (1, 2, 3)}; ids = sorted(L[1])
    for n in L:
        c = [v for v in L[n].values() if v[3]["tipo"] == "control"]
        if L[n]: print(f"lector {n}: controles {sum(v[0] == 'A' for v in c)}/{len(c)}; elige", dict(Counter((v[3]["tipo"], v[0]) for v in L[n].values())))
    ig = [i for i in ids if L[1][i][0] == L[2][i][0]]; print("lectores 1 y 2, iguales:", len(ig), "de", len(ids)); falta = [i for i in ids if i not in ig or L[1][i][0] == "ninguna"]
    for i in falta: p = L[1][i][3]; print(i, p["pre"] + "[" + p["A"] + "|" + p["B"] + "]" + p["pos"], *[(L[n][i][0], L[n][i][1], L[n][i][2][:60]) for n in L if i in L[n]])
    (R / "resultados/juicio_texto_unico_pendientes.txt").write_text("\n".join(falta) + "\n")
    if sys.argv[2] != "escribir": return
    AL, A = alinear(), v1(); dec = {}; dob, uno = dobles(); print('dobles:', len(dob), sorted(dob), '| solo un lector:', sorted(uno))
    for i in ids:
        v = Counter(L[n][i][0] for n in L if i in L[n]); e, c = v.most_common(1)[0]
        dec[i] = (e, "") if c >= 2 and e != "ninguna" else ("B", "sin mayoría")
    with open(R / "resultados/juicio_texto_unico_decisiones.tsv", "w", encoding="utf-8") as h:
        h.write("sitio\ttipo\tcopia_A\tcopia_B\tlector1\tlector2\tlector3\tqueda\tnota\n")
        for i in ids:
            p = L[1][i][3]
            if p["tipo"] != "control": h.write("\t".join([i, p["tipo"], p["A"] or "-", p["B"] or "-", *[(L[n][i][0] if i in L[n] else "") for n in (1, 2, 3)], p[dec[i][0]] or "-", dec[i][1]]) + "\n")
    out = ["# Mss/1492, ff. 299r-299v (BNE): texto único de las dos copias. Hecho con analisis/texto_unico.py según analisis/protocolo_texto_unico.md · 2026-12-29",
           "# Mismos caracteres que la primera copia, salvo la S, que se cuenta como 5, y $ = S de trazo doble (véase el protocolo). ? = borrón en la foto; { } = tachado; [ ] = en claro."]
    for k in sorted(A):
        fijo = {t[1]: t for t in AL[k] if t[0] == "="}; dif = {t[1]: t for t in AL[k] if t[0] == "?"}; s = ""; i = 0
        while i <= len(A[k]):
            if i in dif:
                t = dif.pop(i); e = dec.get(f"{k}:{t[1]}", ("A", ""))[0]; u = {"A": t[3], "B": t[4]}[e]
                if u.count("5") == 1 and any(f"{k}:{x}" in dob for x in range(t[1], t[2])): u = u.replace("5", "$")
                s += u
                if t[2] > i: i = t[2]; continue
            if i == len(A[k]): break
            g = A[k][i]
            if len(g) > 1 or g == "?": s += g
            elif i in fijo: e = dec.get(f"{k}:{i}", ("A", ""))[0]; s += "f" if g == "q" and e == "B" else ("$" if f"{k}:{i}" in dob else "5") if g in "5S" else g
            i += 1
        out.append(f"{k} {s}")
    (R / "resultados/transcripcion_v3_unica.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out))


if __name__ == "__main__": main()
