# changements d'axe en garde (six passages : droite, gauche, haut, dans les deux sens), courts (0,2 s) comme le fondu
# du jeu, mais la main suit une courbe un peu en avant du corps et la pointe reste sur la ligne de l'adversaire ;
# entre droite et gauche la pointe passe un peu sous la ligne (degagement), vers le haut elle monte en restant pointee
import math
from mathutils import Vector
import rapiere_lib as R, clips as CL
from poses import GARDE_D, GARDE_G, GARDE_H
G = {'DROITE': GARDE_D, 'GAUCHE': GARDE_G, 'HAUT': GARDE_H}
N = 8   # images a 30 i/s : 0,233 s (25/12 : un peu plus fluide)
def _n(v): v = Vector(v); return tuple(v.normalized())
def mid(a, b):
    A, B = G[a], G[b]
    m = CL.lerp(A, B, .5)
    p = Vector(m['p']); p.z -= 0.10          # la main passe un peu en avant (loin du buste)
    d = Vector(m['d'])
    if {a, b} == {'DROITE', 'GAUCHE'}:
        p.y -= 0.04; d.y -= 0.18              # pointe qui passe un peu sous la ligne
    else:
        d.z -= 0.15                           # pointe gardee vers l'avant pendant la montee / descente
    m['p'] = tuple(p); m['d'] = _n(d); m['e'] = _n(m['e'])
    return m
def bez(a, m, b, t): return CL.lerp(CL.lerp(a, m, t), CL.lerp(m, b, t), t)
def ease(u): u = max(0, min(1, u)); return u * u * u * (u * (6 * u - 15) + 10)   # depart et arrivee plus doux
def passage(a, b):
    A, B, M = G[a], G[b], mid(a, b)
    return [bez(A, M, B, ease(f / (N - 1))) for f in range(N)]
def clip(a, b): return [R.pose(q) for q in passage(a, b)]
PAIRES = [(a, b) for a in ('DROITE', 'GAUCHE', 'HAUT') for b in ('DROITE', 'GAUCHE', 'HAUT') if a != b]
