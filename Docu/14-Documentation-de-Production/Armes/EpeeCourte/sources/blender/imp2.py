import pli4 as P4
from pli4 import *
def co60(C,t0):
    c=m=0
    for E,F,T,s,k0,k1 in C:
        f=passage(({**E[0]},{q:x/s for q,x in E[1].items()}),(F[0],{q:x/s for q,x in F[1].items()}),T,t0); n=int(round(T*60)); V=[f(j*T/n) for j in range(n+1)]; w=max(pli(V)); m=max(m,w); c+=cout(V)+.06*max(0,w-40)
    return c,m
def go(a):
    k,g=a; C=cas4(*k); r=random.Random(g); t=dict(BOSSE.get(k,{})) if g%2 else {}; c,m=co60(C,t); c0=c
    for it in range(500):
        u=dict(t)
        for q in r.sample(list(ECH),r.choice((1,2,3))): u[q]=max(-4.5*ECH[q],min(4.5*ECH[q],u.get(q,0)+r.gauss(0,ECH[q]*(.8 if it<300 else .22))))
        d,n=co60(C,u)
        if d<c: c,m,t=d,n,u
    return k,round(c0,2),round(c,2),round(m),{q:round(x,2) for q,x in t.items() if abs(x)>.005}
if __name__=='__main__':
    K=[('IMPARABLE',b) for b in D3]+[('E',b) for b in D3]
    with Pool(2) as p: R=p.map(go,[(k,g) for k in K for g in(1,2)],chunksize=1)
    for k in K:
        r=min((x for x in R if x[0]==k),key=lambda x:x[2]); print(r[:4]); BOSSE[k]=r[4]
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w'))
