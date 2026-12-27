# bras gauche dans les liens : détour propre (gx, gy, gz, cl, ci) quand il doit repasser de l'arrière vers l'avant
import sys,json; sys.argv=['x']
from trans8 import *
import gauche9 as GG
from gauche9 import cout as cg
Q5=('gx','gy','gz','cl','ci'); E5=np.array([.3,.3,.35,.5,.5])
def prob(k):
    out=[]
    for c in cas(*k):
        E,F,T_,ral,k0,k1=c[:6]; E=(E[0],{q:x/ral for q,x in E[1].items()}); F=(dict(F[0]),{q:x/ral for q,x in F[1].items()}); x0,x1=BOSSE.get(k,{}),BOSSE.get(('TARD_'+k[0],k[1]),{})
        f=passage(E,F,T_,{q:x0.get(q,0)*k0+x1.get(q,0)*k1 for q in V9}); n=max(6,int(round(T_*60))); V=[f(j*T_/n) for j in range(n+1)]
        class C: dur=n/60; v=staticmethod(lambda t,V=V:V[min(n,int(round(t*60)))])
        C.v=staticmethod(lambda t,V=V,n=n:V[min(n,int(round(t*60)))]); D=GG.prep(C); tr=[np.array([v[q] for v in V]) for q in Q5]; b=np.sin(np.pi*np.arange(n+1)/n)**2; out.append((D,tr,b,k0,k1))
    return out
def go(k):
    P=prob(k); deux=k[0] in D3 and k[1] in L
    def ev(x,det=False):
        r=[cg(D,[t+b*(x[i]*k0+(x[5+i]*k1 if deux else 0)) for i,t in enumerate(tr)],det) for D,tr,b,k0,k1 in P]
        return r if det else sum(r)+.25*np.abs(x/np.tile(E5,2)).sum()
    x=np.zeros(10); c=ev(x); d0=[max(a[i] for a in ev(x,True)) for i in(1,2,3)]; B,X=c,x
    if d0[2]<24 and d0[0]<10: return k,d0,d0,None
    for sd in(0,1):
        rn=np.random.default_rng(sd); x=np.zeros(10); c=ev(x); IT=1500
        for i in range(IT):
            f=1-i/IT; y=x.copy()
            for _ in range(rn.integers(1,4)): j=rn.integers(10 if deux else 5); y[j]+=rn.normal()*E5[j%5]*(.1+f)
            y=np.clip(y,-np.tile([.9,.9,1.2,2,2],2),np.tile([.9,.9,1.2,2,2],2)); d=ev(y)
            if d<c or rn.random()<math.exp((c-d)/(.4*f*f+1e-3)):
                x,c=y,d
                if c<B: B,X=c,x
    return k,d0,[max(a[i] for a in ev(X,True)) for i in(1,2,3)],X
if __name__=='__main__':
    from multiprocessing import Pool; import time; t=time.time()
    with Pool(2) as Po: R=Po.map(go,PAIRES,chunksize=1)
    n=0
    for k,a,b,x in R:
        if x is None: continue
        n+=1; print('_'.join(k),[round(float(z),1) for z in a],'->',[round(float(z),1) for z in b]); BOSSE.setdefault(k,{}).update({q:round(float(v),3) for q,v in zip(Q5,x[:5])})
        if k[0] in D3 and k[1] in L: BOSSE.setdefault(('TARD_'+k[0],k[1]),{}).update({q:round(float(v),3) for q,v in zip(Q5,x[5:])})
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w')); print(n,'liens repris',round(time.time()-t),'s')
