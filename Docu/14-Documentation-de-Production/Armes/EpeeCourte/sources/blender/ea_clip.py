# Épée courte (Épée d'armes) : clips à une main. Repère Roblox : x droite, y haut, -z avant ; sol y = -3.
# La main droite tient l'épée avec la prise du jeu (RightGrip) ; le roulis de la lame suit l'avant-bras (poignet le moins plié possible).
from ea_poses import *
from ge_lib import rot, R3, orient, chaine, dedans, ang, piste, deg, rad
import numpy as np
GI=GRIP.inverted()
G={l.split('|')[0]:dec(l.split('|')[1]) for l in open('/home/claude/ea/anims.txt') if l.startswith('garde_')}
def dirlame(psi,th): return (Ry(rad(psi))@Rx(rad(th-90))).col[1].xyz
def lire_garde(o):
    P=fkea(o); r=o['Root']; b=r.translation; c=R3(r)@R3(o['Waist']); n=c@R3(o['Neck'])
    def dr(M):   # inverse de rot(x,y,z)=Ry(z)Rz(-y)Rx(x)
        z=math.atan2(-M[2][0],M[0][0]); q=Ry(-z)@M; y=math.atan2(q[1][0],q[0][0]); q=Rz(-y)@q; return deg(math.atan2(q[2][1],q[1][1])),-deg(y),deg(z)
    v=dict(bx=b.x,by=b.y,bz=b.z); v['ba'],v['bb'],v['bc']=dr(R3(r)); v['ca'],v['cb'],v['cc']=dr(c); v['na'],v['nb'],v['nc']=dr(n)
    E=P['epee']; h=(E@GI@T(0,.1875,0)).translation; d=E.col[1].xyz; v['px'],v['py'],v['pz']=h; v['th']=deg(math.asin(max(-1,min(1,d.y)))); v['psi']=deg(math.atan2(-d.x,-d.z))
    if abs(v['psi'])>90: v['psi']-=math.copysign(180,v['psi']); v['th']=180-v['th']
    w=P['LH']@T(0,.1875,0); UT=T(*b)@c; q=UT.inverted()@w.translation; v['gx'],v['gy'],v['gz']=q
    for s,k,i in (('R','r',1),('L','l',-1)):
        a=P[s+'LL']@T(0,-.5625,0); v[k+'x'],v[k+'y'],v[k+'z']=a.translation.x,a.translation.y+2.625,a.translation.z; f=R3(P[s+'F']); v[k+'p'],_,v[k+'l']=dr(f)
    v['cr']=0; v['cl']=0; return v
def vr(m):   # vrille autour de l'axe du bras (y)
    q=m.to_quaternion(); return deg(2*math.atan2(q.y,q.w))
def pres(x,ref): return ref+(x-ref+180)%360-180
def bras_garde(o):
    """garde du jeu : orientation de l'épée / de la main, direction des coudes, vrilles des bras (repère du corps)"""
    P=fkea(o); r={}
    ch=R3(o['Root'])@R3(o['Waist'])
    for s in 'RL':
        A,F=R3(P[s+'UA']),R3(P[s+'LA']); e=-A.col[1].xyz; f=-F.col[1].xyz; u=(e*.9375+f).normalized(); po=(e-u*e.dot(u)).normalized()
        r[s]=dict(H=R3(ch).inverted()@R3(P[s+'H']),pole=R3(ch).inverted()@po,a=vr(orient(e).inverted()@A),f=vr(orient(f).inverted()@F))
    return r
def pose_de(v,gd=None,w0=0,w1=0):
    o={}; root=T(v['bx'],v['by'],v['bz'])@rot(v['ba'],v['bb'],v['bc']); chest=rot(v['ca'],v['cb'],v['cc']); neck=rot(v['na'],v['nb'],v['nc'])
    o['Root']=root; o['Waist']=R3(root).inverted()@chest; o['Neck']=chest.inverted()@neck; B=T(*root.translation)@chest
    # bras droit
    sh=B@T(.8125,1.3125,0); but=Vector((v['px'],v['py'],v['pz'])); d=dirlame(v['psi'],v['th']); c=v['cr']
    h=R3(chest)@Vector((.74+.5*c,-1+.9*c,.45-.2*c))
    vv=but-sh.translation; D=vv.length; L=(.9375+1)*.985
    if D>L: but=sh.translation+vv*(L/D); vv=but-sh.translation; D=L
    h=guide(h,chest,gd,w0,w1,'R'); u=vv.normalized(); pole=(h-u*h.dot(u)).normalized(); x=(.9375**2-1+D*D)/(2*D); e=u*x+pole*math.sqrt(max(0,.9375**2-x*x)); f=(vv-e).normalized()
    X=-(f-d*f.dot(d)); X.normalize(); Z=X.cross(d); E=Matrix((( X.x,d.x,Z.x,0),(X.y,d.y,Z.y,0),(X.z,d.z,Z.z,0),(0,0,0,1)))
    HR=R3(E)@R3(GI)
    HR=melange(HR,chest,gd,w0,w1,'R'); A,F=vrilles(e,f,gd,w0,w1,'R'); o['RS']=R3(sh).inverted()@A; o['RE']=A.inverted()@F; o['RW']=F.inverted()@HR
    # bras gauche libre (repère du buste), main dans l'axe de l'avant-bras, un peu ouverte
    sl=B@T(-.8125,1.3125,0); bl=B@Vector((v['gx'],v['gy'],v['gz'])); c=v['cl']; h=R3(chest)@Vector((-.74-.5*c,-1+.9*c,.45-.2*c)); vv=bl-sl.translation; D=vv.length
    if D>L: vv=vv*(L/D); D=L
    h=guide(h,chest,gd,w0,w1,'L'); u=vv.normalized(); pole=(h-u*h.dot(u)).normalized(); x=(.9375**2-1+D*D)/(2*D); e=u*x+pole*math.sqrt(max(0,.9375**2-x*x)); f=vv-e
    HL=melange(orient(f)@Ry(math.pi)@eul(-10,0,5),chest,gd,w0,w1,'L'); A,F=vrilles(e,f,gd,w0,w1,'L'); o['LS']=R3(sl).inverted()@A; o['LE']=A.inverted()@F; o['LW']=F.inverted()@HL
    for s,k,i in (('R','r',1),('L','l',-1)):
        hip=root@T(.3125*i,-.375,0); Rf=rot(v[k+'p'],0,v[k+'l']); la=rad(v[k+'l']); hint=Vector((-math.sin(la)+i*.18,0,-math.cos(la)))
        o[s+'H'],o[s+'K'],o[s+'A'],_=chaine(hip,Vector((v[k+'x'],-2.625+v[k+'y'],v[k+'z'])),hint,Rf,1.125,1.125)
    return o
def melange(H,ch,gd,w0,w1,s):
    if not gd: return H
    for g,w in ((gd[0],w0),(gd[1],w1)):
        if w>0: H=lerpj(H,R3(ch)@g[s]['H'],w)
    return H
def guide(h,ch,gd,w0,w1,s):
    if not gd: return h
    h=h.normalized()
    for g,w in ((gd[0],w0),(gd[1],w1)): h=h.lerp(R3(ch)@g[s]['pole'],w)
    return h
def vrilles(e,f,gd,w0,w1,s):
    A,F=orient(e),orient(f)
    if gd:
        K=180 if s=='L' else 0; a=pres(gd[0][s]['a'],0)*w0+pres(gd[1][s]['a'],0)*w1; b=K+(pres(gd[0][s]['f'],K)-K)*w0+(pres(gd[1][s]['f'],K)-K)*w1; A=A@Ry(rad(a)); F=F@Ry(rad(b))
    return A,F
def lerpj(a,b,w):
    q=a.to_quaternion().slerp(b.to_quaternion(),w).to_matrix().to_4x4(); q.translation=a.translation.lerp(b.translation,w); return q
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
class Clip:
    def __init__(s,nom,dur,g0,g1=None,r0=.16,r1=.30,fps=60,**p):
        s.nom,s.dur,s.N=nom,dur,int(round(dur*fps))+1; s.g0,s.g1=G['garde_'+g0],G['garde_'+(g1 or g0)]; a,b=lire_garde(s.g0),lire_garde(s.g1); s.r0,s.r1=r0,r1; s.p={}
        for k in a:
            c=p.get(k) or [(0,None),(dur,None)]
            if c[0][0]>0: c=[(0,None)]+list(c)
            if c[-1][0]<dur: c=list(c)+[(dur,None)]
            s.p[k]=[(t,(a[k] if i==0 else b[k]) if x is None else x) for i,(t,x) in enumerate(c)]
        s.f={k:piste(c) for k,c in s.p.items()}
        s.gd=(bras_garde(s.g0),bras_garde(s.g1)); o0,o1=pose_de(s.v(0),s.gd,1,0),pose_de(s.v(dur),s.gd,0,1); s.d0={j:o0[j].inverted()@s.g0[j] for j in JN}; s.d1={j:o1[j].inverted()@s.g1[j] for j in JN}
    def v(s,t): return {k:float(f(min(max(t,0),s.dur))) for k,f in s.f.items()}
    def pose(s,t):
        a,b=1-sm(t/s.r0),sm((t-(s.dur-s.r1))/s.r1); o=pose_de(s.v(t),s.gd,a,b); I=Matrix.Identity(4)
        for j in JN: o[j]=o[j]@lerpj(I,s.d0[j],a)@lerpj(I,s.d1[j],b)
        return o
    def poses(s): return [s.pose(i*s.dur/(s.N-1)) for i in range(s.N)]
    def bilan(s):
        P=s.poses(); F=[fkea(o) for o in P]; cont={}; sol=9; pd=(0,0); n=s.N; T_=lambda i:round(i*s.dur/(n-1),2)
        for i,p in enumerate(F):
            pts=[p['epee']@Vector((dx,y,0)) for y in np.linspace(.45,2.55,14) for dx in(-.1,.1)]; sol=min(sol,min(q.y for q in pts)+3); a=ang(p['RH'],p['RLA']); pd=max(pd,(round(a),T_(i)))
            for k in('Head','UT','LT','RUL','LUL','RLL','LLL','LUA','LLA','RUA','LH'):
                d=max(dedans(p[k],BOX[k],q) for q in pts)
                if d>.0 and d>cont.get('lame/'+k,(0,))[0]: cont['lame/'+k]=(round(d,2),T_(i))
            for S in 'RL':
                c=[p[S+'LA']@Vector((a*.15,b*.5,cc*.2)) for a in(-1,1) for b in(-1,0,1) for cc in(-1,1)]+[p[S+'H'].translation]
                for k in('Head','UT','LT'):
                    d=max(dedans(p[k],BOX[k],q) for q in c)
                    if d>.05 and d>cont.get(S+'bras/'+k,(0,))[0]: cont[S+'bras/'+k]=(round(d,2),T_(i))
        w=(0,)
        for i in range(1,n-1):
            for j in JN[3:]:
                g=lambda a,b:min(x:=deg(P[a][j].to_quaternion().rotation_difference(P[b][j].to_quaternion()).angle),360-x)
                e=g(i-1,i); q=abs(g(i,i+1)-e); w=max(w,(round(q),j,T_(i),round(e)))
        tip=[p['epee']@Vector((0,2.5,0)) for p in F]; vit=[(tip[i]-tip[i-1]).length*60 for i in range(1,n)]; m=max(range(n-1),key=lambda i:vit[i])
        fd=max(max(0,-(min((p[k]@Vector((0,-.1875,z))).y for z in(-.42,.42))+3)) for p in F for k in('RF','LF'))
        res=max(deg(s.d0[j].to_quaternion().angle)%360 for j in JN); res=min(res,360-res); print(s.nom,'résidu %.0f'%res,'poignet',pd,'sol %.2f'%sol,'pied sous sol %.2f'%fd,'pointe max %.0f @%.2f'%(vit[m],T_(m)),'à-coup',w,'contacts',cont); return P
