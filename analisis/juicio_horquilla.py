"""¿Es un signo propio la «horquilla con dos patas»? Láminas para agrupar por la forma, sin nombres: los tres sitios dudosos (v13:0, v10:26, r06:1), diez signos que las
dos copias llaman X, cinco y y cinco ♀. Uso: python3 -I analisis/juicio_horquilla.py . <carpeta> <lector>"""
import json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); import juicio_texto_unico as J
D = Path(sys.argv[2]); D.mkdir(parents=True, exist_ok=True); LEC = int(sys.argv[3]); AL, S = J.alinear(), J.situ(); rng = random.Random(20360200)
de = lambda g, n: rng.sample([(k, t[1]) for k in sorted(AL) for t in AL[k] if t[0] == "=" and t[2] == g and k != "r02" and (k, t[1]) != ("v10", 26)], n)
Q = [("v13", 0), ("v10", 26), ("r06", 1)] + de("X", 10) + de("y", 5) + de("f", 5); random.Random(20360210 + LEC).shuffle(Q); im = Image.new("L", (6 * 255, 4 * 330), 255); d = ImageDraw.Draw(im)
for z, (k, i) in enumerate(Q):
    x0, x1, y, _ = S[k][i]; cx = (x0 + x1) // 2; c = J.FOTO[k[0]].crop((cx - 20, y - 28, cx + 20, y + 20)).resize((240, 288), Image.LANCZOS); im.paste(c, (z % 6 * 255 + 6, z // 6 * 330 + 34)); d.text((z % 6 * 255 + 8, z // 6 * 330 + 4), str(z + 1), fill=0, font=J.F)
im.save(D / "lamina.png"); (R / f"resultados/juicio_horquilla_clave_lector{LEC}.json").write_text(json.dumps([dict(n=z + 1, id=f"{k}:{i}") for z, (k, i) in enumerate(Q)]) + "\n")
