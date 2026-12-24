# enchaînement réel : attente, départ, course, sprint, freinage, attente
from trans import *
d=json.load(open("clips.json"))
def arr(c): return [({j:np.array(f[i]).reshape(3,3) for i,j in enumerate(ORDER)},np.array(f[15])) for f in c["f"]]
C={k:arr(v) for k,v in d.items()}
def mix(a,b,u):
    if u<=0:return a
    if u>=1:return b
    return ({j:sl(a[0][j],b[0][j],u) for j in ORDER},a[1]*(1-u)+b[1]*u)
def samp(n,x,loop):
    F=C[n]; N_=len(F)
    if loop: x%=N_; i=int(x); return mix(F[i],F[(i+1)%N_],x-i)
    x=min(max(x,0),N_-1); i=min(int(x),N_-2); return mix(F[i],F[i+1],x-i)
FP=60; out=[]; z=0; ph=0; t=0; st="attente"; dep=0
rest=C["freinage"][-1]; v=0; sw=0; tb=0; last=None; T0=.7
marks=[]
D=d["depart"]["dist"]
for i in range(int(FP*6)):
    t=i/FP
    if t<T0: pose=samp("depart",0,False)
    elif st in("attente","depart"):
        if st=="attente": st="depart"; marks.append(("Depart",i)); t1=t
        tt=t-t1; dep=17*(tt-(1-np.exp(-9*tt))/9); v=17*(1-np.exp(-9*tt)); z=dep
        if dep<D[-1]: pose=samp("depart",float(np.interp(dep,D,range(len(D)))),False); ph=((dep-D[-1])/8.6+d["depart"]["phase"])%1
        else: st="cycle"; marks.append(("Course",i)); t2=t
    if st=="cycle":
        tgt=16 if t<t2+1.2 else 19
        v+=(tgt-v)*(1-np.exp(-4/FP)); k=float(smooth((v-16.8)/1.8)); 
        if k>.05 and len(marks)==2: marks.append(("Sprint",i))
        z+=v/FP; ph0=ph; ph=(ph+v/FP/(8.6*(1-k)+9.8*k))%1
        pose=mix(samp("course",ph*32,True),samp("sprint",ph*32,True),k)
        if t>t2+2.8 and ph0<.40<=ph: st="frein"; t3=t; v0=v; z0=z; last=pose; marks.append(("Freinage",i))
    if st=="frein":
        tt=t-t3; z=z0+v0/11*(1-np.exp(-11*tt)); pose=mix(last,samp("freinage",tt*30,False),float(smooth(tt/.07)))
    out.append((pose,z))
    if st=="frein" and t>t3+1.4: break
res=[]
q=lambda R:Ro.from_matrix(R).as_quat()
B=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
glis=0;prev=None
for pose,zz in out:
    P=fk({j:(pose[0][j],pose[1] if j=="Root" else V(0,0,0)) for j in ORDER},(V(0,0,-zz),np.eye(3)))
    row=[]
    for part in P:
        if part=="HRP":continue
        p,R=P[part]; b=B@p; x,y,zq,w=q(B@R); row+=[round(float(u),4) for u in(*b,w,x,y,zq)]
    res.append(row)
parts=[p for p in P if p!="HRP"]
json.dump(dict(fps=FP,parts=parts,marks=marks,z=[round(float(a[1]),3) for a in out],k=res),open("demo.json","w"),separators=(",",":"))
print(len(res),marks,out[-1][1])
