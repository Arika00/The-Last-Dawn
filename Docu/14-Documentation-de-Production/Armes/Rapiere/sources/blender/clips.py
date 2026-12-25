
import math
from mathutils import Vector
import rapiere_lib as R
from poses import IDLE, BAS, GARDE_D
TAU = 2 * math.pi
def s(t, k=1, p=0.0): return math.sin(TAU * (k * t - p))
def lerp(a, b, u):
    o = {}
    for k in a:
        if isinstance(a[k], (tuple, list)): o[k] = tuple(x + (y - x) * u for x, y in zip(a[k], b[k]))
        elif isinstance(a[k], (int, float)) and not isinstance(a[k], bool): o[k] = a[k] + (b[k] - a[k]) * u
        else: o[k] = a[k] if u < .5 else b[k]
    return o
def add(v, dv): return tuple(x + y for x, y in zip(v, dv))
AX = Vector((0.6, 0, -0.8))     # du pied arriere vers le pied avant
def vivant(base, t, amp=1.0):
    """respiration (3 s) + transfert de poids (6 s) ; t dans [0,1) sur une boucle de 6 s"""
    w = s(t, 1, .25) * amp; b = s(t, 2); bl = s(t, 2, .07)
    dr = AX * (.06 * w); dr.y = .012 * b - .012 * w * w
    r = base['root']
    q = dict(base)
    q['root'] = (r[0] + .6 * b, r[1] + 1.5 * w, r[2] - 1.0 * w, r[3] + dr.x, r[4] + dr.y, r[5] + dr.z)
    q['waist'] = add(base['waist'], (1.4 * b, -1.5 * w, .8 * w))
    q['neck'] = add(base['neck'], (-1.2 * b, 1.4 * w, -.4 * w))
    q['p'] = add(base['p'], (dr.x * .8, dr.y * .8 + .018 * bl, dr.z * .8))
    q['d'] = add(base['d'], (0, .01 * s(t, 1, .4), 0))
    q['hL'] = add(base['hL'], (dr.x, dr.y + .012 * bl, dr.z))
    return q
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def ease_out(u, k=1.25):   # arrive vite, petite stabilisation
    u = max(0, min(1, u)); return 1 - (1 - u) ** 3 * (1 + k * u)
NI = 180
def clip_idle(): return [R.pose(vivant(IDLE, f / NI)) for f in range(NI)]
NB = 120; ND = 11; NR = 12
def clip_bas_descente(): return [R.pose(lerp(IDLE, BAS, ease_out(f / (ND - 1)))) for f in range(ND)]
def clip_bas_tenue(): return [R.pose(vivant(BAS, f / NB, .6)) for f in range(NB)]
def clip_bas_remontee(): return [R.pose(lerp(BAS, IDLE, ease(f / (NR - 1)))) for f in range(NR)]

# 24/12 : garde droite : entree depuis l'attente, tenue (respiration et poids plus discrets), retour a l'attente
NGE, NGT, NGR = 9, 90, 10
def clip_garde_entree(g=None): g = g or GARDE_D; return [R.pose(lerp(IDLE, g, ease_out(f / (NGE - 1)))) for f in range(NGE)]
def clip_garde_tenue(g=None): g = g or GARDE_D; return [R.pose(vivant(g, f / NGT, .45)) for f in range(NGT)]
def clip_garde_sortie(g=None): g = g or GARDE_D; return [R.pose(lerp(g, IDLE, ease(f / (NGR - 1)))) for f in range(NGR)]
