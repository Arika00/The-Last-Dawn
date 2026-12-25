# estoc gauche (« degagement interieur ») : part de la garde gauche, la pointe passe en dessous (petit cercle du poignet)
# et ressort sur la ligne interieure, fente du pied avant, bras tendu vers le centre, retour en garde gauche
import math
import rapiere_lib as R, clips as CL
from poses import GARDE_G as _GG
GG = dict(_GG, prise=(0, 0, 0))
def _ext(base, **k):
    d = dict(base); d.update(k); return d
DEG = _ext(GG, root=(-4, 33, 0, 0.0, -0.42, 0.06), waist=(-7, 11, 0), neck=(4, -39, 0),
           p=(-0.3, -0.02, -1.38), d=(0.12, -0.3, -0.95), e=(0.992, 0.0, 0.125), prise=(-20, 0, 0))
ARME = _ext(GG, root=(-4, 35, 0, 0.0, -0.43, 0.12), waist=(-7, 12, 0), neck=(4, -41, 0),
            p=(-0.05, -0.05, -1.2), d=(-0.12, 0.2, -0.97), e=(0.872, 0.49, -0.007), prise=(-30, 0, 0))
FENTE = _ext(GG, root=(-6, 64, 0, 0.0, -0.5, -0.35), waist=(-10, 8, 0), neck=(6, -68, 0),
             pR=(GG['pR'][0] + 0.05, GG['pR'][1] - 0.8, GG['pR'][2]),
             p=(0.15, 0.72, -3.45), d=(-0.06, 0.07, -0.996), e=(0.502, 0.864, 0.03), prise=(-80, 0, 0))   # main en supination (quarte), sans roulis de l'avant-bras
# images (30 i/s) : degagement 0-6, armement 6-11, frappe 11-16, tenue 16-18, retour 18-29
T_DEG, T_ARME, T_FRAPPE, T_TENUE, N = 6, 11, 16, 18, 30
T_MI = 0.55
RET = _ext(ARME, root=(-5, 40, 0, 0.0, -0.45, 0.0), p=(-0.05, 0.0, -1.45))
def pose_f(f):
    if f <= T_DEG:
        q = CL.lerp(GG, DEG, CL.ease(f / T_DEG))
    elif f <= T_ARME:
        q = CL.lerp(DEG, ARME, CL.ease((f - T_DEG) / (T_ARME - T_DEG)))
    elif f <= T_FRAPPE:
        u = (f - T_ARME) / (T_FRAPPE - T_ARME); u = 1 - (1 - u) ** 2.2
        q = CL.lerp(ARME, FENTE, u)
        q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * min(1, u * 1.1)) * 0.12])
    elif f <= T_TENUE:
        q = dict(FENTE)
    else:
        u = (f - T_TENUE) / (N - 1 - T_TENUE)
        # retour en deux temps : la main revient d'abord au centre (comme a l'armement), puis remonte en garde gauche
        q = CL.lerp(FENTE, RET, CL.ease(u / T_MI)) if u <= T_MI else CL.lerp(RET, GG, CL.ease((u - T_MI) / (1 - T_MI)))
        uf = CL.ease((f - T_TENUE - 2) / (N - 1 - T_TENUE - 4))
        if 0 < uf < 1: q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * uf) * 0.08])
    return R.pose(q)
def clip():
    return [pose_f(f) for f in range(N)]
