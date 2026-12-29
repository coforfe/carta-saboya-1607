"""Escribe en los README y las lecturas la clave y el texto, entre sus marcas <!-- … -->. Antes comprueba que el texto es, letra a letra y corchete a corchete, el de analisis/edicion_v2.py.
También escribe resultados/edicion_v1.txt: la salida literal de la primera clave, sellada, con la primera copia. Uso: python3 -I analisis/generar_textos.py ."""
import sys, re, unicodedata, importlib.util
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1]); sys.path.insert(0, str(R/"analisis"))
import tabla_1607 as T, texto_lectura as L, edicion_v2 as E
from tabla_1607_v2 import VALOR
lin = [(f, *l.rstrip("\n").split(" ", 1)) for f in ("trabajo", "reserva") for l in (R/f"resultados/transcripcion_v1_{f}.txt").read_text(encoding="utf8").splitlines() if l[0] != "#"]
(R/"resultados/edicion_v1.txt").write_text("# Lo que da la clave, renglón a renglón. 00-24: f. 299r; v01-v14: f. 299v. [ ] en claro; { } tachado.\n"+"".join(f"{n} {T.leer(t)}\n" for _, n, t in lin), encoding="utf8")
def pel(x): return "".join(c for c in unicodedata.normalize("NFD", x.lower()) if c.isalpha() or c in "[]").replace("][", "")
S = {k: re.sub(r"\[[^\]]*\]|\{[^}]*\}|\s", "", t) for k, _, t in (l.partition(" ") for l in (R/"resultados/transcripcion_v3_unica.txt").read_text(encoding="utf8").splitlines() if l[0] != "#")}
N = Counter(); a = ""
for k in sorted(E.LECTURA):
    x, al = E.renglon(S[k], E.LECTURA[k]); a += re.sub(r"\{[^}]*\}", "", x)
    for l, e, s in al:
        if e == "bien": N[E.nl(l[0])*len(l) if len(l) > 1 else E.nl(l), s] += 1
        elif s: N["mal", s] += 1
b = re.sub(r"\*[^*]*\*|\([^)]*\)|\[…\]|\[que\]", "", " ".join(x for x, _ in L.P)); a, b = pel(a), pel(b); assert a == b, next((a[i-20:i+20], b[i-20:i+20]) for i in range(min(len(a), len(b))) if a[i] != b[i]); print("el texto coincide con la edición:", len(re.sub(r"[\[\]]", "", a)), "letras")
FORMA = {"x": ("una x con rasgo (ж)", "an x with a stroke (ж)"), "q": ("un rombo con rabo (◊)", "a lozenge with a tail (◊)"), "A": ("una Λ", "a Λ"), "8": ("un 8", "an 8"), "+": ("una cruz", "a cross"),
 "5": ("un 5", "a 5"), "4": ("un 4", "a 4"), "D": ("un triángulo", "a triangle"), "p": ("una ℘", "a ℘"), "3": ("un 3", "a 3"), "n": ("una n con el primer palo largo", "an n with a long first stroke"),
 "v": ("una v", "a v"), "7": ("un >", "a >"), "o": ("un círculo con cruz (♂)", "a circle with a cross (♂)"), "O": ("el mismo, con raya", "the same, with a bar"), "1": ("«14»", "“14”"), "I": ("una ⊐", "a ⊐"),
 "S": ("una s con gancho por debajo", "an s with a hook below"), "X": ("una x con anillo encima", "an x with a ring above"), "y": ("una y", "a y"), "#": ("una almohadilla (#)", "a hash (#)"),
 "w": ("una Ω", "an Ω"), "W": ("una Ω con raya", "an Ω with a bar"), "%": ("dos rayas entre puntos (·//·)", "two strokes between dots (·//·)"), "6": ("un 6", "a 6"), "b": ("un 6 pequeño con cola", "a small 6 with a tail"),
 "t": ("una almohadilla de dos palos (ᵗᵗ)", "a two-stroke hash (ᵗᵗ)"), "f": ("un ♀", "a ♀"), "F": ("un ♀ con raya", "a ♀ with a bar")}
FORMA |= {"$": ("una s de trazo doble (§)", "an s with a double stroke (§)"), "0": ("un círculo abierto con raya larga", "an open circle with a long bar"), "Z": ("una horquilla con dos patas", "a fork with two feet"), "9": ("un círculo con rabo", "a circle with a tail"), "b": ("un 6 dudoso", "a doubtful 6"),
 "O": ("un círculo con cruz y raya encima", "a circle with a cross and a bar on top"),
 "5": ("un 5 (una s larga y fina)", "a 5 (a long thin s)"), "4": ("un 4", "a 4")}
SEGURO = {"$": 1, "Z": 0, "0": 0, "9": 0, "O": 0}
def clave(e):
    t = lambda x, y: x if e else y; g = {}
    for (l, s), n in sorted(N.items(), key=lambda q: (q[0][0], -q[1], q[0][1])):
        if l != "mal": g.setdefault(l, []).append((s, n))
    filas = "\n".join(f"| **{l}** | {'; '.join(FORMA[s][0 if e else 1] + ('*' if s in SEGURO and not SEGURO[s] else '') for s, _ in ss)} | {sum(n for _, n in ss)} |" for l, ss in g.items()); mal = sum(n for (l, _), n in N.items() if l == "mal"); tot = sum(N.values())
    pal = "\n".join(f"| *{w}* | {n} | {v if e else vi} | {c if e else ci} |" for w, n, v, vi, c, ci in L.CONVENIDAS)
    return f'''## {t("La clave y el sistema de cifrado", "The key and the cipher system")}

{t("**Qué sistema es.** Una **sustitución de letras con homófonos**: cada letra se escribe con un signo, y varias con dos o más signos distintos, para que no se note cuánto se repiten. Las palabras van seguidas, sin separar. Una raya encima parece doblar la letra (ll, ss, nn). Dos signos valen dos letras: el 5 es «e» o «p», y el 4, «e» o «h»; se sabe cuál por la palabra. Entre los signos hay **palabras convenidas**, escritas en claro, que valen otra cosa.", "**What system it is.** A **letter substitution with homophones**: each letter is written with a sign, and several with two or more different signs, so that their repetition shows less. Words run on without spaces. A bar on top seems to double the letter (ll, ss, nn). Two signs stand for two letters: the 5 is “e” or “p”, and the 4 is “e” or “h”; the word tells which. Among the signs there are **agreed words**, written in clear, that stand for something else.")}

{t("**Cuál es la clave.** No la hemos encontrado escrita: está **reconstruida** con el propio texto. Las letras x, j, z y ç no tienen signo propio que hayamos visto.", "**What the key is.** We have not found it written down: it was **reconstructed** from the text itself. We have seen no separate sign for x, j, z or ç.")}

| {t("Letra", "Letter")} | {t("Se escribe", "Is written")} | {t("Veces", "Times")} |
|:---:|:---|:---:|
{filas}

{t(f"Se cuentan los dos folios, según el texto único de las dos copias: {tot} signos. En {mal} el signo no da la letra que pide la palabra, y otros faltan: son los corchetes de la lectura. Con asterisco, signos con uno, dos o tres usos: su valor es inferido.", f"Both folios are counted, from the single text of the two copies: {tot} signs. In {mal} the sign does not give the letter the word needs, and others are missing: those are the brackets in the reading. With an asterisk, signs used once, twice or three times: their value is inferred.")}

**{t("Las palabras convenidas", "The agreed words")}**

| {t("Palabra", "Word")} | {t("Veces", "Times")} | {t("Qué creemos que vale", "What we think it means")} | {t("Cómo se sabe", "How we know")} |
|:---:|:---:|:---|:---|
{pal}

![{t("Un renglón en cifra y, debajo, lo que da la clave: está en la cama con calentura continua", "A line of cipher and, below it, what the key gives: is in bed with a continuous fever")}](docs/img/linea_v2.jpg)

*{t("Renglón 8 del f. 299r, con la letra de cada signo debajo; en gris, la que ponemos nosotros. Foto: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; recortada, contrastada y con la lectura añadida.", "Line 8 of f. 299r, with the letter of each sign below; in grey, the one we supply. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, contrast-enhanced, with the reading added.")}*
'''
def tabla(e): return ("| Español | Inglés |" if e else "| Spanish | English |")+"\n|:---|:---|\n"+"".join(f"| {x} | {y} |\n" for x, y in L.P)+(f"| **Sin cifra.** {L.CLARO[0]} | **In clear.** {L.CLARO[1]} |\n")
def solo(e): i = 0 if e else 1; return "\n\n".join(p[i] for p in L.P)+"\n\n"+("**Sin cifra.** " if e else "**In clear.** ")+L.CLARO[i]+"\n"
B = {"README.es.md": dict(clave=clave(True), texto=tabla(True)), "README.md": dict(clave=clave(False), texto=tabla(False)), "lectura_carta_saboya_1607.md": dict(texto=solo(True)), "lectura_carta_saboya_1607.en.md": dict(texto=solo(False))}
for f, d in B.items():
    p = R/f
    if not p.exists(): continue
    s = p.read_text(encoding="utf8")
    for m, x in d.items(): i, j = f"<!-- {m} -->", f"<!-- /{m} -->"; assert s.count(i) == s.count(j) == 1, (f, m); s = s[:s.index(i)+len(i)]+"\n"+x+"\n"+s[s.index(j):]
    p.write_text(s, encoding="utf8"); print(f, "escrito")
