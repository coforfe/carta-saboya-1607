"""Escribe en los README y las lecturas la clave y el texto, entre sus marcas <!-- … -->, y la salida literal de la clave.
Coteja antes la lectura con esa salida y enseña las diferencias. Uso: python3 -I analisis/generar_textos.py ."""
import sys, re, unicodedata, difflib, importlib.util
from pathlib import Path
from collections import Counter
R = Path(sys.argv[1])
def mod(n): s = importlib.util.spec_from_file_location(n, R/f"analisis/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T, L = mod("tabla_1607"), mod("texto_lectura")
lin = [(f, *l.rstrip("\n").split(" ", 1)) for f in ("trabajo", "reserva") for l in (R/f"resultados/transcripcion_v1_{f}.txt").read_text(encoding="utf8").splitlines() if l[0] != "#"]
(R/"resultados/edicion_v1.txt").write_text("# Lo que da la clave, renglón a renglón. 00-24: f. 299r; v01-v14: f. 299v. [ ] en claro; { } tachado.\n"+"".join(f"{n} {T.leer(t)}\n" for _, n, t in lin), encoding="utf8")
def let(x): return "".join(c for c in unicodedata.normalize("NFD", x.lower().replace("ñ", "nn")) if c.isalpha()).replace("v", "u").replace("y", "i").replace("j", "i").replace("h", "")
a = let(re.sub(r"\{[^}]*\}|\[[^\]]*\]", "", "".join(T.leer(t) for f, _, t in lin if f == "trabajo")))
b = let(re.sub(r"\[[^\]]*\]|\*[^*]*\*|\(\?\)|…", "", " ".join(x for x, _ in L.P)))
sm = difflib.SequenceMatcher(None, a, b, False); print(len(a), "letras del recto;", round(sm.ratio(), 3), "de parecido con la lectura")
for o, i, j, m, n in sm.get_opcodes():
    if o != "equal": print(f"  {o:7} clave={a[i:j]!r:30} lectura={b[m:n]!r}")
S = "".join(re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s]", "", t) for _, _, t in lin); N = Counter(S)
FORMA = {"x": ("una x con rasgo (ж)", "an x with a stroke (ж)"), "q": ("un rombo con rabo (◊)", "a lozenge with a tail (◊)"), "A": ("una Λ", "a Λ"), "8": ("un 8", "an 8"), "+": ("una cruz", "a cross"),
 "5": ("un 5", "a 5"), "4": ("un 4", "a 4"), "D": ("un triángulo", "a triangle"), "p": ("una ℘", "a ℘"), "3": ("un 3", "a 3"), "n": ("una n con el primer palo largo", "an n with a long first stroke"),
 "v": ("una v", "a v"), "7": ("un >", "a >"), "o": ("un círculo con cruz (♂)", "a circle with a cross (♂)"), "O": ("el mismo, con raya", "the same, with a bar"), "1": ("«14»", "“14”"), "I": ("una ⊐", "a ⊐"),
 "S": ("una s con gancho por debajo", "an s with a hook below"), "X": ("una x con anillo encima", "an x with a ring above"), "y": ("una y", "a y"), "#": ("una almohadilla (#)", "a hash (#)"),
 "w": ("una Ω", "an Ω"), "W": ("una Ω con raya", "an Ω with a bar"), "%": ("dos rayas entre puntos (·//·)", "two strokes between dots (·//·)"), "6": ("un 6", "a 6"), "b": ("un 6 pequeño con cola", "a small 6 with a tail"),
 "t": ("una almohadilla de dos palos (ᵗᵗ)", "a two-stroke hash (ᵗᵗ)"), "f": ("un ♀", "a ♀"), "F": ("un ♀ con raya", "a ♀ with a bar")}
assert set(N) <= set(T.VALOR) and set(T.VALOR) <= set(FORMA), set(N)-set(T.VALOR)
def clave(e):
    t = lambda x, y: x if e else y; V = T.VALOR; g = {}
    for k in sorted(V, key=lambda k: (V[k], -N[k])): g.setdefault(V[k], []).append(k)
    filas = "\n".join(f"| **{l}** | {'; '.join(FORMA[k][0 if e else 1] for k in ks)} | {sum(N[k] for k in ks)} |" for l, ks in g.items())
    return f'''## {t("La clave y el sistema de cifrado", "The key and the cipher system")}

{t("**Qué sistema es.** Una **sustitución de letras con homófonos**: cada letra se escribe con un signo, y varias (a, e, l, n, o, r, s, u) con dos o tres signos distintos, para que no se note cuánto se repiten. Las palabras van seguidas, sin separar. Entre los signos aparecen palabras en claro que no pertenecen a la frase («Jusepe», «aumenta», «a cuenta», «azer», «ples», «quan»); varias parecen nombres en clave, y «Jusepe» parece ser el rey (inferido: «la parte contraria a la de Jusepe», «si Jusepe será servido»).", "**What system it is.** A **letter substitution with homophones**: each letter is written with a sign, and several (a, e, l, n, o, r, s, u) with two or three different signs, so that their repetition shows less. Words run on without spaces. Among the signs there are words in clear that do not belong to the sentence (“Jusepe”, “aumenta”, “a cuenta”, “azer”, “ples”, “quan”); several look like code names, and “Jusepe” seems to be the king (inferred: “the party opposed to that of Jusepe”, “if Jusepe is pleased”).")}

{t("**Cuál es la clave.** No la hemos encontrado escrita: está **reconstruida** con el propio texto. Faltan h, j, ñ, x y z, que no salen; la h parece omitirse («aré», «acer»).", "**What the key is.** We have not found it written down: it was **reconstructed** from the text itself. There is no h, j, ñ, x or z, which do not occur; the h seems to be left out (“aré”, “acer”).")}

| {t("Letra", "Letter")} | {t("Se escribe", "Is written")} | {t("Veces", "Times")} |
|:---:|:---|:---:|
{filas}

{t("Cuentan los dos folios. Los signos son pequeños y parecidos entre sí (el 5, la s con gancho y el 4; las dos almohadillas), y la copia es de un cronista que quizá no los entendía: es fácil que haya signos mal copiados o mal leídos por nosotros.", "Both folios are counted. The signs are small and alike (the 5, the hooked s and the 4; the two hashes), and the copy is by a chronicler who perhaps did not understand them: some signs are likely miscopied, or misread by us.")}

![{t("Un renglón en cifra y, debajo, lo que da la clave: está en la cama con calentura continua", "A line of cipher and, below it, what the key gives: is in bed with a continuous fever")}](docs/img/linea.jpg)

*{t("Renglón 7 del f. 299r: «[e]stá en la cama con calentura continua y mu[y]…». Foto: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; recortada y con la lectura añadida.", "Line 7 of f. 299r: “[is] in bed with a continuous fever and ver[y]…”. Photo: Biblioteca Nacional de España, Mss/1492, CC BY 4.0; cropped, with the reading added.")}*
'''
def tabla(e): return ("| Español | Inglés |" if e else "| Spanish | English |")+"\n|:---|:---|\n"+"".join(f"| {x} | {y} |\n" for x, y in L.P+L.V)+(f"| **Sin cifra.** {L.CLARO[0]} | **In clear.** {L.CLARO[1]} |\n")
def solo(e): i = 0 if e else 1; return ("**Folio 299r**" if e else "**Folio 299r**")+"\n\n"+"\n\n".join(p[i] for p in L.P)+"\n\n"+("**Folio 299v**" if e else "**Folio 299v**")+"\n\n"+L.V[0][i]+"\n\n"+("**Sin cifra**" if e else "**In clear**")+"\n\n"+L.CLARO[i]+"\n"
B = {"README.es.md": dict(clave=clave(True), texto=tabla(True)), "README.md": dict(clave=clave(False), texto=tabla(False)), "lectura_carta_saboya_1607.md": dict(texto=solo(True)), "lectura_carta_saboya_1607.en.md": dict(texto=solo(False))}
for f, d in B.items():
    p = R/f
    if not p.exists(): continue
    s = p.read_text(encoding="utf8")
    for m, x in d.items(): i, j = f"<!-- {m} -->", f"<!-- /{m} -->"; assert s.count(i) == s.count(j) == 1, (f, m); s = s[:s.index(i)+len(i)]+"\n"+x+"\n"+s[s.index(j):]
    p.write_text(s, encoding="utf8"); print(f, "escrito")
