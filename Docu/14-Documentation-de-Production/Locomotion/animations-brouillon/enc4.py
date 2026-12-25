import json,numpy as np
from fluide import *
from cycle import pack
from depart3 import FPS
import cycle
A64="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
def cr(q0,q1,q2,q3,u): return .5*((2*q1)+(q2-q0)*u+(2*q0-5*q1+4*q2-q3)*u*u+(3*q1-q0-3*q2+q3)*u**3)
def sur(F,k,boucle): # sur-échantillonnage Catmull-Rom, comme dans le module Luau
    n=len(F); out=[]; J_=[]
    for j in ORDER:
        q=quats([f[j][0] for f in F]); J_.append(q)
    pos=np.array([f["Root"][1] for f in F])
    g=lambda arr,i,ref: (lambda v: v if v@ref>0 else -v)(arr[i%n] if boucle else arr[min(max(i,0),n-1)])
    N_=n*k if boucle else (n-1)*k+1
    for m in range(N_):
        i=m//k;u=(m%k)/k; p={}
        for jn,q in zip(ORDER,J_):
            r=q[i%n]; v=cr(g(q,i-1,r),r,g(q,i+1,r),g(q,i+2,r),u); p[jn]=(Ro.from_quat(v/np.linalg.norm(v)).as_matrix(),V(0,0,0))
        h=lambda i:pos[i%n] if boucle else pos[min(max(i,0),n-1)]
        p["Root"]=(p["Root"][0],cr(h(i-1),h(i),h(i+1),h(i+2),u)); out.append(p)
    return out
if __name__=="__main__":
    C={}
    for nom in("course","sprint"):
        F,_=cycle_fluide(nom)
        for pts in(24,32):
            G=F[::192//pts]; S=sur(G,192//pts,True); ep=0;sl=0
            for a,b,i in zip(F,S,range(192)):
                Pa,Pb=fk(a),fk(b); ep=max(ep,max(np.linalg.norm(Pa[s+"F"][0]-Pb[s+"F"][0]) for s in "RL"))
            print(nom,pts,"écart pied max %.3f"%ep)
        C[nom]=F[::8]
    F,d,_,t=depart_fluide(); C["depart"]=F[::8]; da=d[::8]; S=sur(C["depart"],8,False);
    from frein3 import frein
    FR,dfr,_=frein(n=133); C["freinage"]=FR[::4]; print("frein",len(C["freinage"]),"écart pied",round(max(np.linalg.norm(fk(a)[s+"F"][0]-fk(b)[s+"F"][0]) for a,b in zip(FR,sur(C["freinage"],4,False)) for s in "RL"),3)); print("départ écart pied max %.3f"%max(np.linalg.norm(fk(a)[s+"F"][0]-fk(b)[s+"F"][0]) for a,b in zip(F,S) for s in "RL"),len(C["depart"]))
    P_={k:pack(v) for k,v in C.items()}; json.dump(dict(P_,dist=da),open("jeu.json","w"))
    AB=(16,17,25,26); t=""
    def vals(fr):
        v=[]
        for i,j in enumerate(ORDER): v+=list(euler(np.array(fr[i]).reshape(3,3)))
        return v+[p*100 for p in fr[15]]
    for n,FF in P_.items():
        t+=n+" = [[\n"
        for f in FF:
            r=vals(f); s="";c=0
            for i in range(48):
                if i in AB: assert abs(r[i])<.1,(i,r[i]); continue
                q=int(round(r[i]*2048/180)) if i<45 else int(round(r[i]*10.24)); q=max(-2048,min(2047,q))+2048; s+=A64[q>>6]+A64[q&63]; c=(c*31+q)%997
            t+=s+":%d\n"%c
        t+="]],\n"
    open("txt4.txt","w").write(t); print(", ".join("%g"%round(x,3) for x in da)); print(len(t))
