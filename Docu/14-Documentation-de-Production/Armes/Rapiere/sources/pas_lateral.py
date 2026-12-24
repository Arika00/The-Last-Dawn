# pas de la rapiere : pas chasses en profil (le pied du cote du deplacement part en premier,
# l'autre suit sans jamais le croiser) ; la garde (bras, lame, main gauche) ne bouge pas
# Fichier d'origine : D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere\pas_lateral.py (Blender)
import math
import rapiere_lib as R
from poses import IDLE
import clips as CL
STEP = 0.5      # deplacement d'un pied par pas (studs)
DUR = 7         # images d'un pas (pied en l'air)
GAP = 1         # images en double appui entre deux pas
LIFT = 0.10
BAS_PAS = -0.12  # bassin plus bas qu'au repos pendant les pas (garde d'escrime)
# sens -> (direction x, z ; pied qui part en premier)
_k = math.sqrt(0.5)
# diagonales : en avançant le pied avant (droit) mène, en reculant le pied arrière (gauche) mène
SENS = {'D': ((1, 0), 'R'), 'G': ((-1, 0), 'L'), 'AV': ((0, -1), 'R'), 'AR': ((0, 1), 'L'),
        'AVD': ((_k, -_k), 'R'), 'AVG': ((-_k, -_k), 'R'), 'ARD': ((_k, _k), 'L'), 'ARG': ((-_k, _k), 'L')}
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def pas_seq(plan):
    ev = []; f = 0
    for d in plan:
        if isinstance(d, tuple): f += d[1]; continue
        (vx, vz), first = SENS[d]; second = 'L' if first == 'R' else 'R'
        ev.append((first, f, vx * STEP, vz * STEP)); f += DUR + GAP
        ev.append((second, f, vx * STEP, vz * STEP)); f += DUR + GAP
    return ev, f
def pied(ev, foot, f):
    x = z = 0.0; lift = 0.0
    for (p, f0, dx, dz) in ev:
        if p != foot: continue
        if f >= f0 + DUR: x += dx; z += dz
        elif f > f0:
            u = (f - f0) / DUR; e = ease(u); x += dx * e; z += dz * e; lift = max(lift, math.sin(math.pi * u) ** 1.3)
    return x, z, lift
def corps(ev, f):
    xr, zr, _ = pied(ev, 'R', f + 2); xl, zl, _ = pied(ev, 'L', f + 2)
    return 0.5 * (xr + xl), 0.5 * (zr + zl)
def pose_f(ev, f, ip=(0.0, 0.0), t_viv=0.0, amorti=1.0):
    xr, zr, lr = pied(ev, 'R', f); xl, zl, ll = pied(ev, 'L', f)
    cx, cz = corps(ev, f); cx = (cx - ip[0]) * amorti; cz = (cz - ip[1]) * amorti
    b = CL.vivant(IDLE, t_viv, 0.35)
    q = dict(b)
    dy = BAS_PAS - 0.025 * max(lr, ll)
    r = b['root']
    q['root'] = (r[0], r[1] + 2.0 * (lr - ll), r[2] - 1.5 * (lr - ll), r[3] + cx, r[4] + dy, r[5] + cz)
    q['pR'] = (b['pR'][0] + xr - ip[0], b['pR'][1] + zr - ip[1], b['pR'][2], LIFT * lr)
    q['pL'] = (b['pL'][0] + xl - ip[0], b['pL'][1] + zl - ip[1], b['pL'][2], LIFT * ll)
    q['p'] = (b['p'][0] + cx, b['p'][1] + dy * 0.6, b['p'][2] + cz)
    q['hL'] = (b['hL'][0] + cx, b['hL'][1] + dy, b['hL'][2] + cz)
    return R.pose(q), (xr - xl, lr, ll)
def demo():
    plan = ['D', 'D', ('pause', 3), 'G', 'G', 'G', ('pause', 3), 'D', 'D', ('pause', 6)]
    ev, n = pas_seq(plan)
    out = []; info = []
    for f in range(n):
        o, i = pose_f(ev, f, t_viv=f / 180.0); out.append(o); info.append(i)
    return out, info
def cycle(sens, amorti=1.0):
    """boucle sur place (pour le jeu) : un pied puis l'autre, le corps ramene au centre"""
    ev, n = pas_seq([sens]); (vx, vz), _ = SENS[sens]
    out = []
    for f in range(n):
        u = f / n
        o, _ = pose_f(ev, f, ip=(vx * STEP * u, vz * STEP * u), t_viv=f / 180.0, amorti=amorti); out.append(o)
    return out

def demo_deplacements():
    plan = ['AV', 'AV', ('pause', 4), 'AR', 'AR', ('pause', 4), 'AVD', 'AVD', ('pause', 4), 'ARG', 'ARG', ('pause', 4),
            'AVG', 'AVG', ('pause', 4), 'ARD', 'ARD', ('pause', 6)]
    ev, n = pas_seq(plan)
    out = []
    for f in range(n):
        o, _ = pose_f(ev, f, t_viv=f / 180.0); out.append(o)
    return out, ev, n
