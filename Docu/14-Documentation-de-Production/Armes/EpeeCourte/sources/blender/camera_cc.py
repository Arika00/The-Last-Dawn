# Lisibilité dans les deux caméras du jeu (relevées en jeu) : exploration (1,90 ; 3,98 ; 8,42 ; -8° ; champ 65) et combat (4,50 ; 3,73 ; 7,36 ; -11° ; champ 70).
from gestes_cc import *
from course_cc import course
import video as V
from ea_rendu import *
from PIL import Image,ImageDraw,ImageFont
CAMS=dict(exploration=((1.90,3.98,8.42),-8,65),combat=((4.50,3.73,7.36),-11,70))
sc=init(); m=lambda n,c: mat(n,c); peau=m('p',(.62,.47,.34)); g_=m('g',(.45,.3,.22)); noir=m('n',(.05,.05,.07)); fer=m('f',(.85,.88,.92)); cuir=m('c',(.12,.06,.03)); sol=m('s',(.2,.2,.21)); tun=m('t',(.16,.2,.13)); tun2=m('t2',(.11,.14,.09)); r=m('r',(.30,.12,.10))
sc.cycles.samples=10; obs={}; I=Matrix.Identity(4)
for w in(0,1):
    for k,d in BOX.items(): boite(sc,'x%d%s'%(w,k),d,I,r if w else (noir if k in('LT','RUL','RLL','RF') else tun if k in('UT','RUA') else tun2 if k=='LUA' else g_ if k in('LLA','LH','LUL','LLL','LF') else peau)); obs[w,k]=sc.collection.objects[-1]
    for n,d,mm,dec in(('lame',(.22,2.14,.06),fer,(0,1.49,0)),('garde',(.93,.13,.12),noir,(0,.38,0)),('pom',(.2,.75,.18),cuir,(0,-.1,0))): boite(sc,'x%d%s'%(w,n),d,I,mm,dec); obs[w,n]=sc.collection.objects[-1]
boite(sc,'sol',(60,.04,60),C@T(0,-3.02,0),sol)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'; sc.render.resolution_x=480; sc.render.resolution_y=258
def img(nom,P,out,adversaire=True):
    (x,y,z),p,f=CAMS[nom]; cam.angle=math.radians(f); co.matrix_world=C@T(x,y,z)@Rx(math.radians(p))
    Q=fkea(pose(G['HAUT']))
    for w,(X,M) in enumerate(((P,I),(Q,T(0,0,-6)@Ry(math.pi)))):
        for k in list(BOX)+['lame','garde','pom']: o=obs[w,k]; o.hide_render=w==1 and not adversaire; o.matrix_world=C@M@(X['epee'] if k in('lame','garde','pom') else X[k])
    sc.render.filepath=out; bpy.ops.render.render(write_still=True); return Image.open(out).convert('RGB')
c=dict(D=droite(),G_=gauche(),H=haut(),E=milieu(),T=technique(),I=imparable())
L=[('Garde droite',pose(G['DROITE'])),('Garde gauche',pose(G['GAUCHE'])),('Garde haut',pose(G['HAUT'])),('Droite : armé',c['D'].pose(.30)),('Droite : impact',c['D'].pose(.46)),('Gauche : armé',c['G_'].pose(.30)),('Gauche : impact',c['G_'].pose(.46)),('Haut : armé',c['H'].pose(.30)),('Haut : impact',c['H'].pose(.47)),('Milieu : armé',c['E'].pose(.32)),('Milieu : impact',c['E'].pose(.48)),('E : direct du gauche',c['T'].pose(.46))]
def tuile(nom,L,out,adv):
    O=Image.new('RGB',(480*4,(258+26)*((len(L)+3)//4)),(30,30,34)); d=ImageDraw.Draw(O); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
    for i,(t,o) in enumerate(L): x,y=480*(i%4),284*(i//4); O.paste(img(nom,fkea(o),'/tmp/cam.png',adv),(x,y+26)); d.text((x+8,y+4),t,font=f,fill=(240,225,200))
    O.save(out)
tuile('combat',L,'cam_combat.png',True)
tuile('exploration',[('Repos',pose(G['REPOS'])),('Course 1',pose(course(.0))),('Course 2',pose(course(.33))),('Course 3',pose(course(.7))),('Course : attaque',saut().pose(.42)),('Attaque : impact',saut().pose(.60)),('Droite hors garde',c['D'].pose(.46)),('Haut hors garde',c['H'].pose(.30))],'cam_exploration.png',False)
