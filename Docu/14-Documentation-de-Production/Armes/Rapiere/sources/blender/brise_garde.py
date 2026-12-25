# brise-garde de la rapiere (F) et reactions : faits dans Blender (25/12)
# - briseGarde : coup de pied d'arret du pied avant (genou arme haut, pied qui chasse a hauteur de hanche adverse),
#   le poids passe sur la jambe arriere, le buste se rejette un peu (equilibre), la lame RESTE en ligne (bras de la garde
#   tenue en jeu : le clip n'ecrit pas le bras droit). Contact a 11/30 s (CC.KICK.startup 0,38 s).
# - ebranle_<AXE> : la cible encaisse : buste rejete en arriere, tete qui part, bras arme chasse vers l'exterieur
#   (pointe hors ligne : la garde est brisee), genoux qui plient sur la jambe arriere, puis la lame revient.
# - ressaisir_<AXE> : la cible se ressaisit (molette) : appuis replantes d'un coup, lame qui claque en ligne, garde.
# - vacille : l'attaquant dont la cible s'est ressaisie perd l'equilibre un instant.
import math
from mathutils import Vector
import rapiere_lib as R, clips as CL, gardes_rapiere as GR
from poses import GARDE_D, GARDE_G, GARDE_H
G = {k: dict(v, prise=(0, 0, 0)) for k, v in (("DROITE", GARDE_D), ("GAUCHE", GARDE_G), ("HAUT", GARDE_H))}
def add(t, d): return tuple(a + b for a, b in zip(t, d))
def pied(t): return tuple(t) + (0,) * (4 - len(t))
def n(v): return tuple(Vector(v).normalized())
# ---------- interpolation : Catmull-Rom (vitesse continue) sur une liste de cles (image, pose) ----------
def _cr(p0, p1, p2, p3, t0, t1, t2, t3, t):
    def L(a, b, ta, tb, x): return a if tb == ta else a + (b - a) * (x - ta) / (tb - ta)
    a1 = L(p0, p1, t0, t1, t); a2 = L(p1, p2, t1, t2, t); a3 = L(p2, p3, t2, t3, t)
    return L(L(a1, a2, t0, t2, t), L(a2, a3, t1, t3, t), t1, t2, t)
def courbe(cles, f):
    Ts = [c[0] for c in cles]; P = [c[1] for c in cles]
    i = max(k for k in range(len(Ts) - 1) if Ts[k] <= f) if f < Ts[-1] else len(Ts) - 2
    q0, q1, q2, q3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
    t0 = Ts[max(0, i - 1)] - (1 if i == 0 else 0); t1, t2 = Ts[i], Ts[i + 1]; t3 = Ts[min(len(P) - 1, i + 2)] + (1 if i + 2 >= len(P) else 0)
    o = {}
    for k, v in q1.items():
        if k in ('d', 'e', 'dL', 'eL'):
            o[k] = v; continue
        if isinstance(v, (tuple, list)) and all(isinstance(x, (int, float)) for x in v) and k in q2:
            o[k] = tuple(_cr(q0[k][j], v[j], q2[k][j], q3[k][j], t0, t1, t2, t3, f) for j in range(len(v)))
        else: o[k] = v
    # directions : interpolation spherique simple entre q1 et q2 (normalisee)
    u = (f - t1) / (t2 - t1) if t2 > t1 else 0; u = u * u * (3 - 2 * u)
    for k in ('d', 'e'):
        if k in q1 and k in q2: o[k] = n(Vector(q1[k]).lerp(Vector(q2[k]), u))
    return o
# ---------- bras droit tenu comme dans la garde (le jeu garde le bras de la garde pendant le brise-garde) ----------
def bras_garde(q, g):
    o0 = R.pose(g); H0 = R.handle(Vector(g['p']), Vector(g['d']), Vector(g['e']))
    rel = o0['P']['UT'].inverted() @ H0
    o1 = R.pose(q)
    H = o1['P']['UT'] @ rel
    q = dict(q); q['H'] = H
    for k in ('p', 'd', 'e'): q.pop(k, None)
    return q
# ================= BRISE-GARDE =================
def bg_cles(g):
    gp = pied(g['pR']); gl = pied(g['pL'])
    def P(root=(0,)*6, waist=(0, 0, 0), neck=(0, 0, 0), pR=(0, 0, 0, 0), pL=(0, 0, 0, 0)):
        return dict(g, root=add(g['root'], root), waist=add(g['waist'], waist), neck=add(g['neck'], neck),
                    pR=add(gp, pR), pL=add(gl, pL))
    return [
        (0, P()),
        (3, P(root=(2, -2, 0, 0, -0.03, 0.06), waist=(1, -1, 0), pL=(0, 0, 0, 0.07))),            # poids sur l'arriere, pas glisse du pied arriere
        (6, P(root=(5, -4, 0, 0, -0.02, 0.10), waist=(3, -2, 0), neck=(-3, 2, 0), pR=(-0.04, -0.22, 0, 0.92))),  # genou arme
        (11, P(root=(8, 6, 0, 0, -0.04, 0.06), waist=(4, 2, 0), neck=(-5, -4, 0), pR=(-0.12, -1.25, 0, 1.12))),  # contact : pied qui chasse
        (13, P(root=(7, 5, 0, 0, -0.04, 0.05), waist=(4, 2, 0), neck=(-5, -4, 0), pR=(-0.10, -1.15, 0, 1.06))),
        (16, P(root=(4, 1, 0, 0, -0.05, 0.02), waist=(2, 0, 0), neck=(-2, -1, 0), pR=(-0.04, -0.40, 0, 0.62))),  # retrait
        (19, P(root=(-1, -1, 0, 0, -0.06, -0.02), waist=(-1, 0, 0), pR=(0, -0.03, 0, 0))),                    # pied replante, poids revient
        (23, P()),
    ]
# main gauche tenue dans le dos comme dans la garde (repere du buste) : elle suit le buste quand il se rejette
def main_gauche(q, g, dx=(0, 0, 0)):
    from mathutils import Matrix
    o0 = R.pose(g); HL0 = R.handle(Vector(g['hL']), Vector(g['dL']), Vector(g['eL']))
    rel = Matrix.Translation(Vector(dx)) @ (o0['P']['UT'].inverted() @ HL0)
    o1 = R.pose(q); q = dict(q); q['HLm'] = o1['P']['UT'] @ rel
    for k in ('hL', 'dL', 'eL'): q.pop(k, None)
    return q
def brise_garde(g=None):
    g = g or G['DROITE']; cl = bg_cles(g)
    return [R.pose(main_gauche(bras_garde(courbe(cl, f), g), g)) for f in range(24)]
# ================= EBRANLE (cible) =================
AXE = ['DROITE']
# bras chasse par le choc, selon la garde tenue (cherche : poignet <= 58 deg, aucun contact)
FL = {'DROITE': ((0.40, 0.10, 0.30), (0.70, 0.70, -0.10)),
      'GAUCHE': ((-0.30, 0.12, 0.30), (0.20, 0.90, -0.40)),
      'HAUT':   ((0.12, 0.38, 0.38), (0.24, 0.75, -0.60))}
def eb_cles(g):
    gp = pied(g['pR']); gl = pied(g['pL']); dp0, d0 = FL[AXE[0]]
    def P(root=(0,)*6, waist=(0, 0, 0), neck=(0, 0, 0), k=0.0, pR=(0, 0, 0, 0)):
        d = n(Vector(n(g['d'])).lerp(Vector(n(d0)), k))
        return dict(g, root=add(g['root'], root), waist=add(g['waist'], waist), neck=add(g['neck'], neck),
                    pR=add(gp, pR), pL=gl, p=add(g['p'], tuple(x * k for x in dp0)), d=d,
                    hL=add(g['hL'], (0, root[4], root[5])))
    return [
        (0, P()),
        (3, P(root=(12, -10, 0, 0, -0.06, 0.20), waist=(9, -6, 0), neck=(-12, 8, 0), k=0.9)),
        (6, P(root=(10, -12, 0, 0, -0.12, 0.24), waist=(8, -7, 0), neck=(-9, 9, 0), k=1.0, pR=(0, 0.06, 0, 0))),
        (10, P(root=(7, -9, 0, 0, -0.14, 0.20), waist=(6, -5, 0), neck=(-6, 6, 0), k=0.85, pR=(0, 0.06, 0, 0))),
        (16, P(root=(3, -4, 0, 0, -0.08, 0.10), waist=(3, -2, 0), neck=(-2, 3, 0), k=0.45)),
        (21, P(root=(1, -1, 0, 0, -0.02, 0.03), waist=(1, -1, 0), k=0.1)),
        (25, P()),
    ]
_PREV = [None]
def vers_garde(q, g, f, fin, nb=5):
    # dernieres images : la tranche rejoint exactement celle de la garde (pas de roulis au passage a la garde du jeu)
    if 'e' not in q or f < fin - nb: return q
    u = (f - (fin - nb)) / nb; u = u * u * (3 - 2 * u)
    dv = Vector(q['d']).normalized(); e = Vector(q['e']).lerp(Vector(g['e']), u)
    e = (e - dv * e.dot(dv)).normalized()
    return dict(q, e=tuple(e))
def _bras(q):
    if 'p' in q and 'H' not in q:
        b = GR.best(dict(q), q['p'], q['d'], pas=10)
        if b:
            e = b[1]
            pv = _PREV[0]
            if pv is not None:
                # tranche precedente projetee : si son poignet est a moins de 4 deg du meilleur, on la garde (continuite)
                dv = Vector(q['d']).normalized(); ep = Vector(pv) - dv * Vector(pv).dot(dv)
                if ep.length > 1e-3:
                    ep = tuple(ep.normalized()); o = R.pose(dict(q, e=ep)); c = R.controle([o])['contacts']
                    if all(v <= 0 for v in c.values()) and o['bras']['R']['poignet'] <= b[2]['poignet'] + 4: e = ep
            _PREV[0] = e; q = dict(q, e=e)
            # poignet au-dela de 58 deg : la lame suit davantage l'avant-bras (comme une main qui cede au choc)
            o = R.pose(q); k = 0
            while o['bras']['R']['poignet'] > 58 and k < 4:
                k += 1
                fa = (o['P']['mainR'].translation - o['P']['RLA'].translation).normalized()
                d2 = Vector(q['d']).normalized().lerp(fa, 0.25 * k).normalized()
                b2 = GR.best(dict(q), q['p'], tuple(d2), pas=10)
                if not b2: break
                q2 = dict(q, d=tuple(d2), e=b2[1]); o2 = R.pose(q2)
                if o2['bras']['R']['poignet'] < o['bras']['R']['poignet']: q, o = q2, o2
            _PREV[0] = q['e']
    return q
def ebranle(axe):
    _PREV[0] = None; AXE[0] = axe; g = G[axe]; cl = [(f, _bras(c)) for f, c in eb_cles(g)]
    return [R.pose(vers_garde(_bras(main_gauche(courbe(cl, f), g, (-0.06 * min(1, f / 3) * max(0, 1 - max(0, f - 12) / 13), 0, 0))), g, f, 25)) for f in range(26)]
# ================= RESSAISIR (cible, molette) =================
def ressaisir(axe):
    _PREV[0] = None; AXE[0] = axe; g = G[axe]; e6 = eb_cles(g)[2][1]
    snap = dict(g, root=add(g['root'], (-3, 2, 0, 0, -0.07, -0.02)), waist=add(g['waist'], (-2, 1, 0)), neck=add(g['neck'], (2, -2, 0)),
                p=add(g['p'], (0.0, -0.06, -0.06)), pR=pied(g['pR']), pL=pied(g['pL']))
    cl = [(0, _bras(e6)), (4, _bras(snap)), (10, g | {'pR': pied(g['pR']), 'pL': pied(g['pL'])})]
    cl = [(f, c if 'e' in c else _bras(c)) for f, c in cl]
    return [R.pose(vers_garde(_bras(main_gauche(courbe(cl, f), g)), g, f, 10, 4)) for f in range(11)]
# ================= VACILLE (attaquant) =================
def vacille(axe='DROITE'):
    g = G[axe]; base = bg_cles(g)[5][1]
    jolt = dict(g, root=add(g['root'], (8, -6, 0, 0, -0.05, 0.12)), waist=add(g['waist'], (5, -3, 0)), neck=add(g['neck'], (-6, 4, 0)),
                p=add(g['p'], (0.18, 0.16, 0.14)), d=n((0.4, 0.6, -0.7)), pR=pied(g['pR']), pL=pied(g['pL']),
                hL=add(g['hL'], (0, -0.05, 0.12)))
    b0 = bras_garde(base, g); o = R.pose(b0)
    cl = [(0, _bras(dict(base))), (3, _bras(jolt)), (11, g | {'pR': pied(g['pR']), 'pL': pied(g['pL'])})]
    cl[2] = (11, _bras(cl[2][1]))
    return [R.pose(vers_garde(_bras(main_gauche(courbe(cl, f), g)), g, f, 11, 4)) for f in range(12)]
