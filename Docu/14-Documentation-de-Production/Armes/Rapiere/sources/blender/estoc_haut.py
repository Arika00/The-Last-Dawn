# pique haute (axe haut) : part de la garde haute, la pointe monte vers le visage a l'armement, fente du pied avant,
# bras tendu a hauteur d'epaule et pointe qui vise la tete, puis retour en garde haute
import math
import rapiere_lib as R, clips as CL
from poses import GARDE_H as _GH
from estoc_droite import FENTE as _FD
GH = dict(_GH, prise=(0, 0, 0))
def _ext(base, **k):
    d = dict(base); d.update(k); return d
# main en demi-supination (comme la garde haute) tout le coup : pas de roulis de l'avant-bras
ARME = _ext(GH, root=(-4, 34, 0, 0.0, -0.42, 0.12), waist=(-7, 12, 0), neck=(4, -40, 0),
            p=(0.62, 0.12, -1.3), d=(0.0, 0.36, -0.93), e=(0.5, 0.808, 0.313), prise=(-40, 0, 0))
FENTE = _ext(_FD, root=(-6, 60, 0, 0.0, -0.5, -0.35), neck=(6, -64, 0),
             p=(0.28, 0.98, -3.35), d=(-0.05, 0.2, -0.98), e=(0.268, 0.947, 0.179), prise=(-80, 0, 0))
T_ARME, T_FRAPPE, T_TENUE, N = 11, 16, 18, 30
def pose_f(f):
    if f <= T_ARME:
        q = CL.lerp(GH, ARME, CL.ease(f / T_ARME))
    elif f <= T_FRAPPE:
        u = (f - T_ARME) / (T_FRAPPE - T_ARME); u = 1 - (1 - u ** 1.6) ** 2.2  # 25/12 : départ accéléré
        q = CL.lerp(ARME, FENTE, u)
        q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * min(1, u * 1.1)) * 0.12])
    elif f <= T_TENUE:
        q = dict(FENTE)
    else:
        u = CL.ease((f - T_TENUE) / (N - 1 - T_TENUE)); q = CL.lerp(FENTE, GH, u)
        uf = CL.ease((f - T_TENUE - 2) / (N - 1 - T_TENUE - 4))
        if 0 < uf < 1: q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * uf) * 0.08])
    return R.pose(q)
def clip():
    return [pose_f(f) for f in range(N)]
