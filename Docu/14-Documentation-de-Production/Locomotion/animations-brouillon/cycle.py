from rig import *
from scipy.interpolate import CubicSpline
import json,sys
N=32
SP={
"course":dict(v=16,stride=8.6,D=.25,zf=.62,A=.115,y0=-.045,lean=5,chest=5,yaw=10,sh=13,roll=3.5,dx=.05,wx=.30,
  thigh=[(.26,2),(.50,44),(.70,57),(.88,42)],knee=[(.26,92),(.50,104),(.70,72),(.88,30)],
  foot=[(.2,-72),(.45,-42),(.7,-6),(.9,6)],toe=-58,c0=5,arm=40,arm0=2,elb=(92,106),neck=.8),
"sprint":dict(v=19,stride=9.8,D=.225,zf=.62,A=.14,y0=-.045,lean=8,chest=9,yaw=12,sh=16,roll=4,dx=.05,wx=.30,
  thigh=[(.24,2),(.48,56),(.68,72),(.87,48)],knee=[(.24,104),(.48,122),(.68,84),(.87,30)],
  foot=[(.2,-78),(.45,-48),(.7,-8),(.9,4)],toe=-66,c0=0,arm=56,arm0=0,elb=(90,112),neck=.85)}
def smooth(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def body(p,f):
    c=np.cos;t=2*np.pi
    fm=p["D"]+(.5-p["D"])/2-p.get("dy",.028)
    y=p["y0"]+p["A"]*c(2*t*(f-fm))
    z=-.05*np.sin(2*t*(f-p["D"]/2))  # avance / retient à chaque appui
    x=p["dx"]*c(t*(f-p["D"]/2))
    yaw=p["yaw"]*c(t*(f+.02)); roll=-p["roll"]*c(t*(f-p["D"]/2))
    pit=-p["lean"]+1.8*c(2*t*(f-.02))
    R=ry(yaw)@rx(pit)@rz(roll)
    return V(x,y,z),R
def stance(p,s,f):  # f phase propre 0..D ; renvoie cheville, rot pied
    u=f/p["D"]; z=-p["zf"]+p["stride"]*f
    if u<.2: pit=p["c0"]*(1-smooth(u/.2))
    else: pit=p["toe"]*smooth((u-.38)/.72)/smooth(.62/.72)
    x=p["wx"]*(1 if s=="R" else -1)
    R=ry(-4 if s=="R" else 4)@rx(pit)
    piv=V(x,GROUND,z+(.375 if pit>0 else -.375)); loc=V(0,-.1875,.375 if pit>0 else -.375)
    # le pivot (talon ou pointe) reste posé
    return piv+R@(V(0,.1875,.125)-loc),R,pit
def lt(p,f):
    t,R=body(p,f); return fk({"Root":(R,t),**{j:(np.eye(3),V(0,0,0)) for j in ORDER if j!="Root"}})["LT"]
def sag(p,s,f,fb):
    a,R,pit=stance(p,s,f); P,Rl=lt(p,fb); h=P+Rl@V(.3125 if s=="R" else -.3125,-.1875,0)
    d=a-h; dy,dz=-d[1],-d[2]; n=np.hypot(dy,dz); kn=2*np.arccos(min(n/(2*L),1)); return deg(np.arctan2(dz,dy))+deg(kn)/2,deg(kn),pit,a[0]-h[0]
def foot_target(p,s,f):  # f phase du corps
    off=0 if s=="R" else .5; q=(f-off)%1
    if q<=p["D"]: a,R,_=stance(p,s,q); return a,R,True
    S=1-p["D"]; e=1e-3
    if s not in p.setdefault("_c",{}):
        A=np.array(sag(p,s,p["D"],p["D"]+off)); A0=np.array(sag(p,s,p["D"]-e,p["D"]-e+off))
        B=np.array(sag(p,s,0,off)); B1=np.array(sag(p,s,e,e+off))
        da=(A-A0)/e*S; db=(B1-B)/e*S
        da=np.clip(da,-500,500); db=np.clip(db,-500,500)
        k=lambda keys,i:CubicSpline([0]+[a for a,_ in keys]+[1],[A[i]]+[b for _,b in keys]+[B[i]],bc_type=((1,da[i]),(1,db[i])))
        p["_c"][s]=(k(p["thigh"],0),k(p["knee"],1),k(p["foot"],2),A[3],B[3])
    c=p["_c"][s]; u=(q-p["D"])/S
    th,kn,pit=float(c[0](u)),max(3,float(c[1](u))),float(c[2](u)); x=c[3]+(c[4]-c[3])*smooth(u)+p.get('ecart',0)*(1 if s=='R' else -1)*np.sin(np.pi*u)**.8
    P,Rl=lt(p,f); h=P+Rl@V(.3125 if s=="R" else -.3125,-.1875,0)
    sh=th-kn
    a=h+V(x,-L*(np.cos(rad(th))+np.cos(rad(sh))),-L*(np.sin(rad(th))+np.sin(rad(sh))))
    R=ry(-4 if s=="R" else 4)@rx(pit)
    # jamais sous le sol
    low=min((a-R@V(0,.1875,.125)+R@V(0,-.1875,z))[1] for z in(-.375,.375))
    if low<GROUND+.03: a=a+V(0,GROUND+.03-low,0)
    return a,R,False
def haut(p,f):
    t=2*np.pi; pos,R=body(p,f); T={}
    cy=-p["sh"]*np.cos(t*(f-.035)); cp=-(p["lean"]+p["chest"])+2.2*np.cos(2*t*(f-.09))
    U=ry(cy)@rx(cp)@rz(1.5*np.cos(t*(f-p["D"]/2-.05))); H=ry(cy*.12)@rx(cp*(1-p["neck"])-1.5)
    T={"pos":pos,"R":R,"U":U,"H":H}
    for s,off in(("R",0),("L",.5)):
        g=1 if s=="R" else -1
        w=-np.cos(t*(f-off-.03)); w=np.sign(w)*abs(w)**.9
        sh=p["arm0"]+p["arm"]*w-cp*.5
        e=p["elb"][0]+(p["elb"][1]-p["elb"][0])*(.5+.5*(-np.cos(t*(f-off-.09))))+6*np.sin(t*(f-off-.03))
        fwd=max(0,w)
        T[s+"S"]=ry(g*10*fwd)@rx(sh)@rz(g*(9+3*(1-fwd))); T[s+"E"]=ry(g*16*fwd)@rx(e); T[s+"W"]=rx(-6*np.cos(t*(f-off-.12)))
    return T
Z=V(0,0,0)
def compose(T,feet):
    pose={j:(np.eye(3),Z) for j in ORDER}; info={}
    pose["Root"]=(T["R"],T["pos"]); pose["Waist"]=(T["R"].T@T["U"],Z); pose["Neck"]=(T["U"].T@T["H"],Z)
    for s in "RL":
        for k in "SEW": pose[s+k]=(T[s+k],Z)
    lt_=fk(pose)["LT"]
    for s in "RL":
        a,Rf=feet[s]; r=leg(lt_,s,a,Rf,.05); info[s]=r[3]
        for k,q in zip("HKA",r[:3]): pose[s+k]=(q,Z)
    return pose,info
def make(p,n=N):
    out=[];info=[]
    for i in range(n):
        f=i/n; F={}; c={}
        for s in "RL": a,Rf,c[s]=foot_target(p,s,f); F[s]=(a,Rf)
        pose,st=compose(haut(p,f),F); out.append(pose); info+=[(i,s,c[s],st[s]) for s in "RL"]
    return out,info
def check(name,p,F,info):
    n=len(F); Ps=[fk(x) for x in F]
    y=[P["LT"][0][1] for P in Ps]
    print(name,"bassin y %.2f..%.2f"%(min(y),max(y)),"allongement max appui %.3f vol %.3f"%(max(q[3] for q in info if q[2]),max(q[3] for q in info if not q[2])))
    low=min(corners(s+"F",P)[:,1].min() for P in Ps for s in "RL"); print(" pied bas %.3f"%low)
    kn=[deg(np.arccos(np.clip((np.trace(x["RK"][0])-1)/2,-1,1))) for x in F]; print(" genou D",np.round(kn).astype(int).tolist())
    an=[euler(x["RA"][0])[0] for x in F]; print(" cheville D",np.round(an).astype(int).tolist())
    # pointe d'appui : glisse
    worst=0
    for s in "RL":
        for i in range(n):
            j=(i+1)%n; a=[q for q in info if q[0]==i and q[1]==s][0][2]; b=[q for q in info if q[0]==j and q[1]==s][0][2]
            if a and b:
                f=lambda P:P[s+"F"][0]+P[s+"F"][1]@V(0,-.1875,-.375)
                d=f(Ps[j])-f(Ps[i])-V(0,0,p["stride"]/n); 
                if abs(f(Ps[i])[1]+3)<.01 and abs(f(Ps[j])[1]+3)<.01: worst=max(worst,np.linalg.norm(d[[0,2]]))
    print(" glisse/img %.3f"%worst)
    col={}
    for k,P in enumerate(Ps):
        for s in "RL":
            for part in(s+"LA",s+"H"):
                pr,Rr=P[part]; h=SIZE[part][1]/2
                for q in np.linspace(-h,h,7):
                    for t in("UT","LT","Head","RUL","LUL"):
                        d=inside(t,P,pr+Rr@V(0,q,0))+.12
                        if d>0: col[(part,t)]=max(col.get((part,t),0),d)
        for a,b in(("RLL","LLL"),("RF","LF"),("RUL","LUL"),("RF","LLL"),("LF","RLL")):
            for c in list(corners(a,P)): 
                d=inside(b,P,c)
                if d>.01: col[(a,b)]=max(col.get((a,b),0),d)
    print(" contacts",{k:round(v,2) for k,v in col.items()})
def pack(F): return [[ [round(float(x),5) for x in pose[j][0].ravel()] for j in ORDER]+[[round(float(x),4) for x in pose["Root"][1]]] for pose in F]
if __name__=="__main__":
    d={}
    for n,p in SP.items():
        F,info=make(p); check(n,p,F,info); d[n]=dict(stride=p["stride"],f=pack(F))
    json.dump(d,open("clips.json","w"),separators=(",",":"))
