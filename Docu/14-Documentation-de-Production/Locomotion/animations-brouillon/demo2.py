import glob,re
from depart2 import *
t=open(sorted(glob.glob("/tmp/claude-tool-results/*/mcp-remote-devices-Roblox_Studio__execute_luau-gqdijvmlilek*"))[0]).read()
t=re.sub(r"\s+","",t.split("@@W@@")[1].split("@@FIN@@")[0])
W=[]
for fr in t.split("|"):
    v=[float(x) for x in fr.split(",")]; W.append(({j:np.array(v[i*9:i*9+9]).reshape(3,3) for i,j in enumerate(ORDER)},np.array(v[135:138])))
nW=len(W); s=[euler(w[0]["RH"])[0]-euler(w[0]["LH"])[0] for w in W]; a=np.arange(nW)*2*np.pi/nW; phi=np.arctan2(np.dot(s,np.sin(a)),np.dot(s,np.cos(a)))
def P_(x): return fk({j:(x[0][j],x[1] if j=="Root" else V(0,0,0)) for j in ORDER})
w0=W[int(round(phi/(2*np.pi)*nW))%nW]; Q=P_(w0); print("n",nW,"contact: pied D",np.round(Q["RF"][0],2),"G",np.round(Q["LF"][0],2),"bas",[round(min(corners(k+"F",Q)[:,1]),2) for k in "RL"])
def arr(F): return [({j:f[j][0] for j in ORDER},f["Root"][1]) for f in F]
def mix(a,b,u): return a if u<=0 else b if u>=1 else ({j:sl(a[0][j],b[0][j],u) for j in ORDER},a[1]*(1-u)+b[1]*u)
def smp(F,x,loop=False):
    n=len(F)
    if loop: x%=n;i=int(x);return mix(F[i],F[(i+1)%n],x-i)
    x=min(max(x,0),n-1);i=min(int(x),n-2);return mix(F[i],F[i+1],x-i)
A,da,_=course(); B,db,_=marche(); A,B=arr(A),arr(B); Cc=arr(make(SP["course"])[0]); Cs=arr(make(SP["sprint"])[0])
FP=60; out=[]; marks=[]
def chap(nom,D,F,df,cyc,T):
    marks.append((nom,len(out)))
    for i in range(int(.5*FP)): out.append((F[0],0.))
    for i in range(int(T*FP)):
        t=i/FP; d=D(t) if t<2 else D(2)+(t-2)*(D(2)-D(1.99))/.01
        x=float(np.interp(d,df,range(len(df)))); out.append((cyc(d,smp(F,x)),d))
def cm(d,p0):
    ph=.11+(d-2.35)/4.45; w=smooth((d-2.7)/1.5); return mix(p0,smp(W,(ph+phi/(2*np.pi))*nW,True),w)
def cc(d,p0):
    ph=(d-9.9)/8.6; w=smooth((d-9.6)/1.6); k=smooth((d-14)/8)*.6; return mix(p0,mix(smp(Cc,ph*32,True),smp(Cs,ph*32,True),k),w)
if __name__=="__main__":
    chap("Marche",DM,B,db,cm,2.2); chap("Course",DC,A,da,cc,1.9)
    q=lambda R:Ro.from_matrix(R).as_quat(); Bm=np.array([[1,0,0],[0,0,-1],[0,1,0]],float); res=[]
    for pose,zz in out:
        P=fk({j:(pose[0][j],pose[1] if j=="Root" else V(0,0,0)) for j in ORDER},(V(0,0,-zz),np.eye(3))); row=[]
        for k in P:
            if k=="HRP":continue
            o,R=P[k]; b=Bm@o; x,y,z,w=q(Bm@R); row+=[round(float(u),4) for u in(*b,w,x,y,z)]
        res.append(row)
    json.dump(dict(fps=FP,parts=[k for k in P if k!="HRP"],marks=marks,z=[round(float(a[1]),3) for a in out],k=res),open("demo2.json","w"),separators=(",",":")); print(len(res),marks)
