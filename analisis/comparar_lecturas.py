"""Compara nuestra lectura (edicion_v2.py) con la de otro lector que solo recibió las letras de la clave, sin separar. Uso: python3 -I analisis/comparar_lecturas.py .   -> resultados/comparar_lecturas.txt"""
import difflib, re, sys, unicodedata
from pathlib import Path
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "analisis")); from edicion_v2 import LECTURA
def letras(L, f):
    t = "".join(x for k, x in sorted(L.items()) if k[0] == f); t = re.sub(r"\{[^}]*\}|<[^>]*>|\[-[^\]]*\]", "", t)
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if c.isalpha()).replace("y", "i").replace("v", "u")
B = {}
for l in open(R / "resultados/lectura_independiente_v1.txt", encoding="utf-8"):
    if l.strip(): k, t = l.rstrip("\n").split("\t"); B[k] = t
out = []
for f in "rv":
    a, b = letras(LECTURA, f), letras(B, f); s = difflib.SequenceMatcher(None, a, b, False); n = sum(m.size for m in s.get_matching_blocks()); out.append(f"f. 299{f}: {len(a)} letras nuestras, {len(b)} del otro lector, {n} iguales ({100 * n / max(len(a), len(b)):.1f} %)")
    out += [f"   nuestra: {a[max(0, i-8):i]}[{a[i:j]}]{a[j:j+8]}   |   la otra: {b[max(0, m-8):m]}[{b[m:q]}]{b[q:q+8]}" for o, i, j, m, q in s.get_opcodes() if o != "equal"]
print("\n".join(out)); (R / "resultados/comparar_lecturas.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
