"""Clave reconstruida de la cifra del duque de Saboya (1607). Uso: python3 -I analisis/tabla_1607.py <transcripción>"""
import re, sys
VALOR = {'x': 'a', 'q': 'a', '5': 'e', '4': 'e', 'D': 'e', 'n': 'i', 'v': 'y', '1': 'o', 'I': 'o', '6': 'u', 'b': 'u', 't': 'u', 'A': 'b', '8': 'c', '+': 'd', 'p': 'f', '3': 'g', 'f': 'l', 'F': 'l', '7': 'm', 'o': 'n', 'O': 'n', 'X': 'q', 'y': 'r', '#': 'r', 'w': 's', 'W': 's', '%': 't', 'S': 'p'}
def leer(s): return ''.join(p if p[0] in '[{' else ''.join(VALOR.get(c, c) for c in p) for p in re.findall(r'\[[^\]]*\]|\{[^}]*\}|[^\[{]+', s))
if __name__ == '__main__':
    for l in open(sys.argv[1], encoding='utf8'):
        if l[0] != '#': print(l[:2], leer(l[3:].strip()))
