import bcl
from bcl_coups import *
import axes10 as X
R={tuple(a):b for a,b in json.load(open('rendu10.json'))}; A=json.load(open('bcl_coups.json'))
def droit(B):   # le bouclier reste debout : sa face ne se couche pas en route
    n=B['H'][:,1,0]; l=np.linspace(n[0],n[-1],len(n)); return 6*np.sum(np.maximum(0,np.abs(n-l)-.08))
OUT={}; TC=.68
ts=np.arange(23)/60; w=np.array([X.cloche(t) for t in ts]); lim=np.array([.7,.7,.7,60,60,20])
def un(ab):
    a,b=ab; v,d=X.etat(X.L[a],TC); f0=X.seg_((v,d,X.Z0),b,R[ab]); S=scene([f0(t) for t in ts])
    T,K=A[a]; pv=pch(np.array(T),np.array(K,float))(np.array([TC-.002,TC,TC+.002])); x0=pv[1]; v0=(pv[2]-pv[0])/.004; B_=np.array(GB[b],float)
    base=np.array([[X.quint(x0[i],v0[i],0,B_[i],X.TG,t) for i in range(6)] for t in ts])
    f=lambda x:(lambda q:(cout(S,q,None,True),q))(base+x*w[:,None])
    def tot(x): (c,D,B,_),q=f(x); return float(c.sum()*.4)+acc(B,q)+droit(B)+.15*np.abs(x/np.array([.2,.2,.2,20,20,8])).sum()
    rng=np.random.default_rng(1); x=np.zeros(6); best=b0=tot(x)
    for i in range(2500):
        y=np.clip(x+rng.normal(size=6)*np.array([.2,.2,.2,18,18,6])*(rng.random(6)<.5)*(1 if i<1200 else .25),-lim,lim); z=tot(y)
        if z<best: best,x=z,y
    (c,D,B,_),q=f(x); print(ab,'vertical',np.round(B['H'][::3,1,0],2).tolist()); return ab,round(b0,1),round(best,1),np.round(x,2).tolist(),{k:(round(float(v.max()),2),round(float(ts[int(v.argmax())]),2)) for k,v in D.items() if v.max()>.03}
if __name__=='__main__':
    with Pool(2) as P:
        for ab,b0,b,x,d in P.imap_unordered(un,list(R),chunksize=1): print(ab,b0,b,x,d,flush=True); OUT['RENDU_'+'_'.join(ab)]=x
    json.dump(OUT,open('bcl_rendu10.json','w'))
