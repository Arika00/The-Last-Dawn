# Foulée reconstruite sur les courbes mesurées ; pieds plantés au sol, squelette du jeu
from resout import *
import pickle
from scipy.interpolate import CubicSpline, PchipInterpolator as Pc
C_=pickle.load(open("resolu.pkl","rb"))
P3={"course":dict(stride=9.6,D=.25,zf=.72,lean=16,pel=.42,toe=-64,c0=8,wx=.19,dleg=-7,kleg=1.18,ky=1.4,kh=.75,kr=1.1,A=.115,y0=-.03,ka=1.12,serre=1.,it=.55,tete=-3),
    "sprint":dict(stride=10.0,D=.235,zf=.72,lean=27,pel=.50,toe=-70,c0=2,wx=.17,dleg=-9,kleg=1.18,ky=1.15,kh=.6,kr=.9,A=.075,y0=-.05,ka=1.22,serre=1.15,it=.75,tete=-7)}
# légère différence gauche / droite : (amplitude bras, retard bras, ouverture du coude, levée de cuisse)
ASY={"L":(1.05,.010,.03,1.02),"R":(.95,-.008,-.02,.98)}
def serre(u,w,sg,k,it=.45):
    """ramène la main vers le torse quand l'avant-bras passe devant : coude plus fermé, bras moins avancé"""
    u=u/np.linalg.norm(u); w=w/np.linalg.norm(w); av=smooth((-w[2]-.15)/.6)*k
    u=u.copy(); u[2]+=.42*av; u[0]+=sg*.06*av; u/=np.linalg.norm(u)
    e=deg(np.arccos(np.clip(u@w,-1,1))); but=108; e2=e+(but-e)*av*.85 # coude visé quand la main est devant
    c=w-(u@w)*u; c/=max(np.linalg.norm(c),1e-6); c=c+np.array([-sg*it*av**3,0,-.35*av]); c-=(c@u)*u; c/=np.linalg.norm(c)
    w=np.cos(rad(e2))*u+np.sin(rad(e2))*c; return u,w/np.linalg.norm(w)
def degage(u,w,sg,U,marge=.19):
    """écarte le coude juste assez pour que l'avant-bras et la main ne touchent pas le buste"""
    h=np.array([.625,.75,.375])+marge; u=u/np.linalg.norm(u); w=w/np.linalg.norm(w)
    def prof(k):
        a=u+U@np.array([sg*k,0,0]); a/=np.linalg.norm(a); b=w+U@np.array([sg*k*.8,0,0]); b/=np.linalg.norm(b)
        ps=np.array([U.T@(a*.9375+b*t) for t in np.linspace(.15,1.35,9)])+np.array([sg*.8125,.5625,0]); return np.max(np.min(h-np.abs(ps),1)),a,b
    if prof(0)[0]<=0: return u,w
    lo,hi=0.,1.2
    for _ in range(14): m=(lo+hi)/2; lo,hi=(lo,m) if prof(m)[0]<=0 else (m,hi)
    return prof(hi)[1:]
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
        o=MO_[(nom,n)]; ka=P3[nom]["ka"]*ASY[s][0]; k=np.array([1.,ka,ka]); v=o+(v-o)*k; v/=np.linalg.norm(v)
    return v if s=="L" else v*MIR
def centre(nom,n,f): C,_=C_[nom]; return unit(base(np.atleast_1d(f-.5+P3[nom]["s"]))@C[n])[0]
def corps3(nom,f):
    p=P3[nom]; to,ep,ha=[centre(nom,n,f) for n in("TO","EP","HA")]; t=2*np.pi
    pit=-p["lean"]+(deg(np.arctan2(to[2],to[1]))-(-abs(p["mt"])))*.9; ro=deg(np.arctan2(-to[0],to[1]))*p["kr"]; y=deg(np.arctan2(-ep[2],ep[0]))*p["ky"]; h=deg(np.arctan2(-ha[2],ha[0]))*p["kh"]; hr=deg(np.arcsin(np.clip(ha[1],-1,1)))
    fm=p["D"]+(.5-p["D"])/2-.03
    pos=V(.05*np.cos(t*(f-p["D"]/2))+.012*np.sin(2*t*f),p["y0"]+p["A"]*(np.cos(2*t*(f-fm))+.10*np.cos(t*(f-fm))),-.04*np.sin(2*t*(f-p["D"]/2)))
    R=ry(h)@rx(pit*p["pel"])@rz(np.clip(hr*.5,-5,5)); U=ry(y)@rx(pit)@rz(ro); return pos,R,U,pit,y
# --- bras réglés de face : coude près des côtes, main à hauteur de poitrine devant, avant-bras tenu derrière
# (balancier arrière, avant ; ouverture du coude arrière, avant ; flexion arrière, passage, avant ; avant-bras vers l'intérieur arrière, avant)
BR={"course":dict(th=(-54,-4),ab=(19,13),el=(92,88,126),io=(-4,46),pic=.80),
    "sprint":dict(th=(-68,2),ab=(20,13),el=(90,86,126),io=(-4,46),pic=.80)}
def bras_t(th,ab,el,io,sg):
    """repère du buste : th balancier (avant +), ab ouverture du coude, el flexion, io avant-bras vers l'intérieur"""
    a,t=rad(ab),rad(th); u=np.array([sg*np.sin(a),-np.cos(a)*np.cos(t),-np.cos(a)*np.sin(t)])
    fw=np.array([0,np.sin(t),-np.cos(t)]); fw=fw-(fw@u)*u; fw/=np.linalg.norm(fw); inn=np.array([-sg,0,0.]); inn=inn-(inn@u)*u-((inn-(inn@u)*u)@fw)*fw; inn/=np.linalg.norm(inn)
    c=np.cos(rad(io))*fw+np.sin(rad(io))*inn; return u,np.cos(rad(el))*u+np.sin(rad(el))*c
def bras_f(nom,s,f):
    b=BR[nom]; k,ret,_,_=ASY[s]; q=2*np.pi*(f+ret-b["pic"]-(.5 if s=="R" else 0)); av=.5+.5*np.cos(q-.18*np.sin(q)); l=.5+.5*np.cos(q-.35)
    m=sum(b["th"])/2; th=m+(b["th"][0]+(b["th"][1]-b["th"][0])*av-m)*k; e0,e1,e2=b["el"]; el=e0*(1-l)+e2*l-(e0*.5+e2*.5-e1)*4*l*(1-l)
    return th,b["ab"][0]+(b["ab"][1]-b["ab"][0])*av,el,b["io"][0]+(b["io"][1]-b["io"][0])*smooth((l-.5)/.5)
def bras3(nom,T,U,f,y):
    for s in "LR":
        sg=-1 if s=="L" else 1; g=lambda f:bras_t(*bras_f(nom,s,f),sg); u,w=degage(*[U@x for x in g(f)],sg,U); A,e=frame_(u,w); T[s+"S"]=U.T@A; T[s+"E"]=rx(e)
        de=bras_f(nom,s,f-.02)[2]-bras_f(nom,s,f-.08)[2]; T[s+"W"]=rx(np.clip(-de*.5,-16,16)+4)
def bras3_mesure(nom,T,U,f,y):
    p=P3[nom]
    for s in "LR":
        sg=-1 if s=="L" else 1; _,ret,ouv,_=ASY[s]
        def g(f):
            u,w=(sum(D_(nom,n,s,f+ret+d) for d in(-.015,0,.015))/3 for n in("UA","LA")); u=u+np.array([sg*(.02+ouv),0,0]); return degage(*serre(u,w,sg,p["serre"],p["it"]),sg,U)
        A,e=frame_(*g(f)); T[s+"S"]=U.T@A; T[s+"E"]=rx(e)
        de=frame_(*g(f-.02))[1]-frame_(*g(f-.08))[1]; T[s+"W"]=rx(np.clip(-de*.55,-20,20)-4) # la main suit avec un temps de retard
def haut3(nom,f):
    p=P3[nom]; pos,R,U,pit,y=corps3(nom,f); t=2*np.pi
    H=ry(y*.04+1.2*np.sin(t*(f-.1)))@rx(p["tete"]+1.6*np.sin(2*t*(f-.08)))@rz(1.0*np.sin(t*(f-.2))); T={"pos":pos,"R":R,"U":U,"H":H}; bras3(nom,T,U,f,y); return T
def lt3(nom,f): pos,R,*_=corps3(nom,f); return pos+R@V(0,-.1875,0),R
def hanche(nom,s,f): P,R=lt3(nom,f); return P+R@V(.3125 if s=="R" else -.3125,-.1875,0)
def appui3(p,s,q):
    u=q/p["D"]; z=-p["zf"]+p["stride"]*q; pit=p["c0"]*(1-smooth(u/.22)) if u<.22 else p["toe"]*smooth((u-.36)/.74)/smooth(.64/.74)
    R=ry(-5 if s=="R" else 5)@rx(pit); k=.375 if pit>0 else -.375; piv=V(p["wx"]*(1 if s=="R" else -1),GROUND,z)+ry(-5 if s=="R" else 5)@V(0,0,k); return piv+R@(V(0,.1875,.125)-V(0,-.1875,k)),R,pit
def libre(nom,s,f): # cheville mesurée
    p=P3[nom]; a=hanche(nom,s,f).copy()
    for n in("TH","SH"):
        v=D_(nom,n,s,f); t=ang(v)*p["kleg"]*(ASY[s][3] if n=="TH" else 1)+p["dleg"]; lat=np.clip(v[0],-.14,.14); a+=L*np.array([lat,-np.cos(rad(t)),-np.sin(rad(t))])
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
