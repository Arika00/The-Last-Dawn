# réactions de l'attaquant quand son coup est arrêté, calculées depuis la pose vraiment affichée à l'instant du choc (même calcul que EpeeCourteRaccords.choc)
# BLOQUE : la lame bute, le corps continue un peu, le coude se replie, l'épaule encaisse, la lame rebondit sur sa trajectoire puis revient en garde (0,46 s)
# PARE : la lame est chassée hors de sa trajectoire, le buste est emporté avec elle, le pied droit recule d'un pas pour rattraper l'équilibre (0,95 s si le serveur étourdit, 0,55 s sinon)
from pass_cc import *
import json
Z={k:0. for k in PISTES}
ELAN={('BLOQUE','DROITE'):.085,('PARE','DROITE'):.13}   # s : la vitesse du geste au moment du choc s'éteint sur ce temps au lieu de tomber à zéro d'un coup
REC={('BLOQUE','DROITE'):.032,('PARE','DROITE'):.022}   # coup droit de janvier, plus vif : moins de retour en arrière sur le geste, le bras gauche revient avec le buste
# écarts ajoutés à la pose du choc ; (instant s, {piste: écart}) ; « rec » : part de retour en arrière sur le geste (s)
BLOQUE=dict(dur=.46,rec=.055,t=(.035,.11,.20),
  DROITE=[dict(cc=4,bc=3,bz=-.04,ca=-2),dict(px=.22,py=.10,pz=.42,th=8,psi=-10,cc=-12,bc=-5,ca=5,bz=.14,by=-.07,na=-3,gy=.12,gz=-.18),dict(px=.24,py=.06,pz=.36,th=8,psi=-10,cc=-12,bc=-5,ca=4,bz=.16,by=-.11,gy=.12,gz=-.2)],
  GAUCHE=[dict(cc=-4,bc=-3,bz=-.04,ca=-2),dict(px=-.24,py=.04,pz=.40,th=6,psi=12,cc=12,bc=5,ca=4,bz=.14,by=-.07,na=-3,gy=.10,gz=-.12),dict(px=-.24,py=.02,pz=.34,th=8,psi=12,cc=12,bc=5,ca=4,bz=.16,by=-.11,gy=.1,gz=-.14)],
  HAUT=[dict(ca=-4,bz=-.05,by=-.03),dict(px=.05,py=.30,pz=.42,th=22,cc=-5,ca=9,ba=3,bz=.16,by=-.05,na=-5,gy=.12,gz=-.1),dict(px=.06,py=.24,pz=.38,th=22,cc=-6,ca=8,ba=2,bz=.18,by=-.11,na=-3,gy=.12,gz=-.12)])
PARE=dict(dur=.95,rec=.03,t=(.05,.16,.34,.60),
  DROITE=[dict(cc=5,bz=-.06,ca=-3),dict(px=.60,py=.12,pz=.60,th=12,psi=-38,cc=-24,bc=-14,cb=9,ca=4,bz=.20,bx=.12,by=-.10,na=-4,gx=-.35,gy=.35,gz=-.05,rz=.34,ry=.16),dict(px=.72,py=.10,pz=.76,th=12,psi=-48,cc=-32,bc=-18,cb=10,ca=2,bz=.34,bx=.16,by=-.22,na=-3,gx=-.38,gy=.22,gz=-.1,rz=.40),dict(px=.40,py=.08,pz=.34,th=10,psi=-24,cc=-14,bc=-8,cb=3,bz=.16,bx=.06,by=-.14,rz=.34)],
  GAUCHE=[dict(cc=-5,bz=-.06,ca=-3),dict(px=-.70,py=-.10,pz=.52,th=-8,psi=50,cc=26,bc=14,cb=-8,ca=3,bz=.20,bx=-.08,by=-.10,na=-4,gx=-.25,gy=.25,gz=.1,rz=.34,ry=.16),dict(px=-.78,py=-.24,pz=.56,th=-14,psi=60,cc=32,bc=17,cb=-9,ca=2,bz=.34,bx=-.10,by=-.22,na=-3,gx=-.25,gy=.15,gz=.1,rz=.40),dict(px=-.36,py=-.08,pz=.22,th=-2,psi=26,cc=12,bc=7,cb=-3,bz=.16,by=-.14,rz=.34)],
  HAUT=[dict(ca=-5,bz=-.06),dict(px=.80,py=.30,pz=.60,th=30,psi=-46,cc=-22,bc=-10,cb=8,ca=10,ba=4,bz=.24,bx=.10,by=-.06,na=-6,gx=-.3,gy=.35,rz=.34,ry=.16),dict(px=.95,py=.05,pz=.78,th=16,psi=-62,cc=-30,bc=-15,cb=9,ca=8,ba=3,bz=.36,bx=.14,by=-.20,na=-5,gx=-.34,gy=.25,rz=.40),dict(px=.48,py=0,pz=.32,th=8,psi=-28,cc=-13,bc=-7,cb=3,ca=2,bz=.17,bx=.05,by=-.14,rz=.34)])
BO=json.load(open('chocs8.json')) if __import__('os').path.exists('chocs8.json') else {}   # détours du bras trouvés par la recherche en C : deux bosses
def w1(t,d): return math.sin(math.pi*t/(.6*d))**2 if t<.6*d else 0.
def w2(t,d): return math.sin(math.pi*(t-.3*d)/(.7*d))**2 if t>.3*d else 0.
BRAS=('cr','ce','pr','ro')
def cles(c,tc,quoi,dur=None):
    S=BLOQUE if quoi=='BLOQUE' else PARE; n=c.nom; dur=dur or S['dur']; k=dur/S['dur']; v0=c.v(tc); vr=c.v(max(tc-REC.get((quoi,n),S['rec']),0)); g=dict(c.g0); g['ro']+=360*round((v0['ro']-g['ro'])/360); T=[0]+[t*(k+(1-k)*(1-t/S['dur'])) if (quoi,n) in ELAN else t*k for t in S['t']]+[dur]; K=[v0]; m=len(S[n])
    for i,d in enumerate(S[n]):
        v=dict(v0)
        if i>0:
            for q in('px','py','pz','th','psi','ro','cc','bc','ca',*(('gx','gy','gz','cl','ci') if (quoi,n) in REC else ())): v[q]=vr[q]
        for q in BRAS:
            u=(i/m)**1.; v[q]=v0[q]+(g[q]-v0[q])*u*u*(3-2*u)
        for q,x in d.items(): v[q]+=x
        if quoi=='PARE' and i==m-1:
            for q in PISTES:
                if q not in BRAS: v[q]=.5*v[q]+.5*g[q]
        K.append(v)
    return dur,T,K+[g]
def choc(c,tc,quoi,dur=None,bo=None):
    dur,T,K=cles(c,tc,quoi,dur); F={q:piste([(t,v[q]) for t,v in zip(T,K)]) for q in PISTES}; b=BO.get('%s_%s'%(quoi,c.nom),[{},{}]) if bo is None else bo
    tau=ELAN.get((quoi,c.nom)); e0,e1=(c.v(tc-.003),c.v(tc+.003)) if tau else (None,None); vit={q:(e1[q]-e0[q])/.006 if tau else 0. for q in PISTES}
    el=lambda t: t*(1-t/tau)**2 if tau and 0<t<tau else 0.
    return dur,lambda t:{q:float(f(min(max(t,0),dur)))+vit[q]*el(t)+b[0].get(q,0)*w1(t,dur)+b[1].get(q,0)*w2(t,dur) for q,f in F.items()}
ITS=50000
TC=(.37,.40,.43,.455,.48,.505,.53,.56)
def go(a):
    import trans8 as TR; from bras7 import Lb,a_,ptr,KB; import ctypes as Ct
    quoi,n=a; c=TR.L[n]; P=object.__new__(TR.Prob); ln=[];ba=[];w=[];ch=[];sh=[];bm=[]
    for tc in TC:
        for dur in((None,) if quoi=='BLOQUE' else (None,.55)):
            d,f=choc(c,tc,quoi,dur,[{},{}]); N=int(round(d*60)); ln.append(N+4)
            for j in range(-3,N+1):   # trois images du coup avant le choc : la réaction doit partir de sa vitesse
                t=j*d/N; v=f(t) if j>=0 else c.v(tc+j/60); ba+=[v[q] for q in TR.V9]; w+=[w1(t,d),w2(t,d)] if j>=0 else [0.,0.]; M_=rot(v['ca'],v['cb'],v['cc']); r=Matrix.Translation((v['bx'],v['by'],v['bz']))@M_; ch+=[M_[i][k] for i in range(3) for k in range(3)]; sh+=list((r@Matrix.Translation((.8125,1.3125,0))).translation); F=fkea(pose(v))
                for k in KB: m=F[k]; bm+=[m[i][k2] for i in range(3) for k2 in range(3)]+list(m.translation)
    P.arr=[a_(x) for x in(ba,w,ch,sh,bm,[[BOX[k][j]/2 for j in range(3)] for k in KB])]; P.ln=np.array(ln,np.int32); p=TR.RR(); p.nc=len(ln); p.nb=len(KB); p.nx=18; p.len=P.ln.ctypes.data_as(Ct.POINTER(Ct.c_int)); p.base,p.w,p.chest,p.sh,p.boxm,p.boxh=[ptr(x) for x in P.arr]
    for i in range(9): p.GI[i]=GI[i//3][i%3]
    p.ech=ptr(TR.ECH); p.limp=28; p.cy=.12; P.p=p; z=np.zeros(18); c0=P.ev(z); R=[P.ch(z,ITS,sd) for sd in range(1,9)]; b=min(R,key=lambda r:r[0]); return quoi,n,round(c0[0],1),c0[1].round(1).tolist(),round(b[0],2),b[2].round(2).tolist(),[{q:round(float(x),3) for q,x in zip(TR.V9,b[1][o:o+9])} for o in(0,9)]
if __name__=='__main__':
    import sys; from multiprocessing import Pool
    if 'opt' in sys.argv:
        with Pool(2) as P: R=P.map(go,[(q,n) for q in('BLOQUE','PARE') for n in('DROITE','GAUCHE','HAUT')],chunksize=1)
        for r in R: print(r[:6]); BO['%s_%s'%r[:2]]=r[6]
        json.dump(BO,open('chocs8.json','w'))
    from coups7 import coup
    for quoi,ts in(('BLOQUE',(0,.04,.08,.12,.20,.32,.46)),('PARE',(0,.05,.10,.17,.34,.60,.80))):
        P_=[];N=[]
        for n in('DROITE','GAUCHE','HAUT'):
            d,f=choc(coup(n),.44,quoi); bilan(quoi+' '+n,[pose(f(i/60)) for i in range(int(d*60)+1)])
            for t in ts[:7]: P_.append(fkea(pose(f(t)))); N.append('%s %.2f'%(n[:3],t))
        planche(P_,'/tmp/ch_%s.png'%quoi,N,px=125)
        import cv2; cv2.imwrite('/tmp/ch_%s.jpg'%quoi,cv2.imread('/tmp/ch_%s.png'%quoi),[1,86])
