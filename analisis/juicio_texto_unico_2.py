"""Segunda ronda (segundo añadido de protocolo_texto_unico.md).
Uso: python3 -I analisis/juicio_texto_unico_2.py . <cartilla|clases> <carpeta> <lector>
cartilla: los sitios pendientes, con una cartilla numerada de signos. clases: los signos que la copia A llama 6, b o v, para ordenarlos por su forma."""
import json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); import juicio_texto_unico as J, texto_unico as U
F, G = J.F, ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34); FASE, D, LEC = sys.argv[2], Path(sys.argv[3]), int(sys.argv[4]); D.mkdir(parents=True, exist_ok=True)
AL, S, A = J.alinear(), J.situ(), J.v1(); rng = random.Random(20360100 + LEC + (50 if FASE == "clases" else 0))


def lamina(Q, nom, por=18, col=6):
    for h in range(0, len(Q), por):
        im = Image.new("L", (col * 255, por // col * 330), 255); d = ImageDraw.Draw(im)
        for z, (k, i) in enumerate(Q[h:h + por]):
            x0, x1, y, _ = S[k][i]; cx = (x0 + x1) // 2; c = J.FOTO[k[0]].crop((cx - 20, y - 28, cx + 20, y + 20)).resize((240, 288), Image.LANCZOS); im.paste(c, (z % col * 255 + 6, z // col * 330 + 34)); d.text((z % col * 255 + 8, z // col * 330 + 4), str(h + z + 1), fill=0, font=F)
        im.save(D / f"{nom}_{h // por + 1:02d}.png")


if FASE == "clases":
    Q = [(k, i) for k in sorted(A) for i, g in enumerate(A[k]) if g in list("6bv")]; rng.shuffle(Q); lamina(Q, "clases")
    (R / f"resultados/juicio_clases_clave_lector{LEC}.json").write_text(json.dumps([dict(n=n + 1, id=f"{k}:{i}") for n, (k, i) in enumerate(Q)]) + "\n"); print(len(Q)); sys.exit()
M = J.muestras(AL, S); dob = sorted(U.dobles()[0]); M["$"] = [(0, 0, k, i, J.FOTO[k[0]].crop((S[k][i][0] - 1, S[k][i][2] - 21, S[k][i][1] + 2, S[k][i][2] + 19))) for k, i in ((x.split(":")[0], int(x.split(":")[1])) for x in ("v02:21", "r16:10", "r17:20"))]
gs = [g for g in sorted(M) if g != "b"]; random.Random(20360099).shuffle(gs); num = {g: n + 1 for n, g in enumerate(gs)}
im = Image.new("L", (10 * 150, 3 * 470), 255); d = ImageDraw.Draw(im)
for g in gs:
    n = num[g] - 1; im.paste(J.dibuja_opcion([g], M), (n % 10 * 150 + 10, n // 10 * 470 + 46)); d.text((n % 10 * 150 + 30, n // 10 * 470 + 4), str(n + 1), fill=0, font=G)
im.save(D / "cartilla.png"); P = {p["id"]: p for p in json.load(open(R / "resultados/juicio_texto_unico_clave_lector1.json", encoding="utf-8"))}
ids = (R / "resultados/juicio_texto_unico_pendientes.txt").read_text().split(); rng.shuffle(ids); K = []
for h in range(0, len(ids), 4):
    im = Image.new("L", (1560, 1000), 255); d = ImageDraw.Draw(im)
    for z, x in enumerate(ids[h:h + 4]):
        p = P[x]; X, Y = z % 2 * 780, z // 2 * 500; s = S[p["renglon"]]; i, j = p["i"], p["j"]; x0, x1 = (s[i][0], s[j - 1][1]) if j > i else (s[i][0] - 6, s[i][0] + 6); y = s[min(i, len(s) - 1)][2]; cx = (x0 + x1) // 2
        c = J.FOTO[p["renglon"][0]].crop((cx - 62, y - 34, cx + 62, y + 28)).resize((744, 372), Image.LANCZOS); n = h + z + 1; im.paste(c, (X + 10, Y + 80)); q = lambda v: X + 10 + (v - cx + 62) * 6
        d.line([(q(x0), Y + 458), (q(x1), Y + 458)], fill=0, width=8); d.text((X + 10, Y + 6), f"Sitio {n}: entre el {num.get(p['pre'], '(principio)')} y el {num.get(p['pos'], '(final)')}", fill=0, font=G); d.rectangle([X + 2, Y + 2, X + 777, Y + 497], outline=0); K.append(dict(n=n, id=x))
    im.save(D / f"sitios_{h // 4 + 1}.png")
(R / f"resultados/juicio_cartilla_clave_lector{LEC}.json").write_text(json.dumps(dict(signos={str(v): k for k, v in num.items()}, sitios=K), ensure_ascii=False) + "\n", encoding="utf-8"); print(len(ids), num)
