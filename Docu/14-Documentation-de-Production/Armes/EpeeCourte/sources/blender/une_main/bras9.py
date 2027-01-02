import ctypes as Ct, numpy as np, json, sys
from coups9 import *
Lb=Ct.CDLL('/home/claude/ep2/bras.so'); Dp=Ct.POINTER(Ct.c_double)
class PP(Ct.Structure): _fields_=[('N',Ct.c_int),('nt',Ct.c_int),('nb',Ct.c_int),('dt',Ct.c_double),('T',Dp),('nk',Ct.c_int*5),('kt',Dp*5),('ky',Dp*5),('chest',Dp),('sh',Dp),('boxm',Dp),('boxh',Dp),('t0',Ct.c_double),('t1',Ct.c_double),('tc',Ct.c_double),('GI',Ct.c_double*9),('lim',Dp),('wbord',Ct.c_double),('cy',Ct.c_double),('cx',Ct.c_double),('e0',Ct.c_double),('e1',Ct.c_double),('ey',Ct.c_double),('vm',Ct.c_double)]
Lb.cherche.restype=Ct.c_double; Lb.evalue.restype=Ct.c_double; Lb.cherche.argtypes=[Ct.POINTER(PP),Dp,Ct.c_int,Ct.c_ulonglong,Dp]; Lb.evalue.argtypes=[Ct.POINTER(PP),Dp,Dp]
KB=['Head','UT','LT','RUL','LUL','RLL','LLL','LUA','LLA','LH']; a_=lambda x:np.ascontiguousarray(np.array(x,float)); ptr=lambda a:a.ctypes.data_as(Dp)
LIM=a_([-2.5,2.5,-2.5,2.5,0,52,-400,400,-.16,.16,-.16,.16,-.16,.16,-14,14,-14,14])
class Prob:
    def __init__(s,c,T,t0,t1,tc,dt=1/60,wbord=28):
        s.c=c; s.T=a_(T); N=int(round(c.dur/dt))+1; g0,g1=c.g0,c.g1; p=PP(); p.N=N; p.nt=len(T); p.nb=len(KB); p.dt=dt; p.T=ptr(s.T); s.keep=[]
        for i,k in enumerate(('px','py','pz','psi','th')):
            t=a_([q[0] for q in c.p[k]]); y=a_([q[1] for q in c.p[k]]); s.keep+=[t,y]; p.nk[i]=len(t); p.kt[i]=ptr(t); p.ky[i]=ptr(y)
        ch=[];sh=[];bm=[]
        for i in range(N):
            v=c.v(i*dt); M_=rot(v['ca'],v['cb'],v['cc']); r=T_(v)@M_; ch+=[M_[a][b] for a in range(3) for b in range(3)]; q=(r@Matrix.Translation((.8125,1.3125,0))).translation; sh+=list(q); F=fkea(pose(v))
            for k in KB: m=F[k]; bm+=[m[a][b] for a in range(3) for b in range(3)]+list(m.translation)
        s.ch,s.sh,s.bm,s.bh=a_(ch),a_(sh),a_(bm),a_([[BOX[k][j]/2 for j in range(3)] for k in KB]); p.chest,p.sh,p.boxm,p.boxh=ptr(s.ch),ptr(s.sh),ptr(s.bm),ptr(s.bh); p.t0,p.t1,p.tc=t0,t1,tc; p.wbord=wbord
        for i in range(9): p.GI[i]=GI[i//3][i%3]
        s.lim=LIM.copy(); p.cy,p.cx=dict(DROITE=(.55,.55),GAUCHE=(.12,.6),HAUT=(.05,.40)).get(c.nom,(.2,.6)); 
        p.e0,p.e1,p.ey=(.25,.36,.0) if c.nom=='DROITE' else (9.,9.,0.); p.vm=24. if c.nom=='DROITE' else 0.
        if c.nom=='HAUT': s.lim[14:16]=(-5,5)
        p.lim=ptr(s.lim); s.p=p; s.g0,s.g1=g0,g1
    def depart(s,ro=None,X=None):
        x=np.zeros((9,len(s.T)))
        for i,k in enumerate(('cr','ce','pr','ro')):
            for j,t in enumerate(s.T): x[i,j]=float(s.c.f[k](t))
        if ro is not None: x[3,1:-1]=ro
        return x
    def cherche(s,x,it,seed):
        x=np.ascontiguousarray(x.copy()); d=np.zeros(3); c=Lb.cherche(Ct.byref(s.p),ptr(x),it,seed,ptr(d)); return c,x,d
    def dico(s,x):
        o={}
        for i,k in enumerate(('cr','ce','pr','ro')): o[k]=[[float(t),round(float(v),3)] for t,v in zip(s.T[1:],x[i,1:])]
        for i,k in enumerate(('dx','dy','dz','dpsi','dth')): o[k]=[[float(t),round(float(v),3)] for t,v in zip(s.T,x[4+i])]
        return o
def T_(v): return Matrix.Translation((v['bx'],v['by'],v['bz']))
def travail(a):
    nom,seed,it=a; c=coup(nom,{}); S=Prob(c,[0,.05,.12,.20,.29,.36,.41,.45,.49,.53,.58,.65,.76,.92],.385,.515,CONTACT[nom]); r=np.random.default_rng(seed); best=None
    x=S.depart(None if seed%4==0 else float(r.uniform(-200,150))); x[2,1:-1]=r.uniform(0,60); x[3,-1]=S.g1['ro']+360*round((x[3,-2]-S.g1['ro'])/360) if seed%4 else x[3,-1]
    x[0,1:-1]=r.uniform(-1,1); x[1,1:-1]=r.uniform(-1,1); return (nom,seed)+S.cherche(x,it,seed+1)+(S.dico,) if False else (nom,seed,*(lambda R:(R[0],R[1],R[2]))(S.cherche(x,it,seed+1)))
if __name__=='__main__':
    from multiprocessing import Pool; import time
    it=int(sys.argv[1]); ns=int(sys.argv[2]); noms=sys.argv[3:] or list(CLES); t=time.time()
    with Pool(2) as P: R=P.map(travail,[(n,s,it) for n in noms for s in range(ns)],chunksize=1)
    A=json.load(open(F7)) if os.path.exists(F7) else {}
    for n in noms:
        L=sorted([r for r in R if r[0]==n],key=lambda r:r[2]+.08*max(0,r[4][1]-12)); print(n,[(r[1],round(r[2],2),[round(float(z),2) for z in r[4]]) for r in L[:5]]); S=Prob(coup(n,{}),[0,.05,.12,.20,.29,.36,.41,.45,.49,.53,.58,.65,.76,.92],.385,.515,CONTACT[n]); A[n]=S.dico(L[0][3])
    json.dump(A,open(F7,'w')); print(round(time.time()-t))
