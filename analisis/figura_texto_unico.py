"""Renglones con la letra de cada signo debajo (rojo: la da la clave; gris: la ponemos nosotros). Necesita las fotos. Uso: python3 -I analisis/figura_texto_unico.py .
-> docs/img/texto_unico.jpg (v04 y v05) y docs/img/linea_v2.jpg (r08)"""
import csv, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from tabla_1607_v2 import VALOR
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", 30); I = {f: Image.open(R / f"datos/derivados/img{n}.jpeg").convert("RGB") for f, n in (("r", 302), ("v", 303))}
S = {}
for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8"):
    if l[0] != "#": k, _, t = l.rstrip("\n").partition(" "); S[k] = re.sub(r"\[[^\]]*\]|\{[^}]*\}|\s", "", t)
D = {}
for s in csv.DictReader((x for x in open(R / "resultados/situacion_signos_v1.tsv", encoding="utf-8") if x[0] != "#"), delimiter="\t"): D.setdefault(s["renglon"], []).append((int(s["x0"]), int(s["x1"]), int(s["y"])))
LEE = {"r08": "esta en la cama con calentura continua y muy pel", "v04": "ado solo que Gondi que es tan viejo que", "v05": "no se puede menear de una silla y los de Ytalia"}
from edicion_v2 import alinea
Z = 2; tiras = []
for k in LEE:
    P = [p for i, p in enumerate(D[k]) if (k, i) != ("v05", 19)]; assert len(P) == len(S[k]), (k, len(P), len(S[k])); y = [p[2] for p in P]; x0, x1 = P[0][0] - 20, P[-1][1] + 20
    c = ImageOps.autocontrast(I[k[0]].crop((x0, min(y) - 27, x1, max(y) + 30)), cutoff=1); c = c.resize((c.width * Z, c.height * Z), Image.LANCZOS); T = Image.new("RGB", (c.width, c.height + 48), "white"); T.paste(c, (0, 0)); d = ImageDraw.Draw(T); i = 0
    for l, e, s in alinea(S[k], LEE[k].replace(" ", "")):
        if s: a, b, _ = P[i]; i += 1; d.text((((a + b) / 2 - x0) * Z, c.height + 24), l or "·", fill=(190, 20, 20) if e == "bien" else (120, 120, 120), font=F, anchor="mm")
    tiras.append(T)
linea = tiras.pop(0); linea.save(R / "docs/img/linea_v2.jpg", quality=88)
W = max(t.width for t in tiras); H = Image.new("RGB", (W, sum(t.height for t in tiras) + 14), "white"); y = 0
for t in tiras: H.paste(t, (0, y)); y += t.height + 14
H.save(R / "docs/img/texto_unico.jpg", quality=86); print(H.size)
