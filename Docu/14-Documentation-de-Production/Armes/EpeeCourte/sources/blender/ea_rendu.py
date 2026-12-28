import sys; sys.path.append('/home/claude/ge')
import bpy, math
from mathutils import Matrix, Vector, Euler
from ge_lib import BOX, T, Rx, Ry, Rz
import rendu
from rendu import init, mat, boite, C
from PIL import Image, ImageDraw, ImageFont
CLE=['Head','UT','LT','RUA','RLA','RH','LUA','LLA','LH','RUL','RLL','RF','LUL','LLL','LF','epee']
def lire(txt):
    out=[]
    for l in txt.strip().splitlines():
        p=l.split(';')
        if len(p)<17: continue
        P={}
        for k,s in zip(CLE,p[1:]):
            x,y,z,a,b,c=[float(v) for v in s.split(',')]
            P[k]=T(x/100,y/100,z/100)@Ry(math.radians(b))@Rx(math.radians(a))@Rz(math.radians(c))
        out.append((float(p[0]),P))
    return out
def planche(poses,out,titres,vues=('dos','profil','face'),pas=5.4,px=150,sous=None,cible=None):
    sc=init(); bois=mat('bois',(.30,.05,.04)); peau=mat('p',(.62,.47,.34)); g=mat('g',(.45,.3,.22)); noir=mat('n',(.05,.05,.07)); fer=mat('f',(.8,.83,.88)); cuir=mat('c',(.12,.06,.03)); sol=mat('s',(.2,.2,.22)); tun=mat('t',(.16,.2,.13)); tun2=mat('t2',(.11,.14,.09)); rouge=mat('r',(.35,.12,.1))
    lac=dict(dos=0,profil=90,face=180,trois=145); H=7.4
    for r,v in enumerate(vues):
        for i,P in enumerate(poses):
            B=C@Matrix.Translation((i*pas,(len(vues)-1-r)*H,0))@Matrix.Rotation(math.radians(lac[v]),4,'Y')
            def corps(P,B,m=None):
                for k,d in BOX.items(): boite(sc,k,d,B@P[k],m or (noir if k in('LT','RUL','RLL','RF') else tun if k in('UT','RUA') else tun2 if k=='LUA' else g if k in('LLA','LH','LUL','LLL','LF') else peau))
                E=B@P['epee']; boite(sc,'lame',(.22,2.14,.06),E,fer,(0,1.49,0)); boite(sc,'garde',(.93,.13,.12),E,noir,(0,.38,0)); boite(sc,'pom',(.2,.75,.18),E,cuir,(0,-.1,0))
                if 'bcl' in P:
                    for q in range(4): boite(sc,'bcl',(.09,2.17,.9),B@P['bcl']@Matrix.Translation((-.325,0,0))@Rx(math.radians(45*q)),m or bois)
                    boite(sc,'umbo',(.2,.42,.42),B@P['bcl']@Matrix.Translation((-.43,0,0)),fer)
            corps(P,B)
            if cible and cible[i] is not None: corps(cible[i][1],B@cible[i][0],rouge)
            boite(sc,'sol',(3.6,.04,3.6),B@Matrix.Translation((0,-3.03,0)),sol)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; W=pas*len(poses); HH=H*len(vues); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    cam.ortho_scale=max(W,HH); co.location=((len(poses)-1)*pas/2,-60,(len(vues)-1)*H/2+.3); co.rotation_euler=(math.radians(90),0,0)
    k=px/pas*1.0; sc.render.resolution_x=int(W*k); sc.render.resolution_y=int(HH*k); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
    im=Image.open(out).convert('RGB'); o=Image.new('RGB',(im.width,im.height+44),(32,34,38)); o.paste(im,(0,44)); d=ImageDraw.Draw(o); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); w=im.width/len(poses)
    for i,t in enumerate(titres): d.text((i*w+6,5),t,font=f,fill=(255,170,90) if t.isupper() else (235,235,235)); (sous and d.text((i*w+6,25),sous[i],font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12),fill=(170,175,185)))
    o.save(out)
