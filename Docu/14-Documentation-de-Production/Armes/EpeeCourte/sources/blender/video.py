from gestes import *
import cv2, subprocess, sys, time
def cible(): return Clip('CIBLE',1.6,'DROITE',r0=.18,r1=.45,
    px=[(0,None),(.21,None),(.29,1.62),(.46,1.60),(.60,1.75),(.80,1.55),(1.0,1.45),(1.6,None)], py=[(0,None),(.21,None),(.29,.35),(.60,.70),(1.0,.3),(1.6,None)], pz=[(0,None),(.21,None),(.29,-.55),(.60,-.25),(1.0,-.4),(1.6,None)], psi=[(0,None),(.21,None),(.29,-62),(.46,-58),(.65,-80),(1.1,-50),(1.6,None)], th=[(0,None),(.21,None),(.29,22),(.60,30),(1.0,5),(1.6,None)],
    ca=[(0,None),(.44,-2),(.56,20),(.74,12),(.88,-8),(1.1,-12),(1.6,None)], cc=[(0,None),(.21,None),(.30,-22),(.46,-20),(.58,-30),(.76,-22),(.86,16),(1.1,10),(1.6,None)], bc=[(0,None),(.3,-14),(.58,-16),(1.6,None)], na=[(0,None),(.44,-1),(.54,-12),(.70,6),(.88,-14),(1.6,None)],
    bz=[(0,None),(.44,0),(.58,.30),(.80,.20),(1.6,None)], by=[(0,None),(.44,None),(.60,-.36),(.9,-.42),(1.6,None)], gx=[(0,None),(.44,None),(.58,-1.25),(.9,-1.1),(1.6,None)], gy=[(0,None),(.44,None),(.58,.75),(.9,.1),(1.6,None)], gz=[(0,None),(.44,None),(.58,-.75),(.9,-.5),(1.6,None)],
    rz=[(0,None),(.46,None),(.60,1.02),(1.1,1.02),(1.4,None),(1.6,None)], ry=[(0,None),(.46,0),(.53,.12),(.61,0),(1.1,0),(1.25,.08),(1.4,0),(1.6,None)])
adv=piste([(0,0),(.16,0),(.28,.35),(.34,.45),(.48,1.45),(.62,1.55),(.70,1.6),(.80,1.95),(1.24,2.0),(2,2.0)]); recule=piste([(0,0),(.45,0),(.62,.85),(.76,.95),(.90,1.2),(1.3,1.25),(2,1.25)])
CI=cible(); D0=3.85
def scene():
    sc=init(); m=dict(peau=mat('p',(.62,.47,.34)),g=mat('g',(.45,.3,.22)),noir=mat('n',(.05,.05,.07)),fer=mat('f',(.85,.88,.92)),cuir=mat('c',(.12,.06,.03)),sol=mat('s',(.17,.17,.19)),tun=mat('t',(.16,.2,.13)),tun2=mat('t2',(.11,.14,.09)),r=mat('r',(.30,.12,.10)),r2=mat('r2',(.2,.08,.07)))
    sc.cycles.samples=7; I=Matrix.Identity(4); obs={}
    for vue in(0,1):
        for w in(0,1):
            for k,d in BOX.items():
                mm=(m['noir'] if k in('LT','RUL','RLL','RF') else m['tun'] if k in('UT','RUA') else m['tun2'] if k=='LUA' else m['g'] if k in('LLA','LH','LUL','LLL','LF') else m['peau']) if w==0 else (m['peau'] if k in('Head','RH','LH') else m['r2'] if k in('LUL','LLL','RUL','RLL','LT') else m['r'])
                boite(sc,'x%d%d%s'%(vue,w,k),d,I,mm); obs[vue,w,k]=sc.collection.objects[-1]
            for n,d,mm,dec in(('lame',(.22,2.14,.06),m['fer'],(0,1.49,0)),('garde',(.93,.13,.12),m['noir'],(0,.38,0)),('pom',(.2,.75,.18),m['cuir'],(0,-.1,0))): boite(sc,'x%d%d%s'%(vue,w,n),d,I,mm,dec); obs[vue,w,n]=sc.collection.objects[-1]
        boite(sc,'sol',(9.5,.04,9.5),Matrix.Translation((vue*11,0,0))@Matrix.Rotation(math.radians(12),4,'X')@C@T(0,-3.02,0)@Ry(math.radians(ANG[vue])),m['sol'])
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.ortho_scale=21.6; co.location=(5.5,-60,.4); co.rotation_euler=(math.radians(90),0,0); sc.render.resolution_x=1280; sc.render.resolution_y=560; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95
    return sc,obs
ANG=(90,35)
def frame(sc,obs,c,t,out,avec):
    P=fkea(c.pose(t)); a=float(adv(t)) if avec else 0; mid=1.9 if avec else .2
    Q=fkea(CI.pose(t)) if avec else None
    for vue in(0,1):
        B=Matrix.Translation((vue*11,0,0))@Matrix.Rotation(math.radians(12),4,'X')@C@Ry(math.radians(ANG[vue]))@T(0,0,mid)
        for w,(X,M) in enumerate(((P,T(0,0,-a)),(Q,T(0,0,-D0-float(recule(t)))@Ry(math.pi)))):
            for k in list(BOX)+['lame','garde','pom']:
                o=obs[vue,w,k]
                if X is None: o.hide_render=True; continue
                o.hide_render=False; o.matrix_world=B@M@(X['epee'] if k in('lame','garde','pom') else X[k])
    sc.render.filepath=out; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import os; os.makedirs('im',exist_ok=True); sc,obs=scene(); noms=dict(DROITE='Coup droit',GAUCHE='Revers gauche',HAUT='Coup haut, a une main',ESTOC='Molette : fente courte',IMPARABLE='Deux clics : grande taille imparable',E='E : battement, coup d\'epaule, taille')
    if len(sys.argv)>1: frame(sc,obs,technique(),float(sys.argv[1]),'test.jpg',True); sys.exit()
    v=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1280x560 -r 30 -i - -c:v libx264 -crf 19 -pix_fmt yuv420p epee_courte_gestes.mp4'.split(),stdin=subprocess.PIPE)
    from PIL import Image,ImageDraw,ImageFont; f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    for c in(droite(),gauche(),haut(),estoc(),imparable(),technique()):
        L={}; dt=.4/30
        def img(t):
            k=round(t/dt*2)/2
            if k not in L: p='im/%s_%05.1f.jpg'%(c.nom,k); frame(sc,obs,c,min(k*dt,c.dur),p,c.nom=='E'); L[k]=Image.open(p).convert('RGB')
            return L[k]
        def ecrit(t,s):
            i=img(max(0,min(c.dur,t))).copy(); d=ImageDraw.Draw(i); d.text((24,16),noms[c.nom].replace(' a une',' à une').replace("d'epaule","d'épaule"),font=f1,fill=(245,235,220)); d.text((24,48),s,font=f2,fill=(230,180,120)); v.stdin.write(i.tobytes())
        for rep in range(2):
            for i in range(int(c.dur*30)+13): ecrit(i/30-.2,'vitesse du jeu')
        for i in range(int(c.dur/dt)+16): ecrit(i*dt-.1,'ralenti x 0,4')
        print(c.nom,len(L),flush=True)
    v.stdin.close(); v.wait()
