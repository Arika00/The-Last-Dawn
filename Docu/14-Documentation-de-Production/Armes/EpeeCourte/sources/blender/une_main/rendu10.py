# retour du coup vers la garde, confié à la garde (quintique) : à partir de quel instant, et avec quel détour ?
from axes10 import *
def ch_(a,p,b,bo):
    v,d=etat(L[a],p); f=seg_((v,d,Z0),b,bo); return mesure([pose(f(i/60)) for i in range(int(TT*60)+2)])
if __name__=='__main__':
    for a in D3:
        c=L[a]; print(a,'durée',c.dur)
        P=[pose(etat(c,min(.6+i/60,c.dur))[0]) for i in range(int((c.dur-.6)*60)+1)]; print('  geste seul depuis .6',np.round(mesure(P),1))
        for p in(.56,.62,.66,.70,.74,.78):
            print('  ',p,{b[0]:np.round(ch_(a,p,b,{}),1).tolist() for b in D3},flush=True)
    PR_=.68
    def go2(z):
        a,b,sd=z; rn=np.random.default_rng(sd); K=Q+['bx','by','bz']; EE=np.array(list(EC_)+[.05,.05,.05]); f=lambda x:(lambda r:(r[0]+.03*float(np.abs(x/EE).sum()),)+r[1:])(ch_(a,PR_,b,dict(zip(K,x))))
        x=np.zeros(len(K)); c=f(x); b0=c; X,B=x,c; IT=1300
        for i in range(IT):
            h=1-i/IT; y=x.copy()
            for _ in range(rn.integers(1,4)): k=rn.integers(len(K)); y[k]+=rn.normal()*EE[k]*(.08+h)
            y=np.clip(y,-3*EE,3*EE); d=f(y)
            if d[0]<c[0] or rn.random()<math.exp((c[0]-d[0])/(.25*h*h+1e-3)):
                x,c=y,d
                if c[0]<B[0]: X,B=x,c
        return (a,b),b0,B,dict(zip(K,X))
    from multiprocessing import Pool
    O={}
    with Pool(2) as P:
        for ab,b0,c,x in P.imap_unordered(go2,[(a,b,s) for s in range(2) for a in D3 for b in D3],chunksize=1):
            if ab not in O or c[0]<O[ab][0]: O[ab]=(c[0],{k:round(float(v),3) for k,v in x.items()})
            print(ab,np.round(b0,1).tolist(),'->',np.round(c,1).tolist(),flush=True)
    json.dump([[list(k),v[1]] for k,v in O.items()],open('rendu10.json','w'))
