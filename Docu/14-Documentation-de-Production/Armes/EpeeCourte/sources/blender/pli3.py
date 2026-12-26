# tous les raccords ensemble : clic tôt, tard, lame déjà redescendue, départ du repos et retour ; poignet <= 40°
from pli2 import *
import random
from multiprocessing import Pool
ECH=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6)
def cas3(a,b):
    if a=='REPOS': return [(REPOS0,etat(L[b],IN[b]),IN[b]*s,s,1,0) for s in(1,1.35)]
    if b=='REPOS': return [(etat(L[a],L[a].dur-RET[a]),REPOS0,RET[a]*s,s,1,0) for s in(1,1.35)]
    R=[]
    for p,bas,s in((.56,0,1),(.62,0,1.35),(.67,0,1),(.72,0,1),(.80,0,1),(.68,1,1),(.76,1,1.35),(.82,1,1),(.90,1,1)):
        k=0 if bas else max(0,min(1,(.72-p)/.1)); R.append((st_ret(L[a],p) if bas else etat(L[a],p),etat(L[b],IN[b]),(max(CH-p,0)+IN[b])*s,s,k,1-k))
    return R
def co(C,t0,t1):
    c=m=0
    for E,F,T,s,k0,k1 in C:
        bo={q:t0.get(q,0)*k0+t1.get(q,0)*k1 for q in{*t0,*t1}}; E=(E[0],{q:x/s for q,x in E[1].items()}); F=(F[0],{q:x/s for q,x in F[1].items()})
        f=passage(E,F,T,bo); n=int(round(T*40)); V=[f(j*T/n) for j in range(n+1)]; w=max(pli(V)); m=max(m,w); c+=cout(V,1/40)+.06*max(0,w-38)
    return c,m
def opt(k):
    a,b=k; C=cas3(a,b); deux=a!='REPOS' and b!='REPOS'; r=random.Random(7); t0,t1=dict(BOSSE.get((a,b),{})),dict(BOSSE.get(('TARD_'+a,b),{})) if deux else {}; c0,m0=co(C,t0,t1); c,m=c0,m0
    for it in range(450 if deux else 600):
        u=[dict(t0),dict(t1)]; w=r.randrange(2) if deux else 0
        for q in r.sample(list(ECH),r.choice((1,2,3))): u[w][q]=max(-4.5*ECH[q],min(4.5*ECH[q],u[w].get(q,0)+r.gauss(0,ECH[q]*(.8 if it%300<190 else .25))))
        d,n=co(C,*u)
        if d<c: c,m,(t0,t1)=d,n,u
    z=lambda t:{q:round(x,2) for q,x in t.items() if abs(x)>.005}
    return a,b,round(c0,2),round(m0),round(c,2),round(m),z(t0),z(t1)
if __name__=='__main__':
    D=('DROITE','GAUCHE','HAUT'); K=[(a,b) for a in D for b in(*D,'ESTOC')]+[('REPOS',b) for b in(*D,'ESTOC','E','IMPARABLE')]+[(a,'REPOS') for a in(*D,'ESTOC','E','IMPARABLE')]
    with Pool(2) as P:
        for r in P.imap_unordered(opt,K):
            print(*r[:6],flush=True); BOSSE[(r[0],r[1])]=r[6]
            if r[7]: BOSSE[('TARD_'+r[0],r[1])]=r[7]
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w'))
