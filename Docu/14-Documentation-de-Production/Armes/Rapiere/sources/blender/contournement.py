# E : contournement et double estoc (25/12) : le corps sort de la ligne et tourne autour de l'adversaire (le jeu fait l'arc),
# a gauche (s=-1) ou a droite (s=+1), puis premier estoc porte buste encore hors de la ligne, puis un second (coup normal).
# - contourne(axe, s) 0,37 s : poussee de la jambe opposee, bassin qui s'assoit, pied du cote ou l'on va qui part loin et se pose,
#   l'autre le rejoint sans croiser ; le buste se couche dans le mouvement, tete effacee, la lame reste en ligne.
# - pointe(s) : estoc (temps du coup leger) qui part du buste efface de ce cote.
import math, types
import rapiere_lib as R0, clips as CL, brise_garde as BG
import coups_sans_pas as CS, estoc_droite as ED, estoc_gauche as EG
def add(t, d): return tuple(a + b for a, b in zip(t, d))
# buste efface a l'arrivee, par cote (cherche : aucun contact, poignet <= 60)
OFF = {-1: dict(root=(-2, 14, 7, -0.18, -0.08, 0.06), waist=(-3, -6, 5), neck=(3, -10, 5)),
        1: dict(root=(-2, 4, -7, 0.12, -0.08, 0.06), waist=(-3, -8, 2), neck=(3, 2, 2))}
# milieu du glissement : bassin assis, buste couche dans le mouvement
MIL = {-1: dict(root=(-5, 10, 13, -0.26, -0.20, 0.02), waist=(-6, -4, 6), neck=(6, -8, -8)),
        1: dict(root=(-5, -6, -13, 0.22, -0.20, 0.02), waist=(-6, 4, -6), neck=(6, 4, 8))}
N = 12
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def _mix(s, f):
    a = ease(f / 4.0); b = ease((f - 5) / 6.0)          # depart -> milieu, milieu -> arrivee
    return {k: tuple(m * a * (1 - b) + o * b for m, o in zip(MIL[s][k], OFF[s][k])) for k in ('root', 'waist', 'neck')}
def _pose(q, d):
    q = dict(q)
    for nm in ('root', 'waist', 'neck'): q[nm] = add(q[nm], d[nm])
    return q
def contourne(axe, s, pas=1.0):
    g = BG.G[axe]; gp = BG.pied(g['pR']); gl = BG.pied(g['pL']); out = []; f = 0.0
    while f <= N - 1 + 1e-6:
        q = _pose(dict(g, pR=gp, pL=gl), _mix(s, f))
        def vol(f0, f1): return max(0.0, min(1.0, (f - f0) / (f1 - f0)))
        m1, m2 = vol(0, 5), vol(4, 10)
        meneur = 0.50 * math.sin(math.pi * 0.5 * ease(m1)) * (1 - ease(vol(5, 11)))    # part loin devant le corps puis le corps le rattrape
        suiveur = -0.42 * ease(vol(0, 4)) * (1 - ease(m2))                              # pousse, traine, rejoint
        dm = (s * meneur, 0, 0, 0.16 * math.sin(math.pi * m1)); ds = (s * suiveur, 0, 0, 0.13 * math.sin(math.pi * m2))
        q['pR'] = add(gp, dm if s > 0 else ds); q['pL'] = add(gl, ds if s > 0 else dm)
        q = BG.bras_garde(q, g); q = BG.main_gauche(q, g)
        o = R0.pose(q); out.append(o); f += pas
    return out
def pointe(s, pas=1.0):
    mod, args, nm = (ED, (ED.ARME,), 'GD') if s > 0 else (EG, (), 'GG')
    base = getattr(mod, nm); M = mod.N; fr = [0.0]
    def pose(q):
        f = fr[0]
        if f <= 16: k = 1.0 - 0.45 * (f / 16)
        else: k = 0.55 * max(0, 1 - (f - 16) / (M - 1 - 16)); k = k * k * (3 - 2 * k)
        q = _pose(q, {n: tuple(x * k for x in OFF[s][n]) for n in OFF[s]})
        q = BG.main_gauche(q, BG.G['DROITE' if s > 0 else 'GAUCHE'])   # main gauche dans le dos, repere du buste
        return CS.enveloppe(base, -0.18).pose(q)
    m = types.SimpleNamespace(**{k: getattr(R0, k) for k in dir(R0) if not k.startswith('__')}); m.pose = pose
    old = mod.R; mod.R = m; out = []
    try:
        while fr[0] <= M - 1 + 1e-6:
            out.append(mod.pose_f(fr[0], *args)); fr[0] += pas
    finally: mod.R = old
    return out
