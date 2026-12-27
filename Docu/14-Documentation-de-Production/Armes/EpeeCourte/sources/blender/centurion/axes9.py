# passage d'une garde à l'autre : détour (toutes les pistes de l'arme et du bras gauche) sans pli ni à-coup
import sys,json; sys.argv=['x']
from trans8 import *
from gauche9 import cout as cg, prep
Q=V9+['gx','gy','gz','cl','ci']; EC_=np.array(list(ECH)+[.3,.3,.35,.5,.5])
def mel(a,b,u,bo):
    s=u*u*(3-2*u); A,B=G[a],dict(G[b]); B['ro']+=360*round((A['ro']-B['ro'])/360); w=math.sin(math.pi*u)**2; return {k:A[k]+(B[k]-A[k])*s+bo.get(k,0)*w for k in PISTES}
def cd(a,b,x,N=20):   # coût exact (python), 20 images = 0,33 s
    V=[mel(a,b,i/N,dict(zip(Q,x))) for i in range(N+1)]; P=[pose(v) for v in V]; F=[fkea(p) for p in P]; s=0; W=C=J=0
    g=lambda A,B:min(z:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-z)
    for p in F:
        w=ang(p['RH'],p['RLA']); W=max(W,w); s+=.03*max(0,w-24)**1.4
        pts=[p['epee']@Vector((0,y,0)) for y in(.45,.8,1.2,1.6,2.0,2.5)]; q=[p['RLA']@Vector((0,z,0)) for z in(.5,0,-.4)]
        for k in('Head','UT','LT','LUA','LLA','LH','LUL'): c=max(dedans(p[k],BOX[k],z) for z in pts)+.05; s+=12*max(0,c); C=max(C,c)
        for k in('Head','UT','LT'): s+=12*max(0,max(dedans(p[k],BOX[k],z) for z in q[1:])+.12)
    for j in('RS','RE','RW','LS','LE'):
        e=[g(P[i][j],P[i+1][j]) for i in range(N)]; s+=.05*sum(max(0,z-18) for z in e)+.06*sum(max(0,abs(m-n_)-5) for m,n_ in zip(e,e[1:])); J=max(J,max(e))
    return s+.02*float(np.abs(np.array(x)/EC_).sum()),W,J,C
def go(ab):
    a,b=ab; R=None
    for sd in range(3):
        rn=np.random.default_rng(sd); x=np.zeros(14); c=cd(a,b,x); b0=c
        for i in range(1300):
            f=1-i/1300; y=x.copy()
            for _ in range(rn.integers(1,4)): k=rn.integers(14); y[k]+=rn.normal()*EC_[k]*(.1+f)
            y=np.clip(y,-4*EC_,4*EC_); d=cd(a,b,y)
            if d[0]<c[0] or rn.random()<math.exp((c[0]-d[0])/(.3*f*f+1e-3)): x,c=y,d
        if R is None or c[0]<R[1][0]: R=(b0,c,x)
    return ab,R
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P: T=P.map(go,[('GAUCHE','DROITE'),('DROITE','HAUT'),('GAUCHE','HAUT')],chunksize=1)
    O=[]
    for ab,(a,c,x) in T: print(ab,[round(float(z),2) for z in a],'->',[round(float(z),2) for z in c],'(cout, poignet, vitesse, contact)'); O.append([list(ab),{k:round(float(v),3) for k,v in zip(Q,x)}])
    json.dump(O,open('axes9.json','w'))
