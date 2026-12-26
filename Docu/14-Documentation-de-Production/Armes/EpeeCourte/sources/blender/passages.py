# Enchaînements directs : de la fin d'un coup à l'armement du suivant, dans l'espace des courbes (position de main, lame, buste, pieds...), vitesses continues.
from gestes import *
FIN,IN,CH=.56,.28,.36+.15+.39*.78
BOSSE={('DROITE','DROITE'):dict(px=.27,psi=-7.4,th=-16.8,py=.05,pz=-.45,cr=.6),('DROITE','GAUCHE'):dict(psi=-15.8,px=.29,th=-33.2,pz=-.18,cr=.15),('DROITE','HAUT'):dict(psi=-25,px=.41,th=-27.7,py=.12,pz=-.68,cr=.41),
 ('GAUCHE','DROITE'):dict(py=-.18,pz=-.06,cr=.49),('GAUCHE','GAUCHE'):dict(psi=-16.9,px=.23,pz=-.49,cr=.41),('GAUCHE','HAUT'):dict(px=.28,th=1.7,py=.3,pz=-.53,cr=.34),
 ('HAUT','DROITE'):dict(psi=7.6,px=.35,cr=.48),('HAUT','GAUCHE'):dict(psi=-8.2,py=-.29,pz=-.39,cr=.2),('HAUT','HAUT'):dict(px=.29,psi=2.1,th=4.6,py=-.18,pz=-.45,cr=.25)}
def etat(c,t,h=1e-3):
    a,b=c.v(max(t-h,0)),c.v(min(t+h,c.dur)); return c.v(t),{k:(b[k]-a[k])/(2*h) for k in a}
def passage(A,B,p0=FIN):
    v0,d0=etat(A,p0); v1,d1=etat(B,IN); T=CH-p0+IN; bo=BOSSE.get((A.nom,B.nom),{}); b0=sm((p0-(A.dur-A.r1))/A.r1)
    def f(t):
        u=max(0,min(1,t/T)); h00=2*u**3-3*u**2+1; h10=u**3-2*u**2+u; h01=1-h00; h11=u**3-u**2
        v={k:h00*v0[k]+h10*T*d0[k]+h01*v1[k]+h11*T*d1[k]+bo.get(k,0)*math.sin(math.pi*u)**2 for k in v0}
        for s in 'rl':   # le pied qui change de place se lève
            d=math.hypot(v1[s+'x']-v0[s+'x'],v1[s+'z']-v0[s+'z'])
            if d>.12: v[s+'y']+=min(.14,.3*d)*math.sin(math.pi*u)**2
        o=pose_de(v,A.gd,0,b0*(1-sm(u*2))); w=b0*(1-sm(u*2)); I=Matrix.Identity(4)
        for j in JN: o[j]=o[j]@lerpj(I,A.d1[j],w)
        return o
    return f,T
def bilan(nom,P,dt):
    F=[fkea(o) for o in P]; cont={}; sol=9
    for i,p in enumerate(F):
        pts=[p['epee']@Vector((dx,y,0)) for y in np.linspace(.45,2.55,14) for dx in(-.1,.1)]; sol=min(sol,min(q.y for q in pts)+3)
        for k in('Head','UT','LT','RUL','LUL','RLL','LLL','LUA','LLA','RUA','LH'):
            d=max(dedans(p[k],BOX[k],q) for q in pts)
            if d>cont.get('lame/'+k,(0,))[0]: cont['lame/'+k]=(round(d,2),round(i*dt,2))
        for S in 'RL':
            c=[p[S+'LA']@Vector((a*.15,b*.5,cc*.2)) for a in(-1,1) for b in(-1,0,1) for cc in(-1,1)]+[p[S+'H'].translation]
            for k in('Head','UT','LT'):
                d=max(dedans(p[k],BOX[k],q) for q in c)
                if d>max(.05,cont.get(S+'bras/'+k,(0,))[0]): cont[S+'bras/'+k]=(round(d,2),round(i*dt,2))
    w=(0,); r=(0,)
    for i in range(1,len(P)-1):
        for j in JN[3:]:
            g=lambda a,b:min(x:=deg(P[a][j].to_quaternion().rotation_difference(P[b][j].to_quaternion()).angle),360-x)
            e=g(i-1,i); q=abs(g(i,i+1)-e); w=max(w,(round(q),j,round(i*dt,2))); r=max(r,(round(e),j,round(i*dt,2)))
    print(nom,'sol %.2f'%sol,'à-coup',w,'vitesse',r,'contacts',cont,flush=True)
def suite(A,B,p0=FIN):
    f,T=passage(A,B,p0); P=[]; dt=1/60; t=p0-.08
    while t<p0: P.append(A.pose(t)); t+=dt
    s=t-p0
    while s<T: P.append(f(s)); s+=dt
    t=IN+s-T
    while t<.52: P.append(B.pose(t)); t+=dt
    return P
if __name__=='__main__':
    L={c.nom:c for c in(droite(),gauche(),haut())}
    for a in L:
        for b in L: bilan(a[0]+b[0],suite(L[a],L[b]),1/60)
    lignes=[]; tit=[]
    for a in L:
        for b in L:
            f,T=passage(L[a],L[b])
            for u in(.25,.5,.75): lignes.append(fkea(f(u*T))); tit.append('%s%s %.2f'%(a[0],b[0],u))
    planche(lignes[:14],'/home/claude/ea/p1.png',tit[:14],px=110); planche(lignes[14:],'/home/claude/ea/p2.png',tit[14:],px=110)
