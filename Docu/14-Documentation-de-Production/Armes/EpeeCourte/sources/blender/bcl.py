# Épée + bouclier : bras gauche qui porte le bouclier, ajouté aux gestes de l'épée courte (le reste du corps ne change pas).
# Pistes : ux,uy,uz = poignet gauche (relatif au bassin), us = bascule du coude autour de l'axe épaule-poignet, ut = pronation, uw = inclinaison du poignet.
from cc import *
import cc
U=['ux','uy','uz','us','ut','uw']
RAY,EP,DX=1.1,.09,-.325
import os
MARGE=float(os.environ.get('MARGE','.05'))
def nm(M): return np.array(M)
def rx(k,a):   # rotation autour de l'axe k (n,3) d'un angle a (n)
    c,s=np.cos(a)[:,None],np.sin(a)[:,None]
    return lambda v: v*c+np.cross(k,v)*s+k*(np.sum(k*v,1)[:,None])*(1-c)
def un(v): return v/np.maximum(np.linalg.norm(v,axis=1),1e-9)[:,None]
def base(u,X): Y=-u; Z=np.cross(X,Y); return np.stack([X,Y,Z],2)
def bras(S,q):   # S : scène (n images), q (n,6) ; repères monde du haut du bras, avant-bras, main
    sh=S['sh']; but=S['bas']+q[:,:3]; vv=but-sh; D0=np.linalg.norm(vv,axis=1); D=np.clip(D0,.35,LMAX); u=vv/D0[:,None]; vv=u*D[:,None]
    h=S['h0']; h=rx(u,np.radians(q[:,3]))(un(h-u*np.sum(h*u,1)[:,None])); x=(.9375**2-1+D*D)/(2*D)
    e=u*x[:,None]+h*np.sqrt(np.maximum(0,.9375**2-x*x))[:,None]; f=vv-e; eu,fu=un(e),un(f); X=un(np.cross(eu,fu)); A,F=base(eu,X),base(fu,X)
    a,b=np.radians(q[:,4]),np.radians(q[:,5]); ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); z=np.zeros_like(ca)
    W=np.stack([np.stack([ca*cb,-ca*sb,sa],1),np.stack([sb,cb,z],1),np.stack([-sa*cb,sa*sb,ca],1)],1); H=F@W
    return dict(sh=sh,A=A,F=F,H=H,coude=sh+e,poi=sh+vv,main=sh+vv-.1875*H[:,:,1],D0=D0)
an=np.radians(np.arange(0,360,22.5)); DISQ=np.array([[DX+o,r*math.cos(t),r*math.sin(t)] for o in(-.05,.05) for r,ts in((1.08,an),(.6,an[::2])) for t in ts]+[[DX-.2,0,0]])
CORPS=['Head','UT','LT','RUA','RLA','RH','RUL','LUL','RLL','LLL','RF','LF']
def scene(V):   # tout ce qui ne dépend pas du bras gauche
    P=[fkea(pose(v)) for v in V]; n=len(V); ch=np.array([nm(rot(v['ca'],v['cb'],v['cc']))[:3,:3] for v in V]); b=np.array([[v['bx'],v['by'],v['bz']] for v in V])
    S=dict(n=n,sh=b+ch@np.array([-.8125,1.3125,0]),bas=b,h0=ch@np.array([-.74,-1,.45]),ch=ch,P=P)
    for k in CORPS: M=np.array([nm(p[k]) for p in P]); S[k]=(M[:,:3,:3],M[:,:3,3])
    ep=np.array([nm(p['epee']) for p in P]); pts=np.array([[dx,y,0] for y in np.arange(.5,2.6,.15) for dx in(-.1,.1)]+[[dx,.38,0] for dx in(-.46,-.25,.25,.46)]+[[0,-.4,0]]); S['lame']=np.einsum('nij,kj->nki',ep[:,:3,:3],pts)+ep[:,None,:3,3]
    r=[]
    for k in('RUA','RLA','RH'): R,t=S[k]; d=BOX[k]; pt=np.array([[x*d[0]*.45,y*d[1]*.48,z*d[2]*.45] for x in(-1,1) for y in(-1,-.3,.3,1) for z in(-1,1)]); r.append(np.einsum('nij,kj->nki',R,pt)+t[:,None])
    S['bd']=np.concatenate(r,1); return S
def pen(S,k,p,m=0):   # enfoncement de p (n,k,3) dans la boîte k
    R,t=S[k]; q=np.einsum('nji,nkj->nki',R,p-t[:,None]); return np.min(np.array(BOX[k])/2+m-np.abs(q),2)
def cout(S,q,ref=None,detail=False):
    B=bras(S,q); H,m=B['H'],B['main']; dq=np.einsum('nij,kj->nki',H,DISQ)+m[:,None]; C={}
    for k in CORPS: C['B:'+k]=np.max(pen(S,k,dq,.03),1)
    def dans(p,e): z=np.einsum('nji,nkj->nki',H,p-m[:,None]); return np.max(np.minimum(EP+e-np.abs(z[:,:,0]-DX),RAY+.05-np.hypot(z[:,:,1],z[:,:,2])),1)
    C['lame/B']=dans(S['lame'],MARGE); C['brasD/B']=dans(S['bd'],.03)
    fa=np.stack([B['coude'],B['coude']*.6+B['poi']*.4,B['poi'],m],1); la=.17*np.array([[1,0,1],[1,0,-1],[-1,0,1],[-1,0,-1]]); ap=np.concatenate([fa[:,i:i+1]+np.einsum('nij,kj->nki',B['F'],la) for i in range(4)],1)
    for k in('UT','LT','Head','LUL','RH','RLA'): C['brasG/'+k]=np.max(pen(S,k,ap,.02),1)
    # le haut du bras dans le bouclier
    ha=np.stack([B['sh']*(1-t)+B['coude']*t for t in(.35,.7,1.)],1); C['epG/B']=dans(np.concatenate([ha+B['A'][:,None,:,0]*.15,ha-B['A'][:,None,:,0]*.15],1),.0)
    c=sum(10*np.maximum(0,x)+(x>0)*.05 for x in C.values()); c=c+3*np.maximum(0,B['D0']-LMAX)+3*np.maximum(0,.75-B['D0'])+.03*np.maximum(0,np.abs(q[:,4])-60)+.05*np.maximum(0,np.abs(q[:,5])-22)+.004*np.abs(q[:,5])+.002*np.abs(q[:,4])
    c=c+.02*np.maximum(0,np.abs(q[:,3]-20)-60)+5*np.maximum(0,-2.85-dq[:,:,1].min(1))
    n=-H[:,:,0]
    if ref is not None: c=c+1.2*(1-np.sum(n*ref['n'],1))+.9*np.linalg.norm(m-S['bas']-ref['p'],axis=1)
    return (c,C,B,n) if detail else c
def dirn(y,p): y,p=math.radians(y),math.radians(p); return np.array([-math.sin(y)*math.cos(p),math.sin(p),-math.cos(y)*math.cos(p)])   # lacet + = vers la gauche
def cible(l): return dict(p=np.array([x[:3] for x in l],float),n=np.array([dirn(x[3],x[4]) for x in l]))
def rep(S,k): # une scène répétée k fois
    return {a:(x*k if a=='n' else x if a=='P' else tuple(np.repeat(y,k,0) for y in x) if isinstance(x,tuple) else np.repeat(x,k,0)) for a,x in S.items()}
def une(S,i): return {a:(1 if a=='n' else [x[i]] if a=='P' else tuple(y[i:i+1] for y in x) if isinstance(x,tuple) else x[i:i+1]) for a,x in S.items()}
def statique(S1,ref,q0=None,rng=np.random.default_rng(1),N=3000,tours=7,lien=0.):
    S=rep(S1,N); r=dict(p=np.repeat(ref['p'],N,0),n=np.repeat(ref['n'],N,0)); best=None; ec=np.array([.35,.35,.35,40,35,14.])
    c0=np.array(list(ref['p'][0])+[10,0,0.]) if q0 is None else np.array(q0,float); mu=c0.copy()
    for t in range(tours):
        q=mu+rng.normal(size=(N,6))*ec*(.62**t); q[0]=mu; c=cout(S,q,r)
        if lien and q0 is not None: c=c+lien*np.sum(((q-c0)/np.array([.3,.3,.3,30,30,12]))**2,1)
        i=int(np.argmin(c)); mu=q[i]; best=c[i]
    return mu,best
def M4(R,t): m=Matrix.Identity(4); m=Matrix([[*map(float,R[i]),float(t[i])] for i in range(3)]+[[0,0,0,1]]); return m
def pieces(V,Q,S=None):   # toutes les pièces, bras gauche au bouclier compris
    S=S or scene(V); B=bras(S,np.array(Q,float)); out=[]
    for i,p in enumerate(S['P']):
        p=dict(p); A,F,H=B['A'][i],B['F'][i],B['H'][i]; p['LUA']=M4(A,B['sh'][i]+A@np.array([0,-.375,0])); p['LLA']=M4(F,B['coude'][i]+F@np.array([0,-.5,0])); p['LH']=M4(H,B['main'][i]); p['bcl']=p['LH']; out.append(p)
    return out
