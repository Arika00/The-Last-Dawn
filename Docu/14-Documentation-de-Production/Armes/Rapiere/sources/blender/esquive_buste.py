# A : esquive de buste et contre-pointe (inquartata) (25/12)
# - esquiveBuste (0,23 s) : le buste sort de la ligne (le bassin glisse a droite et tourne, le buste se penche, la tete
#   s'efface, le corps glisse a gauche : le jeu fait un pas de cote arriere gauche), pieds qui se replacent pendant le pas de cote du jeu ; la pointe reste tenue (bras de la garde).
# - contrePointe : coup leger (temps du coup leger) : depuis le buste efface, estoc droit SANS pas (coups_sans_pas)
#   porte avec le buste encore hors de la ligne, puis retour en garde.
import math, types
import rapiere_lib as R0, clips as CL, brise_garde as BG
import coups_sans_pas as CS, estoc_droite as ED
def add(t, d): return tuple(a + b for a, b in zip(t, d))
OFF = dict(root=(-2, 14, 7, -0.18, -0.08, 0.06), waist=(-3, -6, 5), neck=(3, -10, 5))   # cherche : aucun contact, poignet <= 58
def _off(q, k):
    q = dict(q)
    for nm in ('root', 'waist', 'neck'):
        q[nm] = add(q[nm], tuple(x * k for x in OFF[nm]))
    return q
def esquive(axe='DROITE'):
    g = BG.G[axe]; gp = BG.pied(g['pR']); gl = BG.pied(g['pL'])
    out = []
    for f in range(8):
        u = f / 7; k = 1 - (1 - u) ** 2.2
        q = _off(dict(g, pR=gp, pL=gl), k)
        # pieds qui se replacent pendant le glissement du jeu (pied arriere d'abord)
        q['pL'] = add(gl, (0.05 * math.sin(math.pi * min(1, u * 1.6)), 0, 0, 0.10 * math.sin(math.pi * min(1, u * 1.6))))
        q['pR'] = add(gp, (0.04 * math.sin(math.pi * max(0, u * 1.6 - 0.6)), 0, 0, 0.08 * math.sin(math.pi * max(0, min(1, u * 1.6 - 0.6)))))
        q = BG.bras_garde(q, g); q = BG.main_gauche(q, g)
        out.append(R0.pose(q))
    return out
def contre_pointe():
    base = ED.GD; N = ED.N
    frame = [0]
    def pose(q):
        f = frame[0]; frame[0] += 1
        # buste efface au depart, tenu jusqu'a la frappe, qui revient pendant le retour
        if f <= 16: k = 1.0 - 0.35 * (f / 16)
        else: k = 0.65 * max(0, 1 - (f - 16) / (N - 1 - 16)); k = k * k * (3 - 2 * k) if k < 1 else k
        q = _off(q, k)
        return CS.enveloppe(base, -0.18).pose(q)
    m = types.SimpleNamespace(**{k: getattr(R0, k) for k in dir(R0) if not k.startswith('__')}); m.pose = pose
    old = ED.R; ED.R = m
    try: c = ED.clip(ED.ARME)
    finally: ED.R = old
    return c
