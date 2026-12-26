# Clip de la grande épée = pistes scalaires (temps en s, valeur). Le même calcul existe en Luau (Combat.GrandeEpeeCle) : Blender = jeu.
from ge_lib import *
def epee(psi, th, ro, pos): return T(*pos) @ Ry(rad(psi)) @ Rx(rad(th - 90)) @ Ry(rad(ro + 90))
def decompose(E):
    d = E.col[1].xyz.normalized(); th = deg(math.asin(d.y)); psi = deg(math.atan2(-d.x, -d.z))
    q = epee(psi, th, 0, (0, 0, 0)).inverted() @ R3(E); return psi, th, deg(math.atan2(q[0][2], q[0][0]))
def defaut(z):
    l, r = max(-z, 0), max(z, 0); g = garde(z); psi, th, ro = decompose(g['epee']); e = g['epee'].translation
    d = dict(bx=.04 * z, by=-.23 - .028 * abs(z), bz=0, ba=0, bb=0, bc=17 - 7 * l + 3 * r, ca=-7, cb=-2 * z, cc=12 + 9 * l - 26 * r, na=-3, nb=0, nc=-2 - 4 * z,
             psi=psi, th=th, ro=ro, px=e.x, py=e.y, pz=e.z, da=0, db=0, ga=0, gb=0, gy=0, gd=0, er=0, el=0)
    for k, i in (('r', 1), ('l', -1)): d.update({k + 'x': i * .59, k + 'y': 0, k + 'z': -.66 * i, k + 'p': 0, k + 'l': -7 if i == 1 else 34})
    return d
def glisse(v): return T(v['gd'], v['gy'], 0)      # main gauche déplacée le long de l'épée (demi-épée) et écartée d'elle
def pose_de(v):
    c, e = v['er'], v['el']
    return pose(dict(root=T(v['bx'], v['by'], v['bz']) @ rot(v['ba'], v['bb'], v['bc']), chest=rot(v['ca'], v['cb'], v['cc']), neck=rot(v['na'], v['nb'], v['nc']),
        epee=epee(v['psi'], v['th'], v['ro'], (v['px'], v['py'], v['pz'])), mD=main(MD, v['da'], v['db']), mG=glisse(v) @ main(MG, v['ga'], v['gb']),
        coudeR=(.74 + .5 * c, -1 + .35 * c, .45 - .75 * c), coudeL=(-.74 - .5 * e, -1 + .35 * e, .45 - .75 * e),
        pieds={K: dict(x=v[k + 'x'], y=v[k + 'y'], z=v[k + 'z'], pas=v[k + 'p'], lacet=v[k + 'l']) for K, k in (('R', 'r'), ('L', 'l'))}))
class Clip:
    def __init__(s, nom, dur, z0=0, z1=None, fps=60, **pistes):
        """pistes : nom=[(t, v), ...] ; None en valeur = valeur de la garde de départ (premier) ou d'arrivée (dernier)"""
        s.nom, s.dur, s.N, s.fps = nom, dur, int(round(dur * fps)) + 1, fps
        s.a, s.b = (defaut(z0) if not isinstance(z0, dict) else z0), (defaut(z0 if z1 is None else z1) if not isinstance(z1, dict) else z1); s.p = {}
        for k in s.a:
            c = pistes.get(k)
            if c is None: c = [(0, None), (dur, None)]
            c = [(t, (s.a[k] if i < len(c) / 2 else s.b[k]) if v is None else v) for i, (t, v) in enumerate(c)]
            s.p[k] = c
        s.f = {k: piste(c) for k, c in s.p.items()}
    def v(s, t): return {k: float(f(min(max(t, 0), s.dur))) for k, f in s.f.items()}
    def temps(s, i): return i * s.dur / (s.N - 1)
    def talon(s, pied='l', seuil=.02, ampl=.22, a=24):
        """talon arrière qui se lève quand le bassin passe devant"""
        ks = []
        for i in range(0, s.N, 4):
            t = s.temps(i); k = max(0, min(1, (-s.v(t)['bz'] - seuil) / ampl)); ks.append((t, a * k))
        s.p[pied + 'p'] = [(t, -x) for t, x in ks]; s.p[pied + 'y'] = [(t, .41 * math.sin(rad(x))) for t, x in ks]
        for k in 'py': s.f[pied + k] = piste(s.p[pied + k])
        return s
    def mains(s, borne=38, w=6e-3, rampe=11, pas=5):
        def fn(i):
            v = s.v(s.temps(i)); q = dict(v, da=0, db=0, ga=0, gb=0)
            c, e = q['er'], q['el']
            return dict(glisse=glisse(v), root=T(v['bx'], v['by'], v['bz']) @ rot(v['ba'], v['bb'], v['bc']), chest=rot(v['ca'], v['cb'], v['cc']), neck=rot(v['na'], v['nb'], v['nc']),
                epee=epee(v['psi'], v['th'], v['ro'], (v['px'], v['py'], v['pz'])), coudeR=(.74 + .5 * c, -1 + .35 * c, .45 - .75 * c), coudeL=(-.74 - .5 * e, -1 + .35 * e, .45 - .75 * e), pieds=garde(0)['pieds'])
        m = lisse_mains(fn, s.N, borne, w)
        for cle, n in (('mD', 'd'), ('mG', 'g')):
            for j, x in enumerate('ab'):
                idx = sorted(set(list(range(0, s.N, pas)) + [s.N - 1])); s.p[n + x] = [(s.temps(i), round(float(m[cle][i][j]), 1)) for i in idx]; s.f[n + x] = piste(s.p[n + x])
        return s
    def poses(s): return [pose_de(s.v(s.temps(i))) for i in range(s.N)]
    def bilan(s, pas=5):
        P = s.poses(); mx = dict(pD=0, pG=0); sol = 9; cont = {}; tx = {}
        for i, o in enumerate(P):
            r = mesure(o)
            for k in ('pD', 'pG'):
                if r[k] > mx[k]: mx[k] = r[k]; mx[k + 't'] = round(s.temps(i), 2)
            sol = min(sol, r['sol']); 
            for k, d in r['cont'].items():
                if d > cont.get(k, (0,))[0]: cont[k] = (d, round(s.temps(i), 2))
            for k, d in r['taux'].items(): tx[k] = max(tx.get(k, 0), d)
        # vitesse angulaire max par articulation et accélération (sauts)
        saut = 0
        for i in range(2, len(P)):
            for j in ('RS','RE','RW','LS','LE','LW','RH','RK','LH','LK'):
                w1 = deg(P[i-1][j].to_quaternion().rotation_difference(P[i][j].to_quaternion()).angle); w0 = deg(P[i-2][j].to_quaternion().rotation_difference(P[i-1][j].to_quaternion()).angle)
                w1, w0 = min(w1, 360-w1), min(w0, 360-w0)
                if abs(w1 - w0) > saut: saut = abs(w1 - w0); ou = (j, round(s.temps(i), 2))
        print(s.nom, {k: round(v, 2) for k, v in mx.items()}, 'sol %.2f' % sol, 'extension', {k: round(v, 2) for k, v in tx.items()}, 'contacts', cont, 'à-coup max %.0f°/image %s' % (saut, ou)); return P
    def luau(s, titre):
        def n(x): return ('%.3f' % x).rstrip('0').rstrip('.') if '.' in '%.3f' % x else '%.3f' % x
        L = []
        for k, c in s.p.items():
            c = [(t, v) for t, v in c]
            if all(abs(v - c[0][1]) < 1e-6 for _, v in c): L.append('%s={0,%s}' % (k, n(c[0][1]) if n(c[0][1]) != '-0' else '0')); continue
            L.append('%s={%s}' % (k, ','.join(n(t) + ',' + (n(v) if n(v) != '-0' else '0') for t, v in c)))
        return '-- %s\n-- Courbes faites dans Blender (%s.py) : temps en s, valeur. Ne pas modifier à la main.\nreturn {dur=%s,n=%d,\n%s\n}\n' % (titre, s.nom, n(s.dur), s.N, ',\n'.join(L))
