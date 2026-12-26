from pass_cc import *
def melange(a,b,u,bo={}):
    s=u*u*(3-2*u); A,B=G[a],dict(G[b]); B['ro']+=360*round((A['ro']-B['ro'])/360); w=math.sin(math.pi*u)**2
    return {k:A[k]+(B[k]-A[k])*s+bo.get(k,0)*w for k in PISTES}
AX_B={('GAUCHE','DROITE'):dict(pz=-.30,th=14,cr=.1),('DROITE','HAUT'):dict(px=.10,pz=-.12),('GAUCHE','HAUT'):dict(px=.05,pz=-.35,cr=.1)}
if __name__=='__main__':
    for (a,b),bo in AX_B.items():
        V=[melange(a,b,i/14,bo) for i in range(15)]; print(round(cout(V),2)); bilan(a+'>'+b,[pose(v) for v in V])
    M=dict(by=-.0,rx=.32,lx=-.32)
    for n,d in dict(MARCHE=dict(px=1.20,py=-.56,pz=-.26,th=-8,psi=-6,cr=-.5,gx=-.74,gy=.24,gz=-.82),PRETEM=dict(px=1.16,py=.06,pz=-.80,th=30,psi=-2,cr=-.4,gx=-.52,gy=.92,gz=-1.05)).items():
        v=garde(**M,**d); bilan(n,[pose(v)])
