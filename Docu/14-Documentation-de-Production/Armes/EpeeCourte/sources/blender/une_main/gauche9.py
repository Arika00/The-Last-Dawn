# bras gauche des trois coups : petites corrections pour qu'il file sans à-coup ni contact, en gardant son grand geste (devant à l'armement, jeté derrière à la frappe)
import json,sys
from scipy.interpolate import PchipInterpolator as PI
from coups9 import *
K=('gx','gy','gz','cl','ci')
def prep(c,N=None):
    N=int(round(c.dur*60))+1; V=[c.v(i/60) for i in range(N)]; M=np.array([[list(r)[:3] for r in rot(v['ca'],v['cb'],v['cc'])][:3] for v in V]); P=[fkea(pose(v)) for v in V]
    ep=np.array([[list(M_.inverted()@(p['epee']@Vector((0,y,0)))) for y in(0,.6,1.2,1.8,2.4)] for p,M_ in zip(P,[T(v['bx'],v['by'],v['bz'])@rot(v['ca'],v['cb'],v['cc']) for v in V])]); tete=np.array([list((T(v['bx'],v['by'],v['bz'])@rot(v['ca'],v['cb'],v['cc'])).inverted()@p['Head'].translation) for p,v in zip(P,V)])
    lt=np.array([list((T(v['bx'],v['by'],v['bz'])@rot(v['ca'],v['cb'],v['cc'])).inverted()@p['LT'].translation) for p,v in zip(P,V)]); return N,M,ep,tete,lt
def orient_(u):
    ax=np.stack([-u[:,2],0*u[:,0],u[:,0]],1); n=np.linalg.norm(ax,axis=1,keepdims=True); ax=ax/np.maximum(n,1e-9); c=-u[:,1]; s=np.sqrt(np.maximum(0,1-c*c)); X=np.zeros((len(u),3,3)); X[:,0,1],X[:,0,2],X[:,1,0],X[:,1,2],X[:,2,0],X[:,2,1]=-ax[:,2],ax[:,1],ax[:,2],-ax[:,0],-ax[:,1],ax[:,0]
    return np.eye(3)+s[:,None,None]*X+(1-c)[:,None,None]*(X@X)
def angs(A): R=np.swapaxes(A[:-1],1,2)@A[1:]; return np.degrees(np.arccos(np.clip((np.trace(R,axis1=1,axis2=2)-1)/2,-1,1)))
SH=np.array([-.8125,1.3125,0]); L=1.9375*.985
def cout(D,tr,det=False):
    N,M,ep,tete,lt=D; gx,gy,gz,c,i_=tr; h=np.stack([-.74-.5*c+.45*i_,-1+.9*c-.3*i_,.45-.2*c+1.6*i_],1); v=np.stack([gx,gy,gz],1)-SH; d=np.linalg.norm(v,axis=1); s=4*np.maximum(0,d-L).sum()+3*np.maximum(0,.8-d).sum(); dd=np.clip(d,.2,L); u=v/d[:,None]; v=u*dd[:,None]
    p=h-u*(h*u).sum(1)[:,None]; pn=np.linalg.norm(p,axis=1); p/=np.maximum(pn,1e-6)[:,None]; s+=2*np.maximum(0,.35-pn).sum(); a=(.9375**2-1+dd**2)/(2*dd); e=u*a[:,None]+p*np.sqrt(np.maximum(0,.9375**2-a*a))[:,None]; f=v-e
    A=orient_(np.einsum('nij,nj->ni',M,e/np.linalg.norm(e,axis=1)[:,None])); F=orient_(np.einsum('nij,nj->ni',M,f/np.linalg.norm(f,axis=1)[:,None])); LS=np.swapaxes(M,1,2)@A; LE=np.swapaxes(A,1,2)@F; j=0
    for X,lim in((LS,17),(LE,19)):
        w=angs(X); k=np.abs(np.diff(w)); s+=.12*np.maximum(0,w-lim).sum()+.10*np.maximum(0,k-5).sum(); j=max(j,k.max())
    el=SH+e; m=SH+v; cm=0
    for q,r in((el,.24),((el+m)/2,.24),(m,.26)):   # buste, bassin, tête, lame
        for ctr,hx in((np.array([0,.75,0]),(1.0,.78,.52)),(lt,(1.0,.36,.55)),(tete,(.55,.55,.55))):
            if q is el and ctr is not lt and ctr is not tete: continue
            g=np.min(np.array(hx)+r-np.abs(q-ctr),axis=1); s+=6*np.maximum(0,g).sum(); cm=max(cm,g.max())
        for a_,b_ in((0,1),(1,2),(2,3),(3,4)):
            P0,Q=ep[:,a_],ep[:,b_]; w=Q-P0; t=np.clip(((q-P0)*w).sum(1)/(w*w).sum(1),0,1); g=.40-np.linalg.norm(P0+w*t[:,None]-q,axis=1); s+=6*np.maximum(0,g).sum(); cm=max(cm,g.max()+.0)
    return (s,j,cm,angs(LE).max()) if det else s
def go(a):
    n,sd=a; c=coup(n); D=prep(c); N=D[0]; tt=np.arange(N)/60; rn=np.random.default_rng(sd); kt=[np.array([q[0] for q in c.p[k]]) for k in K]; ky=[np.array([q[1] for q in c.p[k]],float) for k in K]
    T_=np.array([.10,.20,.28,.35,.42,.48,.55,.63,.72,.81]); f0=[c.f[k](tt) for k in K]; tk=np.concatenate([[0],T_,[c.dur]]); E=(.16,.16,.16,.35,.35)
    ev=lambda x:[f0[i]+PI(tk,np.concatenate([[0],x[i],[0]]))(tt) for i in range(5)]; W=np.array([.35,.35,.35,.05,.05])[:,None]
    cc_=lambda x:cout(D,ev(x))+(W*np.abs(x)).sum()+.3*(W*np.abs(np.diff(x,axis=1))).sum(); x=np.zeros((5,len(T_))); b=cc_(x); d0=cout(D,ev(x),True); X,B=x,b
    IT=14000
    for i in range(IT):
        fr=1-i/IT; y=x.copy()
        for _ in range(rn.integers(1,4)): k=rn.integers(5); y[k,rn.integers(len(T_))]+=rn.normal()*E[k]*(.1+fr)
        y[:3]=np.clip(y[:3],-.6,.6); y[3:]=np.clip(y[3:],-2,2); q=cc_(y)
        if q<b or rn.random()<math.exp((b-q)/(.25*fr*fr+1e-3)):
            x,b=y,q
            if b<B: X,B=x,b
    z=ev(X); return n,B,d0,cout(D,z,True),{k:[[round(float(t),3),round(float(PI(tt,z[i])(t)),3)] for t in tk[1:-1]] for i,k in enumerate(K)}
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P: R=P.map(go,[(n,s) for n in (sys.argv[1:] or CLES) for s in(1,2)],chunksize=1)
    A=json.load(open(F7))
    for n in (sys.argv[1:] or CLES): r=min((r for r in R if r[0]==n),key=lambda r:r[1]); print(n,round(r[1],2),'avant',[round(float(x),2) for x in r[2]],'après',[round(float(x),2) for x in r[3]]); A[n].update(r[4])
    json.dump(A,open(F7,'w'))
