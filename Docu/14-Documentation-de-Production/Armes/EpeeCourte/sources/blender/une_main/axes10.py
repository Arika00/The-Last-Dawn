# 30/12 : passage d'une garde à l'autre, réorientable à tout moment. Chaque groupe de pistes suit une quintique (position, vitesse, accélération
# continues) avec sa propre durée : le buste part d'abord, le bras suit, la lame et le bras gauche finissent. Détour en cloche par sens de passage.
import sys,json; sys.argv=['x']
from trans8 import *
from gauche9 import cout as cg, prep
Q=V9+['gx','gy','gz','cl','ci']; EC_=np.array(list(ECH)+[.3,.3,.35,.5,.5])
CORPS=['bx','by','bz','ba','bb','bc','ca','cb','cc','na','nb','nc']; GAU=['gx','gy','gz','cl','ci']; LAME=['th','psi','ro','pr']
TC,TB,TL,TG=.25,.31,.35,.36; TT=TG
DUR={k:(TC if k in CORPS else TL if k in LAME else TG if k in GAU else TB) for k in PISTES}
def quint(x0,v0,a0,x1,T,t):
    if t>=T: return x1
    u=t/T; d=x1-x0; V=v0*T; A=a0*T*T
    c3=10*d-6*V-1.5*A; c4=-15*d+8*V+1.5*A; c5=6*d-3*V-.5*A
    return x0+u*(V+u*(A/2+u*(c3+u*(c4+u*c5))))
def cloche(t): u=min(max(t/TT,0),1); return 64*(u*(1-u))**3   # position, vitesse, accélération nulles aux deux bouts
FIXE={('DROITE','GAUCHE'):dict(bx=-.035,by=-.05,na=-1.5),('GAUCHE','DROITE'):dict(bx=.035,by=-.05,na=-1.5),('DROITE','HAUT'):dict(by=-.03,ba=1.2),('HAUT','DROITE'):dict(bx=.025,by=-.05,na=-1),('GAUCHE','HAUT'):dict(by=-.03,ba=1.2),('HAUT','GAUCHE'):dict(bx=-.025,by=-.05,na=-1)}
def seg_(E,b,bo):   # E=(v,d,a)
    B=dict(G[b]); B['ro']+=360*round((E[0]['ro']-B['ro'])/360)
    return lambda t:{k:quint(E[0][k],E[1][k],E[2][k],B[k],DUR[k],t)+bo.get(k,0)*cloche(t) for k in PISTES}
Z0={k:0. for k in PISTES}
def boite(a,b,x): d=dict(FIXE[(a,b)]); d.update(dict(zip(Q,x))); return d
g_=lambda A,B:min(z:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-z)
def mesure(P):
    F=[fkea(p) for p in P]; s=0; W=C=J=A=0; 
    for p in F:
        w=ang(p['RH'],p['RLA']); W=max(W,w); s+=.03*max(0,w-26)**1.4
        pts=[p['epee']@Vector((0,y,0)) for y in(.45,.8,1.2,1.6,2.0,2.5)]; q=[p['RLA']@Vector((0,z,0)) for z in(.5,0,-.4)]
        for k in('Head','UT','LT','LUA','LLA','LH','LUL'): c=max(dedans(p[k],BOX[k],z) for z in pts)+.05; s+=12*max(0,c); C=max(C,c)
        for k in('Head','UT','LT'): s+=12*max(0,max(dedans(p[k],BOX[k],z) for z in q[1:])+.10)
        for k in('UT','LT','Head'): s+=8*max(0,max(dedans(p[k],BOX[k],p['LLA']@Vector((0,z,0))) for z in(-.1,-.45))+.12)
    for j in('RS','RE','RW','LS','LE'):
        e=[0]+[g_(P[i][j],P[i+1][j]) for i in range(len(P)-1)]+[0]; J=max(J,max(e)); ac=[abs(m-n_) for m,n_ in zip(e,e[1:])]; A=max(A,max(ac))
        s+=.10*sum(max(0,z-11)**1.3 for z in e)+.16*sum(max(0,z-2.6)**1.5 for z in ac)+.004*sum(e)
    tip=[p['epee']@Vector((0,2.5,0)) for p in F]; L=sum((tip[i+1]-tip[i]).length for i in range(len(tip)-1)); s+=.5*max(0,L-1.25*(tip[-1]-tip[0]).length)
    return s,W,J,A,C
def cd(a,b,x):
    f=seg_((G[a],Z0,Z0),b,boite(a,b,x)); r=mesure([pose(f(i/60)) for i in range(int(TT*60)+2)]); return (r[0]+.03*float(np.abs(np.array(x)/EC_).sum()),)+r[1:]
def go(z):
    a,b,sd=z; rn=np.random.default_rng(sd); x=np.zeros(14); c=cd(a,b,x); b0=c; X,B=x,c; IT=1700
    for i in range(IT):
        f=1-i/IT; y=x.copy()
        for _ in range(rn.integers(1,4)): k=rn.integers(14); y[k]+=rn.normal()*EC_[k]*(.08+f)
        y=np.clip(y,-3*EC_,3*EC_); d=cd(a,b,y)
        if d[0]<c[0] or rn.random()<math.exp((c[0]-d[0])/(.25*f*f+1e-3)):
            x,c=y,d
            if c[0]<B[0]: X,B=x,c
    return (a,b),b0,B,X
if __name__=='__main__':
    from multiprocessing import Pool
    AX=['GAUCHE','DROITE','HAUT']; O={}
    with Pool(2) as P:
        for ab,b0,c,x in P.imap_unordered(go,[(a,b,s) for s in range(3) for a in AX for b in AX if a!=b],chunksize=1):
            print(ab,[round(float(z),2) for z in b0],'->',[round(float(z),2) for z in c],flush=True)
            if ab not in O or c[0]<O[ab][0]: O[ab]=(c[0],{k:round(float(v),3) for k,v in boite(*ab,x).items()})
    json.dump([[list(k),v[1]] for k,v in O.items()],open('axes10.json','w')); print('FINI')
