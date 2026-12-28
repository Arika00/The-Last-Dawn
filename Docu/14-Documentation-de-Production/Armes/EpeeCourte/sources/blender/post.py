import sys; sys.path[:0]=['/home/claude/ea9']
from cc import *
def P(**d): return garde(**{**dict(cr=.1,ce=0),**d})
A=P(bx=.02,by=-.30,bz=.03,ba=-4,bc=-20,ca=-9,cc=-24,na=-3,nc=-3,px=1.10,py=-.30,pz=-.62,th=40,psi=6,gx=-.48,gy=.62,gz=-1.02,lx=-.50,lz=-.62,ll=-6,rx=.54,rz=.50,rl=-42)
V={'A':A,
 'B main plus basse':P(**{**A,'py':-.42,'pz':-.52,'th':36,'psi':4,'ro':None}) if 0 else None}
def var(b,**d):
    v={k:x for k,x in b.items() if k!='ro'}; v.update(d); return garde(**v)
V={'A':A,'B':var(A,py=-.42,pz=-.50,th=38,psi=2,px=1.16),'C':var(A,py=-.22,pz=-.80,th=44,psi=10,px=1.02,ca=-11,by=-.38),'D':var(A,py=-.36,pz=-.70,th=42,psi=8,px=1.06,bc=-26,cc=-32,gx=-.35,gy=.75,gz=-1.0)}
if __name__=='__main__':
    for n,v in V.items():
        o=pose(v); p=fkea(o); e=p['RLL'].col[3].xyz if 'RLL' in p else 0
        f=-p['RLA'].col[1].xyz.normalized(); print('--',n,'avant-bras/lame %.0f'%deg(f.angle(p['epee'].col[1].xyz)),'avant-bras incl %.0f'%deg(math.asin(f.y)),'poing',tuple(round(x,2) for x in p['RH'].translation),'bassin LT',tuple(round(x,2) for x in p['LT'].translation)); bilan(n,[o])
    planche([fkea(pose(v)) for v in V.values()],'v1.png',list(V),vues=('dos','trois','profil','face'),px=260)
