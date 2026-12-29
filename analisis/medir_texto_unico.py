"""Medidas del texto único (protocolo_texto_unico.md), con la clave de 1607 sin tocar.
Uso: python3 -I analisis/medir_texto_unico.py . antes|despues
1) naturalidad y letras en palabras del Quijote, como en prueba_reserva.py, en cada folio y copia;
3) segundo valor del 5 sencillo: para cada letra X, naturalidad si cada 5 puede valer «e» o X (la mejor elección, buscada con un haz).
4) valor de la § (S doble): naturalidad de cada letra X puesta en todas las §, con lo demás igual.
5) lo mismo con las «b» de la copia A que tienen forma de v. 6) y con ♀ y Ω con raya, probando cada letra sencilla y doble."""
import json, math, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); FASE = sys.argv[2]; sys.path.insert(0, str(R / "analisis")); import tabla_1607 as T
def lim(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha()).replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('z', 'c').replace('h', '')
Q = (R / 'datos/referencia/pg2000_es_quijote.txt').read_text(encoding='utf8'); W = Counter(lim(w) for w in re.findall(r'\w+', Q)); W.pop('', None)
q = lim(Q); G = Counter(q[i:i+4] for i in range(len(q) - 3)); G3 = Counter(q[i:i+3] for i in range(len(q) - 2))
lp = lambda a, c: math.log10((G[a + c] + .1) / (G3[a] + 3))
def nat(s): return sum(lp(s[i:i+3], s[i+3]) for i in range(len(s) - 3)) / max(1, len(s) - 3)
def parte(s, m=12):
    b = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1): b[i] = max([b[i-1]] + [b[j] + i - j for j in range(max(0, i - m), i - 3) if W[s[j:i]] >= 3])
    return b[-1] / len(s)
N = {'S': '5', '$': '5', 'T': '+', '9': 'q', '(': 'n', '=': '+', '^': ''}
def carga(fs, folio, nombres=False):
    J = ''
    for f in fs:
        for l in open(R / 'resultados' / f, encoding='utf8'):
            if l.startswith('#') or not l.strip(): continue
            k, _, t = l.rstrip('\n').partition(' '); k = 'v' if k[0] == 'v' else 'r'
            if k == folio: J += re.sub(r'\[[^\]]*\]|\{[^}]*\}|[?\s]', '', t)
    return ''.join(N.get(c, c) for c in J) if nombres else J
VAL = dict(T.VALOR)
def haz(J, X, ancho=400):
    H = {'': (0.0, '')}
    for c in J:
        v = lim(VAL.get(c, '')); op = [v] if c != '5' else sorted({'e', X}); M = {}
        for a, (p, s) in H.items():
            for o in op:
                if not o: M[a] = max(M.get(a, (-1e9, '')), (p, s)); continue
                p2 = p + (lp(a, o) if len(a) == 3 else 0); b = (a + o)[-3:]
                if b not in M or M[b][0] < p2: M[b] = (p2, s + o)
        H = dict(sorted(M.items(), key=lambda t: -t[1][0])[:ancho])
    p, s = max(H.values()); return p / max(1, len(s) - 3), s


def main():
    CO = {"A": (["transcripcion_v1_trabajo.txt", "transcripcion_v1_reserva.txt"], False), "B": (["transcripcion_v2_ciega.txt"], True)}
    if FASE == "despues": CO["texto único"] = (["transcripcion_v3_unica.txt"], True)   # predicción 1: la § se cuenta como 5, como hasta ahora
    res = {"copias": [], "segundo_valor_del_5": {}}
    for n, (fs, no) in CO.items():
        for folio in "rv":
            J = carga(fs, folio, no); s = lim(''.join(T.VALOR.get(c, '') for c in J))
            res["copias"].append(dict(copia=n, folio="299" + folio, signos=len(J), naturalidad=round(nat(s), 3), letras_en_palabras=round(parte(s), 3))); print(res["copias"][-1])
    if FASE == "despues":
        J = {f: carga(["transcripcion_v3_unica.txt"], f) for f in "rv"}; sel = lambda s, V: lim(''.join(V.get(c, '') for c in s)); ABC = "abcdefgilmnopqrstu"
        for n, fs in (("299r", "r"), ("299v", "v"), ("los dos", "rv")):
            L = sorted(((round(sum(nat(s) * (len(s) - 3) for s in (sel(J[f], {**T.VALOR, "$": X}) for f in fs)) / sum(len(J[f]) - 3 for f in fs), 4), X) for X in ABC), reverse=True)
            res.setdefault("valor_de_la_doble", {})[n] = [[x, v] for v, x in L]; print("doble", n, sum(J[f].count("$") for f in fs), [f"{x} {v}" for v, x in L[:6]], "e:", dict((x, v) for v, x in L)["e"])
        ma = json.load(open(R / "resultados/texto_unico_b_con_forma_de_v.json")); lin = {}
        for l in open(R / "resultados/transcripcion_v3_unica.txt", encoding="utf-8"):
            if l[0] != "#": k, _, x = l.rstrip("\n").partition(" "); lin[k] = x
        for k, i in sorted(ma, key=lambda m: -m[1]): assert lin[k][i] == "v"; lin[k] = lin[k][:i] + "&" + lin[k][i + 1:]
        Jm = {f: "".join(re.sub(r"\[[^\]]*\]|\{[^}]*\}|[?\s]", "", lin[k]) for k in sorted(lin) if k[0] == f) for f in "rv"}; assert all(Jm[f].replace("&", "v") == J[f] for f in "rv")
        def prueba(sig, op, V):
            o = []
            for X in op: s = [sel(Jm[f], {**V, sig: X}) for f in "rv"]; o.append((round(sum(nat(x) * (len(x) - 3) for x in s) / sum(len(x) - 3 for x in s), 4), X))
            return [[x, v] for v, x in sorted(o, reverse=True)]
        V1 = {**T.VALOR, "$": res["valor_de_la_doble"]["los dos"][0][0], "&": "u"}; res["valor_de_la_b_con_forma_de_v"] = prueba("&", ABC, V1); print("b con forma de v:", len(ma), res["valor_de_la_b_con_forma_de_v"][:5], "u:", dict(map(tuple, res["valor_de_la_b_con_forma_de_v"]))["u"])
        V1["&"] = res["valor_de_la_b_con_forma_de_v"][0][0]
        for g, n in (("F", "♀ con raya"), ("W", "Ω con raya"), ("O", "círculo con cruz y raya")):
            c = sum(Jm[f].count(g) for f in "rv")
            if c: res[f"valor_de_{g}"] = prueba(g, list(ABC) + [x + x for x in ABC], V1); print(n, c, res[f"valor_de_{g}"][:5])
        VAL["$"] = res["valor_de_la_doble"]["los dos"][0][0]
        for f in "vr":
            L = sorted(((round(haz(J[f], X)[0], 4), X) for X in ABC), reverse=True); s0 = sel(J[f], {**VAL, "5": "e"}); s = haz(J[f], "p")[1]
            res["segundo_valor_del_5"]["299" + f] = [[x, v] for v, x in L]; print("5 sencillo 299" + f, [f"{x} {v}" for v, x in L[:6]], "solo e:", round(nat(s0), 4))
            res["segundo_valor_del_5"]["299" + f + " con p"] = dict(letras_en_palabras_solo_e=round(parte(s0), 3), letras_en_palabras=round(parte(s), 3), texto=s); print(res["segundo_valor_del_5"]["299" + f + " con p"])
    (R / f"resultados/medida_texto_unico_{FASE}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__": main()
