# Film de la revue : trois coups puis le E enchaînés, attaque en course, coup vers l'arrière, feinte. Image par image comme video.py.
import course, passages2, relatifs
from course import *
from passages2 import *
import passages as pp, video as V, subprocess, os
from PIL import Image,ImageDraw,ImageFont
class Suite:
    nom='SUITE'; titre='Droite, gauche, haut, puis E : sans repasser par la garde'
    def __init__(s):
        A=[droite(),gauche(),haut(),technique()]; s.m=[]; t=0; deb=0
        for i,c in enumerate(A):
            if i==3: s.m.append((t,t+c.dur-deb,lambda x,c=c,d=deb:c.pose(d+x))); t+=c.dur-deb; break
            s.m.append((t,t+.56-deb,lambda x,c=c,d=deb:c.pose(d+x))); t+=.56-deb
            n=A[i+1]; pp.IN=passages2.ARME2.get(n.nom,.28); f,T_=passage(c,n); s.m.append((t,t+T_,f)); t+=T_; deb=pp.IN
        s.dur=t
    def pose(s,t):
        for a,b,f in s.m:
            if t<=b: return f(max(0,t-a))
        a,b,f=s.m[-1]; return f(b-a)
class Dos:
    nom='DOS'; titre="Ennemi derrière : il se retourne et frappe"; c=dos(); dur=c.dur
    def pose(s,t): o=dict(s.c.pose(t)); o['Root']=Ry(rad(-180*(1-sm((t-.05)/.43))))@o['Root']; return o
class Feinte:
    nom='FEINTE'; titre='Feinte : le coup part, il est retenu, la garde revient'; c=droite(); r=R['Feinte']; dur=1.0; z=AX['DROITE']
    def pose(s,t):
        if t<.2: return s.c.pose(t)
        a=s.c.pose(.2+min(t-.2,.02)); u=min(t-.2,.42); b=s.r.pose(u,s.z); w=sm((t-.2)/.15); return {j:lerpj(a[j],b[j],w) for j in JN}
S=saut(); S.titre='Attaque en pleine course'; S.nom='SAUT'
if __name__=='__main__':
    os.makedirs('im2',exist_ok=True); sc,obs=V.scene(); f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    v=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1280x560 -r 30 -i - -c:v libx264 -crf 19 -pix_fmt yuv420p epee_courte_revue.mp4'.split(),stdin=subprocess.PIPE)
    for c in(Suite(),S,Dos(),Feinte()):
        L=[]; n=int(c.dur*60)+1
        for i in range(n): p='im2/%s_%03d.jpg'%(c.nom,i); V.frame(sc,obs,c,min(i/60,c.dur),p,False); L.append(Image.open(p).convert('RGB'))
        def ecrit(i,s):
            q=L[max(0,min(n-1,i))].copy(); d=ImageDraw.Draw(q); d.text((24,16),c.titre,font=f1,fill=(245,235,220)); d.text((24,48),s,font=f2,fill=(230,180,120)); v.stdin.write(q.tobytes())
        for rep in range(2):
            for i in range(-12,n+12,2): ecrit(i,'vitesse du jeu')
        for i in range(-8,n+16): ecrit(i,'ralenti x 0,5')
        print(c.nom,n,flush=True)
    v.stdin.close(); v.wait(); print('fini')
