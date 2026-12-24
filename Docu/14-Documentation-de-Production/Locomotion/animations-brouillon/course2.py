# Foulées de course et de sprint relevées dans la vidéo (course : 16 images / cycle ; sprint : 15 images / cycle)
import cycle
from cycle import *
from depart2 import frame_
from scipy.interpolate import CubicSpline as CS
SP2={
"course":dict(v=16,stride=8.6,D=.295,zf=.80,A=.085,y0=-.13,lean=6,yaw=8,roll=3,dx=.05,wx=.23,dy=.02,ecart=.15,
  thigh=[(.24,3),(.50,40),(.72,50),(.89,38)],knee=[(.24,86),(.48,98),(.70,66),(.88,30)],foot=[(.18,-76),(.45,-46),(.72,-4),(.9,8)],toe=-60,c0=6,chest=9,tw=14,tr=3,hd=.6),
"sprint":dict(v=18,stride=9.0,D=.275,zf=.80,A=.10,y0=-.15,lean=8,yaw=9,roll=3.5,dx=.05,wx=.23,dy=.02,ecart=.15,
  thigh=[(.24,2),(.50,52),(.72,62),(.89,42)],knee=[(.24,112),(.48,126),(.70,84),(.88,32)],foot=[(.18,-84),(.45,-58),(.72,-8),(.9,6)],toe=-64,c0=4,chest=14,tw=17,tr=3.5,hd=.62)}
PIC=.24   # le coude est au plus haut derrière 0,24 cycle après la pose du pied opposé
# bras gauche : (phase depuis le pic arrière, bras, avant-bras)
BR=[(0,(-.82,-.30,.49),(.12,-.96,-.24)),(.15,(-.56,-.82,.10),(.14,-.62,-.77)),(.33,(-.34,-.84,-.40),(.34,-.06,-.94)),(.50,(-.28,-.80,-.53),(.36,.10,-.93)),(.66,(-.36,-.85,-.36),(.36,-.08,-.93)),(.80,(-.54,-.81,.18),(.24,-.52,-.82)),(.91,(-.74,-.50,.42),(.10,-.90,-.42))]
def per(vals): 
    t=[b[0] for b in BR]+[1]; v=np.array(vals+[vals[0]],float); return CS(t,v,bc_type="periodic")
CU,CF=per([b[1] for b in BR]),per([b[2] for b in BR])
def haut2(p,f):
    t=2*np.pi; pos,R=body(p,f); k=p.get("ampl",1.)
    pit=-(p["lean"]+p["chest"])+2.0*np.cos(2*t*(f-.12)); y=p["tw"]*np.cos(t*(f-PIC)); r=-p["tr"]*np.cos(t*(f-.15))
    U=ry(y)@rx(pit)@rz(r); T={"pos":pos,"R":R,"U":U,"H":ry(y*.1)@rx(pit*(1-p["hd"])-1)}
    for s,o,g in(("L",0,1),("R",.5,-1)):
        q=(f-PIC-o)%1; u=CU(q)*np.array([g,1,1]); w=CF(q)*np.array([g,1,1])
        if p["chest"]>12: u=u*np.array([1.05,.9,1.12])
        A,e=frame_(ry(y*.35)@u,ry(y*.35)@w); T[s+"S"]=U.T@A; T[s+"E"]=rx(e); T[s+"W"]=rx(-5)
    return T
def make2(p,n=N):
    out=[];info=[]
    for i in range(n):
        f=i/n;F={};c={}
        for s in "RL": a,Rf,c[s]=foot_target(p,s,f); F[s]=(a,Rf)
        pose,st=compose(haut2(p,f),F); out.append(pose); info+=[(i,s,c[s],st[s]) for s in "RL"]
    return out,info
if __name__=="__main__":
    from sheet import sheet
    for n,p in SP2.items():
        F,i=make2(p); check(n,p,F,i); sheet(n,F,f"{n}2_dos.png",view="dos",step=2); sheet(n,F,f"{n}2_cote.png",step=2)
