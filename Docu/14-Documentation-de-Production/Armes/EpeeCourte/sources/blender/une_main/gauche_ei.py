import json,sys
from gestes_cc import *
from gauche9 import cout,prep,K
from scipy.interpolate import PchipInterpolator as PI
SRC=dict(ESTOC=milieu,IMPARABLE=imparable); TT=dict(ESTOC=[.10,.18,.26,.33,.40,.47,.55,.64,.74,.86],IMPARABLE=[.12,.28,.44,.60,.72,.80,.88,.98,1.10,1.22,1.36])
def go(a):
    n,sd=a; c=SRC[n](); D=prep(c); N=D[0]; tt=np.arange(N)/60; rn=np.random.default_rng(sd); T_=np.array(TT[n]); f0=[c.f[k](tt) for k in K]; tk=np.concatenate([[0],T_,[c.dur]]); E=(.2,.2,.2,.45,.45)
    ev=lambda x:[f0[i]+PI(tk,np.concatenate([[0],x[i],[0]]))(tt) for i in range(5)]; W=np.array([.3,.3,.3,.05,.05])[:,None]
    cc_=lambda x:cout(D,ev(x))+(W*np.abs(x)).sum()+.3*(W*np.abs(np.diff(x,axis=1))).sum(); x=np.zeros((5,len(T_))); b=cc_(x); d0=cout(D,ev(x),True); X,B=x,b; IT=16000
    for i in range(IT):
        fr=1-i/IT; y=x.copy()
        for _ in range(rn.integers(1,4)): k=rn.integers(5); y[k,rn.integers(len(T_))]+=rn.normal()*E[k]*(.1+fr)
        y[:3]=np.clip(y[:3],-.8,.8); y[3:]=np.clip(y[3:],-2,2); q=cc_(y)
        if q<b or rn.random()<math.exp((b-q)/(.25*fr*fr+1e-3)):
            x,b=y,q
            if b<B: X,B=x,b
    z=ev(X); ks=sorted(set(np.round(np.concatenate([np.arange(.06,c.dur-.03,.06)]),3))); return n,B,d0,cout(D,z,True),{k:[[float(t),round(float(np.interp(t,tt,z[i])),3)] for t in ks] for i,k in enumerate(K)}
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as P: R=P.map(go,[(n,s) for n in SRC for s in(1,2)],chunksize=1)
    A=json.load(open('prises.json'))
    for n in SRC: r=min((r for r in R if r[0]==n),key=lambda r:r[1]); print(n,[round(float(x),2) for x in r[2]],'->',[round(float(x),2) for x in r[3]]); A.setdefault(n,{}).update(r[4])
    json.dump(A,open('prises.json','w'))
