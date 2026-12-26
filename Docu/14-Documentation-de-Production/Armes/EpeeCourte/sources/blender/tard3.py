# détours pour les clics tardifs et les départs depuis une garde (clés TARD_x)
from pass_cc import *
import json, random
from multiprocessing import Pool
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
L={c.nom:c for c in(droite(),gauche(),haut(),milieu(),imparable(),technique())}
def seqs(a,b,t):
    B=L[b]; i=IN[b]; R=[]
    for p in(.64,.70,.76,.82,.88):
        k=max(0,min(1,(.72-p)/.1)); x=BOSSE.get((a,b),{}); bo={q:x.get(q,0)*k+t.get(q,0)*(1-k) for q in{*x,*t}}; T=max(CH-p,0)+i; f=passage(etat(L[a],p),etat(B,i),T,bo); n=int(round(T*60)); R.append([f(j*T/n) for j in range(n+1)])
    for p in(.64,.70,.76,.82,.88):   # arme basse : la lame redescend déjà vers le repos quand le clic arrive
        r=RET[a]; h=passage(etat(L[a],L[a].dur-r),REPOS0,r,BOSSE.get((a,'REPOS'),{})); q=p-(L[a].dur-r); v0,v1=h(max(q-.002,0)),h(min(q+.002,r)); d={k:(v1[k]-v0[k])/.004 for k in v0}
        T=max(CH-p,0)+i; f=passage((h(q),d),etat(B,i),T,t); n=int(round(T*60)); R.append([f(j*T/n) for j in range(n+1)])
    if b in('ESTOC','IMPARABLE','E'):
        f=passage((G[a],{k:0. for k in PISTES}),etat(B,i),i,t); n=int(round(i*60)); R.append([f(j*i/n) for j in range(n+1)])
    return R
def opt(k):
    a,b=k; rnd=random.Random(5); C=lambda t:sum(cout(V) for V in seqs(a,b,t))+.02*sum(abs(x/ech[q]) for q,x in t.items()); ech=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6)
    best={}; c=c0=C(best)
    if c>.8:
        for it in range(420):
            t=dict(best)
            for q in rnd.sample(list(ech),2): t[q]=max(-4*ech[q],min(4*ech[q],t.get(q,0)+rnd.gauss(0,ech[q]*(.9 if it<250 else .3))))
            d=C(t)
            if d<c: c,best=d,t
    return a,b,round(c0,1),round(c,2),{q:round(x,2) for q,x in best.items() if abs(x)>.005},[round(cout(V),2) for V in seqs(a,b,best)]
if __name__=='__main__':
    with Pool(2) as p: R=p.map(opt,[(a,b) for a in('DROITE','GAUCHE','HAUT') for b in L],chunksize=1)
    A=[x for x in json.load(open('bosses.json')) if not x[0][0].startswith('TARD')]
    for r in R: print(r,flush=True); r[4] and A.append([['TARD_'+r[0],r[1]],r[4]])
    json.dump(A,open('bosses.json','w'))
