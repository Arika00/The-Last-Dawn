from bcl_liens import *
a,b='DROITE','GAUCHE'; ps=(.56,.58,.62,.66,.70); XS=[cas(a,b,p) for p in ps]; W=(1.5,1.2,1,.6,.4)
def f(bo): return sum(w*ev(X,bu(a,b,bo,p,5)) for X,p,w in zip(XS,ps,W))
B=[]
for seed in range(5):
    rng=np.random.default_rng(seed); best,bo=1e9,None
    for i in range(1500):
        w=(rng.normal(size=6)*np.array([.6,.6,.6,45,45,10]) if i<350 else bo+rng.normal(size=6)*np.array([.18,.18,.18,16,16,6])*(1 if i<900 else .25)*(rng.random(6)<.5)); L_=np.array([1.1,1.1,1.1,90,75,22]); w=np.clip(w,-L_,L_); x=f(w)
        if x<best: best,bo=x,w
    B.append((best,bo.tolist())); print(round(best,1),np.round(bo,2),[ev(X,bu(a,b,bo,p,5),True)[1] for X,p in zip(XS,ps)],flush=True)
best=min(B); d=json.load(open('bcl_bosses.json')); d['DROITE_GAUCHE']=[round(x,2) for x in best[1]]; json.dump(d,open('bcl_bosses.json','w'))
