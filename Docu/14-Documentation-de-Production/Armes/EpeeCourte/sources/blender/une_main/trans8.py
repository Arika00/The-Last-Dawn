# tous les raccords : enchaînements, retours en garde ou au repos, départs. Les détours viennent de la recherche en C (bras.c : coutr)
import sys, json, ctypes as Ct
from pass_cc import *
from bras7 import Lb, Dp, a_, ptr, KB
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
D3=('DROITE','GAUCHE','HAUT'); L={c.nom:c for c in(droite(),gauche(),haut(),milieu(),imparable(),saut(),dos(),technique())}; RET.update(SAUT=.3,DOS=.3); Z={k:0. for k in PISTES}
FINC=dict(ESTOC=.965,E=1.24,IMPARABLE=1.49,SAUT=.86,DOS=.98); PSP=dict(ESTOC=(.56,.59,.62,.70,.80,.90,.94),E=(.92,.98,1.04,1.10),IMPARABLE=(1.06,1.16,1.28,1.38),SAUT=(.74,.80,.84),DOS=(.76,.86,.95)); PGA=dict(DROITE=(.56,.62,.70,.78),GAUCHE=(.56,.62,.70,.78),HAUT=(.56,.62,.70,.78),ESTOC=(.60,.68),IMPARABLE=(1.13,),E=(.94,1.0))
V9=['cr','ce','pr','ro','px','py','pz','psi','th']; ECH=a_([.6,.5,8,20,.25,.25,.3,18,15])
class RR(Ct.Structure): _fields_=[('nc',Ct.c_int),('nb',Ct.c_int),('nx',Ct.c_int),('len',Ct.POINTER(Ct.c_int)),('base',Dp),('w',Dp),('chest',Dp),('sh',Dp),('boxm',Dp),('boxh',Dp),('GI',Ct.c_double*9),('ech',Dp),('limp',Ct.c_double),('cy',Ct.c_double)]
Lb.evr.restype=Lb.cherr.restype=Ct.c_double; Lb.cherr.argtypes=[Ct.POINTER(RR),Dp,Ct.c_int,Ct.c_ulonglong,Dp]; Lb.evr.argtypes=[Ct.POINTER(RR),Dp,Dp]
def ret_etat(A,p,vers):
    r=RET[A.nom]; q=p-(A.dur-r); F=REPOS0 if vers=='REPOS' else (G[vers],Z); h=passage(etat(A,A.dur-r),F,r,BOSSE.get((A.nom,'REPOS' if vers=='REPOS' else 'GARDE_'+vers),{})); a,b=h(max(q-.002,0)),h(min(q+.002,r)); return h(q),{k:(b[k]-a[k])/.004 for k in a}
def cas(a,b):   # (E, F, T, ralenti, poids détour tôt, poids détour tardif)
    if a=='REPOS': return [(REPOS0,etat(L[b],IN[b]),IN[b]*s,s,1,0) for s in(1,1.35)]
    if b=='REPOS': return [(etat(L[a],L[a].dur-RET[a]),REPOS0,RET[a]*s,s,1,0) for s in(1,1.35)]
    if b[:6]=='GARDE_': return [(etat(L[a],p),(G[b[6:]],Z),max(.2,min(.45,L[a].dur-p)),1,1,0) for p in PGA[a]]
    R=[]
    if a in D3:
        for p,bas,s in((.56,0,1),(.59,0,1.35),(.62,0,1),(.67,0,1),(.72,0,1),(.80,0,1),(.68,1,1),(.76,1,1.35),(.82,1,1),(.90,1,1)):
            k=0 if bas else max(0,min(1,(.72-p)/.1)); R.append((ret_etat(L[a],p,'REPOS') if bas else etat(L[a],p),etat(L[b],IN[b]),(max(CH-p,0)+IN[b])*s,s,k,1-k))
        if a!=b: R.append(((G[a],Z),etat(L[b],IN[b]),IN[b],1,0,1))
        for p,u,c in((.60,.60,0),(.70,.35,1)):   # la suite change en plein passage
            d=[x for x in('GAUCHE','DROITE','HAUT') if x!=b][c]; T_=max(CH-p,0)+IN[d]; k=max(0,min(1,(.72-p)/.1)); x0,x1=BOSSE.get((a,d),{}),BOSSE.get(('TARD_'+a,d),{}); f=passage(etat(L[a],p),etat(L[d],IN[d]),T_,{q:x0.get(q,0)*k+x1.get(q,0)*(1-k) for q in{*x0,*x1}}); t=T_*u*.5; h=2e-3; v0,v1=f(t-h),f(t+h); p2=p+t; k=max(0,min(1,(.72-p2)/.1)); R.append(((f(t),{q:(v1[q]-v0[q])/(2*h) for q in v0}),etat(L[b],IN[b]),max(CH-p2,0)+IN[b],1,k,1-k))
        return R
    for p in PSP[a]:
        T_=max(FINC[a]-p,0)+IN[b]; R.append((etat(L[a],p),etat(L[b],IN[b]),T_,1,1,0))
    if a in('ESTOC','E','IMPARABLE'):   # déjà en retour vers la garde ou le repos : le détour s'efface (EpeeCourteCle.passage)
        for u in(.25,.6):
            for vers in('REPOS',b):
                p=L[a].dur-RET[a]+u*RET[a]; w=u*u*(3-2*u); R.append((ret_etat(L[a],p,vers),etat(L[b],IN[b]),max(FINC[a]-p,0)+IN[b],1,1-w,0) if vers!='REPOS' else (ret_etat(L[a],p,vers),etat(L[b],IN[b]),max(FINC[a]-p,0)+IN[b],1,1-w,0,{q:x*w for q,x in BOSSE.get(('REPOS',b),{}).items()}))
    return R
class Prob:
    def __init__(s,a,b):
        s.a,s.b=a,b; s.deux=a in D3 and b in L; C=cas(a,b); ln=[];ba=[];w=[];ch=[];sh=[];bm=[]
        for c in C:
            E,F,T_,ral,k0,k1=c[:6]; ex=c[6] if len(c)>6 else {}; E=(E[0],{q:x/ral for q,x in E[1].items()}); F=(dict(F[0]),{q:x/ral for q,x in F[1].items()}); f=passage(E,F,T_,{}); n=max(3,int(round(T_*60))); ln.append(n+1)
            for j in range(n+1):
                t=j*T_/n; v=f(t); B=math.sin(math.pi*t/T_)**2
                for q,x in ex.items(): v[q]+=x*B
                ba+=[v[q] for q in V9]; w+=[k0*B,k1*B]; M_=rot(v['ca'],v['cb'],v['cc']); r=Matrix.Translation((v['bx'],v['by'],v['bz']))@M_; ch+=[M_[i][j2] for i in range(3) for j2 in range(3)]; sh+=list((r@Matrix.Translation((.8125,1.3125,0))).translation); P=fkea(pose(v))
                for k in KB: m=P[k]; bm+=[m[i][j2] for i in range(3) for j2 in range(3)]+list(m.translation)
        s.arr=[a_(x) for x in(ba,w,ch,sh,bm,[[BOX[k][j]/2 for j in range(3)] for k in KB])]; s.ln=np.array(ln,np.int32); p=RR(); p.nc=len(C); p.nb=len(KB); p.nx=18 if s.deux else 9; p.len=s.ln.ctypes.data_as(Ct.POINTER(Ct.c_int)); p.base,p.w,p.chest,p.sh,p.boxm,p.boxh=[ptr(x) for x in s.arr]
        for i in range(9): p.GI[i]=GI[i//3][i%3]
        p.ech=ptr(ECH); p.limp=27; p.cy=.12; s.p=p
    def x0(s):
        t=BOSSE.get((s.a,s.b),{}); u=BOSSE.get(('TARD_'+s.a,s.b),{}); return a_([t.get(q,0) for q in V9]+([u.get(q,0) for q in V9] if s.deux else []))
    def ev(s,x): d=np.zeros(3); return Lb.evr(Ct.byref(s.p),ptr(x),ptr(d)),d
    def ch(s,x,it,sd): x=x.copy(); d=np.zeros(3); c=Lb.cherr(Ct.byref(s.p),ptr(x),it,sd,ptr(d)); return c,x,d
def go(k):
    P=Prob(*k); c0,d0=P.ev(P.x0()); z=np.zeros(P.p.nx); best=(c0,P.x0(),d0)
    for sd in range(4):
        r=P.ch(P.x0() if sd%2 else z,int(24000 if P.deux else 16000),sd+1)
        if r[0]<best[0]: best=r
    return k,P.deux,round(c0,1),d0.round(1).tolist(),round(best[0],2),best[2].round(2).tolist(),best[1].round(3).tolist()
N6=(*D3,'ESTOC','IMPARABLE','E'); PAIRES=[(a,b) for a in(*D3,'IMPARABLE','ESTOC','E') for b in('REPOS',*('GARDE_'+g for g in D3))]+[('REPOS',b) for b in N6]+[(a,b) for a in D3 for b in N6]+[(a,b) for a in PSP for b in D3]
def boucle(tours=2):
    from multiprocessing import Pool; import time
    for t in range(tours):
        t0=time.time()
        with Pool(2) as P: R=P.map(go,PAIRES,chunksize=1)
        for k,deux,c0,d0,c,d,x in R:
            BOSSE[k]={q:v for q,v in zip(V9,x[:9]) if abs(v)>.004}
            if deux: BOSSE[('TARD_'+k[0],k[1])]={q:v for q,v in zip(V9,x[9:]) if abs(v)>.004}
        for r in sorted(R,key=lambda r:-r[4])[:(14 if t==tours-1 else 3)]: print('_'.join(r[0]),'avant',r[2],r[3],'après',r[4],'[poignet, à-coup, contact]',r[5])
        print('tour',t,'somme avant %.0f après %.0f'%(sum(r[2] for r in R),sum(r[4] for r in R)),round(time.time()-t0),'s, pire poignet %.0f à-coup %.0f contact %.2f'%tuple(max(r[5][i] for r in R) for i in range(3)),flush=True)
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w'))
if __name__=='__main__': boucle(int(sys.argv[1]) if len(sys.argv)>1 else 2)
