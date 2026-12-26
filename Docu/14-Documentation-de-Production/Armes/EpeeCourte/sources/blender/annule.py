# coups annulés en plein passage (refusé, plus de souffle, touché) : de n'importe où vers le repos ou une garde
from pass_cc import *
import json, tard3, liens4
from multiprocessing import Pool
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
L=dict(tard3.L)
def der(f,x,T): a,b=max(x-.002,0),min(x+.002,T); v0,v1=f(a),f(b); return f(x),{k:(v1[k]-v0[k])/(b-a) for k in v0}
def cas():
    R=[]
    for a in('DROITE','GAUCHE','HAUT','ESTOC','E','IMPARABLE'):
        ps=dict(ESTOC=(.60,.76),E=(.95,1.1),IMPARABLE=(1.15,1.3)).get(a,(.60,.76)); fin=dict(ESTOC=.815,E=1.24,IMPARABLE=1.49).get(a,CH)
        for p in ps:
            for b in (L if a in('DROITE','GAUCHE','HAUT') else ('DROITE','GAUCHE','HAUT')):
                T=max(fin-p,0)+IN[b]; k=max(0,min(1,(.72-p)/.1)) if a in('DROITE','GAUCHE','HAUT') else 1; x,y=BOSSE.get((a,b),{}),BOSSE.get(('TARD_'+a,b),{}); bo={q:x.get(q,0)*k+y.get(q,0)*(1-k) for q in{*x,*y}}
                f=passage(etat(L[a],p),etat(L[b],IN[b]),T,bo)
                for u in(.25,.5,.75):
                    for d in('REPOS','DROITE','GAUCHE','HAUT'): R.append((a,p,b,u,d,f,T))
    return R
C=cas()
def ev(i):
    a,p,b,u,d,f,T=C[i]; E=der(f,u*T,T); T2=max(.2,min(.45,L[a].dur-p-u*T)); n=int(round(T2*60)); g_=passage(E,(G[d],{k:0. for k in PISTES}),T2,BOSSE.get((a,d if d=='REPOS' else 'GARDE_'+d),{})); return cout([g_(j*T2/n) for j in range(n+1)])
if __name__=='__main__':
    with Pool(2) as P: r=P.map(ev,range(len(C)),chunksize=8)
    r=np.array(r); print(len(r),'moy %.2f'%r.mean(),'>3:',(r>3).sum(),'>10:',(r>10).sum())
    for i in np.argsort(-r)[:25]: print(round(float(r[i]),1),C[i][:5])
