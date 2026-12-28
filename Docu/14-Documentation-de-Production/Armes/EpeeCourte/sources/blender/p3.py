from hinge import *
E0=V2['E']
b=var(E0,by=-.37,bz=-.03,ba=-5,bc=-24,ca=-10,cb=2.5,cc=-30,na=-4,lx=-.54,lz=-.74,ll=-6,rx=.60,rz=.56,rl=-48)
V3={'avant':E0,
 'I':var(b,gx=-.74,gy=.62,gz=-1.06,cl=.0,ci=0),
 'J':var(b,gx=-.66,gy=.84,gz=-1.02,cl=.05,ci=0),
 'K':var(b,gx=-.80,gy=.40,gz=-.86,cl=.1,ci=0),
 'L':var(b,gx=-.60,gy=.95,gz=-.86,cl=.35,ci=0)}
def fin(v,lw=(14,0,6)):
    o=charniere(pose(v)); o['LW']=eul(*lw); return o
if __name__=='__main__':
    P=[]
    for n,v in V3.items():
        o=charniere(pose(v)) if n=='avant' else fin(v); p=fkea(o); P.append(p); bilan(n,[o]); print('   LS',E3(o['LS']),'LE',E3(o['LE']),'main G',tuple(round(x,2) for x in p['LH'].translation))
    planche(P,'v4.png',list(V3),vues=('dos','trois','profil','face'),px=230)
