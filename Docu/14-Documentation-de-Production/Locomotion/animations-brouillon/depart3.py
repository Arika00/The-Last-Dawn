# Départ reconstruit sur les mesures de la vidéo ; f = image vidéo - 60
from depart2 import *
import foulee3
from foulee3 import serre,degage,bras_t,P3,haut3,pied3,ang
from resout_dep import bs
import pickle
M=pickle.load(open("depart_mes.pkl","rb"))
q3=P3["course"]; STR=q3["stride"]; RC=10.6; T_=18.7
def m(n,f): v=sum((bs(60+max(f,6)+d)@M[n])[0]/np.linalg.norm((bs(60+max(f,6)+d)@M[n])[0]) for d in(-.7,0,.7)); return v/np.linalg.norm(v)
LEAN=K([(5,-2),(8,-15),(11.5,-31),(14.5,-39),(19,-38),(22,-33),(26,-32),(28.3,-27),(33,-24),(36.3,-19)])
BASY3=K([(5,-.05),(8,-.20),(11.5,-.40),(14,-.40),(18,-.26),(21,-.17),(23.8,-.25),(26.6,-.10),(28.3,-.10),(30.4,-.20),(34.2,.0),(36.3,-.08),(40,-.16)])
def corps_m(f,d):
    to,ep,ha=m("TO",f),m("EP",f),m("HA",f); s=lambda k:float(FN[k](f)[0]); g=smooth((f-5)/3)
    a=deg(np.arctan2(to[2],to[1])); pit=float(LEAN(f)[0]); ro=deg(np.arctan2(-to[0],to[1]))*g*1.1; y=deg(np.arctan2(-ep[2],ep[0]))*(g*.95+.05); h=deg(np.arctan2(-ha[2],ha[0]))*.6*(.3+.7*g)
    T={"pos":V(s("bx"),float(BASY3(f)[0]),s("bz")),"R":ry(h)@rx(pit*.5)@rz(ro*.45)}; U=ry(y)@rx(pit)@rz(ro); T["U"]=U; T["H"]=ry(y*.06)@rx(pit*.38-1)@rz(ro*.15)
    for S,u0,f0 in(("L","GU","GF"),("R","DU","DF")):
        k=smooth((f-6)/4); u=m(S+"UA",f)*k+np.array(FN[u0](5))*(1-k); w=m(S+"LA",f)*k+np.array(FN[f0](5))*(1-k)
        sg=-1 if S=='L' else 1; a=U.T@(u/np.linalg.norm(u)); b=U.T@(w/np.linalg.norm(w)) # mesure -> repère du buste, coudes ramenés près des côtes
        ab=deg(np.arcsin(np.clip(sg*a[0],-1,1))); th=deg(np.arctan2(-a[2],-a[1])); th=max(th,-78) if th<60 else -78; el=deg(np.arccos(np.clip(a@b,-1,1))); av=smooth((th+45)/50)
        ab=11+min(max(ab-11,0),60)*.25; el=el+(112-el)*av*.75*smooth((f-14)/4) if el<112 else 112+(el-112)*.3; el=max(el,18+55*smooth((f-8)/5)); u,w=[U@x for x in bras_t(th,ab,el,-4+42*smooth((av-.45)/.5),sg)]; u,w=degage(u,w,sg,U); A,e=frame_(u,w); T[S+"S"]=U.T@A; T[S+"E"]=rx(e); T[S+"W"]=rx(-6)
    return T
def hip(T,s): P=T["pos"]+T["R"]@V(0,-.1875,0); return P+T["R"]@V(.3125 if s=="R" else -.3125,-.1875,0)
def jambe(T,s,f):
    a=hip(T,s).copy()
    for n in("TH","SH"): v=m(s+n,f); t=ang(v)*q3["kleg"]+q3["dleg"]*smooth((f-6)/10); t*=(1-.30*smooth((f-11)/3)*(1-smooth((f-19)/3))) if s=='R' and n=='SH' else 1; a+=L*np.array([np.clip(v[0],-.16,.16),-np.cos(rad(t)),-np.sin(rad(t))])
    return a
DL,DR,DL2=.62,3.0,6.6
EV=[(7,0),(11.5,d2t(DC,DL)),(22,d2t(DC,DR)),(28.3,d2t(DC,DL2)),(36.3,d2t(DC,RC)),(36.3+T_/2,d2t(DC,RC+STR/2))]
PAS={"L":[(0,-.33,-.10,8,.04),(DL,-.40,-.42,6,1.7),(DL2,-.34,-.65,5,1.7),(RC+STR/2,-.19,-.80,5,1.65)],
     "R":[(0,.46,.30,-14,1.45),(DR,.40,-.55,-7,1.7),(RC,.19,-.80,-5,1.65),(RC+STR,.19,-.8,-5,1.65)]}
FIN=(RC-.8,RC+1.6)
F_=Pc([e[1] for e in EV],[e[0] for e in EV]); vid=lambda t:float(F_(min(t,EV[-1][1])))
D2T=[DC(q) for q in np.linspace(0,2,2001)]; tt=lambda d:float(np.interp(d,D2T,np.linspace(0,2,2001)))
def etat(d):
    f=vid(tt(d)); T=corps_m(f,d); w=smooth((d-FIN[0])/(FIN[1]-FIN[0])); ph=((d-RC)/STR)%1
    if w>0: T=mixT(T,haut3("course",ph),w)
    return f,T,w,ph
def sol(q,d,k): dp,x,zr,yw,off=q; zw=zr-dp if k else zr; return appui(x,zw,d,yw,off,0 if k==0 else 7,min(.95,off-zr) if k==0 else .95)
C_={}; KA,KB=.8,.35
def pied(s,d):
    f,T,w,ph=etat(d); LL=PAS[s]; k=max(j for j,q in enumerate(LL) if q[0]<=d+1e-9); q=LL[k]; zw=q[2]-q[0] if k else q[2]; doff=q[4]-zw
    if d<=doff or k==len(LL)-1: (a,R),_=sol(q,d,k)
    else:
        nx=LL[k+1]; t0,t1=tt(doff),tt(nx[0]); u=(tt(d)-t0)/(t1-t0); e=.006
        if (s,k) not in C_:
            l=lambda t:(lambda dd:jambe(etat(dd)[1],s,vid(t)))(DC(t)); A=lambda t:sol(q,DC(t),k)[0][0]; B=lambda t:sol(nx,DC(t),k+1)[0][0]
            d1,d2=A(t0)-l(t0),B(t1)-l(t1); S=t1-t0; v1=np.clip(((A(t0)-A(t0-e))-(l(t0)-l(t0-e)))/e*S,-3,3); v2=np.clip(((B(t1+e)-B(t1))-(l(t1+e)-l(t1)))/e*S,-3,3)
            if k==0 and s=="L": C_[(s,k)]=None
            elif k==0: C_[(s,k)]=CubicSpline([0,.3,.65,1],[d1,d1*KA,d1*KB+d2*.35,d2],bc_type=((1,v1*.6),(1,v2)))
            else: C_[(s,k)]=CubicSpline([0,.4,.75,1],[d1,d1*.2+d2*.1,d2*.4,d2],bc_type=((1,v1),(1,v2)))
        if C_[(s,k)] is None: (a,R)=vol((q[1],q[4],q[3],0),(nx[1],nx[2],nx[3],7),u,.12,-20); R=ry(q[3]+(nx[3]-q[3])*u)@rx(float(K([(0,0),(.4,-20),(.75,-10),(1,0)])(u)[0]))
        else:
            a=jambe(T,s,vid(tt(d)))+C_[(s,k)](u); a[0]+=(1 if s=="R" else -1)*.10*np.sin(np.pi*u)
            pi=float(K([(0,-56),(.22,-80),(.5,-52),(.75,-12),(.9,6),(1,7)])(u)[0]); R=ry(q[3]+(nx[3]-q[3])*u)@rx(pi)
        low=min((a-R@V(0,.1875,.125)+R@V(0,-.1875,z))[1] for z in(-.375,.375))
        if low<GROUND+.02: a=a+V(0,GROUND+.02-low,0)
    if s=='L' and k==0 and d<=doff: (a,R)=pied_sol(q[1],zw,d,q[3],0)
    if w>0: ca,cR,_=pied3("course",s,ph); a=a*(1-w)+ca*w; R=sl(R,cR,w)
    return a,R
def course3(n=34):
    out=[];dist=[];inf=[]
    for i in range(n):
        d=DC(i/FPS); T=etat(d)[1]; ps,st=compose(T,{s:pied(s,d) for s in "RL"}); out.append(ps);dist.append(d);inf.append(st)
    return out,dist,inf
def poussees():
    for s in "LR":
        for k,q in enumerate(PAS[s][:3]):
            if q[0]>=RC or k==0: continue
            zw=q[2]-q[0] if k else q[2]; r=[]
            for off in np.arange(1.2,2.4,.02):
                d=off-zw; T=etat(d)[1]; a,_=appui(q[1],zw,d,q[3],off,0,.95 if k else min(.95,off-zw))[0]; r.append((abs(np.linalg.norm(a-hip(T,s))/(2*L)-(.955 if k else .93)),off))
            q2=min(r)[1]; print("poussée",s,k,"décollage à",round(q2,2),"d",round(q2-zw,2)); PAS[s][k]=q[:4]+(q2,)
poussees()
if __name__=="__main__":
    from sheet import sheet
    print("FPS",FPS); A,da,i=course3(); rep("départ",A,i); print([round(x,1) for x in da]); print("allong.",[ (round(q["L"],2),round(q["R"],2)) for q in i]); sheet("d",A,"d3_cote.png",cols=9); sheet("d",A,"d3_dos.png",cols=9,view="dos")
