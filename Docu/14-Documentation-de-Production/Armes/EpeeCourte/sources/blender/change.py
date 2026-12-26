# la suite change en plein passage : quel détour garder ?
from pli4 import *
FA=lambda a:FINC.get(a,CH)
def der(f,x,T): a,b=max(x-.002,0),min(x+.002,T); v0,v1=f(a),f(b); return f(x),{k:(v1[k]-v0[k])/(b-a) for k in v0}
def boss(a,b,p):
    if a in D3 and p is not None: k=max(0,min(1,(.72-p)/.1)); x,y=BOSSE.get((a,b),{}),BOSSE.get(('TARD_'+a,b),{}); return {q:x.get(q,0)*k+y.get(q,0)*(1-k) for q in{*x,*y}}
    if a in D3: return BOSSE.get(('TARD_'+a,b),{})
    return BOSSE.get((a,b),{})
K=[]
for a in('DROITE','GAUCHE','HAUT','ESTOC','E','IMPARABLE'):
    for p in((.58,.74) if a in D3 else (.62,.8) if a=='ESTOC' else (.96,1.1) if a=='E' else (1.12,1.3)):
        D=('DROITE','GAUCHE','HAUT','ESTOC','E','IMPARABLE') if a in D3 else D3
        for b in D:
            for u in(.2,.45,.7):
                for d in D:
                    if d!=b: K.append((a,p,b,u,d))
def ev(k):
    a,p,b,u,d=k; T=max(FA(a)-p,0)+IN[b]; f=passage(etat(L[a],p),etat(L[b],IN[b]),T,boss(a,b,p)); E=der(f,u*T,T); T2=max(FA(a)-p-u*T,0)+IN[d]; B=boss(a,d,None); r=[]
    for s in(0,.35,.7,1): g=passage(({**E[0]},E[1]),etat(L[d],IN[d]),T2,{q:x*s for q,x in B.items()}); n=int(round(T2*60)); r.append(cout([g(j*T2/n) for j in range(n+1)]))
    return r
if __name__=='__main__':
    random.seed(1); K=random.sample(K,min(len(K),420))
    with Pool(2) as P: R=np.array(P.map(ev,K,chunksize=4))
    print(len(K),'moy',R.mean(0).round(2),'>3',(R>3).sum(0),'>8',(R>8).sum(0),'min moy',R.min(1).mean().round(2),(R.min(1)>3).sum())
    for i in np.argsort(-R[:,3])[:12]: print(K[i],R[i].round(1))
def ev2(k):
    a,p,b,u,d=k; T=max(FA(a)-p,0)+IN[b]; f=passage(etat(L[a],p),etat(L[b],IN[b]),T,boss(a,b,p)); E=der(f,u*T,T); T2=max(FA(a)-p-u*T,0)+IN[d]; B=boss(a,d,p+u*T)
    g=passage(({**E[0]},E[1]),etat(L[d],IN[d]),T2,B); n=int(round(T2*60)); V=[g(j*T2/n) for j in range(n+1)]; return cout(V),max(pli(V))
if __name__=='__main__':
    with Pool(2) as P: Q=np.array(P.map(ev2,K,chunksize=4))
    print('avec instant',Q[:,0].mean().round(2),(Q[:,0]>3).sum(),(Q[:,0]>8).sum(),'pli max',Q[:,1].max(),(Q[:,1]>70).sum())
    for i in np.argsort(-Q[:,0])[:10]: print(K[i],Q[i].round(1),R[i].round(1))
