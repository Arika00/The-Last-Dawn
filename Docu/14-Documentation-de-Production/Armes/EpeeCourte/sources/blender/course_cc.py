# Course façon Centurion, bras refaits (26/12 soir) : vrais bras de coureur, coudes pliés près du corps, épaules qui balancent d'avant en arrière ; le poignet reste dans l'axe de l'avant-bras,
# la lame est portée devant, vers le haut. Phase 0 = pose du pied droit. Et le saut en courant : la foulée qui s'envole, du pied qui pousse au pied d'en face.
from cc import *
def per(*c):   # courbe périodique (phase 0..1), dérivée continue
    c=list(c); return piste([(t+k,v) for k in(-1,0,1) for t,v in c]+[(2+c[0][0],c[0][1])])
UP,AV=1.0,.9375
def main_bras(cote,sw,co,ouv,ren):   # épaule (balancement, écart), coude plié : place du poignet depuis l'épaule, dans le repère du buste. sw>0 : bras devant
    s,e=rad(sw),rad(sw+co); o,r=rad(ouv),rad(ren); f=(math.sin(e),-math.cos(e))
    return Vector((cote*(UP*math.sin(o)-AV*math.sin(r)),-UP*math.cos(s)*math.cos(o)+AV*f[1]*math.cos(r),-UP*math.sin(s)-AV*f[0]*math.cos(r))), Vector((-cote*math.sin(r),f[1]*math.cos(r),-f[0]*math.cos(r)))
def bras_course(o,R,L,poign=16,deh=10):
    """R, L : (balancement, coude, écart, rentré) ; règle poignet, coudes et lame. poign : lame couchée vers l'avant dans le poignet, deh : pointe vers l'extérieur"""
    chest=rot(o['ca'],o['cb'],o['cc']); B=T(o['bx'],o['by'],o['bz'])@chest
    m,f=main_bras(1,*R); p=B@(Vector((.8125,1.3125,0))+m); o['px'],o['py'],o['pz']=p
    f=(R3(chest)@f).normalized(); lat=(R3(chest)@Vector((1,0,0))*.35+Vector((.65,0,0))).normalized(); n=lat.cross(f).normalized(); n=n if n.y>0 or f.y>.99 else -n
    d=n*math.cos(rad(poign))+f*math.sin(rad(poign)); d=(d*math.cos(rad(deh))+lat*math.sin(rad(deh))).normalized()
    o['th']=deg(math.asin(max(-1,min(1,d.y)))); o['psi']=deg(math.atan2(-d.x,-d.z)); o['cr'],o['ce']=-1.3,-.7; o['pr']=0
    m,f=main_bras(-1,*L); o['gx'],o['gy'],o['gz']=Vector((-.8125,1.3125,0))+m; o['cl'],o['ci']=-1.1,.75
    o['ro']=pose(o,True)[0]; return o
APPUI=.24
def jambes(foulee,amp=1.0,z0=-.94):
    appui=APPUI; z1=z0+appui*foulee; m=lambda a:z0+a*foulee
    return dict(z=per((0,z0),(appui*.33,m(appui*.33)),(appui*.67,m(appui*.67)),(appui,z1),(.33,z1+.22),(.45,1.30),(.57,.42),(.70,-.72),(.83,-1.36),(.93,-1.22)),
        y=per((0,0),(appui*.5,0),(appui*.8,.04),(appui,.30),(.33,.72),(.45,1.12*amp),(.57,1.02*amp),(.70,.74*amp),(.83,.36),(.93,.10)),
        p=per((0,7),(.05,0),(appui*.5,0),(appui*.8,-16),(appui,-40),(.33,-62),(.45,-60),(.57,-34),(.70,-4),(.83,12),(.93,12)))
def bras_de(ph,k=1.0):   # balancement : le bras gauche part devant avec la jambe droite ; celui de l'épée est lourd, il bouge moins et en retard
    a=math.cos(2*math.pi*(ph-.02)); b=math.cos(2*math.pi*(ph-.05)); h=math.cos(4*math.pi*(ph-.13))
    return (-6-26*k*b,82+9*b+3*h,14,4),(2+40*k*a,94+12*a+3*h,13,10+8*a)
def cycle(foulee,ca,by,amp=1.0,k=1.0):
    P=jambes(foulee,amp); H=per((.09,by-.05),(.34,by+.09),(.59,by-.05),(.84,by+.09)); S=lambda t,d=0:math.cos(2*math.pi*(t-d))
    def v(ph):
        o={q:0.0 for q in PISTES}; o['by']=float(H(ph%1)); o['bz']=-.10; o['bx']=.05*S(ph,.12)
        for q,d in(('r',0),('l',.5)):
            u=(ph-d)%1; o[q+'x']=(.26 if q=='r' else -.26); o[q+'z']=float(P['z'](u)); o[q+'y']=max(0,float(P['y'](u))); o[q+'p']=float(P['p'](u)); o[q+'l']=-7 if q=='r' else 7
        o['ba']=ca*.55; o['bb']=-2.5*S(ph,.12); o['bc']=8*S(ph,.0); o['ca']=ca+1.6*math.cos(4*math.pi*(ph-.10)); o['cb']=2*S(ph,.12); o['cc']=-2-13*S(ph,.02); o['na']=ca*.30; o['nc']=-1
        return bras_course(o,*bras_de(ph,k))
    return v
course=cycle(9.6,-17,-.40); sprint=cycle(10.0,-23,-.44,1.04,1.1)
def genou(o): return deg(o['RK'].to_quaternion().angle)
def plie(o):
    p=fkea(o); a=-p['RLA'].col[1].xyz.normalized(); h=-p['RH'].col[1].xyz.normalized(); return deg(a.angle(h))
# ---- SAUT EN COURANT : u = 0 le pied droit pousse et quitte le sol, 1 le pied gauche se pose ; puis la foulée reprend (phase 0,5 -> 1) en amortissant
Lz=piste([(0,-.98),(.30,-1.22),(.62,-1.52),(.86,-1.36),(1,-.94)]); Ly=piste([(0,.66),(.30,1.22),(.62,.98),(.86,.36),(1,0)]); Lp=piste([(0,0),(.30,-12),(.62,8),(.86,14),(1,7)])
Rz_=piste([(0,1.364),(.22,1.62),(.50,1.50),(.78,1.20),(1,None or 0)]) if False else None
def saut_air(foulee=9.6,ca=-17,by=-.40):
    P=jambes(foulee); r=lambda k,q:float(P[k](q%1))
    Tz=piste([(0,r('z',.24)),(.22,1.66),(.52,1.52),(.80,1.24),(1,r('z',.5))]); Ty=piste([(0,r('y',.24)),(.22,.62),(.52,1.02),(.80,1.14),(1,r('y',.5))]); Tp=piste([(0,r('p',.24)),(.22,-58),(.52,-66),(.80,-58),(1,r('p',.5))])
    H=per((.09,by-.05),(.34,by+.09),(.59,by-.05),(.84,by+.09)); By=piste([(0,float(H(.24))+.12),(.25,-.10),(.55,-.14),(.85,-.24),(1,float(H(.5)))]); Ca=piste([(0,-10),(.35,-5),(.65,-9),(1,-20)])
    base=cycle(foulee,ca,by)
    def v(u,cote='r'):
        ph=.24+.26*u; b=base(ph); o={q:0.0 for q in PISTES}; e=math.sin(math.pi*min(1,max(0,u)))**2
        o['by']=float(By(u)); o['bz']=-.10-.04*e; o['bx']=b['bx']*(1-e); c=float(Ca(u))
        o['rx'],o['lx']=.26,-.26; o['rz'],o['ry'],o['rp']=float(Tz(u)),float(Ty(u)),float(Tp(u)); o['lz'],o['ly'],o['lp']=float(Lz(u)),float(Ly(u)),float(Lp(u)); o['rl'],o['ll']=-7,7
        o['ba']=c*.5; o['bb']=b['bb']*(1-e); o['bc']=b['bc']-3*e; o['ca']=c; o['cb']=b['cb']*(1-e); o['cc']=b['cc']+4*e; o['na']=c*.3-3*e; o['nc']=-1
        if cote=='l':   # appel du pied gauche : bassin et jambes en miroir
            for k in 'xyzp': o['r'+k],o['l'+k]=o['l'+k],o['r'+k]
            o['rx'],o['lx']=.26,-.26
            for k in('bx','bb','bc','cb'): o[k]=-o[k]
            o['cc']=-4-o['cc']; ph+=.5
        R,L=bras_de(ph); s=math.sin(math.pi*min(1,max(0,u)))
        R=(R[0]+8*s,R[1]-6*s,R[2]+13*s,R[3]-8*s); L=(L[0]+10*s,L[1]-22*s,L[2]+20*s,L[3]-14*s)
        return bras_course(o,R,L,poign=16+6*s,deh=10+4*s)
    return v
saut_course=saut_air()
def amorti(ph,cote='r',foulee=9.6,ca=-17,by=-.40):   # ph .5 -> 1 (pied gauche posé) : les jambes plient, le buste passe devant, puis la foulée normale
    q=(ph-.5)/.5; b=q*q*(3-2*q); w=(1-b)*min(1,q/.02+0) if False else (math.sin(math.pi*min(1,q*1.25))**2 if q<.8 else 0)
    p=ph+(.5 if cote=='l' else 0); o=cycle(foulee,ca,by)(p%1); o['by']-=.24*w; o['ca']-=7*w; o['ba']-=3*w; o['na']+=4*w
    R,L=bras_de(p); return bras_course(o,(R[0]-4*w,R[1]-10*w,R[2]+3*w,R[3]),(L[0]-6*w,L[1]-14*w,L[2]+5*w,L[3]))
def appel(ph,foulee=9.6,ca=-17,by=-.40):   # dernier appui avant de sauter : la jambe charge puis pousse, valable pour les deux pieds
    q=ph%.5; o=cycle(foulee,ca,by)(ph%1); b=float(piste([(0,0),(.10,-.13),(.17,-.05),(.24,.12),(.36,.04),(.5,0)])(q)); o['by']+=b; o['ca']+=float(piste([(0,0),(.10,-2),(.24,7),(.5,0)])(q)); return bras_course(o,*bras_de(ph))
if __name__=='__main__':
    for nom,f in(('course',course),('sprint',sprint)):
        V=[f(i/32) for i in range(33)]; P=[pose(v) for v in V]; bilan(nom,P,dt=1/54); print('  plié',[round(plie(o)) for o in P[::3]],'th',[round(v['th']) for v in V[::3]],'psi',[round(v['psi']) for v in V[::3]],'ro',[round(v['ro']) for v in V[::3]])
    planche([fkea(pose(course(i/8))) for i in range(8)],'/home/claude/ea/z_course1.png',['%.2f'%(i/8) for i in range(8)],px=230)
    V=[appel(x) for x in np.linspace(.02,.24,5)]+[saut_course(u) for u in np.linspace(0,1,13)]+[amorti(x) for x in np.linspace(.52,1,10)]; bilan('saut D',[pose(v) for v in V],dt=1/30)
    TT=[('a',.12),('a',.24),('s',.12),('s',.3),('s',.5),('s',.7),('s',.88),('s',1),('m',.66),('m',.82)]; planche([fkea(pose(appel(x) if k=='a' else saut_course(x) if k=='s' else amorti(x))) for k,x in TT],'/home/claude/ea/z_saut.png',[k+' %.2f'%x for k,x in TT],px=200)
