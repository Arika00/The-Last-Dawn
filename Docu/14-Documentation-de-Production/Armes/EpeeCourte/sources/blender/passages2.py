# Un coup léger file aussi vers le E (comme l'épaule du Warden), les deux clics et l'estoc : même calcul que les passages entre coups.
from passages import *
import passages as pp
ARME2={'E':.16,'IMPARABLE':.30,'ESTOC':.28}
pp.BOSSE.update({('DROITE','E'):dict(pz=-.55,cr=.8),('DROITE','IMPARABLE'):dict(pz=-.7,cr=.8,py=.2),('HAUT','IMPARABLE'):dict(pz=-.25),('DROITE','ESTOC'):dict(pz=-.5)})
def suite2(A,B,p0=FIN):
    pp.IN=ARME2[B.nom]; f,T=passage(A,B,p0); P=[A.pose(p0-.08+i/60) for i in range(5)]; s=0
    while s<T: P.append(f(s)); s+=1/60
    t=pp.IN+s-T
    while t<pp.IN+.25: P.append(B.pose(t)); t+=1/60
    return P
if __name__=='__main__':
    F=[]
    for b in (technique(),imparable(),estoc()):
        for a in (droite(),gauche(),haut()):
            P=suite2(a,b); bilan(a.nom[0]+'>'+b.nom,P,1/60); F+=[fkea(P[i]) for i in(8,13,18,23)]
    planche(F[:12],'/home/claude/ea/p3.png',['%d'%i for i in range(12)],px=115); planche(F[12:24],'/home/claude/ea/p4.png',['%d'%i for i in range(12)],px=115)
