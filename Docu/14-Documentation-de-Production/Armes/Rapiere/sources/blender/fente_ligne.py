# fente en ligne (molette) : depuis la garde droite, le bras s'allonge d'abord sur la ligne (bras avant le pied),
# puis grande fente : pied avant loin devant (1,3 stud), jambe arriere tendue, bras tendu a hauteur d'epaule, lame a
# l'horizontale dans l'axe ; retour en garde
import math
import rapiere_lib as R, clips as CL
from poses import GARDE_D as _GD
from estoc_droite import FENTE as _FE
GD = dict(_GD, prise=(0, 0, 0))
def _ext(base, **k):
    d = dict(base); d.update(k); return d
BRAS = _ext(GD, root=(-5, 36, 0, 0.0, -0.42, -0.05), waist=(-9, 10, 0), neck=(5, -42, 0),
            p=(0.5, 0.4, -2.4), d=(-0.05, 0.12, -0.99), e=(0.999, 0.0, -0.05), prise=(-65, 0, 0))
FENTE = _ext(_FE, root=(-8, 62, 0, 0.0, -0.62, -0.62), waist=(-11, 7, 0), neck=(6, -66, 0),
             pR=(GD['pR'][0] + 0.05, GD['pR'][1] - 1.3, GD['pR'][2]),
             p=(0.4, 0.72, -3.8), d=(-0.04, 0.05, -0.998), e=(0.999, 0.0, -0.04), prise=(-80, 0, 0))   # meme tranche que le bras : pas de roulis
# images (30 i/s) : bras 0-9, fente 9-16 (frappe 12-16), tenue 16-18, retour 18-29
T_BRAS, T_FENTE, T_TENUE, N = 9, 16, 18, 30
def pose_q(f):
    if f <= T_BRAS:
        return CL.lerp(GD, BRAS, CL.ease(f / T_BRAS))
    if f <= T_FENTE:
        u = (f - T_BRAS) / (T_FENTE - T_BRAS); u = 1 - (1 - u) ** 2.2
        q = CL.lerp(BRAS, FENTE, u)
        q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * min(1, u * 1.1)) * 0.18])
        return q
    if f <= T_TENUE: return dict(FENTE)
    u = CL.ease((f - T_TENUE) / (N - 1 - T_TENUE))
    q = CL.lerp(FENTE, GD, u)
    uf = CL.ease((f - T_TENUE - 2) / (N - 1 - T_TENUE - 4))
    if 0 < uf < 1: q['pR'] = tuple(list(q['pR'][:3]) + [math.sin(math.pi * uf) * 0.12])
    return q
def clip(): return [R.pose(pose_q(f)) for f in range(N)]
