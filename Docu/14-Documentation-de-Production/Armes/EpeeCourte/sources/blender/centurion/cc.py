# Épée courte façon Centurion : pied gauche devant, lame près du corps, poing gauche prêt.
# Une seule fonction de pose pour tout (gardes, coups, esquives, course). Repère Roblox : x droite, y haut, -z avant ; sol y = -3.
# Le roulis de la lame est une piste (ro) : la main ne peut plus tourner toute seule quand l'avant-bras et la lame s'alignent.
# pr : inclinaison de l'épée dans le poing (degrés), pour que l'avant-bras passe derrière la lame sans casser le poignet.
from ea_poses import *
from ge_lib import rot, R3, orient, chaine, dedans, ang, piste, deg, rad
from ea_rendu import planche
import numpy as np
GI=GRIP.inverted().to_3x3().to_4x4()
PISTES=["bx","by","bz","ba","bb","bc","ca","cb","cc","na","nb","nc","px","py","pz","th","psi","ro","pr","gx","gy","gz","rx","ry","rz","rp","rl","lx","ly","lz","lp","ll","cr","cl","ce","ci"]
LMAX=1.9375*.985; LJ=2.25*.9995
def base_lame(v): return Ry(rad(v['psi']))@Rx(rad(v['th']-90))
def bras2(sh,but,h,L=LMAX):
    vv=but-sh; D=max(vv.length,.2); 
    if D>L: vv=vv*(L/D); D=L
    u=vv.normalized(); pole=(h-u*h.dot(u)).normalized(); x=(.9375**2-1+D*D)/(2*D); e=u*x+pole*math.sqrt(max(0,.9375**2-x*x)); return e,vv-e
def seg(u,X):   # segment de jambe : -Y le long de l'os, X = axe du genou (vraie charnière, la cuisse regarde où le genou plie)
    Y=-u.normalized(); Z=X.cross(Y); return Matrix(((X.x,Y.x,Z.x,0),(X.y,Y.y,Z.y,0),(X.z,Y.z,Z.z,0),(0,0,0,1)))
def jambe(root,hip,but,hint,Rf):
    h=hip.translation; vv=but-h
    if vv.length>LJ: vv=vv*(LJ/vv.length)
    u=vv.normalized(); pole=(hint-u*hint.dot(u)).normalized(); x=vv.length/2; e=u*x+pole*math.sqrt(max(0,1.125**2-x*x)); X=u.cross(pole).normalized(); A,F=seg(e,X),seg(vv-e,X)
    return R3(root).inverted()@A,A.inverted()@F,F.inverted()@Rf
def pose(v,naturel=False):
    o={}; root=T(v['bx'],v['by'],v['bz'])@rot(v['ba'],v['bb'],v['bc']); chest=rot(v['ca'],v['cb'],v['cc']); neck=rot(v['na'],v['nb'],v['nc'])
    o['Root']=root; o['Waist']=R3(root).inverted()@chest; o['Neck']=chest.inverted()@neck; B=T(*root.translation)@chest; Bt=T(*root.translation)@chest
    c=v['cr']; h=R3(chest)@Vector((.74+.5*c-.5*v['ce'],-1+.9*c+.4*v['ce'],.45-.2*c-1.4*v['ce'])); sh=(B@T(.8125,1.3125,0)).translation; e,f=bras2(sh,Vector((v['px'],v['py'],v['pz'])),h)
    b=base_lame(v); fu=f.normalized()
    d=b.col[1].xyz; n=-(fu-d*fu.dot(d)); q=b.to_3x3().transposed()@n; rn=(deg(math.atan2(-q.z,q.x)),n.length)
    if naturel: return rn
    E=b@Ry(rad(v['ro'])); H=E@Rz(-rad(v['pr']))@GI
    A,F=orient(e),orient(f); o['RS']=chest.inverted()@A; o['RE']=A.inverted()@F; o['RW']=F.inverted()@H
    c=v['cl']; i_=v['ci']; h=R3(chest)@Vector((-.74-.5*c+.45*i_,-1+.9*c-.3*i_,.45-.2*c+1.6*i_)); sh=(B@T(-.8125,1.3125,0)).translation; e,f=bras2(sh,B@Vector((v['gx'],v['gy'],v['gz'])),h)
    A,F=orient(e),orient(f); o['LS']=chest.inverted()@A; o['LE']=A.inverted()@F; o['LW']=eul(-8,0,4)
    for s,k,i in (('R','r',1),('L','l',-1)):
        hip=root@T(.3125*i,-.375,0); pp=rad(v[k+'p']); yp=max(v[k+'y'],.42*abs(math.sin(pp))-.375*(1-math.cos(pp))); Rf=rot(v[k+'p'],0,v[k+'l']); la=rad(v[k+'l']); hint=Vector((-math.sin(la)+i*.18,0,-math.cos(la)))
        o[s+'H'],o[s+'K'],o[s+'A']=jambe(root,hip,Vector((v[k+'x'],-2.625+yp,v[k+'z'])),hint,Rf)
    o['GRIP']=GRIP@Rz(rad(v['pr'])); return o
def garde(**d):
    v={k:0.0 for k in PISTES}; v.update(d)
    if 'ro' not in d: v['ro']=pose(v,True)[0]
    return v
def wrap(x): return (x+180)%360-180
def roulis(vs,dt,r0,r1,lam=2.0e-6,confiance=1.0,coupe=None):
    """roulis régulier : suit la prise naturelle là où elle est nette, ne tourne jamais tout seul quand elle ne l'est pas"""
    n=len(vs); N=[pose(v,True) for v in vs]; c=np.array([min(1,max(0,(x[1]-.30)/.45))**2 for x in N])*confiance; rn=np.array([x[0] for x in N])
    if coupe:   # pendant la taille, le tranchant suit le mouvement de la lame
        P=[Vector((v['px'],v['py'],v['pz']))+base_lame(v).col[1].xyz*1.6 for v in vs]
        for i in range(1,n-1):
            k=min(1,max(0,(i*dt-coupe[0])/.05),1)*min(1,max(0,(coupe[1]-i*dt)/.06)); 
            if k<=0: continue
            w=P[i+1]-P[i-1]; q=base_lame(vs[i]).to_3x3().transposed()@w; a=deg(math.atan2(-q.z,q.x)); a=min((a,a+180,a-180),key=lambda x:abs(wrap(x-(coupe[2] if len(coupe)>2 else rn[i]))))
            rn[i]=rn[i]+wrap(a-rn[i])*k if k<1 else a; c[i]=max(c[i],k*.8)
    est=np.linspace(r0,r0+wrap(r1-r0),n); D=np.zeros((n-2,n))
    for i in range(n-2): D[i,i:i+3]=1,-2,1
    Q=lam/dt**4*D.T@D
    for it in range(25):
        z=est+np.array([wrap(a-b) for a,b in zip(rn,est)]); w=c.copy(); w[0]=w[-1]=1e4; z[0]=r0; z[-1]=est[-1]=r0+wrap(est[-1]-r0) if False else z[-1]
        z[-1]=r1+360*round((est[-1]-r1)/360); new=np.linalg.solve(np.diag(w)+Q,w*z)
        if np.abs(new-est).max()<.05: est=new; break
        est=new
    return est
class Clip:
    def __init__(s,nom,dur,g0,g1=None,coupe=None,lam=2.0e-6,**p):
        s.nom,s.dur=nom,dur; a,b=g0,(g1 or g0); s.g0,s.g1=a,b; s.p={}
        for k in PISTES:
            c=p.get(k) or [(0,None),(dur,None)]
            c=list(c)
            if c[0][0]>0: c=[(0,None)]+c
            if c[-1][0]<dur: c=c+[(dur,None)]
            s.p[k]=[(t,(a[k] if i==0 else b[k]) if x is None else x) for i,(t,x) in enumerate(c)]
        s.f={k:piste(c) for k,c in s.p.items()}
        if 'ro' not in p:
            m=int(round(dur*120))+1; ts=np.linspace(0,dur,m); r=roulis([s.v(t) for t in ts],dur/(m-1),a['ro'],b['ro'],lam=lam,coupe=coupe); k=int(round(dur/.05)); tk=np.linspace(0,dur,k+1)
            s.p['ro']=[(round(float(t),3),float(np.interp(t,ts,r))) for t in tk]; s.f['ro']=piste(s.p['ro'])
            # la garde d'arrivée peut être atteinte à un tour près
            s.tour=round((s.p['ro'][-1][1]-b['ro'])/360)
    def v(s,t): t=min(max(t,0),s.dur); return {k:float(f(t)) for k,f in s.f.items()}
    def pose(s,t): return pose(s.v(t))
def bilan(nom,P,dt=1/60,contact=None):
    F=[fkea(o) for o in P]; cont={}; sol=9; pg=(0,); av=[]; 
    for i,p in enumerate(F):
        t=round(i*dt,2); pts=[p['epee']@Vector((dx,y,0)) for y in np.linspace(.45,2.55,14) for dx in(-.1,.1)]; sol=min(sol,min(q.y for q in pts)+3); a=ang(p['RH'],p['RLA']); pg=max(pg,(round(a),t))
        f=-p['RLA'].col[1].xyz.normalized(); av.append(deg(f.angle(p['epee'].col[1].xyz)))
        for k in('Head','UT','LT','RUL','LUL','RLL','LLL','LUA','LLA','RUA','LH'):
            d=max(dedans(p[k],BOX[k],q) for q in pts)
            if d>cont.get('lame/'+k,(0,))[0]: cont['lame/'+k]=(round(d,2),t)
        for S in 'RL':
            c=[p[S+'LA']@Vector((x*.15,b*.5,z*.2)) for x in(-1,1) for b in(-1,0,1) for z in(-1,1)]+[p[S+'H'].translation]
            for k in('Head','UT','LT'):
                d=max(dedans(p[k],BOX[k],q) for q in c)
                if d>max(.05,cont.get(S+'bras/'+k,(0,))[0]): cont[S+'bras/'+k]=(round(d,2),t)
        d=max(dedans(p['UT'],BOX['UT'],p['LH'].translation),0)
    w=(0,); r=(0,); rm=(0,); g=lambda A,B:min(x:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-x)
    for i in range(1,len(P)):
        for j in JN[3:]:
            e=g(P[i-1][j],P[i][j]); r=max(r,(round(e),j,round(i*dt,2)))
            if i<len(P)-1: w=max(w,(round(abs(g(P[i][j],P[i+1][j])-e)),j,round(i*dt,2)))
        # roulis propre de la lame : rotation autour de son axe
        a,b=F[i-1]['epee'],F[i]['epee']; q=a.col[1].xyz.normalized().rotation_difference(b.col[1].xyz.normalized()); x=q@a.col[0].xyz.normalized(); rm=max(rm,(round(deg(x.angle(b.col[0].xyz.normalized()))),round(i*dt,2)))
    tip=[p['epee']@Vector((0,2.55,0)) for p in F]; vit=max(((tip[i]-tip[i-1]).length/dt,round(i*dt,2)) for i in range(1,len(tip))) if len(tip)>1 else (0,0)
    fd=max(max(0,-(min((p[k]@Vector((0,-.1875,z))).y for z in(-.42,.42))+3)) for p in F for k in('RF','LF'))
    ex='' if contact is None else ' contact: avant-bras/lame %.0f, pointe z %.2f'%(av[int(round(contact/dt))],min(q.z for q in tip))
    print(nom,'poignet',pg,'sol %.2f'%sol,'pied<sol %.2f'%fd,'pointe %.0f@%.2f'%vit,'à-coup',w,'vitesse',r,'roulis',rm,'contacts',cont,ex,flush=True)
def poses(c): return [c.pose(min(i/60,c.dur)) for i in range(int(round(c.dur*60))+1)]
# ---------------- GARDES ET TENUES ----------------
PIEDS=dict(lx=-.56,lz=-.66,ll=-8,rx=.60,rz=.56,rl=-44)
# 27/12, 22 h 45 : gardes d'après la vidéo du Centurion : main près de la hanche, avant-bras vers l'avant, lame qui menace l'adversaire
G={'DROITE':garde(bx=-.01,by=-.42,bz=.04,ba=-3,bc=-28,ca=-11,cb=0,cc=-26,na=-3,nc=-2,px=1.08,py=-.10,pz=-1.0,th=30,psi=4,ro=-33,cr=.1,gx=-.42,gy=1.02,gz=-1.10,**PIEDS),
   'GAUCHE':garde(bx=-.01,by=-.42,bz=.04,ba=-3,bc=-20,ca=-11,cb=0,cc=8,na=-3,nc=2,px=-.22,py=.12,pz=-1.42,th=34,psi=26,ro=-56,gx=-.98,gy=.62,gz=-.40,cr=.6,ce=0,**PIEDS),
   'HAUT':garde(bx=-.01,by=-.40,bz=.04,ba=-3,bc=-24,ca=-9,cb=0,cc=-18,na=-3,nc=-1,px=1.04,py=1.12,pz=-.98,th=58,psi=4,gx=-.44,gy=1.04,gz=-1.10,cr=.35,**PIEDS)}
PR=dict(lx=-.46,lz=-.40,ll=-4,rx=.46,rz=.36,rl=-36)
G['REPOS']=garde(bx=0,by=-.17,bz=.02,ba=-1,bc=-18,ca=-5,cc=-12,na=-3,nc=-2,px=1.22,py=-.62,pz=-.16,th=-9,psi=-5,cr=-.5,gx=-.62,gy=.14,gz=-.70,**PR)
G['PRETE']=garde(bx=0,by=-.20,bz=.02,ba=-1,bc=-18,ca=-6,cc=-14,na=-3,nc=-2,px=1.10,py=.10,pz=-.78,th=22,psi=-2,gx=-.46,gy=.92,gz=-.98,**PR)
# gardes d'avant le 27/12 au soir : départ et fin de l'estoc, du E et des deux clics, gardés tels quels (le jeu y passe depuis la garde tenue)
_V={'DROITE':garde(bx=-.01,by=-.37,bz=.02,ba=-2,bc=-24,ca=-9,cb=0,cc=-18,na=-3,nc=-2,px=1.38,py=.62,pz=-.82,th=62,psi=-34,ro=-33,cr=.5,gx=-.42,gy=1.16,gz=-1.12,**PIEDS),
   'GAUCHE':garde(bx=-.01,by=-.37,bz=.02,ba=-2,bc=-20,ca=-9,cb=0,cc=4,na=-3,nc=2,px=-.28,py=.74,pz=-1.42,th=62,psi=44,ro=-56,gx=-.86,gy=.56,gz=-.62,cr=1.2,ce=-.2,**PIEDS),
   'HAUT':garde(bx=-.01,by=-.35,bz=.02,ba=-2,bc=-22,ca=-7,cb=0,cc=-14,na=-3,nc=-1,px=.92,py=1.58,pz=-.86,th=74,psi=-6,gx=-.44,gy=1.10,gz=-1.12,cr=.35,**PIEDS)}
_V['HAUT']=garde(**{**{k:x for k,x in _V['HAUT'].items() if k!='ro'},'ce':-.3,'cr':.5,'px':1.12})
G['VD'],G['VH']=_V['DROITE'],_V['HAUT']
import json as _j, os as _o
if _o.path.exists('/home/claude/ea9/gardes9.json'):
    for _n,_v in _j.load(open('/home/claude/ea9/gardes9.json')).items(): G[_n].update(_v)
if __name__=='__main__':
    for n,v in G.items():
        o=pose(v); p=fkea(o); bilan(n,[o]); print('   ro %.0f avant-bras/lame %.0f'%(v['ro'],deg((-p['RLA'].col[1].xyz).angle(p['epee'].col[1].xyz))))
    planche([fkea(pose(v)) for v in G.values()],'/home/claude/ea9/cc_gardes.png',list(G),px=250)
