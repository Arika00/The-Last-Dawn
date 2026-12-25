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
# v2 (25/12) : vrai engagement (appel du pied avant, genou qui plie, buste et main qui partent), rappel sec (coude qui plie,
# main pres de la poitrine, pointe qui RESTE sur la ligne, pied avant qui revient en glissant, bassin qui recule), reprise.
OFF = dict(eng_air=dict(root=(-2, 2, 0, 0, -0.05, -0.07), waist=(-3, 3, 0), neck=(2, -2, 0), main=0.18, pied=(0, -0.07, 0, 0.09)),
           appel=dict(root=(-5, 4, 0, 0, -0.13, -0.15), waist=(-6, 5, 0), neck=(4, -4, 0), main=0.26, pied=(0, -0.13, 0, 0)),
           rappel=dict(root=(2, -4, 0, 0, -0.07, 0.17), waist=(2, -5, 0), neck=(-5, 6, 0), main=-0.36, pied=(0, 0, 0, 0)),
           reprise=dict(root=(1, -1, 0, 0, -0.01, 0.03), waist=(1, -1, 0), neck=(-1, 1, 0), main=-0.05, pied=(0, 0, 0, 0)))
def _corps(g, o):
    pr = tuple(g['pR']) + (0,) * (4 - len(g['pR'])); pl = tuple(g['pL']) + (0,) * (4 - len(g['pL']))
    return dict(g, root=_add(g['root'], o['root']), waist=_add(g['waist'], o['waist']), neck=_add(g['neck'], o['neck']),
                pR=_add(pr, o['pied']), pL=pl, prise=(0, 0, 0),
                hL=tuple(Vector(g['hL']) + Vector((0, o['root'][4], o['root'][5]))))
def poses(axe):
    if axe in _C: return _C[axe]
    g = G[axe]; a = dict(ARME[axe]); a.setdefault('prise', (0, 0, 0))
    a['pR'] = tuple(a['pR']) + (0,) * (4 - len(a['pR'])); a['pL'] = tuple(a['pL']) + (0,) * (4 - len(a['pL']))
    dv = Vector(g['d']).normalized(); out = [a]
    for nm in ('eng_air', 'appel', 'rappel', 'reprise'):
        o = OFF[nm]; b = _corps(g, o)
        if o['main'] > 0:   # la main part dans l'axe de la lame
            m = o['main'] * (0.7 if axe == 'HAUT' else 1.0)
            p = tuple(Vector(g['p']) + dv * m + Vector((0, 0, o['root'][5])))
        else:               # la main revient vers la poitrine (coude qui plie), pointe toujours sur la ligne
            p = tuple(Vector(g['p']) + Vector((0, 0.04 * (-o['main']) / 0.36, -o['main'])))
        best = GR.best(b, p, tuple(dv), pas=10)
        if best is None:
            print('ECHEC', axe, nm); best = GR.best(dict(b, root=g['root'], waist=g['waist']), p, tuple(dv), pas=10)
        out.append(dict(b, p=p, d=tuple(dv), e=best[1]))
        print('POSE', axe, nm, 'poignet', round(best[2]['poignet']))
    gg = dict(g); gg['pR'] = tuple(g['pR']) + (0,) * (4 - len(g['pR'])); gg['pL'] = tuple(g['pL']) + (0,) * (4 - len(g['pL']))
    out.append(gg)
    _C[axe] = tuple(out)
    return _C[axe]
T = (0, 3, 5, 9, 12, 16)   # images (30 i/s) : 0,53 s
N = 17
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
