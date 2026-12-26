from relatifs import *
from ea_rendu import planche
def brut(**k):
    o={j:Matrix.Identity(4) for j in JN}
    for j,(a,b,c) in k.items(): o[j]=eul(a,b,c)
    return o
AV={'tenue':dec('-6,-22,0,0,-50,5;-12,2,0;10.8,17,0;-15.4,51.9,53.8;82.3,180,180;-8.9,-69.9,6.2;19.2,-67.9,-16.7;56.5,0,0;12,0,-6;21.1,24.1,7.5;-68.8,0,0;39.5,-46.2,-39.3;61.5,21.7,-.4;-59.1,0,0;2.7,10,3'),
 'hold':brut(RS=(-19.2,-.8,24.6),RE=(77.7,0,0),RW=(-40.8,-33.9,-62.9)),'marche':brut(RS=(-29.7,-1.5,30.5),RE=(82.6,180,180),RW=(-24.6,-37.1,-45)),
 'mTenue':brut(Waist=(-8,2,0),RS=(-24.4,40,44.5),RE=(83.5,180,180),RW=(-2.7,-67.2,1.8),LS=(35,-85.9,-20.6),LE=(18,0,0),LW=(12,0,-6))}
def libre(**d):   # pose depuis la garde droite, valeurs absolues
    z=AX['DROITE']; v=dict(z.v); v.update(d); o=pose_rel(v,z); return o
if __name__=='__main__':
    L=list(AV.items())+[('g'+n,AX[n].g) for n in AX]
    for n,o in L: v=lire_garde(o); print(n,' '.join('%s%.2f'%(k,v[k]) for k in('bc','cc','by','px','py','pz','th','psi','gx','gy','gz','rx','rz','lx','lz')))
    planche([fkea(o) for _,o in L],'/home/claude/ea/repos0.png',[n for n,_ in L],px=170)
# ---- nouvelles tenues hors garde : une main, pied droit devant comme la garde, pointe basse à l'extérieur du genou droit, main gauche libre
def bras_seul(o,js=('RS','RE','RW')): return {j:o[j] for j in js}
NV={
 'tenue':libre(bx=.03,by=-.13,bz=.0,ba=-1,bb=0,bc=22,ca=-4,cb=1.5,cc=16,na=-2,nb=0,nc=2, px=1.30,py=-.02,pz=-.72,th=-34,psi=-9, gx=-1.00,gy=-.30,gz=-.22, rx=.46,rz=-.46,rl=-10,lx=-.44,lz=.38,ll=36),
 'marche':libre(bx=0,by=0,bz=0,ba=0,bb=0,bc=0,ca=0,cb=0,cc=0,na=0,nb=0,nc=0, px=1.32,py=.02,pz=-.62,th=-26,psi=-8, gx=-.95,gy=-.4,gz=-.2, rx=.32,rz=0,lx=-.32,lz=0),
 'prete':libre(bx=0,by=0,bz=0,ba=0,bb=0,bc=0,ca=0,cb=0,cc=0,na=0,nb=0,nc=0, px=1.22,py=.30,pz=-.88,th=22,psi=2, gx=-.95,gy=-.4,gz=-.2, rx=.32,rz=0,lx=-.32,lz=0),
}
def txt(o,j): e=o[j].to_euler('ZXY'); t=o[j].translation; return '%s={%.1f,%.1f,%.1f%s}'%(j,deg(e.x),deg(e.y),deg(e.z),',%.3f,%.3f,%.3f'%tuple(t) if j=='Root' else '')
if __name__=='__main__':
    planche([fkea(NV['tenue']),fkea(NV['marche']),fkea(NV['prete']),fkea(AX['HAUT'].g)],'/home/claude/ea/repos1.png',['repos','marche','prete','garde'],px=230)
    for n,o in NV.items():
        p=fkea(o); print(n,'poignet %.0f'%ang(p['RH'],p['RLA']),{k:round(max(dedans(p[k],BOX[k],p['epee']@Vector((0,y,0))) for y in np.linspace(.45,2.55,14)),2) for k in('LT','UT','RUL','RLL','RF')},'pointe bas %.2f'%((p['epee']@Vector((0,2.55,0))).y+3)); print('  ',','.join(txt(o,j) for j in JN))
