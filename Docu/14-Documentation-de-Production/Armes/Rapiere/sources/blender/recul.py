# Ctrl en garde sans direction : retraite sautee de la rapiere (25/12). Le jeu recule le perso de 5 studs en 0,34 s ;
# le pied arriere part en premier vers l'arriere, le pied avant suit, reception jambes flechies, garde tenue
# (le clip n'ecrit pas le bras droit : la lame reste tenue par la garde en cours, pointe vers l'adversaire).
import rapiere_lib as R
import brise_garde as BG
def add(t, d): return tuple(a + b for a, b in zip(t, d))
def recul(axe='DROITE'):
    g = BG.G[axe]; gp = BG.pied(g['pR']); gl = BG.pied(g['pL'])
    def P(root=(0,)*6, waist=(0, 0, 0), neck=(0, 0, 0), pR=(0, 0, 0, 0), pL=(0, 0, 0, 0)):
        return dict(g, root=add(g['root'], root), waist=add(g['waist'], waist), neck=add(g['neck'], neck), pR=add(gp, pR), pL=add(gl, pL))
    cl = [
        (0, P()),
        (2, P(root=(-2, 0, 0, 0, -0.06, -0.02), waist=(-1, 0, 0))),                                   # charge sur la jambe avant
        (5, P(root=(-3, -2, 0, 0, 0.0, 0.03), waist=(-2, -1, 0), neck=(2, 1, 0), pL=(0, 0.26, 0, 0.13), pR=(0, -0.10, 0, 0.04))),  # pied arriere qui part
        (7, P(root=(-3, -2, 0, 0, -0.01, 0.03), waist=(-2, -1, 0), neck=(2, 1, 0), pL=(0, 0.14, 0, 0.07), pR=(0, -0.20, 0, 0.11))), # pied avant qui suit
        (9, P(root=(-2, -1, 0, 0, -0.06, 0.0), waist=(-1, 0, 0), pL=(0, 0, 0, 0), pR=(0, -0.06, 0, 0.04))),  # pied arriere pose
        (11, P(root=(-1, 0, 0, 0, -0.09, -0.01), pR=(0, 0, 0, 0))),                                        # reception : genoux qui amortissent
        (15, P()),
    ]
    out = []
    for f in range(16):
        q = BG.courbe(cl, f)
        q = BG.bras_garde(q, g); q = BG.main_gauche(q, g)
        out.append(R.pose(q))
    return out
