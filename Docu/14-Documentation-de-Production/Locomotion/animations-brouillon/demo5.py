import json
from fluide import *
from frein3 import frein
from depart3 import DC,RC
from trans import sl
def mix(a,b,u): return a if u<=0 else b if u>=1 else {j:(sl(a[j][0],b[j][0],u),a[j][1]*(1-u)+b[j][1]*u) for j in ORDER}
C={k:cycle_fluide(k)[0] for k in("course","sprint")}; D,dd,_,_=depart_fluide(); B,db,_=frein()
def cy(k,ph): x=(ph%1)*192;i=int(x)%192; return mix(C[k][i],C[k][(i+1)%192],x-int(x))
FP=60; out=[];marks=[("Départ",0)]
for i in range(20): out.append((D[0],0.))
v=[0]; d=0; ph=0; t=0; ks=0
while True:
    t+=1/FP; sp=16.9+(18.9-16.9)*smooth((t-1.1)/1.2) if t>1.05 else None
    d2=DC(t) if sp is None else d+sp/FP; spd=(d2-d)*FP; d=d2; ks+=(smooth((spd-16.6)/2.3)-ks)*3/FP
    ph=((d-RC)/9.6) if d<RC+2 else ph+spd/FP/(9.6+.4*ks)
    p=cy("course",ph) if d>RC-1 else None
    if p and ks>.01: p=mix(p,cy("sprint",ph),ks)
    w=smooth((d-RC)/1.5); q=D[min(len(D)-1,int(round(t*240)))] if t<1.1 else None
    out.append((q if p is None or (w<=0) else p if q is None or w>=1 else mix(q,p,w),d))
    if len(marks)==1 and d>RC+1: marks.append(("Course",len(out)))
    if len(marks)==2 and ks>.6: marks.append(("Sprint",len(out)))
    if t>3.3 and abs((ph%1)-.42)<.02: break
marks.append(("Freinage (nouveau, pas encore en jeu)",len(out))); l=out[-1][0]
for i in range(0,150,2): out.append((mix(l,B[i],smooth(i/12)),d+db[i]))
q=lambda R:Ro.from_matrix(R).as_quat(); Bm=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); res=[]
for pose,zz in out:
    P=fk(pose,(V(0,0,-zz),np.eye(3))); row=[]
    for k in P:
        if k=="HRP": continue
        o,R=P[k]; b=Bm@o; x,y,z,w=q(Bm@R); row+=[round(float(u),4) for u in(*b,w,x,y,z)]
    res.append(row)
json.dump(dict(fps=FP,parts=[k for k in P if k!="HRP"],marks=marks,z=[round(float(a[1]),3) for a in out],k=res),open("demo5.json","w"),separators=(",",":")); print(len(res),marks)
