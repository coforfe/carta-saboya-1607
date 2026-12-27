"""Las cuatro conjeturas de Cyphersolver (issue 4274), ampliadas desde las fotos 302 y 303 de la BNE.
Uso: python3 -I analisis/figura_conjeturas.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); F = lambda n: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia.ttf', n)
P = [('299r.12', 'siemere por siempre?', 302, (1350, 1095, 1480, 1140), 'w n 5 7 5 #: la 5ª no lleva gancho; es igual que la 3ª (e)'),
     ('299r.12', 'asegurue por asegure?', 302, (1520, 1080, 1720, 1145), 'x w D 3 6 # 6 5: el 6 después de # es claro'),
     ('299r.13', 'serrurfe por seruirle?', 302, (1180, 1118, 1420, 1180), 'w D # # b y p 5: dos #, sin n; la p (rizo) no es f (cruz)'),
     ('299v.03', 'noades por nouedades?', 303, (840, 270, 1110, 340), 'o 1 x + 5 w: final del renglón, sin más signos')]
H = 230; L = Image.new('RGB', (1500, 60+len(P)*H), 'white'); d = ImageDraw.Draw(L)
d.text((20, 15), 'Saboya 1607: las cuatro conjeturas de Cyphersolver vistas en la foto (BNE Mss/1492)', fill=(0, 0, 0), font=F(28))
for i, (r, w, img, b, nota) in enumerate(P):
    A = Image.open(R/f'datos/derivados/img{img}.jpeg').convert('RGB'); c = A.crop(b); k = min(3.0, 640/c.width); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS)
    y = 60+i*H; L.paste(c, (20, y+10)); d.text((700, y+30), f'{r}   {w}', fill=(0, 0, 0), font=F(28)); d.text((700, y+80), nota, fill=(0, 0, 0), font=F(22))
    d.text((700, y+125), 'signos como los leímos: la conjetura pide un error del copista', fill=(190, 20, 20), font=F(22))
L.save(R/'docs/img/conjeturas_4274.jpg', quality=85); print(L.size)
