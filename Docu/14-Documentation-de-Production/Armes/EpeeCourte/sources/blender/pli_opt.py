# raccords où le poignet pliait encore : la bosse tôt et la bosse tard cherchées ensemble, poignet <= 40°, coup frais et coup ralenti par la fatigue
from pli import *
import random
from multiprocessing import Pool
ECH=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6); PS=(.56,.62,.67,.72,.80)
def co(a,b,t0,t1):
    c=0;m=0
    for p in PS:
        for s in((1,1.35) if p in(.62,.72) else (1,)):
            k=max(0,min(1,(.72-p)/.1)); bo={q:t0.get(q,0)*k+t1.get(q,0)*(1-k) for q in{*t0,*t1}}
            T=(max(CH-p,0)+IN[b])*s; E=etat(L[a],p); F=etat(L[b],IN[b]); E=(E[0],{q:x/s for q,x in E[1].items()}); F=(F[0],{q:x/s for q,x in F[1].items()})
            f=passage(E,F,T,bo); n=int(round(T*40)); V=[f(j*T/n) for j in range(n+1)]; w=max(pli(V)); m=max(m,w); c+=cout(V,1/40)+.06*max(0,w-38)
    return c,m
def opt(k):
    a,b=k; r=random.Random(4); t0,t1=dict(BOSSE.get((a,b),{})),dict(BOSSE.get(('TARD_'+a,b),{})); c0,m0=co(a,b,t0,t1); c=c0; m=m0
    for it in range(420):
        u=[dict(t0),dict(t1)]; w=r.randrange(2)
        for q in r.sample(list(ECH),2): u[w][q]=max(-4.5*ECH[q],min(4.5*ECH[q],u[w].get(q,0)+r.gauss(0,ECH[q]*(.7 if it<230 else .25))))
        d,n=co(a,b,*u)
        if d<c: c,m,(t0,t1)=d,n,u
    z=lambda t:{q:round(x,2) for q,x in t.items() if abs(x)>.005}
    return a,b,round(c0,2),round(m0),round(c,2),round(m),z(t0),z(t1)
if __name__=='__main__':
    import time; s=time.time()
    with Pool(2) as P:
        for r in P.imap_unordered(opt,[('GAUCHE','GAUCHE'),('GAUCHE','HAUT'),('HAUT','HAUT'),('GAUCHE','ESTOC')]):
            print(r,round(time.time()-s),flush=True); BOSSE[(r[0],r[1])]=r[6]; BOSSE[('TARD_'+r[0],r[1])]=r[7]
    json.dump([[list(k),v] for k,v in BOSSE.items()],open('bosses.json','w'))
