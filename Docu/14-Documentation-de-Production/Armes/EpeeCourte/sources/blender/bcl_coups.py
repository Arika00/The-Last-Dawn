import bcl
from pass_cc import *
from bcl import *
import json,sys,rel_cc,course_cc
from multiprocessing import Pool
GB=json.load(open('bcl_gardes.json'))
def bash(g):
    R=rel_cc.R['Epaule']; D=G['DROITE']; tk=[.12,.18,.24,.31,.38,.46,.54]; p={}
    for k in PISTES:
        if k in('ro','gx','gy','gz','cl','ci'): continue
        a=[(t,float(D[k]+(R.f[k](t) if k in R.f else 0))) for t in tk]
        if any(abs(x-G[g][k])>1e-6 for _,x in a) or k in R.f:
            if k in('px','py','pz'): add=dict(px=.10,py=-.10,pz=.34)[k]; a=[(t,x+add*min(1,t/.2)*min(1,(.75-t)/.3)) for t,x in a]
            if g!='DROITE' and k in('px','py','pz','th','psi','cr','ce','nc'): a=[x for x in a if x[0]>=.23]   # la main droite a le temps de s'écarter
            if k[0] in 'rl' and k in R.p: a=[(t,D[k]+x) for t,x in R.p[k] if 0<t<.75]
            p[k]=[(0,None)]+a+[(.75,None)]
    return Clip('BASH_'+g,.75,G[g],**p)
C={'DROITE':(droite,[(.18,-.40,1.0,-1.2,4,4),(.30,-.42,.98,-1.22,2,2),(.38,-.6,.95,-1.05,15,0),(.44,-1.0,.8,-.75,40,0),(.50,-1.4,.8,-.35,72,4),(.57,-1.5,.95,-.12,84,8),(.66,-1.45,.85,-.2,76,4),(.80,-.95,.8,-.75,32,0)]),
 'GAUCHE':(gauche,[(.07,-1.32,.18,-.78,40,0),(.16,-1.25,.35,-.7,50,0),(.30,-1.42,.12,-.55,60,-4),(.40,-1.38,.2,-.58,56,-2),(.48,-1.25,.35,-.65,45,0),(.56,-1.15,.5,-.75,36,0),(.64,-1.1,.55,-.8,30,0),(.76,-1.05,.5,-.9,32,0)]),
 'HAUT':(haut,[(.18,-.45,1.0,-1.1,8,2),(.30,-.5,1.0,-1.05,10,0),(.40,-.8,.85,-.85,28,0),(.48,-1.15,.6,-.55,50,-4),(.60,-1.2,.5,-.45,55,-6),(.76,-.8,.85,-.85,22,0)]),
 'ESTOC':(milieu,[(.18,-.5,1.0,-1.2,6,2),(.32,-.6,1.0,-1.2,10,0),(.42,-1.05,.8,-.7,40,0),(.48,-1.3,.6,-.4,65,-4),(.58,-1.3,.6,-.4,65,-4),(.76,-.9,.85,-.85,25,0)]),
 'IMPARABLE':(imparable,[(.30,-.45,1.05,-1.2,4,4),(.62,-.5,1.05,-1.2,4,2),(.76,-.75,.9,-.95,20,0),(.86,-1.2,.6,-.5,55,-4),(1.02,-1.3,.5,-.35,65,-6),(1.24,-.8,.85,-.85,22,0)]),
 'SAUT':(saut,[(.15,-.9,.5,-.8,30,0),(.30,-.55,1.0,-1.05,10,0),(.42,-.55,1.0,-1.05,10,0),(.54,-1.0,.65,-.7,40,0),(.66,-1.2,.5,-.45,55,-4),(.84,-1.1,.3,-.55,50,-4)]),
 'DOS':(dos,[(.20,-.8,.7,-.95,20,0),(.36,-.6,.9,-1.05,10,0),(.46,-.8,.85,-.9,25,0),(.56,-1.2,.6,-.5,55,-4),(.70,-1.35,.5,-.35,70,-5),(.94,-1.15,.25,-.55,52,-4)])}
for g in('DROITE','GAUCHE','HAUT'): C['BASH_'+g]=(lambda g=g:bash(g),[(.12,-.55,.85,-.62,12,0),(.23,-.45,1.0,-1.05,2,0),(.31,-.35,1.05,-1.72,-2,2),(.38,-.35,1.05,-1.72,-2,2),(.54,-.45,1.0,-1.3,8,3)]+([(.65,-.95,.55,-1.05,24,2)] if g=='GAUCHE' else []))
def pch(T,K):
    f=[piste(list(zip(T,K[:,j]))) for j in range(6)]; return lambda t:np.stack([np.array([float(x(a)) for a in t]) for x in f],1)
from scipy.interpolate import PchipInterpolator
def rapide(T,K,t): return PchipInterpolator(T,K,axis=0)(t)
def acc(B,q):
    m=B['main']; n=-B['H'][:,:,0]; c=0
    a=np.linalg.norm(m[2:]-2*m[1:-1]+m[:-2],axis=1); c+=10*np.sum(np.maximum(0,a-.05))
    a=np.linalg.norm(n[2:]-2*n[1:-1]+n[:-2],axis=1); c+=5*np.sum(np.maximum(0,a-.06))
    for M in('A','F','H'):
        X=B[M]; tr=np.einsum('nij,nij->n',X[1:],X[:-1]); w=np.degrees(np.arccos(np.clip((tr-1)/2,-1,1))); c+=.03*np.sum(np.maximum(0,w-13))+.05*np.sum(np.maximum(0,np.abs(np.diff(w))-4))
    return c
def faire(nom):
    f,k=C[nom]; c=f(); g0=[a for a,v in G.items() if v is c.g0][0]; q0=np.array(GB[g0],float); n=int(round(c.dur*60)); ts=np.minimum(np.arange(n+1)/60,c.dur); V=[c.v(t) for t in ts]; S=scene(V); rng=np.random.default_rng(int(os.environ.get('GRAINE','5')))
    T=np.array([0]+[x[0] for x in k]+[c.dur]); K=[q0]; q=q0
    for x in k:
        S1=scene([c.v(x[0])]); q,b=statique(S1,cible([x[1:]]),q,rng,N=1500,tours=6,lien=.12); K.append(q)
    K=np.array(K+[q0]); tx=np.array([x[1:4] for x in k]); des=[(0,)+tuple(DEB(g0))]+k+[(c.dur,)+tuple(DEB(g0))]; Td=np.array([d[0] for d in des]); dd=PchipInterpolator(Td,np.array([d[1:] for d in des],float),axis=0)(ts); ref=cible([tuple(x) for x in dd]); ref={'p':ref['p'],'n':ref['n']}
    def tot(K): q=rapide(T,K,ts); c_,_,B,_=cout(S,q,ref,True); return float(np.sum(c_)*.35+acc(B,q))
    best=tot(K); b0=best; ec=np.array([.12,.12,.12,14,14,6.]); it=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 2600
    for i in range(it):
        s=(1 if i<it*.35 else .5 if i<it*.7 else .2); K2=K.copy(); j=rng.integers(1,len(T)-1); m=rng.random(6)<.45; K2[j]+=rng.normal(size=6)*ec*s*m
        if rng.random()<.3 and j+1<len(T)-1: K2[j+1]+=(K2[j]-K[j])*.7
        x=tot(K2)
        if x<best: best,K=x,K2
    q=rapide(T,K,ts); c_,D,B,_=cout(S,q,ref,True); cont={a:(round(float(x.max()),2),round(float(ts[int(x.argmax())]),2)) for a,x in D.items() if x.max()>.045}
    return nom,round(b0,1),round(best,1),cont,'poignet %.0f/%.0f'%(np.abs(q[:,4]).max(),np.abs(q[:,5]).max()),[round(float(t),3) for t in T],np.round(K,3).tolist()
CG={'DROITE':(-.35,1.00,-1.15,6,4),'HAUT':(-.38,1.0,-1.12,6,4),'GAUCHE':(-1.12,.30,-1.0,30,2),'REPOS':(-1.05,.10,-.62,52,-4)}
def DEB(g): return CG[g]
if __name__=='__main__':
    noms=[x for x in sys.argv[1:] if not x.isdigit()] or list(C)
    with Pool(2) as p:
        R={}
        for r in p.imap_unordered(faire,noms,chunksize=1): print(r[:5],flush=True); R[r[0]]=r[5:]
    try: A=json.load(open('bcl_coups.json'))
    except Exception: A={}
    A.update(R); json.dump(A,open('bcl_coups.json','w'))
