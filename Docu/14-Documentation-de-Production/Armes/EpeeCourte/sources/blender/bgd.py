import sys; sys.argv=['x']
import bcl_liens as B, numpy as np, json
from multiprocessing import Pool
def une(a):
    ab,sd=a; a_,b=ab; ps=(.56,.59,.62,.66,.70,.80); XS=[B.cas(a_,b,p) for p in ps]; z=np.zeros(6); L=np.array([1.,1.,1.1,80,70,25])
    def f(bo): return sum(B.ev(X,B.bu(a_,b,bo,p,6)) for X,p in zip(XS,ps))+.03*np.abs(bo/np.array([.2,.2,.2,20,20,8])).sum()
    rng=np.random.default_rng(sd); bo=z if sd%2 else np.array(json.load(open('bcl_bosses.json')).get(a_+'_'+b,z),float); best=f(bo)
    for i in range(2200):
        w=np.clip(bo+rng.normal(size=6)*np.array([.25,.25,.25,22,22,8])*(1 if i<1300 else .25)*(rng.random(6)<.5),-L,L); x=f(w)
        if x<best: best,bo=x,w
    return ab,round(best,1),np.round(bo,2).tolist(),[B.ev(X,B.bu(a_,b,bo,p,6),True)[1] for X,p in zip(XS,ps)]
if __name__=='__main__':
    o=json.load(open('bcl_bosses.json'))
    for ab in(('GAUCHE','DROITE'),('DROITE','DROITE')):
        with Pool(2) as P: R=P.map(une,[(ab,s) for s in range(4)],chunksize=1)
        for r in R: print(r)
        r=min(R,key=lambda r:r[1]); o['_'.join(ab)]=r[2]
    json.dump(o,open('bcl_bosses.json','w'))
