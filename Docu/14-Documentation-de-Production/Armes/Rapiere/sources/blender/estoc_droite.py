# estoc droite (« pointe exterieure ») : part de la garde droite, armement court, fente du pied avant, bras tendu
# a droite et lame qui revient vers la cible, puis retour en garde droite
import math
import rapiere_lib as R, clips as CL
from poses import GARDE_D as _GD
GD = dict(_GD, prise=(0, 0, 0))
def _ext(base, **k):
    d = dict(base); d.update(k); return d
# 24/12 (orientation) : la lame vise la cible pendant tout le coup ; la poignee tourne dans le poing (prise) pour que
# la lame passe dans l'axe de l'avant-bras a la frappe, poignet droit (prise de rapiere)
ARME = _ext(GD, root=(-4, 34, 0, 0.0, -0.42, 0.12), waist=(-7, 12, 0), neck=(4, -40, 0),
            p=(1.07, -0.1, -1.17), d=(-0.076, 0.179, -0.981), e=(-0.328, 0.925, 0.194), prise=(-50, 0, 0))
FENTE = _ext(GD, root=(-6, 58, 0, 0.0, -0.5, -0.35), waist=(-10, 8, 0), neck=(6, -62, 0),
             pR=(GD['pR'][0] + 0.05, GD['pR'][1] - 0.8, GD['pR'][2]),
             p=(0.382, 0.744, -3.493), d=(0.059, 0.069, -0.996), e=(-0.709, 0.705, 0.007), prise=(-80, 0, 0))
# images (30 i/s) : armement 0-11 (0,37 s), frappe 11-16 (0,17 s), tenue 16-18, retour 18-29 (0,37 s)
T_ARME, T_FRAPPE, T_TENUE, N = 11, 16, 18, 30
def pose_f(f, arme):
    if f <= T_ARME:
        u = CL.ease(f / T_ARME); q = CL.lerp(GD, arme, u)
    elif f <= T_FRAPPE:
        u = (f - T_ARME) / (T_FRAPPE - T_ARME); u = 1 - (1 - u ** 1.6) ** 2.2   # 25/12 : accélère sur 2 images (plus d'à-coup au départ), arrive tendu
        q = CL.lerp(arme, FENTE, u)
        lift = math.sin(math.pi * min(1, u * 1.1)) * 0.12
        q['pR'] = tuple(list(q['pR'][:3]) + [lift])
    elif f <= T_TENUE:
        q = dict(FENTE)
    else:
        u = CL.ease((f - T_TENUE) / (N - 1 - T_TENUE)); q = CL.lerp(FENTE, GD, u)
        uf = CL.ease((f - T_TENUE - 2) / (N - 1 - T_TENUE - 4))
        if 0 < uf < 1: q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * uf) * 0.08])
    return R.pose(q)
def clip(arme):
    return [pose_f(f, arme) for f in range(N)]
