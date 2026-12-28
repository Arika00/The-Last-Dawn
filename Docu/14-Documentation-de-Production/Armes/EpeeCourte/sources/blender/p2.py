from post import *
B=V['B']
base=var(B,by=-.32,ba=-4,bc=-22,ca=-9,cb=2,cc=-28,na=-5,nb=0,nc=-2,px=1.22,py=-.40,pz=-.50,th=40,psi=-4,gx=-.42,gy=.98,gz=-.98,cl=.0,lx=-.52,lz=-.66,ll=-8,rx=.58,rz=.52,rl=-46)
V2={'E':base,'F':var(base,psi=-9,px=1.26,gx=-.55,gy=.86,gz=-1.12),'G':var(base,psi=-9,th=34,py=-.46,pz=-.42,px=1.28,gx=-.30,gy=.90,gz=-1.05),'H':var(base,psi=-6,th=46,py=-.44,pz=-.44,px=1.24,gx=-.62,gy=.78,gz=-.92,ci=.5)}
if __name__=='__main__':
    for n,v in V2.items():
        o=pose(v); p=fkea(o); f=-p['RLA'].col[1].xyz.normalized(); print('--',n,'av-bras/lame %.0f'%deg(f.angle(p['epee'].col[1].xyz)),'RH',tuple(round(x,2) for x in p['RH'].translation),'pointe',tuple(round(x,2) for x in p['epee']@Vector((0,2.55,0)))); bilan(n,[o])
    planche([fkea(pose(v)) for v in V2.values()],'v2.png',list(V2),vues=('dos','trois','profil','face'),px=260)
