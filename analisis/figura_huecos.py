"""Figura de los huecos resueltos: seis palabras con la letra de cada signo debajo; en rojo, la que antes iba entre corchetes. Uso: python3 -I analisis/figura_huecos.py .   -> docs/img/huecos.jpg"""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from juicio_huecos import V, J, pos
A = "/System/Library/Fonts/Supplemental/Arial"; F, B, P = ImageFont.truetype(A + ".ttf", 26), ImageFont.truetype(A + " Bold.ttf", 30), ImageFont.truetype(A + ".ttf", 21)
# renglón, primer signo, último, letras de cada signo, puesto en rojo, qué se vio
CASOS = [("r05", 11, 13, "q u e", 1, "almohadilla de dos palos: u"), ("v01", 16, 20, "m u c h a", 1, "almohadilla de dos palos: u"), ("v03", 15, 19, "- u e m o", 1, "almohadilla de dos palos: v"),
         ("r12", 5, 9, "p u e ss u", 3, "raya encima: ss (pues su)"), ("r10", 19, 26, "r d o n a r l e", 5, "no es un 5, sino una y: r"), ("v10", 31, 37, "g a ll · r d a", 2, "raya encima: ll")]
C = []
for k, a, b, le, rojo, nota in CASOS:
    le = le.split()
    if le[0] == "-": a += 1; le = le[1:]; rojo -= 1
    p = pos(k)[a:b + 1]; x0, x1 = p[0][0] - 6, p[-1][1] + 8; y = sum(q[2] for q in p) // len(p); e = 4; c = J.FOTO[k[0]].crop((x0, y - 30, x1, y + 24)); c = c.resize((c.width * e, c.height * e), Image.LANCZOS)
    im = Image.new("RGB", (max(c.width, 440), c.height + 84), "white"); im.paste(c.convert("RGB"), (0, 0)); d = ImageDraw.Draw(im)
    for i, (q, l) in enumerate(zip(p, le)): d.text((((q[0] + q[1]) / 2 - x0) * e, c.height + 4), l, font=B, fill=(190, 20, 20) if i == rojo else (90, 90, 90), anchor="ma")
    d.text((2, c.height + 48), f"{k} · {nota}", font=P, fill="black"); C.append(im)
W = 1500; x = y = 12; h = 0; out = Image.new("RGB", (W, 1400), "white")
for im in C:
    if x + im.width > W - 10: x = 12; y += h + 14; h = 0
    out.paste(im, (x, y)); x += im.width + 28; h = max(h, im.height)
out.crop((0, 0, W, y + h + 10)).save(R / "docs/img/huecos.jpg", quality=88); print(out.size, y + h)
