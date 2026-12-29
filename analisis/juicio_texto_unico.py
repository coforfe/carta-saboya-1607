"""Preguntas a ciegas donde las dos copias difieren (protocolo_texto_unico.md).
Uso: python3 -I analisis/juicio_texto_unico.py . hojas <carpeta> <lector 1|2|3> [solo lo que falte: archivo con ids]
Escribe las hojas en <carpeta> y la clave en resultados/juicio_texto_unico_clave_lector<N>.json (la clave no se da al lector)."""
import csv, difflib, json, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from situar_signos import carga, v1
N = {'S': '5', '$': '5', 'T': '+', '(': 'n', '=': '+'}   # el 9 de la copia B («círculo con rabo») no se traduce: se pregunta si es ♀ o rombo
CONF = {'f': 'q', 'q': 'f', '#': 't', 't': '#', 'y': 'p', 'p': 'y', 'x': 'X', '+': 't', '6': '5', 'b': 'v', 'v': 'b', 'D': 'q', '3': '5', 'o': '1', '8': '3', 'A': '4', 'w': 'o'}
MALAS = {'v14:1', 'v01:24', 'v10:30'}                                                     # muestras mal recortadas o manchadas, quitadas a ojo
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 26)


def alinear():
    """Por renglón: lista de ('=', i, signo) y ('?', i, j, signos A, signos B). i, j: puestos en la copia A."""
    A = v1(); B = {}
    for l in open(R / "resultados/transcripcion_v2_ciega.txt", encoding="utf-8"):
        if l.startswith("#") or not l.strip(): continue
        k, _, t = l.rstrip("\n").partition(" ")
        if k == "r02": t = t.split("{")[0]                       # lo tachado no se compara
        t = re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s^]", "", t); B[k] = [N.get(c, c) for c in t]
    out = {}
    for k in A:
        ia = [i for i, g in enumerate(A[k]) if len(g) == 1 and g != "?"]; a = ["5" if A[k][i] == "S" else A[k][i] for i in ia]; b = B[k]; L = []
        for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal": L += [("=", ia[x], a[x]) for x in range(i, j)]
            else: L.append(("?", ia[i] if i < len(ia) else ia[-1] + 1, ia[j - 1] + 1 if j > i else (ia[i] if i < len(ia) else ia[-1] + 1), "".join(a[i:j]), ("".join(b[m:n]) if b[m:n] != ["9"] else ("q" if a[i:j] == ["f"] else "f")).replace("9", "f")))
        out[k] = L
    return out


def situ():
    S = {}
    for r in csv.DictReader(open(R / "resultados/situacion_signos_v1.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        S.setdefault(r["renglon"], []).append((int(r["x0"]), int(r["x1"]), int(r["y"]), float(r["parecido"]) + float(r["margen"])))
    return S


FOTO = {c: Image.open(R / "datos/derivados" / f).convert("L") for c, f in (("r", "img302.jpeg"), ("v", "img303.jpeg"))}


def muestras(AL, S):
    """Tres muestras por signo, de sitios en que las dos copias coinciden: las más parecidas a su forma media y menos a las demás, de ancho corriente."""
    M = {}
    for k, L in AL.items():
        for t in L:
            if t[0] != "=" or k == "r02" or f"{k}:{t[1]}" in MALAS: continue
            x0, x1, y, sim = S[k][t[1]]; c = FOTO[k[0]].crop((x0 - 1, y - 21, x1 + 2, y + 19)); M.setdefault(t[2], []).append((x1 - x0, sim, k, t[1], c))
    out = {}
    for g, v in M.items():
        w = sorted(x[0] for x in v)[len(v) // 2]; v = [x for x in v if abs(x[0] - w) <= 5] or v; v.sort(key=lambda x: (-x[1], x[2], x[3]))
        r = v[:max(3, len(v) // 3)]; out[g] = [r[i * (len(r) - 1) // 2] for i in range(3)] if len(r) > 2 else (r * 3)[:3]
    return out


def dibuja_opcion(gs, M, e=3):
    cs = [[m[4] for m in M[g]] for g in gs]; an = [max(c.width for c in x) * e + 14 for x in cs]; im = Image.new("L", (sum(an) + 4, 3 * 40 * e + 8), 255); x = 4
    for c, a in zip(cs, an):
        for i, m in enumerate(c): im.paste(m.resize((m.width * e, 40 * e), Image.LANCZOS), (x, i * (40 * e + 4)))
        x += a
    return im


def preguntas(AL):
    P = []; ag = []
    for k in sorted(AL):
        L = AL[k]
        for n, t in enumerate(L):
            pre = L[n - 1][2] if n and L[n - 1][0] == "=" else ""; pos = L[n + 1][2] if n + 1 < len(L) and L[n + 1][0] == "=" else ""
            if t[0] == "?" and "O" not in t[3]: P.append(dict(id=f"{k}:{t[1]}", tipo="diferencia", renglon=k, i=t[1], j=t[2], pre=pre, pos=pos, A=t[3], B=t[4]))
            if t[0] == "=" and t[2] == "q" and k != "r02": P.append(dict(id=f"{k}:{t[1]}", tipo="repaso", renglon=k, i=t[1], j=t[1] + 1, pre=pre, pos=pos, A="q", B="f"))
            if t[0] == "=" and t[2] != "q" and pre and pos and t[2] in CONF and k != "r02": ag.append(dict(id=f"{k}:{t[1]}", tipo="control", renglon=k, i=t[1], j=t[1] + 1, pre=pre, pos=pos, A=t[2], B=CONF[t[2]]))
    rng = random.Random(20360010); rng.shuffle(ag); us = {}; C = []
    for c in ag:
        if us.get(c["A"], 0) < 2 and len(C) < 24: C.append(c); us[c["A"]] = us.get(c["A"], 0) + 1
    return P + C


def ganchos(AL, S):
    """Predicción 2: los seis signos que la copia A llamó S («s con gancho»), mezclados con 30 cincos."""
    A = v1(); s6 = [(k, i) for k in A for i, g in enumerate(A[k]) if g == "S"]; c5 = [(k, t[1]) for k in sorted(AL) for t in AL[k] if t[0] == "=" and t[2] == "5" and A[k][t[1]] == "5" and k != "r02"]
    rng = random.Random(20360020); Q = [(x, "S") for x in s6] + [(x, "5") for x in rng.sample(c5, 30)]; rng.shuffle(Q); D = Path(sys.argv[3]); D.mkdir(parents=True, exist_ok=True)
    for h in range(0, 36, 18):
        im = Image.new("L", (6 * 255, 3 * 330), 255); d = ImageDraw.Draw(im)
        for z, ((k, i), g) in enumerate(Q[h:h + 18]):
            x0, x1, y, _ = S[k][i]; cx = (x0 + x1) // 2; c = FOTO[k[0]].crop((cx - 20, y - 26, cx + 20, y + 22)).resize((240, 288), Image.LANCZOS); im.paste(c, (z % 6 * 255 + 6, z // 6 * 330 + 34)); d.text((z % 6 * 255 + 8, z // 6 * 330 + 4), str(h + z + 1), fill=0, font=F)
        im.save(D / f"ganchos_{h // 18 + 1}.png")
    (R / "resultados/juicio_ganchos_clave.json").write_text(json.dumps([dict(n=n + 1, id=f"{k}:{i}", copia_A=g) for n, ((k, i), g) in enumerate(Q)]) + "\n", encoding="utf-8")


def dobles(S):
    """Predicción 4: todos los signos que la copia A llama 5 o S, en orden sorteado (uno por lector), para decir cuáles son de trazo doble."""
    A = v1(); Q = [(k, i) for k in sorted(A) for i, g in enumerate(A[k]) if g in "5S" and len(g) == 1]; lec = int(sys.argv[4]); random.Random(20360030 + lec).shuffle(Q); D = Path(sys.argv[3]); D.mkdir(parents=True, exist_ok=True)
    for h in range(0, len(Q), 18):
        im = Image.new("L", (6 * 255, 3 * 330), 255); d = ImageDraw.Draw(im)
        for z, (k, i) in enumerate(Q[h:h + 18]):
            x0, x1, y, _ = S[k][i]; cx = (x0 + x1) // 2; c = FOTO[k[0]].crop((cx - 20, y - 26, cx + 20, y + 22)).resize((240, 288), Image.LANCZOS); im.paste(c, (z % 6 * 255 + 6, z // 6 * 330 + 34)); d.text((z % 6 * 255 + 8, z // 6 * 330 + 4), str(h + z + 1), fill=0, font=F)
        im.save(D / f"dobles_{h // 18 + 1:02d}.png")
    (R / f"resultados/juicio_dobles_clave_lector{lec}.json").write_text(json.dumps([dict(n=n + 1, id=f"{k}:{i}") for n, (k, i) in enumerate(Q)]) + "\n", encoding="utf-8"); print(len(Q))


def main():
    AL, S = alinear(), situ(); M = muestras(AL, S); P = preguntas(AL)
    if sys.argv[2] == "muestras":
        gs = sorted(M); im = Image.new("L", (1500, 420 * 3), 255); d = ImageDraw.Draw(im)
        for n, g in enumerate(gs): o = dibuja_opcion([g], M); im.paste(o, (n % 14 * 105, n // 14 * 410 + 30)); d.text((n % 14 * 105 + 20, n // 14 * 410), g, fill=0, font=F)
        im.save(sys.argv[3]); print(len(P), sum(p["tipo"] == "control" for p in P)); return
    if sys.argv[2] == "ganchos": return ganchos(AL, S)
    if sys.argv[2] == "dobles": return dobles(S)
    D = Path(sys.argv[3]); D.mkdir(parents=True, exist_ok=True); lec = int(sys.argv[4]); rng = random.Random(20360010 + lec)
    if len(sys.argv) > 5: solo = set(Path(sys.argv[5]).read_text().split()); P = [p for p in P if p["id"] in solo or p["tipo"] == "control" and rng.random() < .3]
    rng.shuffle(P); K = []
    for n, p in enumerate(P, 1): p["n"] = n; p["a"], p["b"] = rng.sample(["A", "B"], 2); K.append(p)
    W, H = 780, 700
    for h in range(0, len(K), 4):
        im = Image.new("L", (2 * W, 2 * H), 255); d = ImageDraw.Draw(im)
        for z, p in enumerate(K[h:h + 4]):
            X, Y = z % 2 * W, z // 2 * H; s = S[p["renglon"]]; i, j = p["i"], p["j"]
            if j > i: x0, x1 = s[i][0], s[j - 1][1]
            else: xx = s[i][0] if i < len(s) else s[-1][1]; x0, x1 = xx - 6, xx + 6
            y = s[min(i, len(s) - 1)][2]; cx = (x0 + x1) // 2; c = FOTO[p["renglon"][0]].crop((cx - 75, y - 32, cx + 75, y + 26)).resize((750, 290), Image.LANCZOS)
            d.text((X + 10, Y + 4), f"Pregunta {p['n']}", fill=0, font=F); im.paste(c, (X + 10, Y + 36)); q = lambda x: X + 10 + (x - cx + 75) * 5; d.line([(q(x0), Y + 331), (q(x1), Y + 331)], fill=0, width=7)
            for u, o in enumerate("ab"):
                g = p["pre"] + p[p[o]] + p["pos"]; m = dibuja_opcion(g, M); m = m.resize((int(m.width * .85), int(m.height * .85)))
                if m.width > 350: m = m.resize((350, int(m.height * 350 / m.width)))
                d.text((X + 10 + u * 385, Y + 340), f"{o})", fill=0, font=F); im.paste(m, (X + 42 + u * 385, Y + 345))
            d.rectangle([X + 2, Y + 2, X + W - 2, Y + H - 2], outline=0)
        im.save(D / f"hoja_{h // 4 + 1:02d}.png")
    (R / f"resultados/juicio_texto_unico_clave_lector{lec}.json").write_text(json.dumps(K, ensure_ascii=False, indent=0) + "\n", encoding="utf-8"); print(len(K), "preguntas", (len(K) + 3) // 4, "hojas")


if __name__ == "__main__": main()
