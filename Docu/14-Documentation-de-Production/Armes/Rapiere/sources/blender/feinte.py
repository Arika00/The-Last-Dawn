# feinte (T), facon For Honor : le corps vend le coup puis se reprend.
# 0-2 : le coup continue un instant (bras qui pousse, buste qui s'engage, poids sur l'avant) ;
# 2-6 : rappel sec : la pointe se retire, le bassin recule et s'assoit sur la jambe arriere, le buste se redresse et
#       les epaules se rouvrent ; 6-10 : petit rebond vers l'avant (le poids revient) ; 10-15 : garde.
# Courbe de Catmull-Rom (non uniforme) a travers ces poses : vitesse continue, aucun arret sec entre deux poses.
import math
from mathutils import Vector
import rapiere_lib as R, clips as CL, gardes_rapiere as GR
from poses import GARDE_D, GARDE_G, GARDE_H
import estoc_droite as ED, estoc_gauche as EGc, estoc_haut as EH
G = {k: dict(v, prise=(0, 0, 0)) for k, v in {'DROITE': GARDE_D, 'GAUCHE': GARDE_G, 'HAUT': GARDE_H}.items()}
ARME = {'DROITE': ED.ARME, 'GAUCHE': EGc.ARME, 'HAUT': EH.ARME}
CIBLE = {'DROITE': ((0.9, 0.2, -1.05), (0.0, 0.85, -0.53)),
         'GAUCHE': ((-0.25, 0.25, -1.1), (0.25, 0.85, -0.45)),
         'HAUT':   ((0.55, 0.25, -1.15), (0.05, 0.88, -0.47))}
def _add(t, d): return tuple(a + b for a, b in zip(t, d))
def _n(v): return tuple(Vector(v).normalized())
_C = {}
def poses(axe):
    if axe in _C: return _C[axe]
    g = G[axe]; a = dict(ARME[axe]); a.setdefault('prise', (0, 0, 0))
    # pousse : le coup continue (main vers la cible, buste engage, poids sur l'avant)
    dv = Vector(a['d']).normalized()
    push = dict(a, p=tuple(Vector(a['p']) + dv * 0.14 + Vector((0, 0.02, 0))),
                root=_add(a['root'], (-1.5, 4, 0, 0, -0.025, -0.07)), waist=_add(a['waist'], (-3, 2, 0)),
                neck=_add(a['neck'], (2, -3, 0)))
    # rappel : pointe retiree, bassin qui recule et s'assoit, buste redresse, epaules rouvertes
    p, d = CIBLE[axe]
    # le bassin repart en arriere (aussi loin que les appuis le permettent) et s'assoit, le buste se redresse
    b = dict(g, root=_add(g['root'], (3, 0, 0, 0, -0.045, 0.12)), waist=g['waist'],
             neck=_add(g['neck'], (-4, 5, 0)), prise=(0, 0, 0))
    p = _add(p, (0, 0, 0.096))
    best = GR.best(b, p, _n(d), pas=15)
    rap = dict(b, p=p, d=_n(d), e=best[1])
    # rebond : le poids revient vers l'avant, la pointe se repose sur la ligne
    reb = dict(g, root=_add(g['root'], (-0.8, 1.5, 0, 0, -0.012, -0.035)), waist=_add(g['waist'], (-1.5, 1, 0)),
               p=tuple(Vector(g['p']) + Vector(g['d']).normalized() * 0.04))
    _C[axe] = (a, push, rap, reb, g)
    return _C[axe]
T = (0, 2, 6, 10, 15)   # images (30 i/s) : 0,5 s
N = 16
def _cr(p0, p1, p2, p3, t0, t1, t2, t3, t):
    # Catmull-Rom non uniforme (Barry-Goldman) sur un scalaire
    def L(a, b, ta, tb, x): return a if tb == ta else a + (b - a) * (x - ta) / (tb - ta)
    a1 = L(p0, p1, t0, t1, t); a2 = L(p1, p2, t1, t2, t); a3 = L(p2, p3, t2, t3, t)
    b1 = L(a1, a2, t0, t2, t); b2 = L(a2, a3, t1, t3, t)
    return L(b1, b2, t1, t2, t)
def _mix(P, Ts, f):
    i = max(0, min(len(P) - 2, max(k for k in range(len(Ts)) if Ts[k] <= f) if f < Ts[-1] else len(P) - 2))
    q0 = P[max(0, i - 1)]; q1 = P[i]; q2 = P[i + 1]; q3 = P[min(len(P) - 1, i + 2)]
    t0 = Ts[max(0, i - 1)] - (1 if i == 0 else 0); t1 = Ts[i]; t2 = Ts[i + 1]; t3 = Ts[min(len(P) - 1, i + 2)] + (1 if i + 2 >= len(P) else 0)
    out = {}
    for k, v in q1.items():
        if isinstance(v, (tuple, list)) and all(isinstance(x, (int, float)) for x in v) and k in q2:
            out[k] = tuple(_cr(q0[k][j], v[j], q2[k][j], q3[k][j], t0, t1, t2, t3, f) for j in range(len(v)))
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out[k] = _cr(q0[k], v, q2[k], q3[k], t0, t1, t2, t3, f)
        else: out[k] = v
    for k in ('d', 'e'):
        if k in out: out[k] = _n(out[k])
    return out
def feinte(axe):
    P = list(poses(axe))
    return [_mix(P, T, f) for f in range(N)]
def clip(axe): return [R.pose(q) for q in feinte(axe)]
