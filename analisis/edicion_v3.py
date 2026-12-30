"""Tercera edición de la lectura: texto único v4 y clave v3, cotejada signo a signo. Uso: python3 -I analisis/edicion_v3.py .   -> resultados/edicion_v3.txt, edicion_v3_correcciones.tsv y edicion_v3_cuentas.json
LECTURA es edición nuestra. «_» al final: la palabra sigue en el renglón siguiente. «·»: signo que no entendemos. <x>: signo de sobra. (x): letras de una abreviatura, que no están en la cifra.
El programa la alinea con los signos. Sale limpia la letra que la clave da en ese sitio; [x]: el signo dice otra cosa o falta; ⟨x⟩: borrón que admite esa letra según los dos lectores a ciegas.
Una palabra es limpia si lo son todas sus letras y no lleva dentro un signo de sobra."""
import json, re, sys
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); import edicion_v2 as E2; from tabla_1607_v2 import VALOR as V2; from tabla_1607_v3 import VALOR as V3
LECTURA = {**E2.LECTURA,
 "r02": "os negocios como se ha hech_", "r06": "rte contraria de la de {Jusepe} como <s> di seguro dal d(i)cho", "r07": "marques entendera el cardenal Aldobrandin", "r08": "esta en la cama con callentura continua y muy pel_",
 "r13": "o dexo siempre de asegurar {Jusepe} {quan} deseoso es de", "r17": "cristiandad y particular de su servicio y reyn_", "r18": "os y de todos sus criados <·> {no queriendo detener más este correo}",
 "r23": "o por aqui y fue nuncio<n> fuese confidente q(ue) creo q_", "r24": "ue a Aldobran<·>dino vendra mas en el que en ninguno y si", "v08": "{ple} pienso que ay poco {aumenta} fiar y por eso que_", "v09": "ria yo {aumenta} fuessen tantos los criados de {Jusepe}",
 "v12": "igacion di eser parciales suyos o los <a> mal conten_"}
ITALIANO = {("r06", "di"), ("r06", "dal"), ("v12", "di"), ("v12", "eser")}      # formas italianas que se dejan como están (inferido)
BORRON = {("r16", "r"), ("r20", "d"), ("v01", "b"), ("v10", "a")}              # los dos lectores nombran el signo de esa letra entre los dos posibles
TOK = r"\{[^}]*\}|\([^)]*\)|<[^>]*>|."


def renglon(k, sg, VAL):
    """Texto marcado de un renglón y la alineación."""
    t = LECTURA[k]; partes = re.findall(TOK, t); le = "".join(p[1:-1] if p[0] == "<" else p for p in partes if p[0] not in "{( _"); E2.VALOR = VAL; al = E2.alinea(sg, le); m = []; det = []
    marcas = [p[0] == "<" for p in partes if p[0] not in "{( _" for _ in (p[1:-1] if p[0] == "<" else p)]
    for l, e, s in al:
        assert e != "sobra", (k, s, "signo de sobra sin marcar en LECTURA")
        for c in l: m.append((c, e, s))
        if marcas[len(m) - 1]: det.append((k, "sobra", s or "-", l))
        elif e != "bien": det.append((k, e, s or "-", l))
    out = ""; i = 0
    for p in partes:
        if p[0] in "{(" or p in " _": out += p; continue
        if p[0] == "<": out += f"<{m[i][0]}>"; i += 1; continue
        c, e, s = m[i]; i += 1; out += c if e == "bien" else c if c == "·" else f"⟨{c}⟩" if s == "?" and (k, c) in BORRON or (k, c, s) == ("r16", "r", "f") or (k, c, s) == ("v01", "b", "D") else f"[{c}]"
    return out.replace("][", ""), det


def cuenta(VAL, sello=""):
    S = {}
    for l in open(R / "resultados/transcripcion_v4_unica.txt", encoding="utf-8"):
        if l[0] != "#": k, _, t = l.rstrip("\n").partition(" "); S[k] = re.sub(r"\[[^\]]*\]|\{[^}]*\}|\s", "", t)
    X = {}; det = []; seg = {"r": "", "v": ""}
    for k in sorted(LECTURA): X[k], d = renglon(k, S[k], VAL); det += d; seg[k[0]] += X[k] if X[k].endswith("_") else X[k] + " "
    res = {}; malas = {}
    for f in "rv":
        w = re.sub(r"\{[^}]*\}|(?<= )<[^>]*>(?= )", " ", seg[f].replace("_", "")).split(); n = lambda p: len(re.sub(r"<[^>]*>|\([^)]*\)|[\[\]⟨⟩]", "", p)); lim = [p for p in w if not re.search(r"[\[<·⟨]", p)]; bor = [p for p in w if "⟨" in p and not re.search(r"[\[<·]", p)]
        res["299" + f] = dict(signos=sum(len(S[k]) for k in S if k[0] == f), palabras=len(w), limpias=len(lim), con_borron=len(bor), letras=sum(map(n, w)), letras_limpias=sum(map(n, lim)), letras_con_borron=sum(map(n, bor))); malas[f] = [p for p in w if p not in lim]
    res["los_dos"] = {k: sum(res[x][k] for x in ("299r", "299v")) for k in res["299r"]}
    for v in res.values(): v["por_ciento"] = round(100 * v["letras_limpias"] / v["letras"], 1); v["por_ciento_con_borrones"] = round(100 * (v["letras_limpias"] + v["letras_con_borron"]) / v["letras"], 1); v["por_ciento_palabras"] = round(100 * v["limpias"] / v["palabras"], 1)
    return X, det, res, malas


def main():
    X, det, r3, malas = cuenta(V3); _, _, r2, _ = cuenta(V2); it = sum(len(p) for _, p in ITALIANO)
    cab = ["# Tercera edición, cotejada signo a signo (analisis/edicion_v3.py): texto único v4 y clave v3.", "# Letra limpia: la da la clave en ese sitio. [ ]: la ponemos nosotros (el signo dice otra cosa o falta). ⟨ ⟩: borrón que la admite. < >: signo de sobra. ( ): letras de una abreviatura.",
           "# { }: palabra en claro entre los signos. ·: signo que no entendemos. _: la palabra sigue en el renglón siguiente. Se conserva la grafía; u/v, i/y, ñ y ç son nuestras."]
    (R / "resultados/edicion_v3.txt").write_text("\n".join(cab + [f"{k}  {X[k]}" for k in sorted(X)] + ["", "# Palabras que no salen limpias"] + [f"# 299{f}: {', '.join(malas[f])}" for f in "rv"]) + "\n", encoding="utf-8")
    (R / "resultados/edicion_v3_correcciones.tsv").write_text("renglon\tque\tsigno\tvalor_en_la_clave\tleemos\n" + "\n".join(f"{k}\t{e}\t{s}\t{'/'.join(V3.get(s, ())) or '-'}\t{l}" for k, e, s, l in det) + "\n", encoding="utf-8")
    J = dict(con_la_clave_v3=r3, con_la_clave_v2=r2, letras_en_formas_italianas=it); (R / "resultados/edicion_v3_cuentas.json").write_text(json.dumps(J, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\n".join(f"{k}  {X[k]}" for k in sorted(X))); print(*("\t".join(d) for d in det), sep="\n"); print(json.dumps(J, ensure_ascii=False)); print(malas)


if __name__ == "__main__": main()
