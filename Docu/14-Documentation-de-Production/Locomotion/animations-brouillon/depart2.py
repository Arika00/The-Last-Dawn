# Départs repris de la vidéo de référence : clés posées en numéros d'image de la vidéo (30 i/s, touche à l'image 5)
from trans import *
from scipy.interpolate import PchipInterpolator as Pc
p=SP["course"]; HAUT=haut
def K(ks): 
    t=[k[0] for k in ks]; v=np.array([np.atleast_1d(k[1]) for k in ks],float); c=Pc(t,v); return lambda f:c(np.clip(f,t[0],t[-1]))
def frame_(u,f): # bras : direction du bras, direction de l'avant-bras -> repère du bras
    u=u/np.linalg.norm(u); f=f/np.linalg.norm(f); y=-u; z=-(f-(f@u)*u); z/=np.linalg.norm(z); x=np.cross(y,z); return np.stack([x,y,z],1),deg(np.arccos(np.clip(u@f,-1,1)))
# --- clés communes (f = image de la vidéo)
TANG=[(5,-2),(9,-12),(13,-26),(16,-32),(19,-28),(24,-21),(30,-16),(36,-14)]
ROUL=[(5,0),(8,-4),(13,-9),(18,-12),(21,-7),(25,9),(28,5),(33,-11),(36,-6),(40,0)]
LACB=[(5,1),(12,13),(17,-17),(24,16),(31,-15),(39,13)]
BASY=[(5,-.05),(9,-.17),(13,-.30),(16,-.33),(20,-.24),(23,-.27),(26,-.10),(28,-.17),(30,-.24),(33,-.08),(36,-.16)]
BASX=[(5,0),(9,.05),(12,.02),(16,-.05),(21,.04),(24,.07),(28,-.04),(31,-.07),(36,.03)]
BASZ=[(5,0),(10,-.10),(15,-.08),(21,.02),(26,-.04),(36,0)]
LACH=[(5,-3),(12,-9),(20,11),(28,-11),(36,10)]
GU=[(5,(-.22,-.97,.05)),(8,(-.45,-.87,.2)),(11,(-.80,-.36,.48)),(13,(-.74,-.48,.46)),(16,(-.32,-.78,-.5)),(19,(-.28,-.78,-.55)),(21,(-.52,-.84,.02)),(24,(-.84,-.24,.48)),(28,(-.52,-.8,.15)),(31,(-.3,-.8,-.5)),(34,(-.45,-.88,-.05)),(38,(-.72,-.45,.5))]
GF=[(5,(-.1,-.97,-.2)),(8,(-.25,-.9,-.35)),(11,(-.3,-.9,-.3)),(13,(-.05,-.95,-.32)),(16,(.3,.0,-.95)),(19,(.32,.1,-.95)),(21,(.2,-.5,-.85)),(24,(-.25,-.93,-.25)),(28,(.1,-.7,-.7)),(31,(.3,.05,-.95)),(34,(.1,-.6,-.8)),(38,(-.1,-.9,-.4))]
DU=[(5,(.25,-.96,.05)),(9,(.42,-.85,-.3)),(12,(.58,-.8,-.15)),(14,(.62,-.74,.25)),(17,(.84,-.24,.48)),(20,(.55,-.8,.25)),(23,(.28,-.8,-.52)),(26,(.28,-.78,-.55)),(29,(.62,-.74,.25)),(32,(.84,-.26,.46)),(36,(.5,-.82,.15)),(39,(.3,-.8,-.5))]
DF=[(5,(.12,-.97,-.2)),(9,(.1,-.6,-.8)),(12,(-.1,-.75,-.65)),(14,(.1,-.95,-.25)),(17,(.28,-.93,-.22)),(20,(.1,-.92,-.35)),(23,(-.3,0,-.95)),(26,(-.32,.1,-.95)),(29,(-.05,-.85,-.5)),(32,(.22,-.94,-.24)),(36,(.0,-.8,-.6)),(39,(-.3,.05,-.95))]
FN={k:K(v) for k,v in dict(T=TANG,R=ROUL,Y=LACB,by=BASY,bx=BASX,bz=BASZ,h=LACH,GU=GU,GF=GF,DU=DU,DF=DF).items()}
def corps(f,amp,rel):
    g=lambda k:FN[k](f); s=lambda k:float(FN[k](f)[0])
    pit=s("T")*amp; ro=s("R")*(.6+.4*amp); T={"pos":V(s("bx"),-.05+(s("by")+.05)*(.75 if amp<1 else 1),s("bz"))}
    T["R"]=ry(s("h"))@rx(pit*.42)@rz(ro*.45); U=ry(s("Y")*(.8 if amp<1 else 1))@rx(pit)@rz(ro); T["U"]=U; T["H"]=rx(pit*.42-1)@rz(ro*.4)
    for q,u,fo in(("L","GU","GF"),("R","DU","DF")):
        a=g(u);b=g(fo); a0,b0=FN[u](5),FN[fo](5)
        a=a/np.linalg.norm(a)*(1-rel)+a0*rel; b=b/np.linalg.norm(b)*(1-rel)+b0*rel
        A,e=frame_(ry(s("Y")*.35)@a,ry(s("Y")*.35)@b); T[q+"S"]=U.T@A; T[q+"E"]=rx(e); T[q+"W"]=rx(-4)
    return T
def pied_sol(x,zw,d,yaw,pit): return flat(x,zw+d,0,pit,yaw)
def appui(x,zw,d,yaw,rel_off,talon=0,span=.95):
    """semelle posée en zw (monde) ; se déroule sur la pointe à l'approche du décollage (rel_off)"""
    r=zw+d; u=(r-(rel_off-span))/span; pit=-56*smooth(u)**1.2 if u>0 else talon*(1-smooth((r+.7)/.35)); return pied_sol(x,zw,d,yaw,pit),pit
def vol(A,B,u,h,kick):
    """A,B=(x,z relatif,yaw,pit)"""
    w=float(K([(0,0),(.3,.22),(.7,.80),(.9,1.0),(1,1)])(u)[0]); x=A[0]+(B[0]-A[0])*w; z=A[1]+(B[1]-A[1])*w; yw=A[2]+(B[2]-A[2])*w
    y=h*float(K([(0,0),(.35,1),(.65,.72),(.9,.12),(1,0)])(u)[0]); pit=float(K([(0,A[3]),(.28,kick),(.6,-22),(.85,4),(1,B[3])])(u)[0]); return flat(x,z,y,pit,yw)
def clip(t2d,ev,n,pas,amp,rel,h,fin=None,noms=""):
    """ev: [(image vidéo, temps)] ; pas: liste par pied de (d pose, x, z relatif à la pose, yaw, décalage de décollage)"""
    F=Pc([e[1] for e in ev],[e[0] for e in ev]); d2t=lambda d:float(np.interp(d,[t2d(q) for q in np.linspace(0,2,801)],np.linspace(0,2,801)))
    out=[];dist=[];inf=[]
    for i in range(n):
        t=i/FPS; d=t2d(t); dist.append(d); f=float(F(min(t,ev[-1][1]))); T=corps(f,amp,rel(f) if callable(rel) else rel)
        if fin: 
            w=smooth((d-fin[0])/(fin[1]-fin[0])); 
            ph=((d-fin[2])/p["stride"])%1
            if w>0: T=mixT(T,HAUT(p,ph),w)
        feet={}
        for s in "RL":
            L_=pas[s]; k=max(j for j,q in enumerate(L_) if q[0]<=d+1e-9) 
            dp,x,zr,yw,off=L_[k]; zw=zr-dp if k else zr
            if zw+d<=off or k==len(L_)-1: (a,R),_=appui(x,zw,d,yw,off,0 if k==0 else 7,min(.95,off-zr) if k==0 else .95)
            else:
                nx=L_[k+1]; doff=off-zw; toff=d2t(doff); tp=d2t(nx[0]); u=min(1,(t-toff)/max(tp-toff,.02))
                A=(x,off+(t2d(t)-doff)*0,yw,-56); (a,R)=vol(A,(nx[1],nx[2],nx[3],7),u,h[k] if isinstance(h,(list,tuple)) else h,-74)
                low=min((a-R@V(0,.1875,.125)+R@V(0,-.1875,z))[1] for z in(-.375,.375))
                if low<GROUND+.02: a=a+V(0,GROUND+.02-low,0)
            if fin:
                w=smooth((d-fin[0])/(fin[1]-fin[0]))
                if w>0: 
                    ca,cR,_=foot_target(p,s,((d-fin[2])/p["stride"])%1); a=a*(1-w)+ca*w; R=sl(R,cR,w)
            feet[s]=(a,R)
        pose,st=compose(T,feet); out.append(pose); inf.append(st)
    return out,dist,inf
# profils de vitesse MESURÉS en jeu
def integ(ts,vs):
    q=np.linspace(0,2,2001); v=np.interp(q,ts,vs); c=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*(q[1]-q[0]))]); return lambda t:float(np.interp(t,q,c))
DC=integ([0,.08,.13,.2,.26,.33,.4,.47,.53,.6,.67,.73,.8,.94,1.2,2],[.6,3.6,6,8,9.7,11.1,12.2,13.1,14,14.5,15.1,15.6,15.9,16.4,16.7,16.9])
DM=integ([0,.05,.1,.15,.2,.25,.3,.35,.4,.5,.6,.8,2],[.6,2,3.2,4.1,4.6,5,5.3,5.5,5.6,5.75,5.8,5.8,5.8])
def d2t(D,d): return float(np.interp(d,[D(q) for q in np.linspace(0,2,2001)],np.linspace(0,2,2001)))
def course():
    ev=[(5,0),(12,d2t(DC,.62)),(21,d2t(DC,2.45)),(28,d2t(DC,6.0)),(36,d2t(DC,9.9)),(43,d2t(DC,14.2))]
    pas={"L":[(0,-.33,-.10,8,.30),(.62,-.36,-.42,6,1.36),(6.0,-.88,-.52,9,1.36),(14.2,-.25,-.80,4,1.5)],
         "R":[(0,.46,.30,-14,1.42),(2.45,.80,-.55,-9,1.38),(9.9,.50,-.80,-6,1.5)]}
    print("ev course",[(a,round(b,2)) for a,b in ev]); return clip(DC,ev,32,pas,1.0,0,[.14,.62,.75,.7],fin=(9.0,11.6,9.9))
def marche():
    ev=[(5,0),(12,d2t(DM,.62)),(21,d2t(DM,2.35)),(28,d2t(DM,4.55))]
    pas={"L":[(0,-.33,-.10,8,.25),(.62,-.35,-.42,6,1.42),(4.55,-.33,-.80,6,1.4)],"R":[(0,.44,.30,-14,1.38),(2.35,.34,-.80,-6,1.4)]}
    print("ev marche",[(a,round(b,2)) for a,b in ev]); rel=lambda f:.25+.45*smooth((f-17)/9); return clip(DM,ev,26,pas,.62,rel,[.12,.30,.3])
if __name__=="__main__":
    from sheet import sheet
    A,da,i=course(); rep("departCourse",A,i); sheet("course",A,"dc_cote.png",cols=8); sheet("course",A,"dc_dos.png",cols=8,view="dos")
    B,db,i=marche(); rep("departMarche",B,i); sheet("marche",B,"dm_cote.png",cols=9); sheet("marche",B,"dm_dos.png",cols=9,view="dos")
    json.dump(dict(departCourse=dict(f=pack(A),dist=da),departMarche=dict(f=pack(B),dist=db)),open("clips2.json","w"),separators=(",",":")); print([round(x,2) for x in da]); print([round(x,2) for x in db])
