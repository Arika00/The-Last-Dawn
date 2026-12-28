from cc import *
M=dict(by=-.0,rx=.32,lx=-.32)
T_={'REPOS':G['REPOS'],
 'M1':garde(**M,px=1.12,py=-.46,pz=-.52,th=30,psi=-3,cr=0,gx=-.80,gy=.42,gz=-.78,cl=-.8,ci=.4),
 'M2':garde(**M,px=1.14,py=-.56,pz=-.38,th=20,psi=-4,cr=0,gx=-.82,gy=.16,gz=-.58,cl=-.8,ci=.4),
 'PRETE':garde(**M,px=1.12,py=-.34,pz=-.62,th=38,psi=-2,cr=.1,gx=-.72,gy=.74,gz=-.98,cl=-.9,ci=.4)}
if __name__=='__main__':
    for n,v in T_.items(): o=pose(v); bilan(n,[o])
    planche([fkea(pose(v)) for v in T_.values()],'/tmp/m1.png',list(T_),vues=('dos','trois','profil','face'),px=200)
