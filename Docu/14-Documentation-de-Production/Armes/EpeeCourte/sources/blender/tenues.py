# Tenues hors garde de l'épée courte : une main, pied droit devant comme en garde, pointe basse à l'extérieur du genou droit, main gauche libre.
from repos import *
def T0(c=-.6,**d):
    z=AX['DROITE']; v=dict(z.v); v.update(d); r=pose_rel(v,z); v['cr']=v['cl']=c; o=pose_de(v,(z.gd,z.gd),0,0)
    for j in JN: r[j]=o[j]
    return r
DEB=dict(bx=0,by=0,bz=0,ba=0,bb=0,bc=0,ca=0,cb=0,cc=0,na=0,nb=0,nc=0,rx=.32,rz=0,lx=-.32,lz=0,rl=0,ll=0)
TN={'repos':T0(bx=.03,by=-.13,bz=0,ba=-1,bb=0,bc=22,ca=-4,cb=1.5,cc=16,na=-2,nb=0,nc=2,rx=.46,rz=-.46,rl=-10,lx=-.44,lz=.38,ll=36,gx=-.98,gy=-.40,gz=-.10,px=1.14,py=-.42,pz=-.66,th=-32,psi=-6),
 'marche':T0(**dict(DEB,gx=-.95,gy=-.5,gz=-.05,px=1.16,py=-.34,pz=-.52,th=-26,psi=-7)),
 'prete':T0(**dict(DEB,gx=-.95,gy=-.5,gz=-.05,px=1.14,py=.02,pz=-.86,th=14,psi=2))}
if __name__=='__main__':
    for n,o in TN.items():
        p=fkea(o); print(n,'poignet %.0f'%ang(p['RH'],p['RLA']),'contact',{k:round(max(dedans(p[k],BOX[k],p['epee']@Vector((0,y,0))) for y in np.linspace(.45,2.55,14)),2) for k in('LT','RUL','RLL')},'pointe %.2f'%((p['epee']@Vector((0,2.55,0))).y+3)); print('  ',','.join(txt(o,j) for j in JN))
    planche([fkea(o) for o in TN.values()]+[fkea(AX['DROITE'].g)],'/home/claude/ea/tenues.png',list(TN)+['garde D'],px=230)
