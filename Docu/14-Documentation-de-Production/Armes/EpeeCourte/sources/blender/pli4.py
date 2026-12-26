# tous les raccords touchés par les gestes refaits (haut, estoc, E, deux clics, attaque sautée, coup arrière), poignet <= 40°
from pli2 import *
import random, sys
from multiprocessing import Pool
L.update(SAUT=saut(),DOS=dos()); RET.update(SAUT=.3,DOS=.3)
ECH=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6); D3=('DROITE','GAUCHE','HAUT'); Z={k:0. for k in PISTES}
FINC=dict(ESTOC=.965,E=1.24,IMPARABLE=1.49,SAUT=.86,DOS=.98); PSP=dict(ESTOC=(.56,.575,.59,.62,.70,.80,.90),E=(.92,1.02,1.12),IMPARABLE=(1.08,1.2,1.32),SAUT=(.74,.84,.92),DOS=(.78,.92,1.05)); PGA=dict(DROITE=(.56,.66,.76),GAUCHE=(.56,.66,.76),HAUT=(.56,.66,.76),ESTOC=(.625,.70,.80),E=(.94,1.05),IMPARABLE=(1.13,1.25))
def cas4(a,b):
    if a=='REPOS': return [(REPOS0,etat(L[b],IN[b]),IN[b]*s,s,1,0) for s in(1,1.35)]
    if b=='REPOS': return [(etat(L[a],L[a].dur-RET[a]),REPOS0,RET[a]*s,s,1,0) for s in(1,1.35)]
    if b[:6]=='GARDE_': return [(etat(L[a],p),(G[b[6:]],Z),max(.2,min(.45,L[a].dur-p)),1,1,0) for p in PGA[a]]
    if a in D3:
        R=[]
        for p,bas,s in((.56,0,1),(.62,0,1.35),(.67,0,1),(.72,0,1),(.80,0,1),(.68,1,1),(.76,1,1.35),(.82,1,1),(.90,1,1)):
            k=0 if bas else max(0,min(1,(.72-p)/.1)); R.append((st_ret(L[a],p) if bas else etat(L[a],p),etat(L[b],IN[b]),(max(CH-p,0)+IN[b])*s,s,k,1-k))
        if a!=b: R.append(((G[a],Z),etat(L[b],IN[b]),IN[b],1,0,1))
        for p,u,c in((.62,.60,0),(.70,.35,1)):   # la suite change en plein passage
            d=[x for x in('GAUCHE','DROITE','HAUT') if x!=b][c]; T=max(CH-p,0)+IN[d]; k=max(0,min(1,(.72-p)/.1)); x0,x1=BOSSE.get((a,d),{}),BOSSE.get(('TARD_'+a,d),{}); f=passage(etat(L[a],p),etat(L[d],IN[d]),T,{q:x0.get(q,0)*k+x1.get(q,0)*(1-k) for q in{*x0,*x1}}); t=u*T
            h=2e-3; v0,v1=f(t-h),f(t+h); p2=p+t; k=max(0,min(1,(.72-p2)/.1)); R.append(((f(t),{q:(v1[q]-v0[q])/(2*h) for q in v0}),etat(L[b],IN[b]),max(CH-p2,0)+IN[b],1,k,1-k))
        return R
    R=[]
    for p in PSP[a]:
        T=max(FINC[a]-p,0)+IN[b]; R.append((etat(L[a],p),etat(L[b],IN[b]),T,1,1,0))
        if a not in('SAUT','DOS') and p-(L[a].dur-RET[a])>.03: R.append((st_ret(L[a],p),etat(L[b],IN[b]),T,1,1,0))
    return R
def co(C,t0,t1):
    c=m=0
    for E,F,T,s,k0,k1 in C:
        bo={q:t0.get(q,0)*k0+t1.get(q,0)*k1 for q in{*t0,*t1}}; E=(E[0],{q:x/s for q,x in E[1].items()}); F=(F[0],{q:x/s for q,x in F[1].items()})
        f=passage(E,F,T,bo); n=int(round(T*40)); V=[f(j*T/n) for j in range(n+1)]; w=max(pli(V)); m=max(m,w); c+=cout(V,1/40)+.06*max(0,w-38)
    return c,m
def opt(k):
    a,b=k; C=cas4(a,b); deux=a in D3 and b!='REPOS' and b[:6]!='GARDE_'; best=None
    for depart in(0,1):
        r=random.Random(7+depart); t0,t1=(dict(BOSSE.get((a,b),{})),dict(BOSSE.get(('TARD_'+a,b),{})) if deux else {}) if depart==0 else ({},{}); c,m=co(C,t0,t1); d0=(c,m)
        for it in range(330 if deux else 380):
            if c<.4: break
            u=[dict(t0),dict(t1)]; w=r.randrange(2) if deux else 0
            for q in r.sample(list(ECH),r.choice((1,2,3))): u[w][q]=max(-4.5*ECH[q],min(4.5*ECH[q],u[w].get(q,0)+r.gauss(0,ECH[q]*(.8 if it%240<160 else .25))))
            d,n=co(C,*u)
            if d<c: c,m,(t0,t1)=d,n,u
        if best is None or c<best[0]: best=(c,m,t0,t1,d0)
        if best[0]<1.2: break
    c,m,t0,t1,d0=best; z=lambda t:{q:round(x,2) for q,x in t.items() if abs(x)>.005}
    return a,b,round(d0[0],2),round(d0[1]),round(c,2),round(m),z(t0),z(t1),deux
if __name__=='__main__':
    N=(*D3,'ESTOC','E','IMPARABLE'); K=[(a,b) for a in D3 for b in N]+[(a,b) for a in PSP for b in D3]+[('REPOS',b) for b in (*D3,'IMPARABLE')]+[(a,'REPOS') for a in(*D3,'IMPARABLE')]+[(a,'GARDE_'+g) for a in(*D3,'IMPARABLE') for g in D3]
    with Pool(2) as P:
        for r in P.imap_unordered(opt,K):
            print(*r[:6],flush=True); BOSSE[(r[0],r[1])]=r[6]
            if r[8]: BOSSE[('TARD_'+r[0],r[1])]=r[7]
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w')); print('fini')
