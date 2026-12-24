from cycle import *
from scipy.spatial.transform import Rotation as Ro, Slerp
def sl(A,B,u): return Slerp([0,1],Ro.from_matrix([A,B]))([float(np.clip(u,0,1))]).as_matrix()[0]
def mixT(A,B,u): return {k:(A[k]*(1-u)+B[k]*u if k=="pos" else sl(A[k],B[k],u)) for k in A}
def keys(ts,vals): # spline monotone par clés
    from scipy.interpolate import PchipInterpolator as Pc
    c=Pc(ts,np.array(vals,float)); return lambda t:c(np.clip(t,ts[0],ts[-1]))
def flat(x,z,y=0,pit=0,yaw=0,side="R"):
    """cheville pour un pied dont la semelle est centrée en x,z ; pit : pivot sur pointe (<0) ou talon (>0)"""
    R=ry(yaw)@rx(pit); q=.375 if pit>0 else -.375
    piv=V(x,GROUND+y,z)+ry(yaw)@V(0,0,q); return piv+R@(V(0,.1875,.125)-V(0,-.1875,q)),R
IDLE=dict(L=(-.33,-.10,8),R=(.33,.12,-8))
REPOS={"pos":V(0,-.05,0),"R":ry(-3)@rx(-1),"U":ry(1)@rx(-2),"H":rx(-1),"RS":rx(3)@rz(7),"LS":rx(1)@rz(-7),"RE":rx(12),"LE":rx(15),"RW":np.eye(3),"LW":np.eye(3)}
FPS=30
def swing(A,B,u,h,pits):
    """vol : A,B=(x,z,yaw,pit) semelle ; h hauteur ; pits=clé du tangage"""
    w=u*u*(3-2*u); x=A[0]+(B[0]-A[0])*w; z=A[1]+(B[1]-A[1])*w; yw=A[2]+(B[2]-A[2])*w
    y=h*np.sin(np.pi*u)**1.2
    return flat(x,z,y,float(keys(*zip(*pits))(u)),yw)
# ---------- départ course ----------
def depart(p,V0=17.,tc=.27,n=14):
    S=lambda t:V0*(t-(1-np.exp(-9*t))/9)   # studs parcourus (accélération réelle du jeu)
    out=[];dist=[];inf=[]
    t_to=.185
    for i in range(n):
        t=i/FPS; s=S(t); dist.append(s)
        f=.5+(s-S(tc))/p["stride"]; C=haut(p,f%1)
        if t<tc:
            # charge sur la jambe droite (genou plié), bassin en avance, puis extension
            k=lambda ts,v:float(keys(ts,v)(t))
            T=dict(REPOS); T["pos"]=V(k([0,.06,.2,tc],[0,.07,.05,0]),k([0,.07,.185,tc],[-.05,-.23,-.10,-.16]),k([0,.07,.18,tc],[0,-.10,-.06,0]))
            T["R"]=ry(k([0,.08,tc],[-3,8,-10]))@rx(k([0,.08,.2,tc],[-1,-12,-10,-6]))
            pc=k([0,.08,.17,tc],[-2,-14,-24,-17]); T["U"]=ry(k([0,.1,tc],[1,-6,13]))@rx(pc); T["H"]=rx(pc*.25-1.5)
            u=smooth(t/.2)
            for q in("RS","RE","RW","LS","LE","LW"): T[q]=sl(REPOS[q],C[q],u)
            T=mixT(T,C,smooth((t-.17)/.10)*.6)
        else: T=mixT(prev,C,smooth((t-tc)/.16)) if t<tc+.16 else C
        F={}
        x0,z0,y0=IDLE["R"]
        if t<=t_to:
            pit=p["toe"]*.95*smooth((t-.05)/(t_to-.05)); F["R"]=flat(x0,z0+s,0,pit,y0)
        else:
            a,R,_=foot_target(p,"R",f%1); 
            u=smooth((t-t_to)/.10); a0,R0=flat(x0,z0+S(t_to)+(s-S(t_to))*.35,.25*smooth((t-t_to)/.06),p["toe"]*.95,y0)
            F["R"]=(a0*(1-u)+a*u,sl(R0,R,u))
        x1,z1,y1=IDLE["L"]; tl=.025
        if t<=tl: F["L"]=flat(x1,z1+s,0,0,y1)
        elif t<tc:
            u=(t-tl)/(tc-tl); A=(x1,z1+s*(1-smooth(u*1.6)),y1); B=(-p["wx"],-p["zf"]-(S(tc)-s)*0,4)
            F["L"]=swing(A,B,u,.62,[(0,0),(.25,-32),(.6,-8),(.85,8),(1,p["c0"])])
        else: a,R,_=foot_target(p,"L",f%1); F["L"]=(a,R)
        pose,st=compose(T,F); out.append(pose); inf.append(st)
        if t<tc: prev=T
    return out,dist,inf,((.5+(dist[-1]-S(tc))/p["stride"])%1)
# ---------- freinage ----------
def freinage(p,V0=16.,n=27,rate=11.):
    S=lambda t:V0/rate*(1-np.exp(-rate*t)); f0=.40; out=[];inf=[]; tl=.085; tr0=.0; tr1=.27
    C0=haut(p,f0); aR0,RR0,_=foot_target(p,"R",f0); aL0,RL0,_=foot_target(p,"L",f0)
    xl,zl,yl=IDLE["L"]; xr,zr,yr=IDLE["R"]; tot=V0/rate
    zp=-.46; zc=zp-(tot-S(tl)); zr=.34; ta,tb=.40,.62
    for i in range(n):
        t=i/FPS; s=S(t); k=lambda ts,v:float(keys(ts,v)(t))
        T={}
        T["pos"]=V(k([0,.1,.2,.38,.6,.87],[C0["pos"][0],-.05,-.08,.05,.015,0]),
            k([0,.085,.17,.36,.52,.87],[C0["pos"][1],-.27,-.44,-.24,-.07,-.05]),
            k([0,.085,.17,.37,.60,.87],[C0["pos"][2],.05,.10,-.10,.02,0]))
        T["R"]=ry(k([0,.12,.3,.5,.87],[euler(C0["R"])[1],-12,-5,2,-3]))@rx(k([0,.1,.2,.38,.6,.87],[-5,5,9,-3,0,-1]))@rz(k([0,.15,.32,.5,.87],[0,-3,2,0,0]))
        pc=k([0,.1,.23,.45,.62,.87],[-(p["lean"]+p["chest"]),-13,-21,4,-3.5,-2]); T["U"]=ry(k([0,.17,.4,.62,.87],[euler(C0["U"])[1],-9,6,-1,1]))@rx(pc); T["H"]=rx(pc*.35-1)
        # bras : partent encore vers l'avant, puis retombent après le buste
        def arm(j,ts,v): return [k(ts,[q[c] for q in v]) for c in range(3)]
        ts=[0,.12,.29,.52,.70,.87]
        e=lambda j:euler(C0[j]); add=lambda j,l:[e(j)]+l
        T["RS"]=(lambda a:ry(a[1])@rx(a[0])@rz(a[2]))(arm("RS",ts,add("RS",[(10,4,15),(24,4,18),(-9,0,10),(7,0,8),(3,0,7)])))
        T["LS"]=(lambda a:ry(a[1])@rx(a[0])@rz(a[2]))(arm("LS",ts,add("LS",[(-22,0,-18),(12,-4,-20),(-4,0,-10),(4,0,-8),(1,0,-7)])))
        T["RE"]=rx(k(ts,[e("RE")[0],86,58,20,9,12])); T["LE"]=rx(k(ts,[e("LE")[0],72,64,24,12,15])); T["RW"]=rx(k(ts,[e("RW")[0],-6,-10,8,-2,0])); T["LW"]=rx(k(ts,[e("LW")[0],-6,-10,8,-2,0]))
        F={}
        if t<tl:
            u=smooth(t/tl); a1,R1=flat(xl,zc,0,12,yl); F["L"]=(aL0*(1-u)+a1*u,sl(RL0,R1,u))
        elif t<ta: F["L"]=flat(xl,zc+(s-S(tl)),0,12*(1-smooth((t-tl)/.06)),yl)
        else:
            u=min(1,(t-ta)/(tb-ta)); F["L"]=swing((xl,zp,yl),(xl,zl,yl),u,.17,[(0,0),(.25,10),(.6,-12),(1,0)])
        if t<tr1:
            u=t/tr1; a1,R1=flat(xr,zr,0,-14,yr); w=smooth(u); a=aR0*(1-w)+a1*w; a=a+V(0,.18*np.sin(np.pi*u),0)
            F["R"]=(a,sl(RR0,R1,smooth(u*1.1)))
        else: F["R"]=flat(xr,zr,0,-14*(1-smooth((t-tr1)/.09)),yr)
        for q in "RL":
            a,R=F[q]; low=min((a-R@V(0,.1875,.125)+R@V(0,-.1875,z))[1] for z in(-.375,.375))
            if low<GROUND: F[q]=(a+V(0,GROUND-low,0),R)
        pose,st=compose(T,F); out.append(pose); inf.append(st)
    return out,[S(i/FPS) for i in range(n)],inf
def rep(name,F,inf):
    Ps=[fk(x) for x in F]
    for s in "RL":
        print(name,s,"genou",[round(deg(np.arccos(np.clip((np.trace(x[s+"K"][0])-1)/2,-1,1)))) for x in F]," reach max %.3f"%max(q[s] for q in inf))
    print("  bassin y",[round(float(P["LT"][0][1]),2) for P in Ps]); print("  bas",round(min(corners(s+"F",P)[:,1].min() for P in Ps for s in "RL"),3))
    col={}
    for P in Ps:
        for s in "RL":
            for part in(s+"LA",s+"H"):
                pr,Rr=P[part]
                for q in np.linspace(-1,1,7):
                    for t in("UT","LT","Head","RUL","LUL"):
                        d=inside(t,P,pr+Rr@V(0,q*SIZE[part][1]/2,0))+.12
                        if d>0: col[(part,t)]=max(col.get((part,t),0),round(d,2))
        for a,b in(("RLL","LLL"),("RF","LF"),("RUL","LUL"),("RF","LLL"),("LF","RLL")):
            d=max(inside(b,P,c) for c in corners(a,P)); 
            if d>.01: col[(a,b)]=max(col.get((a,b),0),round(d,2))
    print("  contacts",col)
if __name__=="__main__":
    from sheet import sheet
    p=SP["course"]
    A,da,i,ph=depart(p); rep("depart",A,i); sheet("depart",A,"depart_cote.png",cols=7)
    B,db,i=freinage(p); rep("frein",B,i); sheet("frein",B,"frein_cote.png",cols=9)
    d=json.load(open("clips.json")); d["depart"]=dict(f=pack(A),dist=da,phase=ph); d["freinage"]=dict(f=pack(B),dist=db); json.dump(d,open("clips.json","w"),separators=(",",":")); print([round(x,2) for x in da],ph)
