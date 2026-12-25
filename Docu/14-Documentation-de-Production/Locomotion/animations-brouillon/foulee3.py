# Foulée reconstruite sur les courbes mesurées ; pieds plantés au sol, squelette du jeu
from resout import *
import pickle
from scipy.interpolate import CubicSpline, PchipInterpolator as Pc
C_=pickle.load(open("resolu.pkl","rb"))
P3={"course":dict(stride=9.6,D=.255,zf=.80,lean=17,pel=.45,toe=-66,c0=8,wx=.19,dleg=-6,kleg=1.20,ky=1.45,kh=.75,kr=1.15,A=.135,y0=-.115,ka=1.18),
    "sprint":dict(stride=9.5,D=.25,zf=.84,lean=24,pel=.45,toe=-68,c0=4,wx=.19,dleg=-7,kleg=1.14,ky=1.25,kh=.6,kr=1.1,A=.125,y0=-.13,ka=1.15)}
def ang(v): return deg(np.arctan2(-v[2],-v[1]))
def cale(nom):
    C,_=C_[nom]; p=P3[nom]; f=np.arange(256)/256; th=unit(base(f)@C["TH"]); sh=unit(base(f)@C["SH"]); p["mt"]=np.mean([ang(v) for v in unit(base(f)@C["TO"])*-1])
    z=np.array([-(np.sin(rad(ang(a)*p["kleg"]+p["dleg"]))+np.sin(rad(ang(b)*p["kleg"]+p["dleg"])))*L for a,b in zip(th,sh)]) # cheville G / hanche (arrière +)
    best=None
    for s in np.arange(.38,.56,.005):
        u=np.arange(0,p["D"]*.75,.01); zz=np.interp((s+u)%1,f,z,period=1); e=((zz-(-p["zf"]+.125+p["stride"]*u))**2).mean()
        if best is None or e<best[0]: best=(e,s)
    p["s"]=best[1]; print(nom,"pose G mesurée phase %.3f  erreur %.2f"%(best[1],best[0]**.5))
for n in P3: cale(n)
MO_={}
def D_(nom,n,s,f): # direction de l'os n, côté s, phase f (0 = pose du pied droit)
    C,_=C_[nom]; q=P3[nom]["s"]
    v=unit(base(np.atleast_1d(f-.5+q if s=="L" else f+q))@C[n])[0]
    if n in("UA","LA"): # bras : même mouvement, amplitude poussée
        if (nom,n) not in MO_: MO_[(nom,n)]=unit(base(np.arange(64)/64)@C[n]).mean(0)
        o=MO_[(nom,n)]; k=np.array([1.,P3[nom]["ka"],P3[nom]["ka"]]); v=o+(v-o)*k; v/=np.linalg.norm(v)
    return v if s=="L" else v*MIR
def centre(nom,n,f): C,_=C_[nom]; return unit(base(np.atleast_1d(f-.5+P3[nom]["s"]))@C[n])[0]
def corps3(nom,f):
    p=P3[nom]; to,ep,ha=[centre(nom,n,f) for n in("TO","EP","HA")]; t=2*np.pi
    pit=-p["lean"]+(deg(np.arctan2(to[2],to[1]))-(-abs(p["mt"])))*.9; ro=deg(np.arctan2(-to[0],to[1]))*p["kr"]; y=deg(np.arctan2(-ep[2],ep[0]))*p["ky"]; h=deg(np.arctan2(-ha[2],ha[0]))*p["kh"]; hr=deg(np.arcsin(np.clip(ha[1],-1,1)))
    fm=p["D"]+(.5-p["D"])/2-.03
    pos=V(.05*np.cos(t*(f-p["D"]/2)),p["y0"]+p["A"]*np.cos(2*t*(f-fm)),-.04*np.sin(2*t*(f-p["D"]/2)))
    R=ry(h)@rx(pit*p["pel"])@rz(np.clip(hr*.5,-5,5)); U=ry(y)@rx(pit)@rz(ro); return pos,R,U,pit,y
def bras3(nom,T,U,f,y):
    for s in "LR":
        g=lambda n,f:sum(D_(nom,n,s,f+d) for d in(-.015,0,.015))/3
        A,e=frame_(g("UA",f),g("LA",f)); 
        if s=="R" and np.linalg.det(A)<0: A[:,0]*=-1
        T[s+"S"]=U.T@A; T[s+"E"]=rx(e); de=(frame_(g("UA",f+.03),g("LA",f+.03))[1]-frame_(g("UA",f-.03),g("LA",f-.03))[1]); T[s+"W"]=rx(np.clip(-de*.35,-14,14))
def haut3(nom,f):
    pos,R,U,pit,y=corps3(nom,f); T={"pos":pos,"R":R,"U":U,"H":ry(y*.08)@rx(pit*.35-1)}; bras3(nom,T,U,f,y); return T
def lt3(nom,f): pos,R,*_=corps3(nom,f); return pos+R@V(0,-.1875,0),R
def hanche(nom,s,f): P,R=lt3(nom,f); return P+R@V(.3125 if s=="R" else -.3125,-.1875,0)
def appui3(p,s,q):
    u=q/p["D"]; z=-p["zf"]+p["stride"]*q; pit=p["c0"]*(1-smooth(u/.22)) if u<.22 else p["toe"]*smooth((u-.36)/.74)/smooth(.64/.74)
    R=ry(-5 if s=="R" else 5)@rx(pit); k=.375 if pit>0 else -.375; piv=V(p["wx"]*(1 if s=="R" else -1),GROUND,z+k); return piv+R@(V(0,.1875,.125)-V(0,-.1875,k)),R,pit
def libre(nom,s,f): # cheville mesurée
    p=P3[nom]; a=hanche(nom,s,f).copy()
    for n in("TH","SH"):
        v=D_(nom,n,s,f); t=ang(v)*p["kleg"]+p["dleg"]; lat=np.clip(v[0],-.14,.14); a+=L*np.array([lat,-np.cos(rad(t)),-np.sin(rad(t))])
    return a
PIED={"course":[(0,None),(.20,-78),(.45,-50),(.70,-10),(.88,8),(1,None)],"sprint":[(0,None),(.20,-88),(.45,-62),(.70,-14),(.88,6),(1,None)]}
def pied3(nom,s,f):
    p=P3[nom]; off=0 if s=="R" else .5; q=(f-off)%1
    if q<=p["D"]: a,R,_=appui3(p,s,q); return a,R,True
    S=1-p["D"]; u=(q-p["D"])/S; e=.004
    if (nom,s) not in PIED:
        a1,_,t1=appui3(p,s,p["D"]); a0,_,_=appui3(p,s,p["D"]-e); b1,_,t2=appui3(p,s,0); b2,_,_=appui3(p,s,e)
        m=lambda x:libre(nom,s,x+off); d1=a1-m(p["D"]); d2=b1-m(1.0)
        v1=((a1-a0)-(m(p["D"])-m(p["D"]-e)))/e*S; v2=((b2-b1)-(m(1+e)-m(1.0)))/e*S
        v1,v2=np.clip(v1,-4,4),np.clip(v2,-4,4)
        ks=PIED[nom]; PIED[(nom,s)]=(CubicSpline([0,.35,.75,1],[d1,d1*.25,d2*.35,d2],bc_type=((1,v1),(1,v2))),Pc([k for k,_ in ks],[t1]+[x for _,x in ks[1:-1]]+[t2]))
    c,pi=PIED[(nom,s)]; a=libre(nom,s,f)+c(u); sg=1 if s=="R" else -1
    a[0]+=sg*.13*np.sin(np.pi*u); R=ry(-5*sg)@rx(float(pi(u)))
    low=min((a-R@V(0,.1875,.125)+R@V(0,-.1875,z))[1] for z in(-.375,.375))
    if low<GROUND+.03: a=a+V(0,GROUND+.03-low,0)
    return a,R,False
def make3(nom,n=N):
    out=[];info=[]
    for i in range(n):
        f=i/n;F={};c={}
        for s in "RL": a,Rf,c[s]=pied3(nom,s,f); F[s]=(a,Rf)
        pose,st=compose(haut3(nom,f),F); out.append(pose); info+=[(i,s,c[s],st[s]) for s in "RL"]
    return out,info
if __name__=="__main__":
    from sheet import sheet
    for n in P3:
        F,i=make3(n); check(n,P3[n],F,i); sheet(n,F,f"{n}3_dos.png",view="dos",step=2); sheet(n,F,f"{n}3_cote.png",step=2)
