# film : garde, enchaînements des trois coups, liens avec l'estoc et le E, bouclier, réactions aux impacts
import sys, os, subprocess, time, json
import film7 as F7
from film7 import *
from trans8 import L, BOSSE, passage, etat, IN, CH, FIN, FINC
import chocs8
FIN=.58
def enchaine(noms,bcl=None):
    A=[L[n] for n in noms]; S=[]; t=0; deb=0
    for i,c in enumerate(A):
        if i==len(A)-1: S.append((t,t+c.dur-deb,lambda x,c=c,d=deb:c.v(d+x))); break
        n=A[i+1]; fc=CH if c.nom in('DROITE','GAUCHE','HAUT') else FINC[c.nom]; fin=FIN if fc==CH else dict(ESTOC=.60,E=.94,IMPARABLE=1.1)[c.nom]; S.append((t,t+fin-deb,lambda x,c=c,d=deb:c.v(d+x))); t+=fin-deb; j=IN[n.nom]; T_=fc-fin+j
        k=max(0,min(1,(.72-fin)/.1)) if fc==CH else 1; x0,x1=BOSSE.get((c.nom,n.nom),{}),BOSSE.get(('TARD_'+c.nom,n.nom),{}); f=passage(etat(c,fin),etat(n,j),T_,{q:x0.get(q,0)*k+x1.get(q,0)*(1-k) for q in{*x0,*x1}}); S.append((t,t+T_,f)); t+=T_; deb=j
    def g(x):
        for a,b,f in S:
            if x<=b: return f(x-a)
        a,b,f=S[-1]; return f(b-a)
    return S[-1][1],g
def reaction(n,quoi,tc=.45):
    c=L[n]; d,f=chocs8.choc(c,tc,quoi); return tc+d+.15,lambda x:c.v(x) if x<tc else f(min(x-tc,d))
def touche(n,tc=.45):   # HITSTOP du jeu : 0,07 s d'arrêt au contact, puis la lame finit sa course
    c=L[n]; return c.dur+.07,lambda x:c.v(x if x<tc else tc if x<tc+.07 else x-.07)
VUES['trois']=((-8.6,2.2,-10.6),(.1,-.2,-.6),30)
def bouclier(noms):
    import bcl; from bcl_coups import rapide; from bcl_vue import q_de
    out=[]
    for n in noms:
        c=L[n]; ts=np.arange(0,c.dur+1e-6,1/30); P=bcl.pieces([c.v(float(t)) for t in ts],q_de(n,ts)); out+=P+[P[-1]]*4
    return out
if __name__=='__main__':
    sc,obs,co=scene(); t0=time.time(); bois=mat('bois',(.34,.13,.07)); DQ=[]
    for q in range(8):
        boite(sc,'dq%d'%q,(.09,2.17,.9),Matrix.Identity(4),bois); DQ.append((sc.collection.objects[-1],T(-.325,0,0)@Rx(math.radians(22.5*q))))
    boite(sc,'umbo',(.2,.42,.42),Matrix.Identity(4),obs[0,'lame'].data.materials[0]); DQ.append((sc.collection.objects[-1],T(-.43,0,0)))
    A=fkea(pose(G['HAUT'])); LAR,HAU=1200,692
    def image(P,adv,p):
        for o,M in DQ:
            o.hide_render='bcl' not in P
            if 'bcl' in P: o.matrix_world=CB@P['bcl']@M
        r=[]
        for vu in('trois','joueur'): img(sc,obs,co,P,vu,p%vu,A if (vu=='joueur' or adv) else None); r.append(Image.open(p%vu).convert('RGB').resize((600,600)))
        return r
    v=subprocess.Popen(('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s %dx%d -r 30 -i - -c:v libx264 -crf 20 -pix_fmt yuv420p '%(LAR,HAU)).split()+['/tmp/f7/enchainements_et_reactions.mp4'],stdin=subprocess.PIPE)
    def carte2(ims,titre,sous):
        q=Image.new('RGB',(LAR,HAU),(26,28,32)); d=ImageDraw.Draw(q); q.paste(ims[0],(0,64)); q.paste(ims[1],(600,64)); d.text((18,8),titre,font=F1,fill=(245,235,220)); d.text((18,38),sous,font=F2,fill=(230,180,120)); d.text((12,668),'trois quarts',font=F2,fill=(200,205,215)); d.text((612,668),'caméra du joueur',font=F2,fill=(200,205,215)); return q.tobytes()
    N0=dict(DROITE='Droite',GAUCHE='Gauche',HAUT='Haut',ESTOC='Estoc',E='E')
    J=[('ench',"Enchaînements : les neuf liens entre droite, gauche et haut",*enchaine(['DROITE','DROITE','GAUCHE','GAUCHE','HAUT','HAUT','DROITE','HAUT','GAUCHE','DROITE']),False),
       ('estoc',"Taille vers estoc, estoc vers taille, puis le E",*enchaine(['DROITE','ESTOC','GAUCHE','E','HAUT']),False)]
    if 'court' in sys.argv: J=J[:0]
    R=[('Coup dans le vide : la lame finit sa course',lambda n:(L[n].dur,L[n].v)),('Coup réussi : court arrêt au contact, puis la lame accompagne',touche),('Coup bloqué : la lame rebondit, le coude se replie',lambda n:reaction(n,'BLOQUE')),('Coup paré : la lame est chassée, le corps est emporté',lambda n:reaction(n,'PARE'))]
    for cle,ti,d,f,_ in J:
        K=[image(fkea(pose(f(min(i/30,d)))),False,'/tmp/f7/%s_%%s_%03d.jpg'%(cle,i)) for i in range(int(d*30)+1)]
        for s,r in(('vitesse du jeu',1),('ralenti x 0,33',3)):
            for q in [K[0]]*8+K+[K[-1]]*8:
                b=carte2(q,ti,s)
                for _ in range(r): v.stdin.write(b)
        print(cle,round(time.time()-t0),flush=True)
    K=[image(P,False,'/tmp/f7/bcl_%%s_%03d.jpg'%i) for i,P in enumerate(bouclier(['DROITE','GAUCHE','HAUT']))]
    for s,r in(('vitesse du jeu',1),('ralenti x 0,33',3)):
        for q in K:
            b=carte2(q,'Avec le bouclier : droite, gauche, haut',s)
            for _ in range(r): v.stdin.write(b)
    print('bouclier',round(time.time()-t0),flush=True)
    for ir,(ti,fr) in enumerate(R):
        K=[]
        for n in('DROITE','GAUCHE','HAUT'):
            d,f=fr(n); k=[image(fkea(pose(f(min(i/30,d)))),True,'/tmp/f7/r%d%s_%%s_%03d.jpg'%(ir,n,i)) for i in range(int(d*30)+1)]; K+=k+[k[-1]]*5
        for s,r in(('vitesse du jeu',1),('ralenti x 0,33',3)):
            for q in K:
                b=carte2(q,ti,s)
                for _ in range(r): v.stdin.write(b)
        print(ti,round(time.time()-t0),flush=True)
    v.stdin.close(); v.wait(); print('fini',round(time.time()-t0))
