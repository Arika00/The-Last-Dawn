# Les quatre coups légers, refaits de zéro façon Centurion. Une seule famille : petit pas du pied gauche, hanche puis épaule droite qui poussent, talon arrière qui se lève, arrêt court.
from cc import *
def g(*a): return [(0,None)]+[tuple(x) for x in a]
# appuis communs : le pied gauche avance et se plante juste avant l'impact, le droit pivote sur la pointe
def appui(t0=.26,t1=.40,t2=.60,t3=.86,av=-.42,pivot=-14,talon=-30,dr=.30,haut=.12):
    zl=-.60+av
    return dict(lz=g((t0,None),(t1,zl),(t2,zl),(t3,None)),ly=g((t0,0),((t0+t1)/2,haut),(t1,0),(t2+.03,0),((t2+t3)/2+.02,haut*.7),(t3,0)),lp=g((t0,0),((t0+t1)/2,10),(t1,0),(t3,0)),
        rl=g((t0,None),(t1+.08,pivot),(t2,pivot),(t3,None)),rp=g((t0+.03,0),(t1+.08,talon),(t2,talon+4),(t3-.04,0)),ry=g((t0+.03,0),(t1+.08,.18),(t2,.17),(t3-.04,0)),rz=g((t0+.02,None),(t1+.10,dr),(t2,dr),(t3,None)))
PRD=g((.34,0),(.46,16),(.60,12),(.75,0)); PRG=g((.34,0),(.46,16),(.60,12),(.75,0)); PRE=g((.14,24),(.34,34),(.47,40),(.56,40),(.76,0)); ROE=g((.14,-68),(.32,-78),(.48,-80),(.58,-80),(.76,-62))   # prise dans le poing (prise.py)
def droite(): return Clip('DROITE',.90,G['DROITE'],coupe=(.38,.62),   # très grande taille : le corps se ferme loin à droite, la lame part dans le dos, puis pas franc du pied gauche, tout se dévisse et finit derrière la hanche gauche
    px=g((.14,1.86),(.29,2.04),(.37,1.96),(.42,1.44),(.47,.42),(.52,-.50),(.60,-.88),(.75,.30)),py=g((.14,1.12),(.29,1.42),(.37,1.32),(.42,1.02),(.47,.52),(.52,.02),(.60,-.30),(.75,.05)),pz=g((.14,.18),(.29,1.02),(.37,.44),(.42,-1.02),(.47,-2.26),(.52,-2.16),(.60,-1.62),(.75,-1.40)),
    psi=g((.14,-94),(.29,-152),(.37,-134),(.42,-76),(.47,-6),(.52,62),(.60,124),(.75,34)),th=g((.14,52),(.29,46),(.37,38),(.42,25),(.47,6),(.52,-15),(.60,-26),(.75,12)),
    cc=g((.17,-60),(.29,-82),(.37,-60),(.46,16),(.54,60),(.62,72),(.79,12)),bc=g((.17,-46),(.28,-60),(.38,-28),(.48,22),(.62,40),(.80,-8)),ca=g((.20,-2),(.30,2),(.46,-13),(.60,-16)),cb=g((.28,8),(.48,-3),(.62,-5),(.82,0)),
    nc=g((.28,-10),(.50,4),(.62,8)),na=g((.30,-2),(.48,-7),(.62,-8)),bz=g((.20,.34),(.29,.32),(.37,.02),(.46,-.30),(.62,-.42)),by=g((.20,-.46),(.31,-.48),(.47,-.62),(.62,-.66)),bx=g((.24,.18),(.48,-.12),(.62,-.18)),
    gx=g((.20,-.66),(.30,-.80),(.40,-1.00),(.50,-1.04),(.62,-.98)),gy=g((.20,1.18),(.30,1.02),(.40,.58),(.50,.32),(.62,.30)),gz=g((.20,-1.38),(.30,-1.24),(.40,-.78),(.50,-.32),(.62,-.14)),cl=g((.34,0),(.48,-.7),(.62,-.6),(.82,0)),ci=g((.34,0),(.50,.6),(.62,.8),(.82,0)),cr=g((.18,.15),(.34,.15),(.48,.25),(.62,.30),(.80,0)),pr=PRD,**appui(av=-.92,pivot=2,talon=-42,dr=.14,haut=.17))
def gauche(): return Clip('GAUCHE',.90,G['GAUCHE'],coupe=(.36,.62),lam=1.1e-6,   # très grand revers : le buste s'enroule à gauche, la lame passe derrière l'épaule gauche, puis le bras s'ouvre en entier loin à droite
    px=g((.14,-.78),(.29,-1.00),(.37,-.78),(.42,.00),(.47,.98),(.52,1.78),(.60,2.22),(.75,1.24)),py=g((.14,1.12),(.29,1.36),(.37,1.30),(.42,1.05),(.47,.64),(.52,.24),(.60,.04),(.75,.26)),pz=g((.14,-.96),(.29,-.62),(.37,-1.04),(.42,-1.90),(.47,-2.28),(.52,-1.50),(.60,-.40),(.75,-1.05)),
    psi=g((.14,100),(.29,152),(.37,132),(.42,78),(.47,10),(.52,-56),(.60,-120),(.75,-26)),th=g((.14,56),(.29,50),(.37,40),(.42,26),(.47,6),(.52,-13),(.60,-22),(.75,12)),
    cc=g((.17,52),(.29,70),(.37,50),(.46,-6),(.54,-44),(.62,-60),(.80,-8)),bc=g((.17,14),(.28,28),(.38,8),(.48,-28),(.62,-48)),ca=g((.20,-9),(.30,-8),(.46,-13),(.60,-15)),cb=g((.28,-8),(.48,3),(.62,6),(.82,0)),
    nc=g((.28,12),(.50,-4),(.62,-10)),na=g((.30,-3),(.48,-7),(.62,-7)),bz=g((.20,.30),(.29,.25),(.37,-.06),(.46,-.34),(.62,-.44)),by=g((.20,-.47),(.30,-.50),(.39,-.62),(.48,-.64),(.62,-.65)),bx=g((.24,-.15),(.48,.08),(.62,.16)),
    gx=g((.22,-.94),(.36,-.98),(.50,-1.02),(.64,-1.06)),gy=g((.22,.42),(.36,.40),(.50,.42),(.64,.50)),gz=g((.22,-.46),(.36,-.36),(.50,-.18),(.64,.02)),cl=g((.2,-.6),(.62,-.7),(.84,0)),ci=g((.30,.2),(.50,.6),(.62,.8),(.84,0)),cr=g((.16,.85),(.36,.80),(.50,.25),(.62,.15)),pr=PRG,**appui(av=-.92,pivot=-24,talon=-30,dr=.22,haut=.17))
def haut(): return Clip('HAUT',.90,G['HAUT'],coupe=(.34,.62,-85),   # fendant : la lame passe derrière l'épaule droite, le corps se grandit en se vissant, puis grand pas du pied gauche, bras tendu, la lame tombe à droite du corps et rentre vers l'intérieur
    px=g((.16,1.50),(.30,1.62),(.37,1.60),(.42,1.46),(.47,1.20),(.52,.92),(.60,.66),(.75,1.02)),py=g((.16,2.12),(.30,2.32),(.37,2.24),(.42,1.86),(.47,1.10),(.52,.24),(.60,-.12),(.75,.40)),pz=g((.16,-.34),(.30,.26),(.37,-.22),(.42,-1.50),(.47,-2.42),(.52,-2.36),(.60,-2.10),(.75,-1.66)),
    psi=g((.16,-14),(.30,-26),(.37,-22),(.42,-8),(.47,8),(.52,18),(.60,28),(.75,8)),th=g((.16,108),(.30,142),(.37,134),(.42,96),(.47,42),(.52,4),(.60,-14),(.75,30)),
    cc=g((.18,-42),(.30,-60),(.37,-48),(.46,6),(.54,36),(.62,44),(.80,2)),bc=g((.18,-38),(.29,-50),(.38,-26),(.48,14),(.62,24),(.80,-14)),ca=g((.18,6),(.30,11),(.42,-6),(.52,-18),(.62,-21)),cb=g((.28,7),(.48,-1),(.62,-2),(.82,0)),
    nc=g((.28,-8),(.50,3),(.62,5)),na=g((.18,3),(.30,5),(.50,-10),(.62,-9)),bz=g((.20,.32),(.29,.26),(.37,-.08),(.46,-.38),(.62,-.50)),by=g((.18,-.32),(.29,-.34),(.38,-.54),(.48,-.65),(.60,-.69)),bx=g((.24,.12),(.48,-.06),(.62,-.08)),
    gx=g((.22,-.54),(.34,-.70),(.48,-1.00),(.62,-1.00)),gy=g((.22,1.26),(.34,1.12),(.48,.46),(.62,.36)),gz=g((.22,-1.36),(.34,-1.24),(.48,-.38),(.62,-.18)),cl=g((.34,0),(.48,-.7),(.62,-.6),(.82,0)),ci=g((.34,0),(.50,.6),(.62,.8),(.82,0)),ce=g((.16,.1),(.36,.1),(.50,0),(.62,0)),cr=g((.16,.5),(.36,.5),(.50,.55),(.62,.55)),pr=g((.3,0),(.6,0)),**appui(av=-.96,pivot=-6,talon=-44,dr=.16,haut=.17))
def milieu(): return Clip('ESTOC',.965,G['VD'],   # grand estoc : la main recule derrière la hanche, buste de profil ; puis fente du pied gauche, la jambe arrière se tend, l'épaule part devant, bras, main et lame sur une même ligne
    px=g((.18,1.30),(.32,1.22),(.39,1.06),(.47,.56),(.56,.54),(.70,.96)),py=g((.18,.10),(.32,.02),(.39,.22),(.47,.56),(.56,.55),(.70,.44)),pz=g((.18,.02),(.32,.62),(.39,-.52),(.47,-2.40),(.56,-2.44),(.70,-1.55)),
    psi=g((.18,-3),(.32,-2),(.40,1),(.47,2),(.56,2),(.70,-8)),th=g((.18,16),(.32,8),(.40,6),(.47,1),(.56,1),(.70,20)),ro=ROE,
    cc=g((.20,-62),(.32,-82),(.40,-34),(.48,54),(.58,56),(.78,2)),bc=g((.20,-48),(.32,-60),(.40,-22),(.48,30),(.58,32),(.78,-12)),ca=g((.22,-4),(.32,-1),(.47,-22),(.58,-22)),cb=g((.3,6),(.48,-6),(.6,-6),(.8,0)),
    nc=g((.28,-10),(.48,3),(.6,3)),na=g((.30,-2),(.48,-5),(.6,-5)),bz=g((.22,.36),(.32,.46),(.47,-.16),(.58,-.20)),by=g((.22,-.48),(.32,-.52),(.47,-.76),(.58,-.76)),bx=g((.24,.14),(.48,-.06),(.6,-.06)),
    gx=g((.22,-.62),(.31,-.80),(.40,-1.06),(.50,-1.10),(.60,-1.04)),gy=g((.22,1.12),(.31,.98),(.40,.48),(.50,.16),(.60,.20)),gz=g((.22,-1.42),(.31,-1.32),(.40,-.80),(.48,-.26),(.60,.02)),cl=g((.34,0),(.48,-.6),(.62,-.6),(.8,0)),ci=g((.34,0),(.48,.8),(.62,.8),(.82,0)),cr=g((.20,-.6),(.36,-.6),(.48,-.3),(.62,-.3),(.80,0)),ce=g((.20,-.5),(.36,-.6),(.47,-.2),(.62,-.2),(.80,0)),pr=PRE,**appui(t0=.27,t1=.43,t2=.60,t3=.90,av=-.92,pivot=4,talon=-46,dr=.16,haut=.16))
# prise dans le poing, coude et petits écarts de la main trouvés par opt_prise.py : le poignet ne plie jamais de plus de 20° pendant le geste
import json as _j
PRISES=_j.load(open('/home/claude/ep2/prises.json'))
def _avec(f,nom):
    def g_():
        X=PRISES.get(nom)
        if not X or BRUT[0]: return f()
        orig=Clip.__init__
        def init(s,n,d,g0,g1=None,coupe=None,lam=2.0e-6,**p):
            q=dict(p)
            for k,c in X.items():
                if k in('dx','dy','dz'):
                    kk='p'+k[1]; h=piste([tuple(x) for x in c]); q[kk]=[(t,x if x is None else round(x+float(h(t)),3)) for t,x in p[kk]]
                else: q[k]=[(0,None)]+[tuple(x) for x in c]
            orig(s,n,d,g0,g1,coupe,lam,**q)
        Clip.__init__=init
        try: return f()
        finally: Clip.__init__=orig
    g_.__name__=f.__name__; return g_
BRUT=[False]
droite,gauche,haut,milieu=_avec(droite,'DROITE'),_avec(gauche,'GAUCHE'),_avec(haut,'HAUT'),_avec(milieu,'ESTOC')
_g0=gauche
def gauche():   # le tranchant se tourne un peu plus tôt vers la coupe (ro.py) : 23° d'écart à l'impact au lieu de 39°, 7° au plus fort
    c=_g0()
    if BRUT[0]: return c
    c.p['ro']=[(t,{.35:-108,.40:-85,.45:-12,.5:11}.get(round(t,2),v)) for t,v in c.p['ro']]; c.f['ro']=piste(c.p['ro']); return c
_m0=milieu
def milieu():   # 02/01/2027 : bras gauche de l'estoc redessiné : il pointe l'adversaire à l'armement, puis le coude tire en arrière, poing à la hanche (il pendait, tendu) ; lissé par estopt.py
    X=_j.load(open('/home/claude/ep2/estoc_gauche.json')); o=Clip.__init__
    def init(s,n,d,g0,g1=None,coupe=None,lam=2.0e-6,**p): o(s,n,d,g0,g1,coupe,lam,**{**p,**{k:[(0,None)]+[tuple(x) for x in v] for k,v in X.items()}})
    Clip.__init__=init
    try: return _m0()
    finally: Clip.__init__=o
import coups9 as _c7   # refonte du 27/12 : trois coups redessinés (coups7.py)
droite=lambda:_c7.coup('DROITE')
gauche=lambda:_c7.coup('GAUCHE')
haut=lambda:_c7.coup('HAUT')
droite.__name__,gauche.__name__,haut.__name__='droite','gauche','haut'
CONTACT=dict(DROITE=.46,GAUCHE=.46,HAUT=.47,ESTOC=.48)
def tranchant(c,t,h=.004):   # angle entre le tranchant et le mouvement de la lame (0 = la lame coupe, 90 = elle frappe du plat)
    A,B,M=[fkea(c.pose(x))['epee'] for x in (t-h,t+h,t)]; p=Vector((0,2.0,0)); w=(B@p)-(A@p); d=M.col[1].xyz.normalized(); w=w-d*w.dot(d); a=deg(w.angle(M.col[0].xyz)); return min(a,180-a)
if __name__=='__main__':
    import sys
    TT=[0,.12,.24,.34,.40,.44,.48,.53,.62,.74,.90]
    for f in (droite,gauche,haut,milieu):
        if len(sys.argv)>1 and f.__name__ not in sys.argv[1:]: continue
        c=f(); bilan(c.nom,poses(c),contact=CONTACT[c.nom]); c.nom!='ESTOC' and print('  tranchant',['%.2f:%.0f'%(t,tranchant(c,t)) for t in(.40,.42,.44,.46,.48,.50,.52)]); print('  ro',[round(x[1]) for x in c.p['ro']])
        planche([fkea(c.pose(min(t,c.dur))) for t in TT],'/home/claude/ep2/cc_%s.png'%c.nom,['%.2f'%t for t in TT],px=130)
