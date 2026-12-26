import bcl
from bcl_coups import *
for g,tgt in(('GAUCHE',(-1.12,.30,-1.0,30,2)),('DROITE',(-.35,1.0,-1.15,6,4)),('HAUT',(-.38,1.0,-1.12,6,4))):
    V=[G[g]]*12
    for n,R in rel_cc.R.items():
        if n in('Pied','Epaule'): continue
        for i in range(int(R.dur*24)+1):
            v=dict(G[g]); 
            for k,f in R.f.items(): v[k]+=float(f(min(i/24,R.dur)))
            V.append(v)
    S=scene(V); N=len(V); ref=cible([tgt]*N); rng=np.random.default_rng(1); q=np.array(GB[g],float); f=lambda q:float(cout(S,np.repeat(q[None],N,0),ref).sum()); best=f(q); b0=best
    for i in range(3000):
        w=q+rng.normal(size=6)*np.array([.15,.15,.15,14,14,5])*(rng.random(6)<.5)*(1 if i<1300 else .25); x=f(w)
        if x<best: best,q=x,w
    c,D,B,n=cout(S,np.repeat(q[None],N,0),ref,True); GB[g]=[round(float(x),2 if i<3 else 1) for i,x in enumerate(q)]; print(g,round(b0,1),round(best,1),GB[g],'face',np.round(n[0],2),{a:round(float(x.max()),2) for a,x in D.items() if x.max()>.02})
json.dump(GB,open('bcl_gardes.json','w'))
