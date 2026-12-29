"""Dónde cae cada signo de la primera copia en la foto: reparte los signos de cada renglón sobre la tinta (programación dinámica: los cortes, donde hay
menos tinta; el ancho y la forma media, los habituales de cada signo, que se aprenden en varias vueltas). Solo sirve para recortar; no decide ninguna lectura.
Uso: python3 -I analisis/situar_signos.py .   -> resultados/situacion_signos_v1.tsv (renglón, puesto, signo, x0, x1, y en la foto, parecido con la forma media, margen sobre la forma de otro signo que más se acerca, y cuál es)"""
import json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
R = Path(sys.argv[1])
# renglón: foto, x inicial, x final, y a la izquierda, y a la derecha (vistos en las fotos)
Y1 = [612, 650, 688, 724, 768, 812, 858, 898, 942, 988, 1030, 1075, 1120, 1160, 1198, 1240, 1280, 1322, 1367, 1412, 1452, 1500, 1542, 1582, 1620]
Y2 = [(222, 205), (270, 247), (315, 290), (360, 330), (402, 370), (450, 414), (492, 462), (545, 512), (590, 555), (630, 600), (672, 638), (715, 678), (757, 715), (802, 757)]
FIL = {f"r{i+1:02d}": ("img302.jpeg", 1130 + (775 if i == 0 else 92), 1130 + 1045, y, y) for i, y in enumerate(Y1)}
FIL.update({f"v{i+1:02d}": ("img303.jpeg", 130, 1118, a, b) for i, (a, b) in enumerate(Y2)})
foto = {}


def tira(k, alto=22):
    """Renglón enderezado (gris), con la y corregida unos píxeles para centrar la tinta."""
    f, x0, x1, ya, yb = FIL[k]
    if f not in foto: foto[f] = Image.open(R / "datos/derivados" / f).convert("L")
    im = foto[f]; a = np.asarray(im, float); fondo = np.asarray(im.filter(ImageFilter.GaussianBlur(25)), float); t = np.clip(fondo - a - 12, 0, 90)
    xs = np.arange(x0, x1); ym = ya + (yb - ya) * (xs - x0) / (x1 - x0)
    band = lambda d, h: np.stack([t[np.clip((ym + d + j).astype(int), 0, a.shape[0] - 1), xs] for j in range(-h, h)])
    d = max(range(-9, 10), key=lambda d: band(d, 11).sum() - .5 * (band(d - 19, 5).sum() + band(d + 19, 5).sum()))
    return band(d, alto // 2 + 3), xs, ym + d


def carga(f):
    d = {}
    for l in open(R / "resultados" / f, encoding="utf-8"):
        if l.startswith("#") or not l.strip(): continue
        k, _, t = l.rstrip("\n").partition(" "); 
        if k in ("14", "v13"): t = re.sub(r"[{}]", "", t)      # signos con una raya encima: se sitúan uno a uno
        d[k] = re.findall(r"\[[^\]]*\]|\{[^}]*\}|\S", t)
    return d


def v1():
    a = {**carga("transcripcion_v1_trabajo.txt"), **carga("transcripcion_v1_reserva.txt")}
    return {(f"r{int(k)+1:02d}" if k[0] != "v" else k): v for k, v in a.items()}


H = 15                                                            # media ventana, en píxeles, para comparar formas


def ventanas(b):
    """Cada ventana de 2H px de ancho del renglón, borrosa y normalizada: una por columna."""
    g = np.asarray(Image.fromarray(b.astype("uint8")).filter(ImageFilter.GaussianBlur(1.3)), float); g = np.pad(g, ((0, 0), (H, H)))
    V = np.stack([g[:, i:i + 2 * H].ravel() for i in range(b.shape[1] + 1)]); V = V - V.mean(1, keepdims=True); return V / (np.linalg.norm(V, axis=1, keepdims=True) + 30)


def reparte(k, gs, mu, V=None, forma={}):
    b, xs, _ = tira(k, 34); sim = {g: V @ forma[g] for g in set(gs) if g in forma} if V is not None else {}; b = b[4:-4]; col = b.sum(0) / 90; n = len(xs); m = len(gs); INF = 1e9
    F = np.full((m + 1, n + 1), INF); de = np.zeros((m + 1, n + 1), int); ink = np.r_[0, np.cumsum(col)]; corte = np.r_[col, 0] * 1.2
    F[0] = ink * 1.5                                              # tinta sin signo delante
    for i, g in enumerate(gs, 1):
        if len(g) > 1: lo, hi = 24, 60 + (24 if g[0] == '{' else 14) * len(g); w0, s = 10.5 * len(g) + (200 if len(g) > 15 and g[0] == '{' else 0), 6 + 3 * len(g)
        else: w0, s = mu.get(g, 23), 5.0; lo, hi = 7, 48
        for e in range(lo, n + 1):
            s0 = max(0, e - hi); r = np.arange(s0, e - lo + 1); w = e - r
            c = F[i - 1, r] + ((w - w0) / s) ** 2 / 2 + corte[e] + np.where(ink[e] - ink[r] < 2, 8, 0); c = c - 9 * sim[g][(r + e) // 2] if g in sim else c; j = int(np.argmin(c)); F[i, e] = c[j]; de[i, e] = r[j]
    e = int(np.argmin(F[m] + (ink[-1] - ink) * 1.5)); out = []
    for i in range(m, 0, -1): out.append((de[i, e], e)); e = de[i, e]
    return [(xs[a], xs[min(b, n) - 1]) for a, b in reversed(out)]


PAR = {'f': 'fF', 'F': 'fF', 'w': 'wW', 'W': 'wW', 'b': 'bv', 'v': 'bv', '5': '5S', 'S': '5S'}   # formas casi iguales: no cuentan en el margen


def uno(a): return reparte(*a)


def main():
    ex = ProcessPoolExecutor(4)
    S = v1(); mu, forma = {}, {}; VV = {k: ventanas(tira(k, 34)[0]) for k in S}; X0 = {k: tira(k)[1][0] for k in S}
    for _ in range(5):
        P = dict(zip(S, ex.map(uno, [(k, S[k], mu, VV[k], {g: forma[g] for g in set(S[k]) if g in forma}) for k in S]))); w, fo = {}, {}
        for k in S:
            for g, (a, b) in zip(S[k], P[k]):
                if len(g) == 1 and g != "?": w.setdefault(g, []).append(b - a); fo.setdefault(g, []).append(VV[k][(a + b) // 2 - X0[k]])
        forma = {g: (lambda m: m / np.linalg.norm(m))(np.median(np.stack(v), 0)) for g, v in sorted(fo.items()) if len(v) > 3}
        mu = {g: float(np.median(v)) for g, v in w.items()}
    with open(R / "resultados/situacion_signos_v1.tsv", "w", encoding="utf-8") as h:
        h.write("renglon\tpuesto\tsigno\tx0\tx1\ty\tparecido\tmargen\totra\n")
        for k in S:
            _, xs, ym = tira(k)
            for i, (g, (a, b)) in enumerate(zip(S[k], P[k])):
                w = VV[k][(a + b) // 2 - xs[0]]; si = w @ forma[g] if g in forma else 0; ot, otra = max((w @ f, h2) for h2, f in forma.items() if h2 not in PAR.get(g, g))
                h.write(f"{k}\t{i}\t{g}\t{a}\t{b}\t{ym[min(len(ym) - 1, (a + b) // 2 - xs[0])]:.0f}\t{si:.2f}\t{si - ot:.2f}\t{otra}\n")
    print(json.dumps({k: round(v, 1) for k, v in sorted(mu.items())}, ensure_ascii=False))


if __name__ == "__main__": main()
