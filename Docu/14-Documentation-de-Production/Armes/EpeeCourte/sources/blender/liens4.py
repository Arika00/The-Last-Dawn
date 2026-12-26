# après l'estoc, le E, les deux clics, le saut et le coup arrière : détours vers les coups légers (clés ESTOC_DROITE, ...)
from pass_cc import *
import json, random, tard3
from multiprocessing import Pool
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
L=dict(tard3.L); L['SAUT']=saut(); L['DOS']=dos(); RET.update(SAUT=.3,DOS=.3)
FINC=dict(ESTOC=.815,E=1.24,IMPARABLE=1.49,SAUT=.86,DOS=.98); PS=dict(ESTOC=(.56,.64,.72,.80,.90),E=(.92,1.0,1.1,1.2),IMPARABLE=(1.10,1.2,1.3,1.4),SAUT=(.74,.82,.92),DOS=(.78,.88,1.0,1.1))
def seqs(a,b,t):
    B=L[b]; i=IN[b]; R=[]; A=L[a]
    for p in PS[a]:
        T=max(FINC[a]-p,0)+i; 
        for bas in(0,1):
            if bas:
                r=RET[a]; q=p-(A.dur-r)
                if q<=.02 or a in('SAUT','DOS'): continue
                h=passage(etat(A,A.dur-r),REPOS0,r,BOSSE.get((a,'REPOS'),{})); v0,v1=h(max(q-.002,0)),h(min(q+.002,r)); st=(h(q),{k:(v1[k]-v0[k])/.004 for k in v0})
            else: st=etat(A,p)
            f=passage(st,etat(B,i),T,t); n=int(round(T*60)); R.append([f(j*T/n) for j in range(n+1)])
    return R
def opt(k):
    a,b=k; rnd=random.Random(5); ech=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6); C=lambda t:sum(cout(V) for V in seqs(a,b,t))+.02*sum(abs(x/ech[q]) for q,x in t.items())
    best={}; c=c0=C(best)
    if c>.8:
        for it in range(380):
            t=dict(best)
            for q in rnd.sample(list(ech),2): t[q]=max(-4*ech[q],min(4*ech[q],t.get(q,0)+rnd.gauss(0,ech[q]*(.9 if it<230 else .3))))
            d=C(t)
            if d<c: c,best=d,t
    return a,b,round(c0,1),round(c,2),{q:round(x,2) for q,x in best.items() if abs(x)>.005},[round(cout(V),2) for V in seqs(a,b,best)]
if __name__=='__main__':
    with Pool(2) as p: R=p.map(opt,[(a,b) for a in PS for b in('DROITE','GAUCHE','HAUT')],chunksize=1)
    A=[x for x in json.load(open('bosses.json')) if x[0][0] not in PS or x[0][1]=='REPOS']
    for r in R: print(r,flush=True); r[4] and A.append([[r[0],r[1]],r[4]])
    json.dump(A,open('bosses.json','w'))
