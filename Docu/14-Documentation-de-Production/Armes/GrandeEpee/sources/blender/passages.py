# Passages directs entre deux coups de la grande épée : neuf gestes (D = droite, G = gauche, H = haut). Chacun part de la fin d'un coup (la lame a
# fini sa course) et arrive à l'armement du suivant, sans repasser par la garde. t = 0..1 : part du temps disponible (0,83 s pour deux coups légers).
from ge_clip import *
_ = None
def base(**k): d = defaut(0); d.update(k); return d
P0 = dict(rx=.59, rz=-.66, rl=-7, lx=-.59, lz=.66, ll=34)
FIN = dict(   # fin de chaque coup (relevé dans le jeu : Droite 62 %, Gauche 66 %, Haut 62 %)
  D=base(psi=70, th=-35, ro=163, px=-.95, py=-.30, pz=-1.14, bx=.01, by=-.45, bz=-.16, bc=41, ca=-21, cb=0, cc=46, na=-7, nc=2),
  G=base(psi=-113, th=54, ro=172, px=.91, py=2.33, pz=-.72, bx=.09, by=-.23, bz=-.11, bc=-4, ca=4, cb=0, cc=-47, na=1, nc=-10),
  H=base(psi=4, th=-34, ro=90, px=.02, py=.01, pz=-1.93, bx=0, by=-.52, bz=-.23, ba=-10, bc=2, ca=-30, cb=0, cc=-3, na=-9, nc=0, ly=.16, lp=-23))
ARME = dict(  # armement de chaque coup (33 %)
  D=base(psi=-135, th=47, ro=214, px=.87, py=2.41, pz=-.29, bx=-.03, by=-.24, bz=.09, bc=-4, ca=4, cb=0, cc=-51, na=0, nc=-11),
  G=base(psi=101, th=2, ro=136, px=-1.43, py=-.82, pz=-.01, bx=-.11, by=-.53, bz=.16, bc=48, ca=-21, cb=0, cc=77, na=-7, nc=6),
  H=base(psi=177, th=51, ro=-90, px=.22, py=2.21, pz=-.61, bx=0, by=-.17, bz=.20, ba=3, bc=25, ca=8, cb=0, cc=16, na=3, nc=0))
def arr(k, **m): d = dict(ARME[k]); d.update(m); return d
def fin(k, **m): d = dict(FIN[k]); d.update(m); return d
def K(*c): return [(0, _), *c, (1, _)]
CL = {}
# droite -> gauche : la lame file encore derrière à gauche, il s'assoit dessus et s'enroule
CL['DG'] = lambda: Clip('DG', 1, FIN['D'], ARME['G'], psi=K((.22,86),(.62,116)), th=K((.18,-23),(.45,-11),(.7,-3)), ro=K((.5,150)), px=K((.25,-1.14),(.62,-1.46)), py=K((.25,-.32),(.6,-.60)), pz=K((.25,-.92),(.65,-.18)),
    by=K((.35,-.40),(.72,-.56)), bz=K((.4,-.02),(.72,.16)), bc=K((.3,42),(.7,50)), cc=K((.3,52),(.7,80)), ca=K((.35,-16),(.7,-22)), rp=K((.5,0)))
# droite -> haut : la lame remonte par la gauche, pointe derrière, et passe au-dessus de la tête
CL['DH'] = lambda: Clip('DH', 1, FIN['D'], arr('H', ro=270), psi=K((.18,84),(.40,112),(.62,142),(.82,168)), th=K((.18,-28),(.40,4),(.62,42),(.80,54)), ro=K((.35,178),(.65,232)), px=K((.2,-1.08),(.42,-1.0),(.66,-.34),(.85,.10)), py=K((.2,-.18),(.42,.75),(.66,1.75),(.84,2.16)), pz=K((.2,-1.0),(.45,-.92),(.7,-.84)),
    by=K((.25,-.40),(.6,-.22),(.8,-.15)), bz=K((.45,.02),(.8,.18)), bc=K((.4,36),(.75,27)), cc=K((.2,48),(.45,42),(.75,22)), ca=K((.3,-14),(.65,2),(.85,8)), cb=K((.45,-5),(.75,-2)))
# droite -> droite : moulinet : la lame passe par la gauche, derrière la tête, et retombe sur l'épaule droite
CL['DD'] = lambda: Clip('DD', 1, FIN['D'], arr('D', psi=225, ro=214), psi=K((.16,86),(.34,116),(.52,152),(.72,196),(.88,220)), th=K((.16,-26),(.34,12),(.52,46),(.72,56),(.88,50)), ro=K((.3,172),(.55,196)), px=K((.16,-1.06),(.34,-.92),(.52,-.22),(.72,.52),(.88,.82)), py=K((.16,-.14),(.34,.80),(.52,1.82),(.72,2.36),(.88,2.44)), pz=K((.16,-1.02),(.34,-1.0),(.52,-.98),(.72,-.66),(.88,-.36)),
    by=K((.25,-.38),(.5,-.20),(.72,-.18)), bz=K((.4,0),(.75,.12)), bc=K((.35,32),(.65,10),(.85,-2)), cc=K((.18,46),(.4,28),(.65,-14),(.85,-46)), ca=K((.3,-12),(.6,3),(.8,5)), cb=K((.4,-5),(.6,0),(.75,4)))
# gauche -> droite : la lame est déjà à droite : elle continue derrière l'épaule, il s'étire dessous
CL['GD'] = lambda: Clip('GD', 1, FIN['G'], ARME['D'], psi=K((.25,-126),(.62,-142)), th=K((.25,48),(.62,38)), ro=K((.4,190),(.7,212)), px=K((.4,.90),(.7,.86)), py=K((.25,2.40),(.62,2.34)), pz=K((.25,-.52),(.62,-.20)),
    by=K((.3,-.20),(.65,-.29)), bz=K((.35,.0),(.65,.15)), bc=K((.35,-7),(.65,-9)), cc=K((.3,-52),(.65,-58)), ca=K((.3,4),(.65,6)), cb=K((.4,3),(.7,4)))
# gauche -> haut : la lame glisse de l'épaule au milieu du dos
CL['GH'] = lambda: Clip('GH', 1, FIN['G'], arr('H', psi=-183, ro=270), psi=K((.22,-128),(.5,-156),(.78,-178)), th=K((.22,50),(.5,46),(.78,48)), ro=K((.3,196),(.6,238)), px=K((.25,.84),(.5,.58),(.78,.28)), py=K((.25,2.44),(.5,2.38),(.78,2.24)), pz=K((.25,-.60),(.55,-.52)),
    by=K((.3,-.17),(.6,-.24),(.8,-.20)), bz=K((.4,.06),(.75,.18)), bc=K((.3,-3),(.7,18)), cc=K((.25,-46),(.6,-8),(.82,12)), ca=K((.4,6),(.8,9)))
# gauche -> gauche : moulinet : par-dessus la tête, puis la lame retombe derrière à gauche
CL['GG'] = lambda: Clip('GG', 1, fin('G', psi=247), ARME['G'], psi=K((.16,232),(.34,192),(.52,152),(.72,122),(.88,110)), th=K((.16,52),(.34,56),(.52,46),(.72,16),(.88,2)), ro=K((.34,172),(.6,158)), px=K((.16,.82),(.34,.34),(.52,-.42),(.72,-1.10),(.88,-1.38)), py=K((.16,2.44),(.34,2.40),(.52,1.90),(.72,.50),(.88,-.55)), pz=K((.16,-.66),(.34,-.80),(.52,-.92),(.72,-.72),(.88,-.18)),
    by=K((.3,-.18),(.55,-.28),(.8,-.54)), bz=K((.4,.0),(.75,.14)), bc=K((.3,4),(.55,24),(.8,46)), cc=K((.2,-40),(.4,0),(.6,38),(.82,72)), ca=K((.35,4),(.6,-6),(.82,-20)), cb=K((.4,4),(.65,-5),(.85,-2)))
# haut -> droite : la lame part derrière à droite, basse, et remonte sur l'épaule
CL['HD'] = lambda: Clip('HD', 1, FIN['H'], arr('D', ro=214), psi=K((.16,-14),(.34,-62),(.52,-104),(.72,-130),(.88,-138)), th=K((.16,-25),(.34,-11),(.52,10),(.72,36),(.88,46)), ro=K((.34,150),(.6,196)), px=K((.16,.34),(.34,.92),(.52,1.10),(.72,1.0),(.88,.90)), py=K((.16,-.04),(.34,.16),(.52,.86),(.72,1.86),(.88,2.36)), pz=K((.16,-1.70),(.34,-1.24),(.52,-.86),(.72,-.52),(.88,-.32)),
    by=K((.2,-.48),(.5,-.32),(.75,-.21)), bz=K((.4,-.06),(.75,.12)), ba=K((.4,-4),(.8,0)), bc=K((.4,-2),(.8,-6)), cc=K((.18,-14),(.4,-36),(.7,-54)), ca=K((.3,-20),(.6,-3),(.82,5)), cb=K((.4,4),(.7,3)))
# haut -> gauche : la lame glisse au ras du sol vers la gauche et file derrière
CL['HG'] = lambda: Clip('HG', 1, FIN['H'], ARME['G'], psi=K((.2,24),(.45,66),(.72,98)), th=K((.16,-26),(.42,-17),(.72,-5)), ro=K((.4,124)), px=K((.2,-.32),(.45,-.98),(.72,-1.38)), py=K((.2,-.02),(.45,-.26),(.72,-.64)), pz=K((.2,-1.76),(.45,-1.16),(.72,-.32)),
    by=K((.25,-.46),(.5,-.44),(.78,-.55)), bz=K((.4,-.04),(.75,.16)), ba=K((.4,-3),(.7,0)), bc=K((.2,10),(.5,32),(.8,48)), cc=K((.2,12),(.5,50),(.8,78)), ca=K((.3,-24),(.6,-17),(.8,-21)))
# haut -> haut : grand moulinet par la droite : bas, derrière, puis au-dessus de la tête
CL['HH'] = lambda: Clip('HH', 1, FIN['H'], arr('H', psi=-183, ro=270), psi=K((.14,-16),(.30,-64),(.48,-108),(.66,-146),(.84,-176)), th=K((.14,-24),(.30,-8),(.48,18),(.66,42),(.84,52)), ro=K((.3,150),(.5,196),(.75,250)), px=K((.14,.34),(.30,.90),(.48,1.04),(.66,.78),(.84,.38)), py=K((.14,-.02),(.30,.24),(.48,1.02),(.66,1.94),(.84,2.24)), pz=K((.14,-1.70),(.30,-1.26),(.48,-.92),(.66,-.74),(.84,-.62)),
    by=K((.2,-.47),(.5,-.28),(.75,-.15)), bz=K((.4,-.04),(.75,.18)), ba=K((.4,-3),(.8,3)), bc=K((.35,2),(.7,16)), cc=K((.16,-12),(.38,-30),(.6,-16),(.82,10)), ca=K((.3,-18),(.6,2),(.82,8)), cb=K((.4,4),(.7,1)))
# trajectoires réglées pour que le coude ne bascule jamais d'un coup (recherche automatique)
AJ = dict(
  GG=dict(px=[.91,1.4,.75,-.12,-1.16,-1.2,-1.43], py=[2.33,2.05,2.28,2.34,.68,-.63,-.82], pz=[-.72,-.85,-.53,-.68,-.68,-.26,-.01], cc=[-47,-36.4,10.3,29.1,66.4,77]),
  DD=dict(px=[-.95,-1.09,-.80,-.19,.67,1.02,.87], py=[-.30,-.16,.79,1.85,2.18,2.46,2.41], pz=[-1.14,-1.10,-.91,-1.07,-.50,-.39,-.29], cc=[46,45.4,29.1,-21.6,-45.4,-51]),
  DH=dict(px=[-.95,-1.12,-1.01,-.49,.04,.22], py=[-.30,.08,.76,1.73,2.06,2.21], pz=[-1.14,-.82,-.90,-.93,-.61], cc=[46,43.4,41.9,12.3,16]))
def clip(n):
    c = CL[n](); c.N = 51
    for k, vs in AJ.get(n, {}).items(): c.p[k] = [(t, v) for (t, _v), v in zip(c.p[k], vs)]; c.f[k] = piste(c.p[k])
    c.p['lp'] = [(t, v) for t, v in ((0, c.a['lp']), (.35, c.a['lp'] * .4), (.6, 0), (1, 0))] if c.a['lp'] else c.p['lp']; c.f['lp'] = piste(c.p['lp'])
    if c.a['lp']: c.p['ly'] = [(t, round(.41 * math.sin(rad(-c.f['lp'](t))), 3)) for t in (0, .15, .35, .5, .6, 1)]; c.f['ly'] = piste(c.p['ly'])
    return c.mains(borne=30, w=.05)
def verifie(c):
    n = max(((c.v(0)[k] - c.p[k][0][1]) for k in c.p), key=abs); return n
if __name__ == '__main__':
    import rendu, sys
    noms = sys.argv[1:] or list(CL)
    lua = ["-- Passages directs entre deux coups (passages.py, Blender) : t = 0..1. Ne pas modifier à la main.\nreturn {"]
    for g in range(0, len(noms), 3):
        L = []
        for n in noms[g:g + 3]:
            c = clip(n); P = c.bilan(); L += [P[round(t * 50)] for t in (0, .2, .4, .6, .8, 1)]
            lua.append(n + '=' + c.luau(n).split('return ', 1)[1].rstrip() + ',')
        rendu.planche(L, 'passages_%d.png' % (g // 3), vues=('profil', 'face'), px=105)
    lua.append('}\n')
    if not sys.argv[1:]: open('GrandeEpeePassages.lua', 'w').write('\n'.join(lua))
