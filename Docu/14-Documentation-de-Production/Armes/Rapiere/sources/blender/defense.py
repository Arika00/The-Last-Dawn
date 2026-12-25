# defense de la rapiere sur les trois axes : pose de parade (la lame se met en travers juste avant l'impact),
# blocage (choc recu : la main et le corps encaissent puis reviennent) et parade active (battement qui chasse la lame
# adverse, la pointe revient sur la ligne pour la riposte). Droite = sixte (lame a droite, pointe haute),
# gauche = quarte (main a gauche, lame verticale), haut = quinte (lame en travers au-dessus de la tete).
import math
from mathutils import Vector
import rapiere_lib as R, clips as CL
from poses import GARDE_D, GARDE_G, GARDE_H
G = {'DROITE': GARDE_D, 'GAUCHE': GARDE_G, 'HAUT': GARDE_H}
def _ext(base, **k):
    d = dict(base); d.update(k); return d
PARE = {
    'DROITE': _ext(GARDE_D, p=(1.25, 0.1, -1.3), d=(0.15, 0.9, -0.4), e=(-0.317, 0.429, 0.846)),
    'GAUCHE': _ext(GARDE_G, p=(-0.6, 0.2, -1.4), d=(0.0, 0.9, -0.45), e=(0.966, 0.116, 0.231)),
    'HAUT':   _ext(GARDE_H, p=(0.7, 0.5, -1.65), d=(-0.95, 0.2, -0.25), e=(-0.254, 0.0, 0.967)),
}
# sens du choc recu (la lame adverse pousse la main) et du battement (la main chasse la lame adverse)
CHOC = {'DROITE': (0.14, -0.03, 0.05), 'GAUCHE': (-0.12, -0.03, 0.12), 'HAUT': (0.0, -0.14, 0.1)}
def _dec(q, v, k):
    p = Vector(q['p']) + Vector(v) * k
    r = list(q['root']); r[4] -= 0.04 * abs(k); r[5] += 0.06 * k
    return _ext(q, p=tuple(p), root=tuple(r))
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
# passage garde <-> parade par une pose intermediaire (tranche choisie pour un poignet naturel) : courbe de Bezier
_MID = {}
# haut : pose de passage cherchee (la lame monte d'abord verticale puis se couche en travers) : poignet <= 52 deg
_MID['HAUT'] = _ext(CL.lerp(GARDE_H, PARE['HAUT'], .5), p=(0.73, 0.165, -1.54), d=(0.0, 0.914, -0.406), e=(0.5, 0.352, 0.791))
def mid(axe):
    if axe not in _MID:
        import gardes_rapiere as GR
        m = CL.lerp(G[axe], PARE[axe], .5)
        dv = Vector(m['d']).normalized(); m['d'] = tuple(dv)
        r = GR.best(m, m['p'], m['d'], pas=10)
        if r: m['e'] = r[1]
        _MID[axe] = m
    return _MID[axe]
def gp(axe, u):   # garde (u=0) -> parade (u=1)
    a, m, b = G[axe], mid(axe), PARE[axe]
    return CL.lerp(CL.lerp(a, m, u), CL.lerp(m, b, u), u)
# blocage (0,53 s) : parade tenue, choc (2 images), encaisse, revient en parade puis en garde
NB = 16
def bloc(axe):
    g, pa = G[axe], PARE[axe]; choc = _dec(pa, CHOC[axe], 1.0); out = []
    for f in range(NB):
        if f <= 2: q = CL.lerp(pa, choc, 1 - (1 - f / 2) ** 2)
        elif f <= 7: q = CL.lerp(choc, pa, ease((f - 2) / 5))
        else: q = gp(axe, 1 - ease((f - 7) / (NB - 1 - 7)))
        out.append(q)
    return out
# parade active (0,43 s) : battement sec depuis la garde, au-dela de la parade, puis la pointe revient sur la ligne
NP = 13
def parade(axe):
    g, pa = G[axe], PARE[axe]; bat = _dec(pa, CHOC[axe], -0.8); out = []
    for f in range(NP):
        if f <= 3:
            u = 1 - (1 - f / 3) ** 2.5; q = _dec(gp(axe, u), CHOC[axe], -0.8 * u)
        elif f <= 6: q = CL.lerp(bat, pa, ease((f - 3) / 3))
        else: q = gp(axe, 1 - ease((f - 6) / (NP - 1 - 6)))
        out.append(q)
    return out
def clip_bloc(axe): return [R.pose(q) for q in bloc(axe)]
def clip_parade(axe): return [R.pose(q) for q in parade(axe)]
def clip_pare_entree(axe, n=6): return [R.pose(gp(axe, ease(f / (n - 1)))) for f in range(n)]
