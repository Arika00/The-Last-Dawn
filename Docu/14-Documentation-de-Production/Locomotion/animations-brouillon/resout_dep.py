# Départ : directions des os mesurées image par image (60..108), splines, échelle variable
from resout import *
from scipy.interpolate import BSpline
from scipy.signal import savgol_filter
import pickle
C_=pickle.load(open("resolu.pkl","rb")); Cc,Tc=C_["course"]
A_,B_=60,110; fr=np.arange(A_,B_); KS=2.5; kn=np.arange(A_-KS*4,B_+KS*5,KS); NBs=len(kn)-4
def bs(t): t=np.atleast_1d(np.asarray(t,float)); return np.stack([BSpline(kn,np.eye(NBs)[i],3,extrapolate=True)(t) for i in range(NBs)],1)
BF=bs(fr); xy=savgol_filter(XY[[ix(k) for k in fr]],5,2,axis=0); wl=savgol_filter(WL[[ix(k) for k in fr]],5,2,axis=0)*np.array([1,-1,-1])
names=[a+b for a in "LR" for b in("UA","LA","TH","SH")]+["TO","EP","HA"]
def px(n):
    if n=="TO": d=(xy[:,11]+xy[:,12]-xy[:,23]-xy[:,24])/2
    else: a,b=BONES[n]; d=xy[:,b]-xy[:,a]
    return d*np.array([1,-1])
def w3(n):
    if n=="TO": d=(wl[:,11]+wl[:,12]-wl[:,23]-wl[:,24])/2
    else: a,b=BONES[n]; d=wl[:,b]-wl[:,a]
    return unit(d)
cam=rx(9.9)@ry(-10.8)
REL={"UA":.60,"LA":.40,"TH":.84,"SH":.87,"TO":1.,"EP":.68,"HA":.355} # longueurs relatives au buste (course)
def cyc(n,t): # cycle de course mesuré, image t
    m=n[1:] if n[0] in "LR" and n not in("EP","HA") else n
    if n in("TO","EP","HA"): return unit(base(np.atleast_1d(t/Tc-.125)%1)@Cc[n])
    return unit(base(np.atleast_1d(t/Tc-.125+(0 if n[0]=="L" else .5))%1)@Cc[m])*(1 if n[0]=="L" else MIR)
W3_={n:w3(n) for n in names}
for n,a,b in(("RSH",73,81),("LSH",81.5,87.5),("RSH",89.5,95.5)): # profondeur ambiguë vue de dos : jambe libre = tibia replié vers l'arrière (semelle visible sur la vidéo)
    m=(fr>=a)&(fr<=b); W3_[n][m,2]=np.abs(W3_[n][m,2])
P2={n:px(n) for n in names}; W3=W3_; kS=np.linspace(A_,B_-1,8)
Bsc=np.stack([np.interp(fr,kS,np.eye(8)[i]) for i in range(8)],1)
Y0=ry(-10.8)
def vue(u,p): v=u@Y0.T; c,s=np.cos(p),np.sin(p); return np.stack([v[:,0],c*v[:,1]-s*v[:,2],s*v[:,1]+c*v[:,2]],1)
def solve():
    fin=smooth_=np.clip((fr-98)/8.,0,1)[:,None]; x0=[]
    for n in names: x0.append(np.linalg.lstsq(BF,(W3[n]@cam)*(1-fin)+cyc(n,fr)*fin,rcond=None)[0].ravel())
    x0=np.concatenate(x0+[np.array([24,20,14,10,10,10,10,10.]),np.full(8,1.)]); D2=np.diff(np.eye(NBs),2,axis=0)
    from scipy.sparse import lil_matrix
    def obs(x,cnt=False):
        S=(Bsc@x[-8:])*190.; pp=np.radians(Bsc@x[-16:-8]); U={}; r=[];own=[]
        def add(v,i): v=np.ravel(v); r.append(v); own.append(np.full(len(v),i))
        for i,n in enumerate(names):
            C=x[i*NBs*3:(i+1)*NBs*3].reshape(NBs,3); v=BF@C; add((np.linalg.norm(v,axis=1)-1)*2,i); u=unit(v); c=vue(u,pp); U[n]=u; l=REL[n[1:] if n not in("TO","EP","HA") else n]
            add((c[:,:2]*(S*l)[:,None]-P2[n])/190/l*.9,i); add((c-W3[n])*.18,i); add((u-cyc(n,fr))*fin*.5,i); add(D2@C*.12,i)
        for q,g in(("LTH","LSH"),("RTH","RSH")): a,b=U[q],U[g]; add(np.minimum(a[:,2]*b[:,1]-a[:,1]*b[:,2]-.10,0)*1.5,names.index(g)*0-1)
        for q,g in(("LUA","LLA"),("RUA","RLA")): a,b=U[q],U[g]; add(np.minimum(-(a[:,2]*b[:,1]-a[:,1]*b[:,2])-.10,0)*1.,-1)
        for n in("LTH","LSH","RTH","RSH","TO"): add(((U[n][:,2]+(.03 if n=="TO" else .06))*np.clip((69-fr)/3.,0,1))*.8,-1)
        add((x[-8:]-1)*.05,-1); add((x[-16:-8]-np.array([24,20,14,10,10,10,10,10.]))*.02,-1); add(np.diff(x[-16:-8])*.01,-1)
        return (np.concatenate(r),np.concatenate(own)) if cnt else np.concatenate(r)
    r,own=obs(x0,True); sp=lil_matrix((len(r),len(x0)),dtype=int); sp[:,-16:]=1
    for i in range(len(names)): 
        w=np.where(own==i)[0]; sp[w[0]:w[-1]+1,i*NBs*3:(i+1)*NBs*3]=1
    sp[np.where(own==-1)[0][0]:,:]=1
    s=least_squares(obs,x0,jac_sparsity=sp,max_nfev=60); x=s.x; S=(Bsc@x[-8:])*190
    for i,n in enumerate(names):
        u=unit(BF@x[i*NBs*3:(i+1)*NBs*3].reshape(NBs,3)); l=REL[n[1:] if n not in("TO","EP","HA") else n]; e=(vue(u,np.radians(Bsc@x[-16:-8]))[:,:2]*(S*l)[:,None]-P2[n])/190/l; print(n,"%.2f"%np.sqrt((e[5:]**2).sum(1).mean()),end="  ")
    print("\nplongée",np.round(x[-16:-8]),"échelle",np.round(S,0)[::6]); return {n:x[i*NBs*3:(i+1)*NBs*3].reshape(NBs,3) for i,n in enumerate(names)}
if __name__=="__main__":
    R=solve(); pickle.dump(R,open("depart_mes.pkl","wb")); g=lambda v:deg(np.arctan2(-v[2],-v[1])); la=lambda v:deg(np.arcsin(v[0]))
    print("img | cuisse/tibia G (lat) | cuisse/tibia D (lat) | buste tang roul lacE lacH | brasG avbG | brasD avbD")
    for t in range(64,108,2):
        e=lambda n:unit(bs(t)@R[n])[0]; to,ep,ha=e("TO"),e("EP"),e("HA")
        print("%3d | %4.0f %4.0f (%3.0f %3.0f) | %4.0f %4.0f (%3.0f %3.0f) | %4.0f %4.0f %4.0f %4.0f | %s %s | %s %s"%(t,g(e("LTH")),g(e("LSH")),la(e("LTH")),la(e("LSH")),g(e("RTH")),g(e("RSH")),la(e("RTH")),la(e("RSH")),deg(np.arctan2(to[2],to[1])),deg(np.arctan2(-to[0],to[1])),deg(np.arctan2(-ep[2],ep[0])),deg(np.arctan2(-ha[2],ha[0])),*[np.round(e(n),1) for n in("LUA","LLA","RUA","RLA")]))
