import json,math,sys,numpy as np
C=json.load(open('course.json'))
def M(q,p=(0,0,0)):
    w,x,y,z=q; n=math.sqrt(w*w+x*x+y*y+z*z); w,x,y,z=w/n,x/n,y/n,z/n
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    m=np.eye(4); m[:3,:3]=R; m[:3,3]=p; return m
def T(*p): m=np.eye(4); m[:3,3]=p; return m
def inv(m): r=np.eye(4); r[:3,:3]=m[:3,:3].T; r[:3,3]=-m[:3,:3].T@m[:3,3]; return r
J={'Root':('HRP','LowerTorso',(0,0,0),(0,.1875,0)),'Waist':('LowerTorso','UpperTorso',(0,.1875,0),(0,-.75,0)),'Neck':('UpperTorso','Head',(0,.8,0),(0,-.375,0))}
for s,S,x in(('R','Right',1),('L','Left',-1)):
    J[s+'S']=('UpperTorso',S+'UpperArm',(.8125*x,.5625,0),(0,.375,0));J[s+'E']=(S+'UpperArm',S+'LowerArm',(0,-.5625,0),(0,.5,0));J[s+'W']=(S+'LowerArm',S+'Hand',(0,-.5,0),(0,.1875,0))
    J[s+'H']=('LowerTorso',S+'UpperLeg',(.3125*x,-.1875,0),(0,.5625,0));J[s+'K']=(S+'UpperLeg',S+'LowerLeg',(0,-.5625,0),(0,.5625,0));J[s+'A']=(S+'LowerLeg',S+'Foot',(0,-.5625,0),(0,.1875,.125))
ORD=['Root','Waist','Neck','RS','RE','RW','LS','LE','LW','RH','RK','RA','LH','LK','LA']
SZ={'LowerTorso':(1.25,.375,.75),'UpperTorso':(1.25,1.5,.75),'Head':(.75,.75,.825)}
for S in('Right','Left'):
    SZ.update({S+'UpperArm':(.375,1.125,.375),S+'LowerArm':(.375,1,.375),S+'Hand':(.375,.375,.375),S+'UpperLeg':(.5,1.125,.5),S+'LowerLeg':(.5,1.125,.5),S+'Foot':(.5,.375,.75)})
def fk(pose):
    P={'HRP':np.eye(4)}
    for n in ORD:
        a,b,c0,c1=J[n]; P[b]=P[a]@T(*c0)@pose[n]@T(*[-v for v in c1])
    return P
U=lambda v:np.array(v,float)/np.linalg.norm(v)
def arm(UT,s,H,d,pole,twl=42):
    """main H (monde), lame d, pôle du coude -> RS,RE,RW"""
    x=1 if s=='R' else -1
    S=(UT@np.array([.8125*x,.5625,0,1]))[:3]; L1,L2=.9375,1.0
    W=np.array(H,float); f=None
    for _ in range(12):
        v=W-S; r=min(np.linalg.norm(v),L1+L2-.03); u0=U(v); W2=S+u0*r
        p=U(pole-u0*np.dot(pole,u0)); a=(r*r+L1*L1-L2*L2)/(2*r); h=math.sqrt(max(L1*L1-a*a,0)); E=S+u0*a+p*h
        f=U(W2-E); dd=U(d); y=-(f-dd*np.dot(f,dd)); y=U(y)
        # limite de flexion du poignet
        ang=math.acos(np.clip(np.dot(-y,f),-1,1)); mx=math.radians(twl)
        if ang>mx:
            ax=U(np.cross(-y,f)); k=ang-mx; c,s_=math.cos(k),math.sin(k)
            rot=lambda q:q*c+np.cross(ax,q)*s_+ax*np.dot(ax,q)*(1-c)
            y=rot(y); dd=rot(dd)
        W=np.array(H)+y*.1875
    u=U(E-S); Y=-u; fz=U(f-u*np.dot(f,u)); Z=-fz; X=np.cross(Y,Z); RU=np.stack([X,Y,Z],1)
    th=math.acos(np.clip(np.dot(u,f),-1,1)); c,s_=math.cos(th),math.sin(th); RX=np.array([[1,0,0],[0,c,-s_],[0,s_,c]])
    RH=np.stack([np.cross(y,dd),y,dd],1); m=lambda R:np.block([[R,np.zeros((3,1))],[np.zeros((1,3)),np.ones((1,1))]])
    return m(UT[:3,:3].T@RU),m(RX),m((RU@RX).T@RH),math.degrees(ang)
def euler(R): # YXZ
    x=math.asin(np.clip(-R[1,2],-1,1)); y=math.atan2(R[0,2],R[2,2]); z=math.atan2(R[1,0],R[1,1]); return [round(math.degrees(v)) for v in(x,y,z)]
def q_of(R):
    w=math.sqrt(max(0,1+R[0,0]+R[1,1]+R[2,2]))/2
    if w>.05: return [w,(R[2,1]-R[1,2])/(4*w),(R[0,2]-R[2,0])/(4*w),(R[1,0]-R[0,1])/(4*w)]
    vals,vec=np.linalg.eigh(np.array([[R[0,0]-R[1,1]-R[2,2],R[1,0]+R[0,1],R[0,2]+R[2,0],R[2,1]-R[1,2]],[R[1,0]+R[0,1],R[1,1]-R[0,0]-R[2,2],R[2,1]+R[1,2],R[0,2]-R[2,0]],[R[0,2]+R[2,0],R[2,1]+R[1,2],R[2,2]-R[0,0]-R[1,1],R[1,0]-R[0,1]],[R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1],R[0,0]+R[1,1]+R[2,2]]])/3); v=vec[:,-1]; return [v[3],v[0],v[1],v[2]]
PAR=dict(x=.64,y=-.04,z=-1.36,amp=.42,haut=.13,lat=.08,pole=(.80,-.42,.42),lame=(.60,-.26,-.75),buste=.45,pench=6,leve=4.5)
def rx(a): a=math.radians(a); c,s=math.cos(a),math.sin(a); return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1]])
def construire(P=PAR,clip='course'):
    out=[]; info=[]
    for i in range(32):
        ph=i/32; src=C[clip][i]; pose={k:M(v[3:],v[:3]) for k,v in src.items()}
        pose['Waist']=rx(-P['pench'])@pose['Waist']; pose['Neck']=rx(P['leve'])@pose['Neck']; B=fk(pose); UT=B['UpperTorso']; ry=pose['Root'][1,3]
        yaw=math.atan2(-UT[0,2],UT[2,2])*-1
        for s,x in(('R',1),('L',-1)):
            t=2*math.pi*(ph-(.27 if s=='R' else .77)); c=math.cos(t); c2=math.cos(t-.45)
            g=1 if s=='R' else 0; h=np.array([x*(P['x']-P['lat']*c),P['y']+.05*g+P['haut']*c2+ry*.7+.03*math.cos(2*t-.6),P['z']+.06*g-P['amp']*c])
            a=yaw*P['buste']; h=np.array([h[0]*math.cos(a)+h[2]*math.sin(a),h[1],-h[0]*math.sin(a)+h[2]*math.cos(a)])
            d=np.array([x*(P['lame'][0]-.10*c2),P['lame'][1]+.10*c2,P['lame'][2]-.06*c2]); d=np.array([d[0]*math.cos(a)+d[2]*math.sin(a),d[1],-d[0]*math.sin(a)+d[2]*math.cos(a)])
            p=np.array([x*P['pole'][0],P['pole'][1],P['pole'][2]])
            pose[s+'S'],pose[s+'E'],pose[s+'W'],ang=arm(UT,s,h,d,p); info.append((i,s,round(ang),euler(pose[s+'S'][:3,:3]),euler(pose[s+'E'][:3,:3])[0],euler(pose[s+'W'][:3,:3])))
        out.append(pose)
    return out,info
LAME=[(0,0,z) for z in np.linspace(-.15,1.09,12)]
def boite(P,n,p): q=(inv(P[n])@np.append(p,1))[:3]; s=np.array(SZ[n])/2; e=s-np.abs(q); return e.min()
def controle(poses):
    res={}; rot={}
    for i,po in enumerate(poses):
        P=fk(po)
        for S,O in(('Right','Left'),('Left','Right')):
            for z in LAME[2:]:
                p=(P[S+'Hand']@np.array([*z,1]))[:3]
                for n in SZ:
                    if n in(S+'Hand',): continue
                    e=boite(P,n,p)+.05
                    if e>0: k=S[0]+'lame/'+n; res[k]=max(res.get(k,(0,0)),(round(e,2),i))
            for prt,ys in((S+'LowerArm',(-.5,-.25,0,.25)),(S+'Hand',(0,)),(S+'UpperArm',(-.56,-.3))):
                for y in ys:
                    p=(P[prt]@np.array([0,y,0,1]))[:3]
                    for n in('UpperTorso','LowerTorso','RightUpperLeg','LeftUpperLeg','Head',O+'Hand',O+'LowerArm'):
                        e=boite(P,n,p)+.1875
                        if e>.02: k=prt+'/'+n; res[k]=max(res.get(k,(0,0)),(round(e,2),i))
        for n in('RS','RE','RW','LS','LE','LW'):
            a=poses[i-1][n][:3,:3].T@po[n][:3,:3]; rot[n]=max(rot.get(n,0),math.degrees(math.acos(np.clip((np.trace(a)-1)/2,-1,1))))
    return res,{k:round(v,1) for k,v in rot.items()}
if __name__=='__main__':
    po,inf=construire()
    for r in inf[::8]+inf[1::8]: print(r)
    print(controle(po))
