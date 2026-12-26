"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras.py ."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1]); OUT = R/'docs/img'; F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf', 30)
A = Image.open(R/'datos/derivados/img302.jpeg').convert('RGB')
p = A.crop((1170, 150, 2330, 1760)); d = ImageDraw.Draw(p); d.rectangle((40, 728, 1060, 785), outline=(200, 20, 20), width=4); p.save(OUT/'carta_en_cifra.jpg', quality=82)
c = A.crop((1215, 871, 2210, 929)); c = c.resize((c.width*2, c.height*2), Image.LANCZOS)
D = Image.new('RGB', (c.width, c.height+60), 'white'); D.paste(c, (0, 0))
ImageDraw.Draw(D).text((c.width//2, c.height+30), 'e s t a   e n   l e   c a m a   c o n   c a l e n t u r a   c o n t i n u a   y   m u i   e   e n', fill=(190, 20, 20), font=F, anchor='mm')
D.save(OUT/'linea.jpg', quality=88); print(p.size, D.size)
