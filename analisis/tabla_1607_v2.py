"""Clave de la cifra del duque de Saboya, segunda versión (2026-12-29), con el texto único. La primera, sellada, es tabla_1607.py y no se cambia.
Un signo puede tener varios valores: el primero es el corriente. Uso: python3 -I analisis/tabla_1607_v2.py   (imprime la tabla)"""
VALOR = {'x': ('a',), 'q': ('a',), '$': ('a',), 'A': ('b',), '8': ('c',), '+': ('d',), '4': ('e', 'h'), 'D': ('e',), '5': ('e', 'p'), 'p': ('f',), '3': ('g',), 'n': ('i',), 'v': ('i',), 'f': ('l',), 'F': ('ll',),
         '7': ('m',), 'o': ('n',), '0': ('n',), 'O': ('nn',), '1': ('o',), 'I': ('o',), 'X': ('q',), '#': ('r',), 'y': ('r',), 'w': ('s',), 'W': ('ss',), '%': ('t',), 'Z': ('t',), '6': ('u',), 't': ('u',), 'b': ('u', 'i'), '9': ('l',)}
# De dónde sale cada cambio respecto a la primera
NUEVO = {'$': 'S de trazo doble: medido (predicción 4)', '5': 'también p: medido (3 y 7)', '4': 'también h: medido (7)', 'v': 'incluye las b con forma de v: medido (5)', 'F': 'raya encima, letra doble: medido (6)',
         'W': 'raya encima, letra doble: a medias (6)', 'O': 'un solo uso: inferido', '0': 'dos usos: inferido', 'Z': 'tres usos: inferido', '9': 'un solo uso: inferido', 'b': 'cuatro usos de forma dudosa'}
if __name__ == '__main__':
    for k, v in VALOR.items(): print(k, '/'.join(v), NUEVO.get(k, ''), sep='\t')
