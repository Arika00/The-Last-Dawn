# retours vers une garde (coup annulé, ou estoc / E / deux clics donnés depuis un autre axe) : clés X_GARDE_Y
from pass_cc import *
import json, random, tard3
from multiprocessing import Pool
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
L=dict(tard3.L); L['SAUT']=saut(); L['DOS']=dos()
PS=dict(DROITE=(.56,.66,.76),GAUCHE=(.56,.66,.76),HAUT=(.56,.66,.76),ESTOC=(.625,.70,.80),E=(.94,1.05),IMPARABLE=(1.13,1.25))
def seqs(a,g,t):
    A=L[a]; R=[]
    for p in PS[a]:
        T=max(.2,min(.45,A.dur-p)) ; f=passage(etat(A,p),(G[g],{k:0. for k in PISTES}),T,t); n=int(round(T*60)); R.append([f(j*T/n) for j in range(n+1)])
    return R
def opt(k):
    a,b=k; rnd=random.Random(5); ech=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6); C=lambda t:sum(cout(V) for V in seqs(a,b,t))+.02*sum(abs(x/ech[q]) for q,x in t.items())
    best={}; c=c0=C(best)
    if c>.8:
        for it in range(420):
            t=dict(best)
            for q in rnd.sample(list(ech),2): t[q]=max(-4*ech[q],min(4*ech[q],t.get(q,0)+rnd.gauss(0,ech[q]*(.9 if it<260 else .3))))
            d=C(t)
            if d<c: c,best=d,t
    return a,b,round(c0,1),round(c,2),{q:round(x,2) for q,x in best.items() if abs(x)>.005},[round(cout(V),2) for V in seqs(a,b,best)]
if __name__=='__main__':
    with Pool(2) as p: R=p.map(opt,[(a,b) for a in PS for b in('DROITE','GAUCHE','HAUT')],chunksize=1)
    A=[x for x in json.load(open('bosses.json')) if not x[0][1].startswith('GARDE_')]
    for r in R: print(r,flush=True); r[4] and A.append([[r[0],'GARDE_'+r[1]],r[4]])
    json.dump(A,open('bosses.json','w'))
