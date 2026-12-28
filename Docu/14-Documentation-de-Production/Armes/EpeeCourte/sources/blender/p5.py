from p4 import *
V5={'R':monde(b,-.52,.60,-1.62,cl=-.7,ci=.2),
 'S':monde(b,-.46,.72,-1.66,cl=-1.0,ci=.4),
 'T':monde(b,-.50,.42,-1.58,cl=-.8,ci=.5),
 'U':monde(b,-.38,.58,-1.70,cl=-1.2,ci=.3),
 'W':monde(b,-.44,.86,-1.52,cl=-1.2,ci=.6)}
if __name__=='__main__':
    P=[]
    for n,v in V5.items():
        o=fin(v); p=fkea(o); P.append(p); bilan(n,[o]); print('   LS',E3(o['LS']),'LE',E3(o['LE']))
    planche(P,'v6.png',list(V5),vues=('dos','trois','profil','face'),px=230)
