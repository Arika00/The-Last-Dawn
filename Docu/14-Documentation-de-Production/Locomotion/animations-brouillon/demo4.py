import depart3
from depart3 import *
from foulee3 import make3
A,da,i=course3(38); rep("departCourse",A,i)
def arr(F): return [({j:f[j][0] for j in ORDER},f["Root"][1]) for f in F]
def mix(a,b,u): return a if u<=0 else b if u>=1 else ({j:sl(a[0][j],b[0][j],u) for j in ORDER},a[1]*(1-u)+b[1]*u)
def smp(F,x,loop=False):
    n=len(F)
    if loop: x%=n;i=int(x);return mix(F[i],F[(i+1)%n],x-i)
    x=min(max(x,0),n-1);i=min(int(x),n-2);return mix(F[i],F[i+1],x-i)
fA=pack(A); mc,ms=make3("course")[0],make3("sprint")[0]
json.dump(dict(course=dict(stride=STR,f=pack(mc)),sprint=dict(stride=10.0,f=pack(ms)),departCourse=dict(f=fA,dist=da,contactR=RC)),open("clips4.json","w"),separators=(",",":"))
A,Cc,Cs=arr(A),arr(mc),arr(ms); FP=60; out=[];marks=[];ref=[]
def add(nom): marks.append((nom,len(out)))
add("Départ de course"); D=DC; z=0
for i in range(30): out.append((A[0],0.)); ref.append(1.667+i/FP)
for i in range(int(2.1*FP)):
    t=i/FP; d=D(t) if t<2 else D(2)+(t-2)*16.9; x=float(np.interp(d,da,range(len(da)))); ph=(d-RC)/STR; w=smooth((d-RC+.3)/1.6); k=smooth((d-16)/10)
    ref_t=(vid(t)+60)/30 if d<RC+STR/2 else (60+EV[-1][0]+(d-RC-STR/2)/STR*18.7)/30
    out.append((mix(smp(A,x),mix(smp(Cc,ph*32,True),smp(Cs,ph*32,True),k),w),d)); ref.append(ref_t)
add("Course"); z0=0
for i in range(int(1.55*FP)): ph=i/FP*16/STR; out.append((smp(Cc,ph*32,True),ph*STR)); ref.append((95.8+ph*18.7)/30)
add("Sprint")
for i in range(int(1.85*FP)): ph=i/FP*18/10.0; out.append((smp(Cs,ph*32,True),ph*10.0)); ref.append((179.3+ph*14.8)/30)
q=lambda R:Ro.from_matrix(R).as_quat(); Bm=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); res=[]
for pose,zz in out:
    P=fk({j:(pose[0][j],pose[1] if j=="Root" else V(0,0,0)) for j in ORDER},(V(0,0,-zz),np.eye(3))); row=[]
    for k in P:
        if k=="HRP":continue
        o,R=P[k]; b=Bm@o; x,y,z,w=q(Bm@R); row+=[round(float(u),4) for u in(*b,w,x,y,z)]
    res.append(row)
json.dump(dict(fps=FP,parts=[k for k in P if k!="HRP"],marks=marks,ref=[round(r,3) for r in ref],z=[round(float(a[1]),3) for a in out],k=res),open("demo4.json","w"),separators=(",",":")); print(len(res),marks)
