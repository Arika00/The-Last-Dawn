import numpy as np
from course2 import *
from scipy.optimize import least_squares
from scipy.signal import find_peaks
Z=np.load("mesure.npz"); K0=Z["k"]; XY=Z["xy"].astype(float); WL=Z["W"]
ix=lambda k:int(k-K0[0])
CAM=rx(21)@ry(16)     # monde -> caméra (vue de dos, plongeante, décalée à droite)
BONES={"LUA":(11,13),"LLA":(13,15),"RUA":(12,14),"RLA":(14,16),"LTH":(23,25),"LSH":(25,27),"RTH":(24,26),"RSH":(26,28),"EP":(11,12),"HA":(23,24)}
def vec(k,a,b): d=XY[ix(k)][b]-XY[ix(k)][a]; return np.array([d[0],-d[1]])
def tor(k): q=XY[ix(k)]; d=(q[11]+q[12]-q[23]-q[24])/2; return np.array([d[0],-d[1]])
def periode(a,b):
    y=np.array([XY[ix(k)][27][1]-XY[ix(k)][28][1] for k in range(a,b)]); x=np.array([XY[ix(k)][13][0]-XY[ix(k)][14][0]+0 for k in range(a,b)])
    best=None
    for T in np.arange(13,19,.05):
        t=np.arange(a,b); M=np.stack([f(2*np.pi*h*t/T) for h in(1,2,3) for f in(np.sin,np.cos)]+[np.ones(len(t)),t*1.],1); r=sum(np.linalg.lstsq(M,v,rcond=None)[1][0] for v in(y,x)); 
        if best is None or r<best[0]: best=(r,T)
    return best[1]
def plie(a,b,T,H=4):
    """série de Fourier (4 harmoniques) de chaque os, en pixels, sur l'intervalle [a,b)"""
    t=np.arange(a,b); M=lambda ph:np.stack([np.ones_like(ph)]+[f(2*np.pi*h*ph) for h in range(1,H+1) for f in(np.sin,np.cos)],1)
    out={}
    for n,f in [(n,(lambda k,q=q:vec(k,*q))) for n,q in BONES.items()]+[("TO",tor)]:
        Y=np.array([f(k) for k in t]); c=np.linalg.lstsq(M(t/T),Y,rcond=None)[0]; out[n]=(lambda ph,c=c:M(np.atleast_1d(ph))@c); res=Y-M(t/T)@c; out[n+"_r"]=float(np.sqrt((res**2).mean()))
    return out
def dirs(p,f): # directions 3D des os de MA foulée à la phase f
    T=haut2(p,f); F={s:foot_target(p,s,f)[:2] for s in "RL"}; pose,_=compose(T,F); P=fk(pose); J_={}
    for s in "RL":
        J_[s+"UA"]=-P[s+"UA"][1][:,1]; J_[s+"LA"]=-P[s+"LA"][1][:,1]; J_[s+"TH"]=-P[s+"UL"][1][:,1]; J_[s+"SH"]=-P[s+"LL"][1][:,1]
    J_["TO"]=P["UT"][1][:,1]; J_["EP"]=P["UT"][1][:,0]; J_["HA"]=P["LT"][1][:,0]; return J_
if __name__=="__main__":
    for nom,(a,b) in {"course":(92,146),"sprint":(176,238)}.items():
        T=periode(a,b); p=SP2[nom]; S=plie(a,b,T); ph=np.arange(64)/64
        # calage de phase : pose du pied droit = moment où la cheville droite est la plus haute à l'image puis descend ... on cale sur l'écart vertical des chevilles
        mine=[dirs(p,f) for f in ph]; m2=lambda n:np.array([(CAM@q[n])[:2] for q in mine])
        best=None
        for d in np.arange(0,1,1/128):
            e=0
            for n in("LSH","RSH","LTH","RTH","LUA","RUA"):
                o=S[n]((ph+d)%1); L_=np.percentile(np.linalg.norm(o,axis=1),97); e+=((o/L_-m2(n))**2).sum()
            if best is None or e<best[0]: best=(e,d)
        d=best[1]; print("==",nom,"période %.2f images = %.2f cycles/s"%(T,30/T),"phase",d,"pose pied D ~ image %.1f"%((d+np.ceil(a/T-d))*T))
        L={}
        for n in list(BONES)+["TO"]:
            o=S[n]((ph+d)%1); L[n]=np.percentile(np.linalg.norm(o,axis=1),97); e=o/L[n]-m2(n); print("  %s L=%3.0fpx bruit %.1f  écart moyen %.2f  (max %.2f à phase %.2f)"%(n,L[n],S[n+"_r"],np.sqrt((e**2).sum(1).mean()),np.linalg.norm(e,axis=1).max(),ph[np.linalg.norm(e,axis=1).argmax()]))
