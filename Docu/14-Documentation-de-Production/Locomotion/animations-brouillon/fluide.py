# Fluidité : filtrage circulaire (ou borné) des rotations, pieds d'appui re-verrouillés au sol ensuite
import numpy as np
from foulee3 import *
from cycle import check
from scipy.spatial.transform import Rotation as Ro
SIG={"RS":.030,"RE":.026,"RW":.045,"Root":.012,"Waist":.018,"Neck":.03}
def quats(Rs):
    q=Ro.from_matrix(np.array(Rs)).as_quat()
    for i in range(1,len(q)):
        if q[i]@q[i-1]<0: q[i]*=-1
    return q
def noyau(sig,n): w=max(1,int(np.ceil(3*sig*n))); x=np.arange(-w,w+1)/n; k=np.exp(-.5*(x/sig)**2); return k/k.sum(),w
def lisse_rot(Rs,sig,boucle,n):
    q=quats(Rs); k,w=noyau(sig,n)
    if boucle: 
        s=1 if q[-1]@q[0]>0 else -1
        Q=np.vstack([s*q[-w:],q,s*q[:w]])
    else: Q=np.vstack([np.repeat(q[:1],w,0),q,np.repeat(q[-1:],w,0)])
    o=np.stack([np.convolve(Q[:,c],k,"valid") for c in range(4)],1); return Ro.from_quat(o/np.linalg.norm(o,axis=1,keepdims=True)).as_matrix()
def lisse_vec(v,sig,boucle,n):
    k,w=noyau(sig,n); v=np.array(v); V_=np.vstack([v[-w:],v,v[:w]]) if boucle else np.vstack([np.repeat(v[:1],w,0),v,np.repeat(v[-1:],w,0)])
    return np.stack([np.convolve(V_[:,c],k,"valid") for c in range(v.shape[1])],1)
CYC={}
def cycle_fluide(nom,n=192,sp=.028):
    p=P3[nom]; Ts=[haut3(nom,i/n) for i in range(n)]; O={}
    for j,s in(("RS",.030),("RE",.026),("RW",.045),("LS",.030),("LE",.026),("LW",.045),("R",.02),("U",.02),("H",.03)): O[j]=lisse_rot([T[j] for T in Ts],s,True,n)
    P=lisse_vec([T["pos"] for T in Ts],.015,True,n); F={}
    for s in "RL":
        L_=[pied3(nom,s,i/n) for i in range(n)]; c=np.array([x[2] for x in L_]); a=np.array([x[0] for x in L_]); R=np.array([x[1] for x in L_])
        for i in range(n): # jambe libre : jamais étirée au maximum, sinon le genou claque quand elle se replie
            if c[i]: continue
            q=P[i]+O["R"][i]@V(.3125 if s=="R" else -.3125,-.375,0); d=a[i]-q; r=np.linalg.norm(d)/(2*L); m0,m1=.90,.985
            if r>m0: a[i]=q+d/r*(m0+(m1-m0)*(1-np.exp(-(r-m0)/(m1-m0))))
        # filtrer dans le repère du tapis (le pied d'appui avance à vitesse constante) puis rendre l'appui exact
        a2=lisse_vec(a,sp,True,n); R2=lisse_rot(R,sp,True,n); d=np.array([min((abs(i-k)) if abs(i-k)<=n/2 else n-abs(i-k) for k in np.where(~c)[0])/n if c[i] else 0 for i in range(n)])
        w=np.array([1-smooth(x/.07) for x in d]); a3=a*(1-w[:,None])+a2*w[:,None]; R3=np.array([sl_(R[i],R2[i],w[i]) for i in range(n)])
        for i in range(n):
            if True:
                low=min((a3[i]-R3[i]@V(0,.1875,.125)+R3[i]@V(0,-.1875,z))[1] for z in(-.375,.375)); a3[i][1]+=max(0,GROUND-low)
        F[s]=(a3,R3,c)
    CYC[nom]=(O,P,F,n); out=[];inf=[]
    for i in range(n):
        T={k:v[i] for k,v in O.items()}; T["pos"]=P[i]; ps,st=compose(T,{s:(F[s][0][i],F[s][1][i]) for s in "RL"}); out.append(ps); inf+=[(i,s,bool(F[s][2][i]),st[s]) for s in "RL"]
    return out,inf
def lit(nom,ph):
    O,P,F,n=CYC[nom]; x=(ph%1)*n; i=int(x)%n; j=(i+1)%n; u=x-int(x)
    T={k:sl_(v[i],v[j],u) for k,v in O.items()}; T["pos"]=P[i]*(1-u)+P[j]*u
    return T,{s:(F[s][0][i]*(1-u)+F[s][0][j]*u,sl_(F[s][1][i],F[s][1][j],u),bool(F[s][2][i])) for s in "RL"}
def depart_fluide(tmax=1.1,fps=240):
    import depart3 as D
    from trans import mixT
    if "course" not in CYC: cycle_fluide("course")
    n=int(tmax*fps)+1; t=np.arange(n)/fps; d=np.array([D.DC(x) for x in t]); a0,a1=D.RC-.8,D.RC+1.6; per=tmax/ (n/fps)
    Ts=[];A={"R":[],"L":[]};RR={"R":[],"L":[]};C={"R":[],"L":[]}
    D.FIN=(1e6,2e6)
    for i in range(n):
        T=D.corps_m(D.vid(t[i]),d[i]); w=smooth((d[i]-a0)/(a1-a0)); ph=((d[i]-D.RC)/D.STR)%1
        if w>0: Tc,Fc=lit("course",ph); T=mixT(T,Tc,w)
        Ts.append(T)
        for s in "RL":
            a,R=D.pied(s,d[i]); q=D.PAS[s]; k=max(j for j,x in enumerate(q) if x[0]<=d[i]+1e-9); zw=q[k][2]-q[k][0] if k else q[k][2]; st=d[i]<=q[k][4]-zw or k==len(q)-1
            if w>0: a=a*(1-w)+Fc[s][0]*w; R=sl_(R,Fc[s][1],w); st=(Fc[s][2] if w>.5 else st)
            A[s].append(a);RR[s].append(R);C[s].append(st)
    f=lambda sec:(sec*fps/n) # secondes -> fraction
    O={}
    for j,sc in(("RS",.022),("RE",.020),("RW",.03),("LS",.022),("LE",.020),("LW",.03),("R",.016),("U",.016),("H",.024)): O[j]=lisse_rot([T[j] for T in Ts],f(sc),False,n)
    P=lisse_vec([T["pos"] for T in Ts],f(.014),False,n); F={}
    for s in "RL":
        a=np.array(A[s]);R=np.array(RR[s]);c=np.array(C[s])
        for i in range(n):
            if c[i]: continue
            q=P[i]+O["R"][i]@V(.3125 if s=="R" else -.3125,-.375,0); e=a[i]-q; r=np.linalg.norm(e)/(2*L); m0,m1=.90,.985
            if r>m0: a[i]=q+e/r*(m0+(m1-m0)*(1-np.exp(-(r-m0)/(m1-m0))))
        # filtre dans le repère du sol : un pied posé y est immobile
        off=np.stack([0*d,0*d,d],1); g=a-off; g2=lisse_vec(g,f(.016),False,n); R2=lisse_rot(R,f(.016),False,n); nc=np.where(~c)[0]
        w=np.array([1-smooth((np.abs(nc-i).min()/fps)/.04) if c[i] and len(nc) else 1. for i in range(n)]); w[:3]=w[:3]*0
        a3=(g*(1-w[:,None])+g2*w[:,None])+off; R3=np.array([sl_(R[i],R2[i],w[i]) for i in range(n)])
        for i in range(n): low=min((a3[i]-R3[i]@V(0,.1875,.125)+R3[i]@V(0,-.1875,z))[1] for z in(-.375,.375)); a3[i][1]+=max(0,GROUND-low)
        F[s]=(a3,R3)
    out=[];inf=[]
    for i in range(n):
        T={k:v[i] for k,v in O.items()}; T["pos"]=P[i]; ps,st=compose(T,{s:(F[s][0][i],F[s][1][i]) for s in "RL"}); out.append(ps); inf.append(st)
    return out,list(d),inf,t
def sl_(A,B,u):
    from trans import sl
    return sl(A,B,u)
if __name__=="__main__":
    from lisse import rep
    from cycle import pack
    for nom in("course","sprint"):
        A=make3(nom,192)[0]; B,i=cycle_fluide(nom); a,b=rep(pack(A)),rep(pack(B)); print(nom,{k:"v%.0f>%.0f a%.0f>%.0f@%.2f"%(a[k][0],b[k][0],a[k][1],b[k][1],b[k][2]) for k in a}); check(nom,P3[nom],B,i)
    import trans
    from depart3 import course3
    A,_,_=course3(34); B,d,i,t=depart_fluide(); b=rep(pack(B),cyc=240/len(B),loop=False); print("départ",{k:"v%.0f a%.0f@t%.2f"%(v[0],v[1],v[2]*1.1) for k,v in b.items()}); trans.rep("départ",B[::8],i[::8])
