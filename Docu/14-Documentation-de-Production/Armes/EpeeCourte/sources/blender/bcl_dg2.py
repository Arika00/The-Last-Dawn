import bcl_liens as B, numpy as np, json
from multiprocessing import Pool
def go(a):
    ab,g=a; ps=(.56,.60,.64,.70); XS=[B.cas(*ab,p) for p in ps]; f=lambda bo:sum(B.ev(X,B.bu(*ab,bo,p,4)) for X,p in zip(XS,ps)); r=np.random.default_rng(g); o=json.load(open('bcl_bosses_v2.json')).get('_'.join(ab),[0]*6); bo=np.array(o if g%2 else [0]*6,float); best=f(bo); m=np.array([1.,1,1,75,75,30])
    for i in range(1800):
        w=np.clip(bo+r.normal(size=6)*np.array([.2,.2,.2,18,18,8])*(1 if i%600<380 else .3)*(r.random(6)<.5),-m,m); x=f(w)+.03*np.abs(w/np.array([.2,.2,.2,20,20,8])).sum()
        if x<best: best,bo=x,w
    return ab,round(float(best),2),np.round(bo,2).tolist(),[B.ev(X,B.bu(*ab,bo,p,4),True)[1] for X,p in zip(XS,ps)]
if __name__=='__main__':
    with Pool(2) as P: R=P.map(go,[(ab,g) for ab in(('DROITE','GAUCHE'),('DROITE','IMPARABLE')) for g in(1,2,3,4)],chunksize=1)
    b=json.load(open('bcl_bosses.json'))
    for r in R: print(r)
    for ab in(('DROITE','GAUCHE'),('DROITE','IMPARABLE')): b['_'.join(ab)]=min((r for r in R if r[0]==ab),key=lambda r:r[1]+5*sum(map(len,r[3])))[2]
    json.dump(b,open('bcl_bosses.json','w'))
