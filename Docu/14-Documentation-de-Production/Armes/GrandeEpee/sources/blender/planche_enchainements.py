import sys; sys.argv=['x']
from passages import *; import rendu, charge
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
nom=dict(D='droite',G='gauche',H='haut'); ims=[]
for n in ('DG','DH','DD','GD','GH','GG','HD','HG','HH'):
    c=clip(n); rendu.planche([pose_de(c.v(t)) for t in (0,.15,.3,.45,.6,.75,.9,1)],'/tmp/p.png',vues=('face',),px=120)
    im=Image.open('/tmp/p.png').convert('RGB'); o=Image.new('RGB',(im.width+190,im.height),(33,34,38)); o.paste(im,(190,0)); d=ImageDraw.Draw(o); d.text((14,im.height//2-32),nom[n[0]].capitalize(),font=F,fill=(240,240,240)); d.text((14,im.height//2),'→ '+nom[n[1]],font=F,fill=(255,170,90)); ims.append(o)
W=ims[0].width; H=ims[0].height; T=Image.new('RGB',(W,H*9+8*6),(90,92,96))
for i,o in enumerate(ims): T.paste(o,(0,i*(H+6)))
T.save('enchainements_neuf_passages.png'); print(T.size)
c=charge.clip(); ts=(0,.13,.27,.42,.6,.84,1.05,1.32,1.42,1.47,1.52,1.6,1.8); rendu.planche([pose_de(c.v(t)) for t in ts],'charge_v2_planche.png',vues=('profil','face'),px=135)
