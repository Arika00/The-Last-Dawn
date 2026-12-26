from demi_epee import *; import rendu
from PIL import Image, ImageDraw, ImageFont
P = clip().poses(); T_ = [0, .14, .34, .46, .68, .80, .92, .98, 1.10, 1.40]
rendu.planche([P[round(t*60)] for t in T_], 'demi_grand.png', px=190)
im = Image.open('demi_grand.png').convert('RGB'); w = im.width / len(T_); out = Image.new('RGB', (im.width, im.height + 60), (32, 34, 38)); out.paste(im, (0, 60)); d = ImageDraw.Draw(out)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); g = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
for i, (t, n) in enumerate(zip(T_, ['Garde', 'Saisit la lame', 'Se tasse', 'POUSSÉE', 'Libère la lame', 'Épée haute', 'Descend', 'COUP', 'Suit le poids', 'Revient'])):
    d.text((i*w+10, 10), n, font=f, fill=(255, 170, 90) if n.isupper() else (235, 235, 235)); d.text((i*w+10, 34), ('%.2f s' % t).replace('.', ','), font=g, fill=(170, 175, 185))
out.save('demi_epee_proposition.png')
