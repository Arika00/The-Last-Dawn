# Freinage refait pour la nouvelle course (aperçu) : pied gauche planté devant, buste retenu, puis retour au repos
import fluide
from fluide import *
import trans
from trans import IDLE,keys,swing,flat,sl,rep
def frein(V0=18.5,n=151,fps=120,rate=9.5,f0=.42):
    cycle_fluide("course") if "course" not in CYC else 0
    T0,F0=lit("course",f0); T1,F1=lit("course",f0+.004); S=lambda t:V0/rate*(1-np.exp(-rate*t)); tot=V0/rate; vph=V0/9.6
    xl,zl,yl=IDLE["L"]; xr,zr,yr=IDLE["R"]; tl=.075; tr1=.27; zp=-.62; ta,tb=.52,.80; e=lambda R:euler(R)
    Ts=[];A={"L":[],"R":[]};RR={"L":[],"R":[]}; RE=trans.REPOS
    # poses clés du haut du corps : (temps, tangage buste, lacet, tangage bassin, y, z)
    K=lambda ts,v:keys(ts,v)
    bu=K([0,.07,.17,.30,.48,.72,1.25],[e(T0["U"])[0],-14,4,1,-6,-1.5,-2]); la=K([0,.09,.22,.42,.7,1.25],[e(T0["U"])[1],-6,-13,3,-1,1]); ba=K([0,.08,.18,.34,.55,1.25],[e(T0["R"])[0],4,11,3,-2,-1])
    lb=K([0,.09,.22,.5,1.25],[e(T0["R"])[1],-9,-12,-2,-3]); by=K([0,.075,.17,.32,.55,.8,1.25],[T0["pos"][1],-.26,-.47,-.34,-.10,-.07,-.05]); bz=K([0,.08,.19,.36,.6,1.25],[T0["pos"][2],.10,.26,.06,-.05,0]); bx=K([0,.1,.25,.5,1.25],[T0["pos"][0],-.09,-.10,.04,0])
    ro=K([0,.1,.22,.45,1.25],[e(T0["U"])[2],-4,-3,1,0])
    br={}
    for j,v in dict(RS=[(-8,6,18),(26,6,22),(10,2,14),(5,0,8)],LS=[(-30,0,-22),(8,-4,-24),(4,0,-13),(2,0,-8)]).items(): br[j]=[K([0,.10,.26,.55,1.25],[e(T0[j])[c]]+[x[c] for x in v]) for c in range(3)]
    el={j:K([0,.10,.26,.55,.85,1.25],[e(T0[j])[0] if abs(e(T0[j])[1])<90 else 180-e(T0[j])[0]]+v) for j,v in dict(RE=[78,66,24,10,12],LE=[84,60,26,13,15]).items()}
    for i in range(n):
        t=i/fps; s=S(t); ph=min(t,.10)*vph*(1-t/.4); T,F=lit("course",f0+ph); w=smooth(t/.11); g=lambda k:float(k(t))
        U=ry(g(la))@rx(g(bu))@rz(g(ro)); C=dict(R=ry(g(lb))@rx(g(ba)),U=U,H=rx(g(bu)*.3-1),pos=V(g(bx),g(by),g(bz)),RW=rx(-5*np.exp(-t*3)),LW=rx(-5*np.exp(-t*3)))
        for j in("RS","LS"): a=[g(k) for k in br[j]]; C[j]=ry(a[1])@rx(a[0])@rz(a[2])
        for j in("RE","LE"): C[j]=rx(g(el[j]))
        Ts.append({k:(T[k]*(1-w)+C[k]*w if k=="pos" else sl(T[k],C[k],w)) for k in C})
        zc=zp-(tot-S(tl))
        if t<tl: u=smooth(t/tl); a1,R1=flat(xl,zc,0,14,yl); a=F["L"][0]*(1-u)+a1*u; R=sl(F["L"][1],R1,u)
        elif t<ta: a,R=flat(xl,zc+(s-S(tl)),0,14*(1-smooth((t-tl)/.07)),yl)
        else: u=min(1,(t-ta)/(tb-ta)); a,R=swing((xl,zp+(S(ta)-tot),yl),(xl,zl,yl),u,.13,[(0,0),(.25,-12),(.6,-8),(1,0)])
        A["L"].append(a);RR["L"].append(R)
        if t<tr1: u=t/tr1; a1,R1=flat(xr,zr+.16,0,-22,yr); w2=smooth(u); a=F["R"][0]*(1-w2)+a1*w2+V(0,.13*np.sin(np.pi*u),0); R=sl(F["R"][1],R1,smooth(u*1.1))
        else: a,R=flat(xr,zr+.16,0,-22*(1-smooth((t-tr1)/.16)),yr)
        A["R"].append(a);RR["R"].append(R)
    f=lambda sec:sec*fps/n; O={j:lisse_rot([T[j] for T in Ts],f(sg),False,n) for j,sg in(("RS",.03),("LS",.03),("RE",.028),("LE",.028),("RW",.03),("LW",.03),("R",.018),("U",.022),("H",.03))}; P=lisse_vec([T["pos"] for T in Ts],f(.018),False,n); d=np.array([S(i/fps) for i in range(n)]); FF={}
    for s in "LR":
        off=np.stack([0*d,0*d,d],1); a=lisse_vec(np.array(A[s])-off,f(.014),False,n)+off; R=lisse_rot(RR[s],f(.014),False,n)
        for i in range(n):
            low=min((a[i]-R[i]@V(0,.1875,.125)+R[i]@V(0,-.1875,z))[1] for z in(-.375,.375)); a[i][1]+=max(0,GROUND-low)
        FF[s]=(a,R)
    out=[];inf=[]
    for i in range(n):
        T={k:v[i] for k,v in O.items()}; T["pos"]=P[i]; ps,st=compose(T,{s:(FF[s][0][i],FF[s][1][i]) for s in "LR"}); out.append(ps); inf.append(st)
    return out,list(d),inf
if __name__=="__main__":
    from sheet import sheet
    from lisse import rep as jr
    from cycle import pack
    F,d,i=frein(); rep("frein",F[::6],i[::6]); b=jr(pack(F),cyc=120/len(F),loop=False); print({k:"v%.0f a%.0f"%v[:2] for k,v in b.items()}); sheet("frein",F[::4][:27],"fr3_cote.png",cols=9)
