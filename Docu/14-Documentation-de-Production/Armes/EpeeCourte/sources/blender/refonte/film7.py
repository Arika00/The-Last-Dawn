# film et fichier .blend : trois coups (face, profil, caméra du joueur) et la course (avant / maintenant)
import sys, os, subprocess, time
from course7 import *
import course7, importlib.util
sys.path.append('/home/claude/ea8')
from ea_rendu import init, mat, boite, C as CB
from PIL import Image, ImageDraw, ImageFont
import course_cc as vieux
OUT='/tmp/f7'; os.makedirs(OUT,exist_ok=True); W,H=512,512
def scene():
    sc=init(); m=dict(peau=mat('p',(.62,.47,.34)),g=mat('g',(.45,.3,.22)),noir=mat('n',(.05,.05,.07)),fer=mat('f',(.85,.88,.92)),cuir=mat('c',(.12,.06,.03)),tun=mat('t',(.16,.2,.13)),tun2=mat('t2',(.11,.14,.09)),r=mat('r',(.34,.12,.10)))
    I=Matrix.Identity(4); obs={}
    for w in(0,1):
        for k,d in BOX.items():
            mm=m['r'] if w else m['noir'] if k in('LT','RUL','RLL','RF') else m['tun'] if k in('UT','RUA') else m['tun2'] if k=='LUA' else m['g'] if k in('LLA','LH','LUL','LLL','LF') else m['peau']
            boite(sc,'x%d%s'%(w,k),d,I,mm); obs[w,k]=sc.collection.objects[-1]
        for n,d,mm,dec in(('lame',(.22,2.14,.06),m['fer'],(0,1.49,0)),('garde',(.93,.13,.12),m['noir'],(0,.38,0)),('pom',(.2,.75,.18),m['cuir'],(0,-.1,0))): boite(sc,'x%d%s'%(w,n),d,I,mm,dec); obs[w,n]=sc.collection.objects[-1]
    s=bpy.data.materials.new('damier'); s.use_nodes=True; nt=s.node_tree; ck=nt.nodes.new('ShaderNodeTexChecker'); ck.inputs[1].default_value=(.20,.20,.21,1); ck.inputs[2].default_value=(.27,.27,.28,1); ck.inputs['Scale'].default_value=.25; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],ck.inputs['Vector']); nt.links.new(ck.outputs[0],nt.nodes['Principled BSDF'].inputs[0]); nt.nodes['Principled BSDF'].inputs['Roughness'].default_value=1
    boite(sc,'sol',(240,.04,240),CB@T(0,-3.02,0),s); obs['sol']=sc.collection.objects[-1]
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.cycles.samples=10; sc.world.node_tree.nodes['Background'].inputs[1].default_value=1.5; sc.render.image_settings.file_format='JPEG'; sc.render.use_persistent_data=True
    return sc,obs,co
def regarde(co,oeil,cible,fov):
    o=CB@Vector(oeil); t=CB@Vector(cible); co.matrix_world=Matrix.Translation(o)@(t-o).to_track_quat('-Z','Y').to_matrix().to_4x4(); co.data.angle=math.radians(fov)
VUES=dict(face=((-3.6,1.6,-13.5),(.0,-.1,-.6),30),profil=((-15,1.0,-.9),(0,-.1,-.9),32),joueur=((4.50,3.73,7.36),None,70),derriere=((2.2,3.6,9.6),(0,-.6,-1),42),profilc=((-13,.6,0),(0,-.5,0),32))
def img(sc,obs,co,P,vue,out,adv=None,sol=0):
    e,c,f=VUES[vue]
    if c is None: co.matrix_world=CB@T(*e)@Rx(math.radians(-11)); co.data.angle=math.radians(58); co.data.shift_x=-.14; co.data.shift_y=-.06
    else: regarde(co,e,c,f); co.data.shift_x=co.data.shift_y=0
    for w,(X,M) in enumerate(((P,Matrix.Identity(4)),(adv,T(0,0,-5.9)@Ry(math.pi)))):
        for k in list(BOX)+['lame','garde','pom']:
            o=obs[w,k]; o.hide_render=X is None
            if X is not None: o.matrix_world=CB@M@(X['epee'] if k in('lame','garde','pom') else X[k])
    obs['sol'].matrix_world=CB@T(0,-3.02,sol%8); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
F1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
def carte(ims,titre,sous,noms,w=W*3,h=H+92):
    q=Image.new('RGB',(w,h),(26,28,32)); d=ImageDraw.Draw(q)
    for i,(m,n) in enumerate(zip(ims,noms)): q.paste(m,(i*w//len(ims)+(w//len(ims)-m.width)//2,64)); d.text((i*w//len(ims)+12,H+66),n,font=F2,fill=(200,205,215))
    d.text((18,8),titre,font=F1,fill=(245,235,220)); d.text((18,38),sous,font=F2,fill=(230,180,120)); return q
if __name__=='__main__':
    sc,obs,co=scene(); t0=time.time(); A=fkea(pose(G['HAUT'])); T_N=dict(DROITE='Droite : taille diagonale descendante',GAUCHE='Gauche : revers qui remonte',HAUT='Haut : abattage vertical')
    if len(sys.argv)>1 and sys.argv[1]=='test':
        c=coup('DROITE'); P=fkea(c.pose(.46))
        for v in('face','profil','joueur'): img(sc,obs,co,P,v,'%s/t_%s.jpg'%(OUT,v),A if v=='joueur' else None)
        P=fkea(pose(course(.2))); img(sc,obs,co,P,'derriere',OUT+'/t_der.jpg'); img(sc,obs,co,P,'profilc',OUT+'/t_pc.jpg'); print(time.time()-t0); sys.exit()
    v=subprocess.Popen(('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s %dx%d -r 60 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p '%(W*3,H+92)).split()+['/tmp/f7/coups_et_course.mp4'],stdin=subprocess.PIPE); w=lambda q:v.stdin.write(q.tobytes())
    for n in CLES:
        c=coup(n); K={}
        for i in range(55):
            P=fkea(c.pose(i/60)); L=[]
            for vu in('face','profil','joueur'): p='%s/%s_%s_%02d.jpg'%(OUT,n,vu,i); img(sc,obs,co,P,vu,p,A if vu=='joueur' else None); L.append(Image.open(p).convert('RGB'))
            K[i]=L
        noms=('face','profil','caméra du joueur'); ph=lambda i:'armement' if i<15 else 'déclenchement' if i<21 else 'zone de contact' if i<=30 else 'accompagnement' if i<40 else 'récupération'
        norm=[carte(K[i],T_N[n],'vitesse du jeu',noms) for i in range(55)]; lent=[carte(K[i],T_N[n],'ralenti x 0,25 — image %d / 54, %s'%(i,ph(i)),noms) for i in range(55)]
        for r in range(2):
            for q in [norm[0]]*20+norm+[norm[-1]]*20: w(q)
        for q in lent:
            for _ in range(4): w(q)
        print(n,round(time.time()-t0),flush=True)
    # course : avant (cycle de 9,6 studs) / maintenant (12 studs), même vitesse : 18 studs/s
    N1,N2=32,40; K={}
    for nom,f,N,fl in(('avant',vieux.course,N1,9.6),('apres',course,N2,12.0)):
        for i in range(N):
            P=fkea(pose(f(i/N))); L=[]
            for vu in('derriere','profilc'): p='%s/c_%s_%s_%02d.jpg'%(OUT,nom,vu,i); img(sc,obs,co,P,vu,p,None,i/N*fl); L.append(Image.open(p).convert('RGB').resize((W*3//4,W*3//4)))
            K[nom,i]=L
    print('course',round(time.time()-t0),flush=True)
    for x,s,dur in((1,'vitesse du jeu, 18 studs/s',5.0),(.35,'ralenti x 0,35',5.0)):
        for k in range(int(dur*60)):
            t=k/60*x; i=int(t*18/9.6*N1)%N1; j=int(t*18/12*N2)%N2; w(carte(K['avant',i]+K['apres',j],"Course à l'épée : avant, puis maintenant",s,('avant','avant, profil','maintenant','maintenant, profil')))
    v.stdin.close(); v.wait(); print('fini',round(time.time()-t0))
