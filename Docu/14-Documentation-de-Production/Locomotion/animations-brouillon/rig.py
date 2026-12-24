import numpy as np
from math import radians as rad, degrees as deg
def rx(a):c,s=np.cos(rad(a)),np.sin(rad(a));return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):c,s=np.cos(rad(a)),np.sin(rad(a));return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=np.cos(rad(a)),np.sin(rad(a));return np.array([[c,-s,0],[s,c,0],[0,0,1]])
V=lambda *a:np.array(a,float)
# joint: parent part, child part, c0, c1
J={"Root":("HRP","LT",V(0,0,0),V(0,.1875,0)),"Waist":("LT","UT",V(0,.1875,0),V(0,-.75,0)),"Neck":("UT","Head",V(0,.8,0),V(0,-.375,0)),
"RS":("UT","RUA",V(.8125,.5625,0),V(0,.375,0)),"RE":("RUA","RLA",V(0,-.5625,0),V(0,.5,0)),"RW":("RLA","RH",V(0,-.5,0),V(0,.1875,0)),
"LS":("UT","LUA",V(-.8125,.5625,0),V(0,.375,0)),"LE":("LUA","LLA",V(0,-.5625,0),V(0,.5,0)),"LW":("LLA","LH",V(0,-.5,0),V(0,.1875,0)),
"RH":("LT","RUL",V(.3125,-.1875,0),V(0,.5625,0)),"RK":("RUL","RLL",V(0,-.5625,0),V(0,.5625,0)),"RA":("RLL","RF",V(0,-.5625,0),V(0,.1875,.125)),
"LH":("LT","LUL",V(-.3125,-.1875,0),V(0,.5625,0)),"LK":("LUL","LLL",V(0,-.5625,0),V(0,.5625,0)),"LA":("LLL","LF",V(0,-.5625,0),V(0,.1875,.125))}
SIZE={"LT":(1.25,.375,.75),"UT":(1.25,1.5,.75),"Head":(.75,.75,.825)}
for s in "RL":
    SIZE.update({s+"UA":(.375,1.125,.375),s+"LA":(.375,1,.375),s+"H":(.375,)*3,s+"UL":(.5,1.125,.5),s+"LL":(.5,1.125,.5),s+"F":(.5,.375,.75)})
ORDER=list(J)
def fk(pose,root=(V(0,0,0),np.eye(3))):
    """pose[j]=(rot3x3,pos). -> part:(pos,rot)"""
    P={"HRP":root}
    for j in ORDER:
        a,b,c0,c1=J[j]; p,R=P[a]; T,t=pose[j]
        r=R@T; P[b]=(p+R@(c0+t)-r@c1,r)
    return P
GROUND=-3.
L=1.125
def leg(LT,side,ankle,foot,out=0.):
    """IK 2 os : renvoie rotations hanche, genou, cheville. genou vers l'avant du bassin/pied"""
    p,R=LT; h=p+R@V(.3125 if side=="R" else -.3125,-.1875,0)
    d=ankle-h; n=np.linalg.norm(d); st=n/(2*L); F=2*L-.004; S=2*L*.955; m=n if n<=S else S+(F-S)*(1-np.exp(-(n-S)/(F-S)))
    ax=d/n; fw=(-foot[:,2]+ -R[:,2]); fw=fw+out*R[:,0]*(1 if side=="R" else -1)
    pe=fw-ax*(fw@ax); pe/=np.linalg.norm(pe)
    k=h+ax*(m/2)+pe*np.sqrt(max(0,L*L-m*m/4))
    def fr(a,pole):
        y=-a/np.linalg.norm(a); x=np.cross(pole,y); x=np.cross(y,-pole) if 0 else x; x/=np.linalg.norm(x)
        z=np.cross(x,y); return np.stack([x,y,z],1)
    # z arrière = -avant
    U=fr(k-h,-pe*1.0); 
    a2=h+ax*m
    Lw=fr(a2-k,-pe)
    if U[:,0]@R[:,0]<0: U[:,0]*=-1;U[:,2]*=-1
    if Lw[:,0]@R[:,0]<0: Lw[:,0]*=-1;Lw[:,2]*=-1
    return R.T@U,U.T@Lw,Lw.T@foot,st
def corners(part,P):
    s=np.array(SIZE[part])/2; p,R=P[part]
    return np.array([p+R@(s*V(i,j,k)) for i in(-1,1) for j in(-1,1) for k in(-1,1)])
def euler(R): # YXZ intrinsèque -> (x,y,z) degrés
    x=np.arcsin(np.clip(-R[1,2],-1,1)); y=np.arctan2(R[0,2],R[2,2]); z=np.arctan2(R[1,0],R[1,1]); return deg(x),deg(y),deg(z)
def inside(part,P,q):
    s=np.array(SIZE[part])/2; p,R=P[part]; return float(np.min(s-np.abs(R.T@(q-p))))
