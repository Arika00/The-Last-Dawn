import bcl
from bcl_coups import *
import axes10 as A
B0={tuple(a):b for a,b in json.load(open('axes10.json'))}
def droit(B):   # le bouclier reste debout : sa face ne se couche pas en route
    n=B['H'][:,1,0]; l=np.linspace(n[0],n[-1],len(n)); return 6*np.sum(np.maximum(0,np.abs(n-l)-.08))
OUT={}
ts=np.arange(23)/60; 
s=np.array([min(t/A.TG,1) for t in ts]); s=s**3*(10-15*s+6*s*s); w=np.array([A.cloche(t) for t in ts])
def un(ab):
    a,b=ab; f0=A.seg_((G[a],A.Z0,A.Z0),b,B0[ab]); S=scene([f0(t) for t in ts]); A_,B_=np.array(GB[a],float),np.array(GB[b],float)
    f=lambda x:(lambda q:(cout(S,q,None,True),q))(A_+(B_-A_)*s[:,None]+x*w[:,None])
    def tot(x): (c,D,B,_),q=f(x); return float(c.sum()*.4)+acc(B,q)+droit(B)+.15*np.abs(x/np.array([.2,.2,.2,20,20,8])).sum()
    rng=np.random.default_rng(1); x=np.zeros(6); best=b0=tot(x)
    for i in range(2500):
        y=x+rng.normal(size=6)*np.array([.2,.2,.2,18,18,6])*(rng.random(6)<.5)*(1 if i<1200 else .25); y=np.clip(y,-np.array([.7,.7,.7,60,60,20]),np.array([.7,.7,.7,60,60,20])); z=tot(y)
        if z<best: best,x=z,y
    (c,D,B,_),q=f(x); print(ab,'vertical',np.round(B['H'][::3,1,0],2).tolist()); return ab,round(b0,1),round(best,1),np.round(x,2).tolist(),{k:(round(float(v.max()),2),round(float(ts[int(v.argmax())]),2)) for k,v in D.items() if v.max()>.03}
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P:
        for ab,b0,b,x,d in P.imap_unordered(un,list(B0),chunksize=1): print(ab,b0,b,x,d,flush=True); OUT['_'.join(ab)]=x
    json.dump(OUT,open('bcl_axes10.json','w'))
