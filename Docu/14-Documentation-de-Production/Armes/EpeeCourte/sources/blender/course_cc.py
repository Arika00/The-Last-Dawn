# Course façon Centurion : foulée lourde et basse, buste penché, le poing gauche pompe, l'épée traîne basse à droite. Phase 0 = pose du pied droit.
from cc import *
def per(*c):   # courbe périodique (phase 0..1), dérivée continue
    c=list(c); return piste([(t+k,v) for k in(-1,0,1) for t,v in c]+[(2+c[0][0],c[0][1])])
def cycle(foulee,ca,by,amp=1.0,appui=.24,z0=-.94):
    z1=z0+appui*foulee; m=lambda a:z0+a*foulee
    P=dict(z=per((0,z0),(appui*.33,m(appui*.33)),(appui*.67,m(appui*.67)),(appui,z1),(.33,z1+.22),(.45,1.30),(.57,.42),(.70,-.72),(.83,-1.36),(.93,-1.22)),
        y=per((0,0),(appui*.5,0),(appui*.8,.04),(appui,.30),(.33,.72),(.45,1.12*amp),(.57,1.02*amp),(.70,.74*amp),(.83,.36),(.93,.10)),
        p=per((0,7),(.05,0),(appui*.5,0),(appui*.8,-16),(appui,-40),(.33,-62),(.45,-60),(.57,-34),(.70,-4),(.83,12),(.93,12)))
    B=dict(by=per((.09,by-.05),(.34,by+.09),(.59,by-.05),(.84,by+.09)),bz=lambda t:-.10)
    S=lambda t,d=0:math.cos(2*math.pi*(t-d))
    def v(ph):
        o={k:0.0 for k in PISTES}; o['by']=float(B['by'](ph%1)); o['bz']=-.10; o['bx']=.05*S(ph,.12)
        for k,d in(('r',0),('l',.5)):
            q=(ph-d)%1; o[k+'x']=(.26 if k=='r' else -.26); o[k+'z']=float(P['z'](q)); o[k+'y']=max(0,float(P['y'](q))); o[k+'p']=float(P['p'](q)); o[k+'l']=-7 if k=='r' else 7
        o['ba']=ca*.55; o['bb']=-2.5*S(ph,.12); o['bc']=7*S(ph,.0); o['ca']=ca+1.6*math.cos(4*math.pi*(ph-.10)); o['cb']=2*S(ph,.12); o['cc']=-6-11*S(ph,.02); o['na']=ca*.30; o['nc']=-1
        a=S(ph,.0)   # +1 : jambe droite devant, bras gauche devant, bras droit derrière
        o['gx']=-.90+.12*a; o['gy']=.62+.36*a; o['gz']=-.50-.62*a; o['cl']=-.45; o['ci']=1.0
        o['px']=1.18+.02*a; o['py']=-.30+by*.4-.09*a+.04*math.cos(4*math.pi*(ph-.13)); o['pz']=-.16+.44*a; o['th']=PT-13*S(ph,.04); o['psi']=PSI+4*S(ph,.06); o['cr']=-.7; o['ce']=-.8; o['pr']=PP
        o['ro']=pose(o,True)[0]; return o
    return v
PSI,PT,PP=-9,12,0
course=cycle(9.6,-19,-.40); sprint=cycle(10.0,-26,-.44,1.04)
def genou(o): return deg(o['RK'].to_quaternion().angle)
if __name__=='__main__':
    n=16
    for nom,f in(('course',course),('sprint',sprint)):
        V=[f(i/32) for i in range(33)]; P=[pose(v) for v in V]; bilan(nom,P,dt=1/54); print('  genou',[round(genou(o)) for o in P],'\n  ro',[round(v['ro']) for v in V][::4])
    planche([fkea(pose(course(i/12))) for i in range(12)],'/home/claude/ea/cc_course.png',['%.2f'%(i/12) for i in range(12)],px=130)
