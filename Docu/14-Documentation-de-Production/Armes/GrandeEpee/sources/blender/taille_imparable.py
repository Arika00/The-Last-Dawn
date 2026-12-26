# Deux clics : GRANDE TAILLE IMPARABLE (1,51 s). Seule la fin de l'ancienne charge (charge.py) : il s'enroule, lame derrière lui (0-0,66, on le voit
# venir), puis grande taille horizontale, le pied droit passe devant (coup de 0,73 à 0,91), il suit le poids de la lame et revient. Plus de course ni de poussée.
import charge
from ge_clip import *
def clip():
    a = charge.clip(); D = 1.51; p = {}
    def t(x): return x / .42 * .5 if x <= .421 else x - 1.33 + .66
    for k, c in a.p.items():
        if k in ('da', 'db', 'ga', 'gb'): continue
        q = [(round(t(x), 3), v) for x, v in c if x <= .421 or x >= 1.329]
        if len(c) == 1 or all(abs(v - c[0][1]) < 1e-9 for _, v in c): q = [(0, c[0][1]), (D, c[0][1])]
        p[k] = q
    # l'enroulement continue jusqu'au départ du coup : il se tasse et tire encore un peu
    c = Clip('taille_imparable', D, **p)
    for k in 'rl':
        ks = sorted({round(i * .04, 2) for i in range(38)} | {D}); c.p[k + 'y'] = [(x, round(max(c.v(x)[k + 'y'], .41 * math.sin(rad(abs(c.v(x)[k + 'p'])))), 3)) for x in ks]; c.f[k + 'y'] = piste(c.p[k + 'y'])
    return c.mains(borne=30, w=.1)   # prise douce : les mains tournent lentement sur la fusée
if __name__ == '__main__':
    import rendu, sys
    c = clip(); P = c.bilan(); rendu.planche([P[round(x * 60)] for x in (0, .12, .25, .38, .5, .62, .7, .75, .8, .84, .9, .97, 1.1, 1.3)], 'taille_imparable.png', px=130)
