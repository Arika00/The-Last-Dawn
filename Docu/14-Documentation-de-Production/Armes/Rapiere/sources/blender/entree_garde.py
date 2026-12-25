# clic droit : entree en garde depuis l'attente et retour a l'attente, pour les trois axes (droite, gauche, haut)
# entree : la lame se presente (pointe qui monte un peu, main qui se ramene), puis s'etend sur la ligne et se pose,
# genoux qui flechissent en garde ; sortie : la main se ramene, la pointe se releve, genoux qui se deplient
import math
import rapiere_lib as R, clips as CL
from poses import IDLE, GARDE_D, GARDE_G, GARDE_H
G = {'DROITE': GARDE_D, 'GAUCHE': GARDE_G, 'HAUT': GARDE_H}
def _ext(base, **k):
    d = dict(base); d.update(k); return d
def _mi(a, b, u=.5): return CL.lerp(a, b, u)
# poses de passage (entree) : lame presentee plus droite, main un peu ramenee
MID_IN = {
    'DROITE': lambda: _ext(_mi(IDLE, GARDE_D, .45), p=(0.98, -0.05, -1.30), d=(0.12, 0.78, -0.62)),
    'GAUCHE': lambda: _ext(_mi(IDLE, GARDE_G, .45), p=(0.28, 0.06, -1.42), d=(0.38, 0.74, -0.56)),
    'HAUT':   lambda: _ext(_mi(IDLE, GARDE_H, .45), p=(0.74, 0.02, -1.40), d=(0.12, 0.82, -0.56)),
}
# poses de passage (sortie) : la main se ramene, la pointe se releve
MID_OUT = {
    'DROITE': lambda: _ext(_mi(GARDE_D, IDLE, .5), p=(0.95, -0.08, -1.26), d=(0.25, 0.7, -0.67)),
    'GAUCHE': lambda: _ext(_mi(GARDE_G, IDLE, .5), p=(0.25, 0.0, -1.38), d=(0.42, 0.66, -0.62)),
    'HAUT':   lambda: _ext(_mi(GARDE_H, IDLE, .5), p=(0.72, -0.05, -1.32), d=(0.25, 0.72, -0.64)),
}
def bez(a, m, b, t): return CL.lerp(CL.lerp(a, m, t), CL.lerp(m, b, t), t)
NE, NS = 10, 11   # images a 30 i/s : entree 0,33 s, sortie 0,37 s
def ease_in_out(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def ease_out_s(u):  # part vite, arrive en douceur (pas de rebond)
    u = max(0, min(1, u)); return 1 - (1 - u) ** 2.4
def entree(axe):
    g = G[axe]; m = MID_IN[axe](); out = []
    for f in range(NE):
        u = f / (NE - 1); t = ease_out_s(u)
        q = bez(IDLE, m, g, t)
        r = list(q['root']); r[4] += -0.035 * math.sin(math.pi * min(1, u * 1.15)); q['root'] = tuple(r)  # petit flechi
        out.append(q)
    return out
def sortie(axe):
    g = G[axe]; m = MID_OUT[axe](); out = []
    for f in range(NS):
        u = f / (NS - 1); t = ease_in_out(u)
        q = bez(g, m, IDLE, t)
        r = list(q['root']); r[4] += 0.015 * math.sin(math.pi * u); q['root'] = tuple(r)  # se redresse en soufflant
        out.append(q)
    return out
def clip_entree(axe): return [R.pose(q) for q in entree(axe)]
def clip_sortie(axe): return [R.pose(q) for q in sortie(axe)]
