"""Repaso a ciegas de los huecos (sexto añadido de protocolo_texto_unico.md).
Uso: python3 -I analisis/juicio_huecos.py . <formas|ventanas> <carpeta> <lector>   Hojas en <carpeta>; clave (que no se da al lector) en resultados/juicio_huecos_*_clave_lector<N>.json"""
import difflib, json, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); import juicio_texto_unico as J
F, G = J.F, ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)
# ventanas con un hueco de la lectura v2: renglón, primer signo, último
VENT = """r03 0 7;r03 6 13;r03 31 38;r05 8 15;r05 31 38;r06 19 26;r06 29 38;r07 23 32;r07 29 36;r08 32 38;r09 0 6;r09 21 28;r10 0 6;r10 20 28;r10 30 36;r11 0 6;r11 30 36;r12 0 9;r12 31 39;r13 0 6;r13 16 21;r13 24 34;r14 0 8;r15 19 26;r15 28 34;
r16 16 23;r17 32 38;r18 0 5;r18 13 19;r20 17 25;r21 30 38;r22 9 17;r23 30 39;r24 0 7;r24 7 16;v01 11 18;v01 18 25;v03 12 19;v03 24 28;v04 22 30;v06 21 29;v08 23 30;v09 20 26;v10 21 28;v10 29 37;v11 21 30;v12 0 8;v12 25 33;v14 14 21;v14 25 33;v02 0 7"""
VENT = [(a, int(b), int(c)) for a, b, c in (x.split() for x in VENT.replace("\n", "").split(";"))]


def texto(f="transcripcion_v3_unica.txt"):
    V = {}
    for l in open(R / "resultados" / f, encoding="utf-8"):
        if l[0] != "#": k, _, t = l.rstrip("\n").partition(" "); V[k] = re.findall(r"\[[^\]]*\]|\{[^}]*\}|\S", t)
    return V


V, S, A = texto(), J.situ(), J.v1()


def pos(k):
    """Dónde cae en la foto cada signo del texto único: lo que se midió para la copia A y, donde difieren, a partes iguales."""
    a = ["5" if g == "S" else g for g in A[k]]; b = ["5" if g == "$" else g for g in V[k]]; P = [None] * len(b); s = S[k]
    for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if j - i == n - m:
            for t in range(j - i): P[m + t] = s[i + t][:3]
        elif n > m:
            x0 = s[i][0] if i < len(s) else s[-1][1]; x1 = s[j - 1][1] if j > i else x0 + 8 * (n - m)
            for t in range(n - m): P[m + t] = (int(x0 + (x1 - x0) * t / (n - m)), int(x0 + (x1 - x0) * (t + 1) / (n - m)), s[min(i, len(s) - 1)][2])
    return P


def corta(k, cx, y, dx, arr, ab, e): return J.FOTO[k[0]].crop((cx - dx, y - arr, cx + dx, y + ab)).resize((2 * dx * e, (arr + ab) * e), Image.LANCZOS)


def formas(D, lec):
    M = J.muestras(J.alinear(), S); clave = {}
    for nom, gs, seed in (("almohadilla", "#t", 1), ("omega", "wW", 2), ("venus", "fF", 3), ("cinco", "5y", 4)):
        Q = [(k, i) for k in sorted(V) for i, g in enumerate(V[k]) if g in gs and len(g) == 1 and k != "r02" or (k == "r02" and i < 22 and g in gs)]; random.Random(20360200 + 10 * lec + seed).shuffle(Q); clave[nom] = [f"{k}:{i}" for k, i in Q]
        for h in range(0, len(Q), 18):
            im = Image.new("L", (6 * 255, 3 * 370), 255); d = ImageDraw.Draw(im)
            for z, (k, i) in enumerate(Q[h:h + 18]):
                x0, x1, y = pos(k)[i]; im.paste(corta(k, (x0 + x1) // 2, y, 20, 32, 22, 6), (z % 6 * 255 + 6, z // 6 * 370 + 36)); d.text((z % 6 * 255 + 8, z // 6 * 370 + 4), str(h + z + 1), fill=0, font=F)
            im.save(D / f"{nom}_{h // 18 + 1:02d}.png")
        if nom in ("almohadilla", "cinco"):
            im = Image.new("L", (420, 440), 255); d = ImageDraw.Draw(im)
            for z, g in enumerate(gs): im.paste(J.dibuja_opcion([g], M), (z * 200 + 20, 46)); d.text((z * 200 + 40, 4), "ab"[z], fill=0, font=G)
            im.save(D / f"{nom}_muestras.png")
    (R / f"resultados/juicio_huecos_formas_clave_lector{lec}.json").write_text(json.dumps(clave) + "\n"); print({k: len(v) for k, v in clave.items()})


def ventanas(D, lec):
    M = J.muestras(J.alinear(), S); gs = [g for g in sorted(M) if g != "b"] + ["$"]; c = {x: (x.split(":")[0], int(x.split(":")[1])) for x in ("v02:21", "r16:10", "r17:20")}
    M["$"] = [(0, 0, k, i, J.FOTO[k[0]].crop((S[k][i][0] - 1, S[k][i][2] - 21, S[k][i][1] + 2, S[k][i][2] + 19))) for k, i in c.values()]
    gs = sorted(set(gs)); random.Random(20360199).shuffle(gs); num = {g: n + 1 for n, g in enumerate(gs)}; im = Image.new("L", (1500, 3 * 470), 255); d = ImageDraw.Draw(im)
    for g in gs: n = num[g] - 1; im.paste(J.dibuja_opcion([g], M), (n % 10 * 150 + 10, n // 10 * 470 + 46)); d.text((n % 10 * 150 + 30, n // 10 * 470 + 4), str(n + 1), fill=0, font=G)
    im.save(D / "cartilla.png"); usado = {(k, i) for k, a, b in VENT for i in range(a - 1, b + 2)}; al = []
    for k in sorted(V):
        for a in range(0, len(V[k]) - 7):
            w = range(a, a + 8)
            if k != "r02" and all(len(V[k][i]) == 1 and V[k][i] != "?" and (k, i) not in usado for i in w): al.append((k, a, a + 7))
    rng = random.Random(20360200); rng.shuffle(al); C = []
    for k, a, b in al:
        if len(C) < 24 and not any(k == q[0] and a <= q[2] and b >= q[1] for q in C): C.append((k, a, b))
    Q = [(*q, "hueco") for q in VENT] + [(*q, "azar") for q in C]; random.Random(20360200 + lec).shuffle(Q); K = []
    for h in range(0, len(Q), 3):
        im = Image.new("L", (1560, 3 * 420), 255); d = ImageDraw.Draw(im)
        for z, (k, a, b, t) in enumerate(Q[h:h + 3]):
            P = pos(k); x0, x1 = P[a][0], P[b][1]; y = round(sum(p[2] for p in P[a:b + 1]) / (b - a + 1)); dx = (x1 - x0) // 2 + 14; e = min(6, 1540 // (2 * dx)); cx = (x0 + x1) // 2; n = h + z + 1
            c = corta(k, cx, y, dx, 32, 28, e); im.paste(c, (8, z * 420 + 40)); q = lambda v: 8 + (v - cx + dx) * e; Y = z * 420 + 40 + c.height + 6; d.line([(q(x0), Y), (q(x1), Y)], fill=0, width=7); d.text((10, z * 420 + 2), f"Ventana {n}", fill=0, font=G); K.append(dict(n=n, renglon=k, a=a, b=b, tipo=t))
        im.save(D / f"ventanas_{h // 3 + 1:02d}.png")
    (R / f"resultados/juicio_huecos_ventanas_clave_lector{lec}.json").write_text(json.dumps(dict(signos={str(v): k for k, v in num.items()}, ventanas=K), ensure_ascii=False) + "\n", encoding="utf-8"); print(len(Q), len(C), (len(Q) + 2) // 3)


if __name__ == "__main__":
    D = Path(sys.argv[3]); D.mkdir(parents=True, exist_ok=True); {"formas": formas, "ventanas": ventanas}[sys.argv[2]](D, int(sys.argv[4]))
