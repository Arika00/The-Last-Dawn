import depart3 as D,numpy as np
from depart3 import *
def deg_(A,B): return deg(np.arccos(np.clip((np.trace(A.T@B)-1)/2,-1,1)))
def run():
    P=[compose(etat(DC(i/60))[1],{s:pied(s,DC(i/60)) for s in "RL"})[0] for i in range(68)]
    for j in("RK","LK","RH","LH","RA","LA","RS","LS","RE","LE","Waist"):
        v=[deg_(a[j][0],b[j][0]) for a,b in zip(P,P[1:])]; k=int(np.argmax(v)); print(j,"max %.0f°/img60 à t=%.2f"%(v[k],k/60),np.round(sorted(v)[-4:]).astype(int),end=" | ")
    print()
if __name__=="__main__":
    run()
