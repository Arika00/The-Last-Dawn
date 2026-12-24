import depart2
from depart2 import *
import course2; from course2 import SP2,make2,haut2
depart2.p=SP2["course"]; depart2.HAUT=haut2
A,da,i=depart2.course(); rep("departCourse",A,i)
def arr(F): return [({j:f[j][0] for j in ORDER},f["Root"][1]) for f in F]
def mix(a,b,u): return a if u<=0 else b if u>=1 else ({j:sl(a[0][j],b[0][j],u) for j in ORDER},a[1]*(1-u)+b[1]*u)
def smp(F,x,loop=False):
    n=len(F)
    if loop: x%=n;i=int(x);return mix(F[i],F[(i+1)%n],x-i)
    x=min(max(x,0),n-1);i=min(int(x),n-2);return mix(F[i],F[i+1],x-i)
fA=pack(A); mc,ms=make2(SP2["course"])[0],make2(SP2["sprint"])[0]
json.dump(dict(course=dict(stride=8.6,f=pack(mc)),sprint=dict(stride=9.0,f=pack(ms)),departCourse=dict(f=fA,dist=da,contactR=9.9)),open("clips3.json","w"),separators=(",",":"))
A,Cc,Cs=arr(A),arr(mc),arr(ms); FP=60; out=[];marks=[];ref=[]
def add(nom): marks.append((nom,len(out)))
add("Départ de course"); D=DC; z=0
for i in range(30): out.append((A[0],0.)); ref.append(1.667+i/FP)
for i in range(int(2.1*FP)):
    t=i/FP; d=D(t) if t<2 else D(2)+(t-2)*16.9; x=float(np.interp(d,da,range(len(da)))); ph=(d-9.9)/8.6; w=smooth((d-9.6)/1.6); k=smooth((d-16)/10)
    out.append((mix(smp(A,x),mix(smp(Cc,ph*32,True),smp(Cs,ph*32,True),k),w),d)); ref.append(2.167+t)
add("Course"); z0=0
for i in range(int(1.55*FP)): ph=i/FP*30/16; out.append((smp(Cc,ph*32,True),ph*8.6)); ref.append(3.233+i/FP)
add("Sprint")
for i in range(int(1.9*FP)): ph=i/FP*2; out.append((smp(Cs,ph*32,True),ph*9.0)); ref.append(5.95+i/FP)
q=lambda R:Ro.from_matrix(R).as_quat(); Bm=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); res=[]
for pose,zz in out:
    P=fk({j:(pose[0][j],pose[1] if j=="Root" else V(0,0,0)) for j in ORDER},(V(0,0,-zz),np.eye(3))); row=[]
    for k in P:
        if k=="HRP":continue
        o,R=P[k]; b=Bm@o; x,y,z,w=q(Bm@R); row+=[round(float(u),4) for u in(*b,w,x,y,z)]
    res.append(row)
json.dump(dict(fps=FP,parts=[k for k in P if k!="HRP"],marks=marks,ref=[round(r,3) for r in ref],z=[round(float(a[1]),3) for a in out],k=res),open("demo3.json","w"),separators=(",",":")); print(len(res),marks)
