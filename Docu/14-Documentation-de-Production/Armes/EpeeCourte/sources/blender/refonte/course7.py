# Course à l'épée refaite (27/12) d'après la vidéo du jeu : foulée plus longue et cadence plus calme (12 studs, 3 pas/s à 18 studs/s), bassin haut, jambe qui se tend à la poussée,
# talon qui remonte vers la fesse, genou qui passe devant, pose du pied presque sous le bassin, deux vrais temps de vol, épaules contre bassin, bras qui pompent d'avant en arrière.
from coups7 import *
def per(*c): c=list(c); return piste([(t+k,v) for k in(-1,0,1) for t,v in c]+[(2+c[0][0],c[0][1])])
UP,AV=1.0,.9375; AP=.22
def jambes(foulee,amp=1.0,z0=-.88):
    m=lambda u:z0+u*foulee; e=m(AP)
    return dict(z=per((0,z0),(AP*.30,m(AP*.30)),(AP*.60,m(AP*.60)),(AP*.80,m(AP*.80)-.10),(AP,e-.42),(.30,1.60),(.40,1.32),(.52,.50),(.64,-.40),(.76,-.94),(.87,-1.10),(.94,-1.03)),
        y=per((0,0),(AP*.30,0),(AP*.55,.02),(AP*.80,.19),(AP,.46),(.30,.84*amp),(.40,1.14*amp),(.52,1.14*amp),(.64,.92*amp),(.76,.60),(.87,.30),(.94,.11)),
        p=per((0,6),(AP*.22,0),(AP*.50,0),(AP*.80,-24),(AP,-52),(.30,-74),(.40,-78),(.52,-58),(.64,-32),(.76,-6),(.86,11),(.94,12)))
def main_bras(cote,sw,co,ouv,ren):
    s,e=rad(sw),rad(sw+co); o,r=rad(ouv),rad(ren); f=(math.sin(e),-math.cos(e))
    return Vector((cote*(UP*math.sin(o)-AV*math.sin(r)),-UP*math.cos(s)*math.cos(o)+AV*f[1]*math.cos(r),-UP*math.sin(s)-AV*f[0]*math.cos(r))), Vector((-cote*math.sin(r),f[1]*math.cos(r),-f[0]*math.cos(r)))
def bras_course(o,R,L,poign=16,deh=10):
    chest=rot(o['ca'],o['cb'],o['cc']); B=Matrix.Translation((o['bx'],o['by'],o['bz']))@chest
    m,f=main_bras(1,*R); p=B@(Vector((.8125,1.3125,0))+m); o['px'],o['py'],o['pz']=p
    f=(R3(chest)@f).normalized(); lat=(R3(chest)@Vector((1,0,0))*.35+Vector((.65,0,0))).normalized(); n=lat.cross(f).normalized(); n=n if n.y>0 or f.y>.99 else -n
    d=n*math.cos(rad(poign))+f*math.sin(rad(poign)); d=(d*math.cos(rad(deh))+lat*math.sin(rad(deh))).normalized()
    o['th']=deg(math.asin(max(-1,min(1,d.y)))); o['psi']=deg(math.atan2(-d.x,-d.z)); o['cr'],o['ce']=-1.3,-.7; o['pr']=0
    m,f=main_bras(-1,*L); o['gx'],o['gy'],o['gz']=Vector((-.8125,1.3125,0))+m; o['cl'],o['ci']=-1.1,.75
    o['ro']=pose(o,True)[0]; return o
S=lambda t,d=0:math.cos(2*math.pi*(t-d))
def bras_de(ph,k=1.0):   # (balancement, coude, écart, rentré) ; le bras gauche passe devant avec la jambe droite. Le bras de l'épée bat aussi, un peu moins et un rien plus tard : la lame pèse
    a=S(ph,.03); b=S(ph,.07); h=math.cos(4*math.pi*(ph-.14))
    R=(-9-29*k*b,86+8*b+3*h,10,1); L=(-4+41*k*a,92+15*a+3*h,9,8+8*a); poign=17-13*b   # le poignet amortit : la lame hoche moins que l'avant-bras
    return R,L,poign
def cycle(foulee,ca,by,amp=1.0,k=1.0):
    P=jambes(foulee,amp); H=per((.10,by-.12),(.36,by+.06),(.60,by-.12),(.86,by+.06))
    def v(ph):
        o={q:0.0 for q in PISTES}; o['by']=float(H(ph%1)); o['bz']=-.06+.03*math.cos(4*math.pi*(ph-.30)); o['bx']=.045*S(ph,.11)
        for q,d in(('r',0),('l',.5)):
            u=(ph-d)%1; o[q+'x']=(.23 if q=='r' else -.23); o[q+'z']=float(P['z'](u)); o[q+'y']=max(0,float(P['y'](u))); o[q+'p']=float(P['p'](u)); o[q+'l']=-4 if q=='r' else 4
        o['ba']=ca*.55; o['bb']=-3.2*S(ph,.11); o['bc']=10*S(ph,-.02); o['ca']=ca+1.8*math.cos(4*math.pi*(ph-.12)); o['cb']=2.2*S(ph,.11); o['cc']=-1-16*S(ph,.03); o['na']=ca*.22; o['nc']=0
        R,L,w=bras_de(ph,k); return bras_course(o,R,L,w,8)
    return v
FOULEE=12.0; course=cycle(FOULEE,-12.5,-.12); sprint=cycle(12.8,-17,-.16,1.05,1.1)
def genou(p,s): return deg((-p[s+'UL'].col[1].xyz).angle(-p[s+'LL'].col[1].xyz))
if __name__=='__main__':
    for nom,f,fl in(('course',course,FOULEE),('sprint',sprint,12.8)):
        V=[f(i/36) for i in range(37)]; P=[pose(v) for v in V]; bilan(nom,P,dt=1/54); F=[fkea(o) for o in P]
        gl=[(F[i]['RF'].translation.z-F[0]['RF'].translation.z)-i/36*fl for i in range(0,5)]; print('  genou droit',[round(genou(p,'R')) for p in F[::3]],'glissement appui %.2f'%max(map(abs,gl)),'th',[round(v['th']) for v in V[::3]],'tête y %.2f'%(max(p['Head'].translation.y for p in F)-min(p['Head'].translation.y for p in F)))
    planche([fkea(pose(course(i/10))) for i in range(10)],'/tmp/v7_course.png',['%.2f'%(i/10) for i in range(10)],px=205)
    import cv2; cv2.imwrite('/tmp/v7_course.jpg',cv2.imread('/tmp/v7_course.png'),[1,88])
