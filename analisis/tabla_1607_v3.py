"""Clave de la cifra del duque de Saboya, tercera versión (2026-12-30). La primera, sellada, es tabla_1607.py; la segunda, tabla_1607_v2.py. Ninguna de las dos se cambia.
Un signo puede tener varios valores: el primero es el corriente. Uso: python3 -I analisis/tabla_1607_v3.py   (imprime la tabla)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from tabla_1607_v2 import VALOR as V2, NUEVO as N2
VALOR = {**V2, "w": ("s", "x", "j"), "+": ("d", "g")}
NUEVO = {**N2, "w": "también x/j: cuatro de las cinco palabras que la llevan (medida_valores_que_faltaban.json)", "+": "también g, solo al final de la carta: tres de tres (la misma medida)"}
if __name__ == "__main__":
    for k, v in VALOR.items(): print(k, "/".join(v), NUEVO.get(k, ""), sep="\t")
