"""Lectura de la carta con la clave v2 (tabla_1607_v2.py) y el texto único, cotejada signo a signo. Uso: python3 -I analisis/edicion_v2.py .   -> resultados/edicion_v2.txt
LECTURA es edición nuestra, renglón a renglón; «_» al final: la palabra sigue en el renglón siguiente; «·»: signo que no entendemos. El programa la alinea con los signos: una letra
sale limpia solo si la clave la da en ese sitio; si el signo dice otra cosa o falta, va entre [ ]; los signos que sobran se cuentan aparte."""
import json, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from tabla_1607_v2 import VALOR
LECTURA = {
 "r01": "no se traten l_", "r02": "os negocios como se ha hech_", "r03": "o ·· hasta agora pues si este papa falta no se mira",
 "r04": "sino a hacer uno de los tres que son Serafino Ver_", "r05": "ona y Baronyo que son los mas confidentes de la pa_",
 "r06": "rte contraria de la de {Jusepe} como es de seguro del dicho", "r07": "marques entendera el cardenal Aldobrandin_",
 "r08": "o esta en la cama con calentura continua y muy pel_", "r09": "igroso creo yo de pena y de congoxa de las cosas pa_",
 "r10": "sadas el suplica a {Jusepe} de perdonarle si no le a pod_", "r11": "ido dar entera y particular cuenta de todo lo su_",
 "r12": "cedido pues su grave enfermedad lo a estorbado y que n_", "r13": "o dexo siempre de asegurar a {Jusepe} {quan} deseoso es de",
 "r14": "servirle como no sea estorbado ni engañado", "r15": "como el presupone de sus ministros la pruden_",
 "r16": "cia de VM es tal que mirara por el bien general de la", "r17": "cristiandad y particular de su servicio y reyno_",
 "r18": "s y de todos sus criados · {no queriendo detener más este correo}", "r19": "{solo diré que} en los ya propuestos a {Jusepe} creaturas de A_",
 "r20": "ldobrandino abra facilidad en hacer uno dellos si l_", "r21": "os cardenales sus vasallos y afecionados le ayuda_",
 "r22": "ran en ello si el cardenal Gimnasio {a cuenta} a pasad_", "r23": "o por aqui y fue nuncio fuese confidente que creo q_",
 "r24": "ue Aldobrandino vendra mas en el que en ninguno y si", "r25": "{Jusepe} sera servido embiar aun los cardenales que qued_",
 "v01": "an en España {aumenta} son de mucha cabeça prudencia y t_", "v02": "ienen hacienda que gastar no seria que de grandissi_",
 "v03": "mo servicio a {Jusepe} pues vemos {aumenta} {azer} no a dex_", "v04": "ado solo que Gondi que es tan viejo que",
 "v05": "no se puede menear de una silla y los de Ytalia", "v06": "tienen entre ellos tantos intereses y facion_",
 "v07": "es {aumenta} si no son de los Alemanes y Oria", "v08": "{ple} pienso que ay poco {aumenta} fiar y por eso que_",
 "v09": "rria yo {aumenta} fuessen tantos los criados de {Jusepe}", "v10": "que de si solos hiciesen una parte tan gallarda",
 "v11": "{aumenta} añadiendose a ellos los que tienen obl_", "v12": "igacion de ser parciales suyos o los mal conten_",
 "v13": "tos de otras faciones pudiesen escluir y ayudar", "v14": "a los que pareciese mejor y fuese de gusto de {Jusepe}"}


def nl(c):
    c = "".join(x for x in unicodedata.normalize("NFD", c.lower()) if x.isalpha() or x == "·"); return {"v": "u", "y": "i", "ñ": "n", "ç": "c"}.get(c, c)


def alinea(sg, le):
    """Alineación más barata. Devuelve [(letras, estado, signo)]: bien, cambia, falta, sobra, ilegible."""
    m, n = len(sg), len(le); L = [nl(c) for c in le]; C = [[(1e9, None)] * (n + 1) for _ in range(m + 1)]; C[0][0] = (0, None)
    for i in range(m + 1):
        for j in range(n + 1):
            op = []
            if i and j:
                va = VALOR.get(sg[i - 1], ()); l = L[j - 1]
                if l == "·": op.append((C[i - 1][j - 1][0] + .5, (i - 1, j - 1, "ilegible")))
                elif l in va: op.append((C[i - 1][j - 1][0], (i - 1, j - 1, "bien")))
                else: op.append((C[i - 1][j - 1][0] + 1.1, (i - 1, j - 1, "cambia")))
                if j > 1 and L[j - 2] + l in va: op.append((C[i - 1][j - 2][0], (i - 1, j - 2, "bien")))
            if i: op.append((C[i - 1][j][0] + 1, (i - 1, j, "sobra")))
            if j: op.append((C[i][j - 1][0] + 1, (i, j - 1, "falta")))
            if op: C[i][j] = min(op, key=lambda t: t[0])
    o = []; i, j = m, n
    while i or j: a, b, e = C[i][j][1]; o.append((le[b:j], e, sg[a:i])); i, j = a, b
    return o[::-1]


def renglon(sg, t):
    """Texto con corchetes de un renglón y cuentas."""
    le = re.sub(r"\{[^}]*\}|[ _]", "", t); al = alinea(sg, le); marca = []; sob = []
    for l, e, s in al:
        if e == "sobra": sob.append((len(marca), s)); continue
        for c in l: marca.append((c, e, s))
    out = ""; k = 0; dentro = False
    for p in re.findall(r"\{[^}]*\}|.", t):
        if len(p) > 1 or p in " _": out += "]" * dentro + p; dentro = False; continue
        mal = marca[k][1] in ("cambia", "falta")
        if mal != dentro: out += "[" if mal else "]"; dentro = mal
        out += p; k += 1
    return out + "]" * dentro, al


def main():
    S = {}
    for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8"):
        if l[0] != "#": k, _, t = l.rstrip("\n").partition(" "); S[k] = t
    out = ["# Lectura cotejada signo a signo (analisis/edicion_v2.py). Letra limpia: la da la clave v2 en ese sitio. [ ]: la ponemos nosotros (el signo dice otra cosa o falta).",
           "# { }: palabra en claro entre los signos. ·: signo que no entendemos. _: la palabra sigue en el renglón siguiente. Se conserva la grafía; u/v, i/y, ñ y ç son nuestras."]; T = {f: dict(signos=0, bien=0, cambia=0, falta=0, sobra=0, ilegible=0) for f in "rv"}; det = []; seg = {"r": "", "v": ""}
    for k in sorted(LECTURA):
        sg = re.sub(r"\[[^\]]*\]|\{[^}]*\}|[\s]", "", S[k]); x, al = renglon(sg, LECTURA[k]); out.append(f"{k}  {x}"); t = T[k[0]]; seg[k[0]] += x if x.endswith("_") else x + " "
        for l, e, s in al:
            t[e] += 1; t["signos"] += len(s)
            if e != "bien": det.append(f"{k}\t{e}\t{s or '-'}\t{'/'.join(VALOR.get(s, ())) or '-'}\t{l or '-'}")
    res = {}
    for f in "rv":
        w = [p for p in re.sub(r"\{[^}]*\}", " ", seg[f].replace("_", "")).split()]; lim = [p for p in w if not re.search(r"[\[\]·]", p)]; le = sum(len(re.sub(r"[\[\]·]", "", p)) for p in w); t = T[f]
        res["299" + f] = {**t, "por_ciento_signos_que_lee_la_clave": round(100 * t["bien"] / t["signos"], 1), "palabras": len(w), "palabras_enteras_sin_corchetes": len(lim), "letras": le, "letras_en_palabras_enteras": sum(map(len, lim)), "por_ciento_letras_en_palabras_enteras": round(100 * sum(map(len, lim)) / le, 1)}
    out += ["", "# Cuentas"] + [f"# {k}: {json.dumps(v, ensure_ascii=False)}" for k, v in res.items()]; (R / "resultados/edicion_v2.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (R / "resultados/edicion_v2_correcciones.tsv").write_text("renglon\tque\tsigno\tvalor_en_la_clave\tleemos\n" + "\n".join(det) + "\n", encoding="utf-8"); print("\n".join(out)); print("\n".join(det))


if __name__ == "__main__": main()
