# Deux clics (clic droit + clic gauche) : FENTE PROFONDE, coup imparable de la rapiere (25/12)
# Reference For Honor : l'imparable s'annonce (armement long et lisible, aura du jeu), part d'un coup et se punit s'il rate
# (longue recuperation). Rapiere : rassemblement (le pied avant recule, le poids s'assoit, le bras se replie, la pointe vise),
# temps d'arret, puis grande fente : pied avant tres loin, jambe arriere tendue, bras tendu a l'epaule, main gauche
# qui reste dans le dos (identite de la rapiere) ; retour en garde lent (punissable).
# Temps (30 i/s) : armement 0-18 (0,6 s), frappe 18-23, tenue 23-26, retour 26-40 -> CombatConfig.Rapier.signature
import math
import rapiere_lib as R, clips as CL, brise_garde as BG
from fente_ligne import FENTE as _FL
def add(t, d): return tuple(a + b for a, b in zip(t, d))
GD = BG.G['DROITE']
def _ext(base, **k):
    d = dict(base); d.update(k); return d
gp = BG.pied(GD['pR']); gl = BG.pied(GD['pL'])
RASS = _ext(GD, root=(-3, 40, 0, 0.0, -0.50, 0.16), waist=(-6, 13, 0), neck=(4, -46, 0),
            pR=add(gp, (0.02, 0.18, 0, 0)), pL=gl,
            p=(0.95, -0.05, -0.95), d=(-0.08, 0.20, -0.98), e=(-0.33, 0.92, 0.19), prise=(-50, 0, 0))
FENTE = _ext(GD, root=(-9, 64, 0, 0.0, -0.72, -0.78), waist=(-12, 7, 0), neck=(7, -68, 0),
             pR=add(gp, (0.05, -1.60, 0, 0)), pL=gl,
             p=(0.40, 0.70, -4.10), d=(-0.04, 0.05, -0.998), e=(0.999, 0.0, -0.04), prise=(-80, 0, 0))   # main gauche : reste dans le dos (repere du buste), comme toute la rapiere
T_RASS, T_TENSION, T_FRAPPE, T_TENUE, N = 15, 18, 23, 26, 41
def pose_q(f):
    g = dict(GD, pR=gp, pL=gl)
    if f <= T_RASS:
        q = CL.lerp(g, RASS, CL.ease(f / T_RASS))
    elif f <= T_TENSION:
        q = dict(RASS); u = (f - T_RASS) / (T_TENSION - T_RASS)
        q['root'] = add(RASS['root'], (0, 0, 0, 0, -0.015 * math.sin(math.pi * u), 0.01 * u))   # tension : petite assise
    elif f <= T_FRAPPE:
        u = (f - T_TENSION) / (T_FRAPPE - T_TENSION); u = 1 - (1 - u ** 1.5) ** 2.2  # 25/12 : départ explosif mais accéléré (1 image de mise en vitesse)
        q = CL.lerp(RASS, FENTE, u)
        if u < 0.6: q['p'] = add(q['p'], (-0.14 * math.sin(math.pi * u / 0.6), 0, 0))   # 25/12 : le coude s'ouvre en partant (avant-bras loin du buste)
        q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * min(1, u * 1.1)) * 0.22])
    elif f <= T_TENUE:
        q = dict(FENTE)
    else:
        u = CL.ease((f - T_TENUE) / (N - 1 - T_TENUE)); q = CL.lerp(FENTE, g, u)
        uf = CL.ease((f - T_TENUE - 2) / (N - 1 - T_TENUE - 5))
        if 0 < uf < 1: q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * uf) * 0.14])
    return q
def clip():
    out = []
    for f in range(N):
        q = BG.main_gauche(pose_q(f), GD); o = R.pose(q); o['_prise'] = tuple(q.get('prise') or (0, 0, 0)); out.append(o)
    return out
