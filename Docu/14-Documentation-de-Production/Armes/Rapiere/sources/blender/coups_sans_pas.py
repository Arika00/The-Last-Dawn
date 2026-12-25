# 25/12 : coups de la rapiere SANS pas : les pieds restent ceux de la garde (jambes flechies, posture arquee),
# le bassin descend et tourne mais n'avance que jusqu'a ce que les jambes plantees permettent (l'elan du jeu fait le reste).
# La main (et la main gauche) suivent le bassin : le bras garde exactement le geste d'origine.
import types
import rapiere_lib as R0
def enveloppe(base, zmin=-0.18):
    def pose(q):
        q = dict(q); r = list(q['root']); dz = 0.0
        if r[5] < zmin: dz = zmin - r[5]; r[5] = zmin
        q['root'] = tuple(r)
        if 'p' in q: q['p'] = (q['p'][0], q['p'][1], q['p'][2] + dz)
        if 'hL' in q: q['hL'] = (q['hL'][0], q['hL'][1], q['hL'][2] + dz)
        q['pR'] = tuple(base['pR'][:3]); q['pL'] = tuple(base['pL'][:3])
        o = R0.pose(q); o['_prise'] = tuple(q.get('prise') or (0, 0, 0)); return o
    m = types.SimpleNamespace(**{k: getattr(R0, k) for k in dir(R0) if not k.startswith('__')}); m.pose = pose
    return m
def clips(zmin=-0.18):
    import estoc_droite as ED, estoc_gauche as EG, estoc_haut as EH
    out = {}
    for nm, mod, args in (("DROITE", ED, (ED.ARME,)), ("GAUCHE", EG, ()), ("HAUT", EH, ())):
        base = getattr(mod, {'DROITE': 'GD', 'GAUCHE': 'GG', 'HAUT': 'GH'}[nm])
        old = mod.R; mod.R = enveloppe(base, zmin)
        try: out[nm] = mod.clip(*args)
        finally: mod.R = old
    return out
