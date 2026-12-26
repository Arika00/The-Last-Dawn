# Film de l'épée courte façon Centurion : gardes, quatre coups, enchaînement jusqu'au E, deux clics, course, attaque en course, coup de pied.
from pass_cc import *
import json
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
import course_cc, axes_cc, rel_cc
import video as V, subprocess, os
from PIL import Image,ImageDraw,ImageFont
class Seq:
    def __init__(s,nom,titre,dur,f): s.nom,s.titre,s.dur,s.f=nom,titre,dur,f
    def pose(s,t): return s.f(t)
def clip(c,titre): return Seq(c.nom,titre,c.dur,c.pose)
def suite(noms):
    A=[dict(DROITE=droite,GAUCHE=gauche,HAUT=haut,E=technique,ESTOC=milieu)[n]() for n in noms]; m=[]; t=0; deb=0
    for i,c in enumerate(A):
        fin=c.dur if i==len(A)-1 else FIN
        m.append((t,t+fin-deb,lambda x,c=c,d=deb:pose(c.v(d+x)))); t+=fin-deb
        if i==len(A)-1: break
        n=A[i+1]; j=IN[n.nom]; T_=CH-FIN+j; f=passage(etat(c,FIN),etat(n,j),T_,BOSSE.get((c.nom,n.nom),{})); m.append((t,t+T_,lambda x,f=f:pose(f(x)))); t+=T_; deb=j
    def g(x):
        for a,b,f in m:
            if x<=b: return f(max(0,x-a))
        a,b,f=m[-1]; return f(b-a)
    return Seq('SUITE','Droite, gauche, haut, milieu, puis E',t,g)
def gardes():
    S=[('DROITE','GAUCHE'),('GAUCHE','HAUT'),('HAUT','DROITE')]
    def g(t):
        i=min(2,int(t/.75)); u=max(0,min(1,(t-i*.75-.40)/.30)); a,b=S[i]
        if (a,b) in axes_cc.AX_B: return pose(axes_cc.melange(a,b,u,axes_cc.AX_B[a,b]))
        return pose(axes_cc.melange(b,a,1-u,axes_cc.AX_B[b,a]))
    return Seq('GARDES','Les trois gardes, pied gauche devant',2.25,g)
Lg=[gardes(),clip(droite(),'Coup droit'),clip(gauche(),'Coup gauche'),clip(haut(),'Coup haut'),clip(milieu(),'Coup du milieu (molette)'),suite(['DROITE','GAUCHE','HAUT','ESTOC','E']),clip(imparable(),'Deux clics : taille imparable'),
   Seq('COURSE',"Course avec l'épée",.5333*3,lambda t:pose(course_cc.course(t/.5333))),clip(saut(),'Attaque en pleine course'),Seq('PIED','F : coup de pied, jambe arrière',1.0,lambda t:rel_cc.R['Pied'].pose(t,'DROITE'))]
if __name__=='__main__':
    import sys
    AMPLE='ample' in sys.argv   # seulement ce qui a changé dans la version ample
    if AMPLE: Lg=[c for c in Lg if c.nom in('DROITE','GAUCHE','HAUT','ESTOC','SUITE','COURSE')]
    sortie='epee_courte_ample.mp4' if AMPLE else 'epee_courte_centurion.mp4'
    os.makedirs('im3',exist_ok=True); sc,obs=V.scene(); f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    v=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1280x560 -r 30 -i - -c:v libx264 -crf 19 -pix_fmt yuv420p '.split()+[sortie],stdin=subprocess.PIPE)
    for c in Lg:
        L=[]; n=int(c.dur*60)+(0 if c.nom=='COURSE' else 1)
        for i in range(n): p='im3/%s_%03d.jpg'%(c.nom,i); V.frame(sc,obs,c,min(i/60,c.dur),p,False); L.append(Image.open(p).convert('RGB'))
        def ecrit(i,s):
            q=(L[i%n] if c.nom=='COURSE' else L[max(0,min(n-1,i))]).copy(); d=ImageDraw.Draw(q); d.text((24,16),c.titre,font=f1,fill=(245,235,220)); d.text((24,48),s,font=f2,fill=(230,180,120)); v.stdin.write(q.tobytes())
        for rep in range(2):
            for i in (range(0,n,2) if c.nom=='COURSE' else range(-12,n+12,2)): ecrit(i,'vitesse du jeu')
        if c.nom!='GARDES':
            for i in range(0 if c.nom=='COURSE' else -8,n+(0 if c.nom=='COURSE' else 16)): ecrit(i,'ralenti x 0,5')
        print(c.nom,n,flush=True)
    v.stdin.close(); v.wait(); print('fini')
