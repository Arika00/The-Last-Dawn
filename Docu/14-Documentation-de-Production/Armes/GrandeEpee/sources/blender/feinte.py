# A : FEINTE. Le coup part, l'épée est retenue net (rappel des mains vers la poitrine, bassin qui recule et s'assoit), un petit rebond, puis la
# garde de l'axe tenu : prêt à repartir ailleurs. Une version par axe d'arrivée. La 1re image est remplacée en jeu par la vraie pose du coup.
from ge_clip import *
_ = None
D = .42
def clip(nom, z):
    a = defaut(z); s = 1 if z > 0 else (-1 if z < 0 else 0)
    dep = dict(a, py=a['py'] + .75, pz=a['pz'] + .15, px=a['px'] + .12 * s, th=a['th'] + 42, bz=.10, ca=a['ca'] + 6, by=a['by'] + .05)
    if z == 0:   # la vraie pose du coup haut au moment où on l'annule (en jeu, la 1re image est toujours la pose réelle)
        import taille_haut; dep = taille_haut.clip().v(.33)
    def k(n, r, rb): return [(0, _), (.13, a[n] + r), (.24, a[n] + rb), (D, _)]
    return Clip('feinte', D, dep, a, th=k('th', 26, -5), py=k('py', .16, -.05), pz=k('pz', .16, -.04), px=k('px', .03 * s, 0), by=k('by', -.13, -.02), bz=k('bz', .17, -.02),
        ca=k('ca', 5, -1.5), bc=k('bc', 5, -1), cc=k('cc', 6, -1), na=k('na', -3, 1)).mains(rampe=6)
if __name__ == '__main__':
    import rendu
    R = []
    for n, z in (('FeinteHaut', 0), ('FeinteDroite', 1), ('FeinteGauche', -1)):
        c = clip(n, z); P = c.bilan(); R += [P[i] for i in (0, 8, 15, 25)]; open(n + '.lua', 'w').write(c.luau('(Combat.GrandeEpeeCle.%s) A : feinte' % n))
    rendu.planche(R, 'feinte.png', px=125)
