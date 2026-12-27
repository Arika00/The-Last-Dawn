import bcl
from bcl_coups import *
import axes_cc
A=json.load(open('bcl_coups.json')); FU={n:[piste([(t,k[j]) for t,k in zip(*A[n])]) for j in range(6)] for n in A}
L={c.nom:c for c in(droite(),gauche(),haut(),milieu(),imparable())}
B0={tuple(k):v for k,v in json.load(open('bosses.json'))}
def qv(n,t): return np.array([float(f(min(max(t,0),A[n][0][-1]))) for f in FU[n]])
def et(n,t,h=2e-3): return qv(n,t),(qv(n,t+h)-qv(n,max(t-h,0)))/(t+h-max(t-h,0))
def herm(a,b,T,t,bo): u=t/T; h3=u**3-u**2; h1=u**3-2*u**2+u; h2=3*u*u-2*u**3; return (1-h2)*a[0]+h1*T*a[1]+h2*b[0]+h3*T*b[1]+bo*math.sin(math.pi*u)**2
def ten(a): return a=='REPOS' or a[:2]=='G:'
def gn(a): return a.replace('G:','')
def k_de(a,p): return min(1,max(0,(.72-p)/.1))
def bosse(a,b,p):
    if ten(a): return B0.get((a,b),{}) if a=='REPOS' else {}
    k=k_de(a,p); x=B0.get((a,b),{}); y=B0.get(('TARD_'+a,b),{}); return {q:x.get(q,0)*k+y.get(q,0)*(1-k) for q in{*x,*y}}
def cas(a,b,p):   # a : coup (à l'instant p) ou tenue ; b : coup ou REPOS
    if ten(a): EA=(dict(G[gn(a)]),{k:0. for k in PISTES}); ua=(np.array(GB[gn(a)],float),np.zeros(6))
    else: EA=etat(L[a],p); ua=et(a,p)
    if ten(b): EB=(dict(G[gn(b)]),{k:0. for k in PISTES}); ub=(np.array(GB[gn(b)],float),np.zeros(6)); T=RET[a]
    else: EB=etat(L[b],IN[b]); ub=et(b,IN[b]); T=(max(CH-p,0) if not ten(a) else 0)+IN[b]
    f=passage(EA,EB,T,bosse(a,b,p)); n=int(round(T*60)); ts=[j*T/n for j in range(n+1)]; return scene([f(t) for t in ts]),ua,ub,T,ts
def ev(X,bo,det=False):
    S,ua,ub,T,ts=X; q=np.array([herm(ua,ub,T,t,bo) for t in ts]); c,D,B,_=cout(S,q,None,True); v=float(c.sum()*.4+acc(B,q)); return (v,{a:(round(float(x.max()),2),round(ts[int(x.argmax())],2)) for a,x in D.items() if x.max()>.05}) if det else v
try: TU={tuple(k.split('>')):np.array(v) for k,v in json.load(open('bcl_tard.json')).items()}
except Exception: TU={}
def bu(a,b,bo,p,n): return bo*k_de(a,p)+TU.get((a,b),0)*(1-k_de(a,p)) if n>1 else TU.get((a[2:],b),0*bo) if a[:2]=='G:' else bo
def travail(ab):
    a,b=ab; ps=(.56,.62,.70,.80) if not ten(a) and not ten(b) else (L[a].dur-RET[a],) if ten(b) else (0,)
    XS=[cas(a,b,p) for p in ps]; z=np.zeros(6); f=lambda bo:sum(ev(X,bu(a,b,bo,p,len(ps))) for X,p in zip(XS,ps))
    best=b0=f(z); bo=z; rng=np.random.default_rng(2); bad=any(ev(X,z,True)[1] for X in XS)
    if bad or b0>1.5*len(ps):
        for i in range(1600 if ab in(('DROITE','GAUCHE'),('GAUCHE','ESTOC')) else 500):
            w=bo+rng.normal(size=6)*np.array([.18,.18,.18,16,16,6])*(1 if i%500<300 else .4)*(rng.random(6)<.5); w=np.clip(w,-np.array([.7,.7,.7,60,60,20]),np.array([.7,.7,.7,60,60,20])); x=f(w)+.03*np.abs(w/np.array([.2,.2,.2,20,20,8])).sum()
            if x<best: best,bo=x,w
    return a,b,round(b0,1),round(best,1),np.round(bo,2).tolist(),[ev(X,bu(a,b,bo,p,len(ps)),True)[1] for X,p in zip(XS,ps)]
def tard(ab):
    a,b=ab; ps=(.73,.78,.84,.90); XS=[cas(a,b,p) for p in ps]+([cas('G:'+a,b,0)] if b in('ESTOC','IMPARABLE') else []); f=lambda w:sum(ev(X,w) for X in XS); w=np.zeros(6); best=b0=f(w); rng=np.random.default_rng(4)
    if not any(ev(X,w,True)[1] for X in XS) and b0<1.5*len(XS): return a,b,b0,b0,None
    for i in range(1500):
        x=w+rng.normal(size=6)*np.array([.18,.18,.18,16,16,6])*(1 if i%500<300 else .3)*(rng.random(6)<.5); x=np.clip(x,-np.array([.7,.7,.7,60,60,20]),np.array([.7,.7,.7,60,60,20])); y=f(x)+.03*np.abs(x/np.array([.2,.2,.2,20,20,8])).sum()
        if y<best: best,w=y,x
    return a,b,round(float(b0),1),round(float(best),1),np.round(w,2).tolist(),[ev(X,w,True)[1] for X in XS]
if __name__=='__main__' and 'tard' in sys.argv:
    with Pool(2) as p: R=p.map(tard,[(a,b) for a in('DROITE','GAUCHE','HAUT') for b in('DROITE','GAUCHE','HAUT','IMPARABLE','ESTOC')])
    for r in R: print(r)
    json.dump({r[0]+'>'+r[1]:r[4] for r in R if r[4]},open('bcl_tard.json','w')); sys.exit()
if __name__=='__main__':
    P=[(a,b) for a in('DROITE','GAUCHE','HAUT') for b in('DROITE','GAUCHE','HAUT','IMPARABLE','ESTOC')]+[('REPOS',b) for b in L]+[(a,'REPOS') for a in L]+[('G:'+g,b) for b in('IMPARABLE','ESTOC') for g in('DROITE','GAUCHE','HAUT')]+[(b,'G:'+g) for b in('IMPARABLE','ESTOC') for g in('DROITE','GAUCHE','HAUT')]
    with Pool(2) as p:
        R=[]
        for r in p.imap(travail,P): print(r,flush=True); R.append(r)
    json.dump({**{'TARD_%s_%s'%k:np.round(v,2).tolist() for k,v in TU.items()},**{r[0].replace('G:','GARDE_')+'_'+r[1].replace('G:','GARDE_'):r[4] for r in R if any(r[4]) and r[0][:2]!='G:'}},open('bcl_bosses.json','w'))
