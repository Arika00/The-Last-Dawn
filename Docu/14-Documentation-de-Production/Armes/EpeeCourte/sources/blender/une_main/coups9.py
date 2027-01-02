# Les trois coups directionnels refaits de zéro (27/12), d'après le cahier des charges : une trajectoire propre à chacun,
# et une vraie chaîne : appui -> bassin -> buste -> épaule/main -> pointe. Chaque étage part et finit un peu après le précédent.
# DROITE : taille diagonale, haut droit -> bas gauche. GAUCHE : revers presque horizontal qui remonte. HAUT : abattage dans l'axe.
import sys; sys.path[:0]=['/home/claude/ep2']
from cc import *
import json, os
def g(*a): return [(0,None)]+[tuple(x) for x in a]
def appui(t0=.22,t1=.39,t2=.62,t3=.86,zl=-1.34,pivot=-10,talon=-40,rx=.60,rz=.56,haut=.12):
    """pied gauche : petit pas franc posé avant l'impact, puis rendu ; pied droit : il pivote sur la pointe, le talon se lève quand le bassin passe"""
    return dict(lz=g((t0,None),(t1,zl),(t2,zl),(t3,None)),ly=g((t0,0),((t0+t1)/2,haut),(t1,0),(t2+.03,0),((t2+t3)/2+.02,haut*.7),(t3,0)),lp=g((t0,0),((t0+t1)/2,9),(t1,0),(t3,0)),
        rl=g((t0-.02,None),(t1+.08,pivot),(t2,pivot),(t3,None)),rp=g((t0+.03,0),(t1+.07,talon),(t2,talon+6),(t3-.04,0)),ry=g((t0+.03,0),(t1+.07,.14),(t2,.12),(t3-.04,0)),rz=g((t0+.02,None),(t1+.10,rz),(t2,rz),(t3,None)))
def fente(pivot,talon,rz):
    """02/01/2027 : comme le coup droit : le corps avance de 0,94 stud entre .28 et .45 ; le pied gauche se pose quand le corps s'arrête, là où il reste ; le pied droit est tenu dans le monde par CorpsPropre « 2 bis »"""
    return dict(lz=g((.19,None),(.43,-.78),(.62,-.76),(.84,None)),ly=g((.17,0),(.32,.17),(.43,0),(.84,0)),lp=g((.18,0),(.30,11),(.43,0),(.84,0)),
        rl=g((.14,None),(.46,pivot),(.64,pivot),(.86,None)),rp=g((.19,0),(.45,talon),(.62,talon+4),(.82,0)),ry=g((.19,0),(.45,.14),(.62,.12),(.82,0)),rz=g((.18,None),(.47,rz),(.64,rz),(.86,None)))
def penche(yaw,av,co=0):   # buste penché de « av » degrés vers l'adversaire et « co » vers la droite, quel que soit le lacet du buste
    a,c,z=rad(av),rad(co),rad(yaw); w=Vector((math.sin(c),0,-math.sin(a))); w.y=math.sqrt(max(.05,1-w.x**2-w.z**2)); l=Ry(-z).to_3x3()@w; x=math.asin(l.z); return deg(x),deg(math.asin(max(-1,min(1,l.x/math.cos(x)))))
def buste(*k):   # (t, lacet, penché avant, penché droite) -> pistes ca, cb, cc ; points intermédiaires pour que la direction du penché reste juste pendant la rotation
    t=[x[0] for x in k]; Y,A,C=[piste([(a,x[n]) for a,x in zip(t,k)]) for n in(1,2,3)]; ts=sorted(set(t+[round((a+b)/2,4) for a,b in zip(t,t[1:])])); R=[(u,float(Y(u)),*penche(float(Y(u)),float(A(u)),float(C(u)))) for u in ts]
    return dict(cc=g(*[(r[0],r[1]) for r in R]),ca=g(*[(r[0],r[2]) for r in R]),cb=g(*[(r[0],r[3]) for r in R]))
# 28/12 : trois coups à une main dessinés depuis la posture à la hanche : compacts, le bassin tourne puis l'épaule puis la pointe ; petit pas du pied gauche ; court arrêt ; retour.
# 02/01/2027 soir : coup droit, deuxième dessin. Vraie diagonale (la lame passe derrière l'épaule droite et revient par la droite, plus par-dessus la tête), départ écrasé dès la première image,
# une seule boucle sans arrêt en haut, coude haut devant à l'armé, bras gauche bas et derrière à la frappe, main dégagée du ventre à la fin. Portée d'avant.
def _droite(**k): return dict(
    bc=g((.05,-37),(.14,-52),(.24,-48),(.31,-27),(.38,3),(.45,21),(.54,29),(.66,26),(.84,-16)),
    **buste((.05,-50,20,6),(.12,-70,28,8),(.20,-77,23,6),(.27,-66,14,3),(.33,-43,12,0),(.39,-8,20,-4),(.45,31,32,-8),(.53,52,35,-9),(.64,52,32,-8),(.81,-8,16,0)),
    px=g((.05,1.46),(.11,1.52),(.17,1.48),(.23,1.32),(.28,1.18),(.34,1.20),(.40,1.14),(.45,.64),(.50,-.06),(.56,-.66),(.65,-.86),(.72,-.54),(.80,.40)),
    py=g((.05,-.54),(.11,-.38),(.17,.24),(.23,.98),(.28,1.28),(.34,1.34),(.40,1.22),(.45,.54),(.50,-.14),(.56,-.58),(.65,-.60),(.72,-.52),(.80,-.34)),
    pz=g((.05,-.40),(.11,.02),(.17,.20),(.23,.14),(.28,.02),(.34,-.40),(.40,-1.28),(.45,-1.98),(.50,-2.04),(.56,-1.88),(.65,-1.74),(.72,-1.72),(.80,-1.28)),
    psi=g((.05,-8),(.10,-22),(.15,-52),(.20,-112),(.25,-152),(.29,-162),(.335,-142),(.38,-104),(.42,-62),(.46,-8),(.51,50),(.57,82),(.65,92),(.80,22)),
    th=g((.05,9),(.10,28),(.15,58),(.20,76),(.25,58),(.29,30),(.335,10),(.38,24),(.415,38),(.46,13),(.51,-15),(.57,-22),(.65,-18),(.80,24)),
    nc=g((.18,-8),(.34,-2),(.46,6),(.62,8)),na=g((.10,-9),(.20,-8),(.34,-3),(.46,-11),(.62,-12),(.84,-5)),
    bz=g((.05,.06),(.14,.18),(.25,.12),(.36,-.05),(.46,-.13),(.57,-.19),(.68,-.16)),by=g((.05,-.60),(.12,-.78),(.19,-.80),(.28,-.66),(.35,-.62),(.43,-.74),(.52,-.86),(.64,-.82),(.84,-.46)),bx=g((.10,.10),(.20,.14),(.32,.06),(.46,-.06),(.60,-.10),(.68,-.08)),
    gx=g((.07,-1.40),(.16,-1.72),(.26,-1.72),(.34,-1.64),(.43,-1.54),(.52,-1.52),(.66,-1.48),(.80,-1.18)),gy=g((.07,1.14),(.16,1.02),(.26,.90),(.34,.46),(.43,-.04),(.52,-.28),(.66,-.24),(.80,.68)),gz=g((.07,-1.02),(.16,-.82),(.26,-.76),(.34,-.66),(.43,-.16),(.52,.34),(.66,.30),(.80,-.62)),
    cl=g((.18,-.6),(.30,-.3),(.42,0),(.52,0),(.66,0),(.84,None)),ci=g((.18,.4),(.30,.3),(.42,.3),(.52,.4),(.66,.4),(.84,None)),cr=g((.14,.1),(.28,1.0),(.36,1.0),(.48,.2),(.62,.2),(.82,None)),ce=g((.16,0),(.28,1.2),(.36,.8),(.48,0),(.64,0),(.84,None)),
    # pieds : le corps avance d'un stud entre 0,28 et 0,45 s (jeu). Le gauche voyage en l'air avec lui et se pose à l'impact là où il restera ; le droit est planté par CorpsPropre puis ramené d'un pas.
    lz=g((.19,None),(.43,-.78),(.62,-.76),(.84,None)),ly=g((.17,0),(.32,.17),(.43,0),(.84,0)),lp=g((.18,0),(.30,11),(.43,0),(.84,0)),rl=g((.14,None),(.46,-14),(.64,-14),(.86,None)),
    rp=g((.19,0),(.45,-44),(.62,-40),(.82,0)),ry=g((.19,0),(.45,.14),(.62,.12),(.82,0)),rz=g((.18,None),(.47,.46),(.64,.46),(.86,None)))
def _gauche(**k): return dict(
    bc=g((.10,-16),(.22,2),(.32,-4),(.41,-20),(.50,-36),(.59,-43),(.68,-41),(.84,-27)),
    **buste((.10,27,10,-3),(.22,46,1,-5),(.32,42,4,-4),(.42,4,15,1),(.50,-30,20,4),(.58,-45,21,6),(.67,-43,19,5),(.83,-12,12,0)),
    px=g((.10,-.30),(.22,-.48),(.32,-.64),(.39,-.30),(.44,.40),(.48,1.06),(.53,1.58),(.60,1.80),(.67,1.72),(.80,.92)),
    py=g((.10,.26),(.22,.62),(.32,.52),(.39,.34),(.44,.30),(.48,.36),(.53,.46),(.60,.54),(.67,.48),(.80,.04)),
    pz=g((.10,-1.18),(.22,-.98),(.32,-1.00),(.39,-1.56),(.44,-2.02),(.48,-1.90),(.53,-1.44),(.60,-.98),(.67,-.92),(.80,-.98)),
    psi=g((.10,42),(.22,96),(.32,128),(.39,100),(.44,42),(.48,-10),(.53,-54),(.60,-84),(.67,-82),(.80,-20)),
    th=g((.10,48),(.22,50),(.32,26),(.39,8),(.44,3),(.48,7),(.53,13),(.60,18),(.67,19),(.80,33)),
    nc=g((.22,6),(.50,-3),(.64,-5)),na=g((.22,-3),(.46,-6),(.64,-6),(.84,-4)),
    bz=g((.10,.04),(.22,.13),(.32,.04),(.43,-.17),(.54,-.26),(.67,-.25)),by=g((.10,-.39),(.21,-.35),(.31,-.46),(.42,-.60),(.51,-.65),(.60,-.65),(.68,-.61),(.84,-.44)),bx=g((.10,0),(.23,-.06),(.34,-.01),(.46,.07),(.60,.12),(.68,.10)),
    gx=g((.10,-.96),(.24,-1.02),(.36,-1.06),(.46,-1.12),(.56,-1.14),(.68,-1.10)),gy=g((.10,1.02),(.24,.72),(.36,.50),(.46,.44),(.56,.48),(.68,.52)),gz=g((.10,-.84),(.24,-.62),(.36,-.38),(.46,-.14),(.56,.02),(.68,-.06)),
    ci=g((.30,None),(.48,.5),(.66,.5),(.86,None)),cl=g((.30,None),(.48,-.4),(.66,-.4),(.86,None)),cr=g((.18,.6),(.34,.6),(.50,.2),(.64,.1),(.84,None)),ce=g((.20,.1),(.34,.1),(.50,0),(.64,0),(.84,None)),**fente(-36,-36,.46))
def _haut(**k): return dict(   # 28/12 soir : la lame tombe dans l'axe du corps, plus à droite
    bc=g((.10,-28),(.22,-36),(.32,-28),(.41,-10),(.50,4),(.59,9),(.68,7),(.84,-20)),
    **buste((.10,-28,5,2),(.22,-44,-4,4),(.32,-38,-1,3),(.42,-8,15,0),(.50,13,27,-3),(.58,21,31,-4),(.67,19,28,-3),(.83,-14,13,1)),
    px=g((.10,.98),(.22,.95),(.32,.86),(.39,.72),(.44,.57),(.48,.48),(.53,.43),(.60,.43),(.67,.50),(.80,.84)),
    py=g((.10,1.68),(.22,1.94),(.32,2.00),(.39,1.72),(.44,1.18),(.48,.56),(.53,-.02),(.60,-.34),(.67,-.26),(.80,.86)),
    pz=g((.10,-.74),(.22,-.28),(.32,-.24),(.39,-.96),(.44,-1.82),(.48,-2.26),(.53,-2.16),(.60,-1.86),(.67,-1.68),(.80,-1.28)),
    psi=g((.10,-12),(.22,-10),(.32,-6),(.44,5),(.48,10),(.53,12),(.60,9),(.80,0)),
    th=g((.10,130),(.22,142),(.32,150),(.39,132),(.44,92),(.48,40),(.53,2),(.60,-8),(.67,4),(.80,78)),
    nc=g((.22,-4),(.50,1),(.64,2)),na=g((.22,1),(.46,-7),(.64,-9),(.84,-4)),
    bz=g((.10,.04),(.22,.14),(.32,.05),(.43,-.16),(.54,-.27),(.67,-.26)),by=g((.10,-.36),(.21,-.28),(.31,-.37),(.42,-.56),(.51,-.70),(.60,-.74),(.68,-.70),(.84,-.46)),bx=g((.10,.04),(.23,.08),(.34,.03),(.46,-.02),(.60,-.04)),
    gx=g((.10,-1.06),(.24,-.98),(.36,-1.00),(.46,-1.08),(.56,-1.08),(.68,-1.06)),gy=g((.10,1.18),(.24,1.06),(.36,.74),(.46,.34),(.56,.20),(.68,.26)),gz=g((.10,-1.10),(.24,-1.18),(.36,-.98),(.46,-.44),(.56,-.14),(.68,-.22)),
    cl=g((.30,None),(.46,-.5),(.66,-.5),(.86,None)),ci=g((.30,None),(.46,.5),(.66,.5),(.86,None)),cr=g((.16,.5),(.36,.5),(.50,.2),(.64,.2),(.84,None)),ce=g((.16,.1),(.36,.1),(.50,0),(.66,0)),**fente(-24,-42,.46))
COUPE=dict(DROITE=(.37,.60),GAUCHE=(.37,.60),HAUT=(.37,.60,-85)); LAM=dict(DROITE=2.0e-6,GAUCHE=1.4e-6,HAUT=2.0e-6)
CLES=dict(DROITE=_droite,GAUCHE=_gauche,HAUT=_haut); CONTACT=dict(DROITE=.45,GAUCHE=.45,HAUT=.46)
F7='/home/claude/ep2/prises10.json'
def prises(nom):
    return json.load(open(F7)).get(nom,{}) if os.path.exists(F7) else {}
def coup(nom,X=None):
    X=prises(nom) if X is None else X; q=dict(CLES[nom]())
    for k,c in X.items():
        if k[0]=='d': kk='p'+k[1] if len(k)==2 else k[1:]; h=piste([tuple(x) for x in c]); q[kk]=[(t,x if x is None else x+float(h(t))) for t,x in q[kk]]
        else: q[k]=[(0,None)]+[tuple(x) for x in c]
    return Clip(nom,.92,G[nom],coupe=COUPE[nom],lam=LAM[nom],**q)
def tranchant(c,t,h=.004):
    A,B,M=[fkea(c.pose(x))['epee'] for x in (t-h,t+h,t)]; p=Vector((0,2.0,0)); w=(B@p)-(A@p); d=M.col[1].xyz.normalized(); w=w-d*w.dot(d); a=deg(w.angle(M.col[0].xyz)); return min(a,180-a)
if __name__=='__main__':
    TT=[0,.12,.24,.33,.38,.42,.46,.50,.55,.62,.74]
    for n in (sys.argv[1:] or CLES):
        c=coup(n); bilan(n,poses(c),contact=CONTACT[n]); print('  tranchant',['%.2f:%.0f'%(t,tranchant(c,t)) for t in(.38,.40,.42,.44,.46,.48,.50,.52)])
        planche([fkea(c.pose(t)) for t in TT],'/tmp/v9_%s.png'%n,['%.2f'%t for t in TT],px=190)
