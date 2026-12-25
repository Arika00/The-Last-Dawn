# à-coups : vitesse et accélération angulaire de chaque articulation sur le cycle (rapport pic / moyenne)
import json,sys,numpy as np
from rig import *
from scipy.spatial.transform import Rotation as Ro
def rep(F,cyc=1.9,loop=True):
    n=len(F); out={}
    for i,j in enumerate(ORDER):
        R=[np.array(f[i]).reshape(3,3) for f in F]
        w=np.array([Ro.from_matrix(R[k].T@R[(k+1)%n]).as_rotvec(degrees=True) for k in range(n if loop else n-1)])*n*cyc
        a=np.diff(np.vstack([w,w[:1]]) if loop else w,axis=0)*n*cyc
        out[j]=(np.linalg.norm(w,axis=1).max(),np.linalg.norm(a,axis=1).max()/1000,int(np.linalg.norm(a,axis=1).argmax())/n)
    return out
if __name__=="__main__":
    import depart3
    from foulee3 import make3
    from cycle import pack
    for n in("course","sprint"):
        F=pack(make3(n,96)[0]); print(n,{k:"v%.0f a%.0fk@%.2f"%v for k,v in rep(F).items()})
