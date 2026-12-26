# gestes relatifs (esquives, défense), course, marche : contrôles et réglages
import bcl
from bcl_coups import *
import course_cc
def dur(R): return R.dur
if __name__=='__main__':
    for n,R in rel_cc.R.items():
        if n in('Pied','Epaule'): continue
        for g in('DROITE','GAUCHE','HAUT'):
            V=[]; 
            for i in range(int(R.dur*30)+1):
                v=dict(G[g]); 
                for k,f in R.f.items(): v[k]+=float(f(min(i/30,R.dur)))
                V.append(v)
            S=scene(V); q=np.repeat(np.array([GB[g]],float),len(V),0); c,D,B,_=cout(S,q,None,True); bad={a:(round(float(x.max()),2),round(int(x.argmax())/30,2)) for a,x in D.items() if x.max()>.05}
            if bad: print(n,g,round(float(c.sum()),1),bad)
    for nom,cy in(('course',course_cc.course),('sprint',course_cc.sprint)):
        N=24; ph=np.arange(N)/N; S=scene([cy(p) for p in ph]); ref=cible([(-1.12+.0*math.cos(2*math.pi*p),.42+.06*math.cos(2*math.pi*(p+.05)),-.50-.12*math.cos(2*math.pi*p),58,-2) for p in ph])
        W=np.stack([np.ones(N),np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)],1); q0,_=statique(rep(une(S,0),1) if 0 else une(S,0),{a:x[:1] for a,x in ref.items()},GB['REPOS']); K=np.zeros((3,6)); K[0]=q0; rng=np.random.default_rng(3)
        def tot(K): q=W@K; c,_,B,_=cout(S,q,ref,True); return float(c.sum())+.5*acc({a:np.concatenate([x,x[:2]]) for a,x in B.items()},np.concatenate([q,q[:2]]))
        best=tot(K)
        for i in range(6000):
            K2=K+rng.normal(size=(3,6))*np.array([[.1,.1,.1,12,12,4],[.06,.06,.06,6,6,2],[.06,.06,.06,6,6,2]])*(rng.random((3,6))<.3)*(1 if i<2500 else .3); x=tot(K2)
            if x<best: best,K=x,K2
        c,D,B,_=cout(S,W@K,ref,True); print(nom,round(best,2),np.round(K,3).tolist(),{a:round(float(x.max()),2) for a,x in D.items() if x.max()>.02})
