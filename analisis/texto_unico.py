"""Texto único a partir de las dos copias y de los juicios a ciegas (protocolo_texto_unico.md y sus dos añadidos).
Uso: python3 -I analisis/texto_unico.py . cotejo|segunda|escribir
cotejo: controles, acuerdo entre los lectores 1 y 2 y sitios pendientes. segunda: lectores 3 y 4 (cartilla) y clases 6/b/v. escribir: el texto único y las decisiones."""
import csv, json, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from juicio_texto_unico import alinear; from situar_signos import v1
tsv = lambda f: {int(x["n"]): x for x in csv.DictReader(open(R / "resultados" / f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
jso = lambda f: json.load(open(R / "resultados" / f, encoding="utf-8"))
NUEVO = "0"                                                      # «círculo abierto con raya larga a la derecha, sin palo»: no estaba en ninguna copia

# Lo que los lectores 3 y 4 describen con palabras («28», vecinos que no casan), pasado a signos. El motivo, al lado; sus respuestas, en resultados/.
DESCRITO = {"r22:4": ("0", "círculo abierto con raya larga; los dos lo igualan con v05:11"), "v05:11": ("0", "el mismo signo que r22:4, los dos"),
            "r14:6": ("9", "círculo con rabo largo, sin raya que lo cruce; los cuatro lectores"), "r03:0": ("?", "signo corregido o sobrescrito; los cuatro"),
            "r06:1": ("Z", "horquilla con dos patas: juicio_horquilla"), "v13:0": ("Z", "horquilla con dos patas: juicio_horquilla"),
            "r20:22": ("", "los cuatro descartan la x de la copia B: solo está el borrón"), "v01:31": ("+", "una cruz, los cuatro; la 6 que citan el 3 y el 4 es la vecina"),
            "v10:36": ("", "borrón, los dos: ya está el ? de la copia A"),
            "v13:19": ("t+", "los cuatro ven un solo signo de palos con una raya, y una cruz detrás; no hay #")}
QUITA = {"v13:19"}                                               # aquí lo visto incluye el signo siguiente de la copia A
CAMBIA = {"v10:27": "Z",                                         # las dos copias ponían X; los lectores lo agrupan con v13:0
          "v10:26": "", "r16:19": ""}                            # el borrón es el mismo signo que los lectores ven como ♀: no se cuenta dos veces


def lector(n):
    """id -> (copia elegida: 'A', 'B' o 'ninguna'; seguridad; motivo; pregunta)"""
    r = tsv(f"juicio_texto_unico_respuestas_lector{n}.tsv")
    return {p["id"]: (p.get(r[p["n"]]["respuesta"].strip().lower(), "ninguna"), r[p["n"]]["seguridad"].strip(), (r[p["n"]].get("motivo") or "").strip(), p) for p in jso(f"juicio_texto_unico_clave_lector{n}.json")}


def dobles():
    """Sitios que los dos lectores ven de trazo doble, y los que ve solo uno."""
    v = Counter()
    for n in (1, 2):
        r = tsv(f"juicio_dobles_respuestas_lector{n}.tsv")
        for p in jso(f"juicio_dobles_clave_lector{n}.json"): v[p["id"]] += r[p["n"]]["clase"].strip() == "doble"
    return {i for i in v if v[i] == 2}, {i for i in v if v[i] == 1}


def cartilla(n):
    """id -> (signos, seguridad, motivo), con los nombres de la primera copia."""
    c = jso(f"juicio_cartilla_clave_lector{n}.json"); r = tsv(f"juicio_cartilla_respuestas_lector{n}.tsv"); m = {**c["signos"], "0": "", "28": NUEVO, "?": "?"}
    return {p["id"]: ("".join(m[x] for x in r[p["n"]]["signos"].split()), r[p["n"]]["seguridad"].strip(), (r[p["n"]]["motivo"] or "").strip()) for p in c["sitios"]}


def clases():
    """id -> clase de forma ('6', 'v', 'b') si los dos lectores coinciden; y los desacuerdos."""
    m = {"seis": "6", "ve": "v", "be": "b", "otro": "?"}; a, b = ({p["id"]: m[r[p["n"]]["clase"].strip()] for p in jso(f"juicio_clases_clave_lector{n}.json")} for n, r in ((n, tsv(f"juicio_clases_respuestas_lector{n}.tsv")) for n in (1, 2)))
    return {i: a[i] for i in a if a[i] == b[i] != "?"}, {i: (a[i], b[i]) for i in a if a[i] != b[i] or a[i] == "?"}


def main():
    L = {n: lector(n) for n in (1, 2)}; ids = sorted(L[1]); corch = lambda p: p["pre"] + "[" + p["A"] + "|" + p["B"] + "]" + p["pos"]
    ig = [i for i in ids if L[1][i][0] == L[2][i][0]]; falta = [i for i in ids if i not in ig or L[1][i][0] == "ninguna"]
    if sys.argv[2] == "cotejo":
        for n in L:
            c = [v for v in L[n].values() if v[3]["tipo"] == "control"]; print(f"lector {n}: controles {sum(v[0] == 'A' for v in c)}/{len(c)}; elige", dict(Counter((v[3]["tipo"], v[0]) for v in L[n].values())))
        print("lectores 1 y 2, iguales:", len(ig), "de", len(ids))
        for i in falta: print(i, corch(L[1][i][3]), *[(L[n][i][0], L[n][i][1], L[n][i][2][:60]) for n in L])
        (R / "resultados/juicio_texto_unico_pendientes.txt").write_text("\n".join(falta) + "\n"); return
    C = {n: cartilla(n) for n in (3, 4)}; cl, clx = clases(); A = v1(); dob, _ = dobles()
    letra = lambda i: A[i.split(":")[0]][int(i.split(":")[1])]
    if sys.argv[2] == "segunda":
        for i in falta: print(i, corch(L[1][i][3]), L[1][i][0], L[2][i][0], "|", *[C[n][i] for n in C])
        print("clases (copia A -> forma):", dict(Counter((letra(i), c) for i, c in cl.items()))); print("cambian:", {i: letra(i) + ">" + c for i, c in sorted(cl.items()) if letra(i) != c}); print("sin acuerdo:", {i: letra(i) + ":" + "/".join(x) for i, x in sorted(clx.items())}); return
    AL = alinear(); q = {}                                       # id -> (signos que quedan, nota)
    for i in ids:
        p = L[1][i][3]; ab = {"A": p["A"], "B": p["B"], "ninguna": None}
        if i in DESCRITO: q[i] = DESCRITO[i]; continue
        if i not in falta: q[i] = (ab[L[1][i][0]], ""); continue
        a, b = C[3][i][0], C[4][i][0]; vistos = [ab[L[n][i][0]] for n in L]; una = lambda s: s.replace("$", "5")
        if una(a) == una(b): q[i] = (a if a == b else una(a), "cartilla, los dos")
        elif una(a) in vistos: q[i] = (a, "cartilla, lector 3 con el 1 o el 2")
        elif una(b) in vistos: q[i] = (b, "cartilla, lector 4 con el 1 o el 2")
        else: q[i] = (p["B"], "sin mayoría: copia B")
    def pon(k, i, g):                                            # clase de forma de un signo suelto de la copia A
        x = f"{k}:{i}"
        if g in "5S" and x in dob: return "$"
        return "5" if g == "S" else cl.get(x, g) if g in "6bv" else g
    out = ["# Mss/1492, ff. 299r-299v (BNE): texto único de las dos copias. Hecho con analisis/texto_unico.py según analisis/protocolo_texto_unico.md · 2026-12-29",
           "# Mismos caracteres que la primera copia, y además: $ = S de trazo doble (§); 0 = círculo abierto con raya larga a la derecha. La S con gancho se cuenta como 5.",
           "# Z = horquilla con dos patas; 9 = círculo con rabo, sin raya que lo cruce.",
           "# 6, b y v, según la forma que vieron los dos lectores. ? = borrón; { } = tachado; [ ] = en claro."]; marcas = []
    for k in sorted(A):
        fijo = {t[1]: t for t in AL[k] if t[0] == "="}; dif = {t[1]: t for t in AL[k] if t[0] == "?"}; s = ""; i = 0
        while i <= len(A[k]):
            if i in dif:
                t = dif.pop(i); u = q[f"{k}:{t[1]}"][0] if f"{k}:{t[1]}" in q else t[3]
                g = [x for x in range(t[1], t[2]) if len(A[k][x]) == 1]
                for fam in ("5S$", "6bv"):                       # si en el sitio hay un solo signo de esa familia, se le pone su forma
                    ga = [x for x in g if A[k][x] in fam]; gu = [x for x in range(len(u)) if u[x] in fam]
                    if len(ga) == len(gu) == 1 and f"{k}:{t[1]}" not in falta: u = u[:gu[0]] + pon(k, ga[0], A[k][ga[0]]) + u[gu[0] + 1:]
                if len(ga) == 1 and A[k][ga[0]] == "b" and "v" in u: marcas.append([k, len(s) + u.index("v")])
                s += u; i = t[2] + (f"{k}:{t[1]}" in QUITA)
                if t[2] > t[1] or f"{k}:{t[1]}" in QUITA: continue
            if i == len(A[k]): break
            g = A[k][i]
            if f"{k}:{i}" in CAMBIA: s += CAMBIA[f"{k}:{i}"]; i += 1; continue
            if len(g) > 1 or g == "?": s += g
            elif i in fijo:
                h = q[f"{k}:{i}"][0] if g == "q" and f"{k}:{i}" in q else pon(k, i, g)
                if g == "b" and h == "v": marcas.append([k, len(s)])
                s += h
            i += 1
        out.append(f"{k} {s}")
    with open(R / "resultados/juicio_texto_unico_decisiones.tsv", "w", encoding="utf-8") as h:
        h.write("sitio\ttipo\tcopia_A\tcopia_B\tlector1\tlector2\tlector3\tlector4\tqueda\tnota\n")
        for i in ids:
            p = L[1][i][3]
            if p["tipo"] != "control": h.write("\t".join([i, p["tipo"], p["A"] or "-", p["B"] or "-", L[1][i][0], L[2][i][0], *[(C[n][i][0] or "-") if i in C[n] else "" for n in C], q[i][0] or "-", q[i][1]]) + "\n")
    (R / "resultados/texto_unico_b_con_forma_de_v.json").write_text(json.dumps(marcas) + "\n")
    (R / "resultados/transcripcion_v3_unica.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out)); print(len(marcas), "b con forma de v;", dict(Counter(q[i][1] for i in falta if i not in DESCRITO)))


if __name__ == "__main__": main()
