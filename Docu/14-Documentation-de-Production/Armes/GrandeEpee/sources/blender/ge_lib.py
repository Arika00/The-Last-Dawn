# Grande épée : bibliothèque de poses (Blender / bpy). Repère Roblox : x droite, y haut, -z avant ; sol y = -3 sous le HumanoidRootPart.
import bpy
# La garde et la prise à deux mains sont celles du jeu (GardeNordiqueR15) : un geste part de la garde et y revient exactement.
import math, numpy as np
from mathutils import Matrix, Vector, Quaternion
from scipy.interpolate import PchipInterpolator
rad, deg = math.radians, math.degrees
def T(x, y, z): return Matrix.Translation((x, y, z))
def Rx(a): return Matrix.Rotation(a, 4, 'X')
def Ry(a): return Matrix.Rotation(a, 4, 'Y')
def Rz(a): return Matrix.Rotation(a, 4, 'Z')
def rot(x, y, z): return Ry(rad(z)) @ Rz(-rad(y)) @ Rx(rad(x))          # même convention que le module du jeu
def R3(M): return M.to_3x3().to_4x4()
def cf(*v):
    m = Matrix.Identity(4)
    for r in range(3):
        for c in range(3): m[r][c] = v[3 + 3 * r + c]
        m[r][3] = v[r]
    q = m.to_quaternion(); q.normalize(); o = q.to_matrix().to_4x4(); o.translation = Vector(v[:3]); return o
PRISE = cf(0, 0, 0.1500008, -0.9598151, 0, 0.2806335, -0.2806334, 0, -0.959815, 0, -0.9999999, 0)
PIVOT = T(.28, .32, -1.23)
MAINS = dict(R=PIVOT.inverted() @ cf(0.2081178,0.4667586,-1.4815859,0.6567909,0.7149927,0.2396053,-0.5544522,0.673255,-0.4891933,-0.5110853,0.1884482,0.8386173),
             L=PIVOT.inverted() @ cf(0.327921,0.2221611,-1.0622774,0.6448964,-0.7257398,0.2396048,0.7258816,0.4835139,-0.4891937,0.239175,0.4894041,0.8386173))
EPEE_H = MAINS['R'] @ PRISE              # épée dans le repère de la poignée
MG = EPEE_H.inverted() @ MAINS['L']; MD = EPEE_H.inverted() @ MAINS['R']     # mains dans le repère de l'épée
def garde(z=0):
    l, r = max(-z, 0), max(z, 0)
    root = T(.04 * z, -.23 - .028 * abs(z), 0) @ rot(0, 0, 17 - 7 * l + 3 * r)
    chest = rot(-7, -2 * z, 12 + 9 * l - 26 * r); neck = rot(-3, 0, -2 - 4 * z)
    hilt = T(.28 - .74 * l + .32 * r, .32 + .22 * abs(z), -1.23 + .20 * abs(z)) @ rot(16 * abs(z), -7 * z, 26 * l - 48 * r)
    pieds = {k: dict(x=i * .59, z=-.66 * i, y=0, pas=0, lacet=(-7 if i == 1 else 34)) for k, i in (('R', 1), ('L', -1))}
    return dict(root=root, chest=chest, neck=neck, epee=hilt @ EPEE_H, pieds=pieds)
def orient(v):
    u = v.normalized(); ax = Vector((-u.z, 0, u.x))
    return Matrix.Identity(4) if ax.length < 1e-6 else Matrix.Rotation(math.acos(max(-1, min(1, -u.y))), 4, ax.normalized())
def chaine(base, but, hint, rotation, la, lb):
    """deux os (base -> but), coude vers hint ; renvoie les 3 rotations locales + taux d'extension"""
    v = but - base.translation; D = v.length; taux = D / (la + lb)
    if D > (la + lb) * .9995: v = v * ((la + lb) * .9995 / D)
    u = v.normalized(); pole = (hint - u * hint.dot(u)).normalized()
    x = (la * la - lb * lb + v.dot(v)) / (2 * v.length)
    e = u * x + pole * math.sqrt(max(0, la * la - x * x))
    # base des os : l'axe X suit la charnière (coude / genou en flexion pure)
    A, B = os_(e, v - e, hint), None
    B = os_(v - e, None, None, A, e, v)
    return R3(base).inverted() @ A, A.inverted() @ B, B.inverted() @ R3(rotation), taux
def os_(seg, suivant, hint, ref=None, e=None, v=None):
    return orient(seg)
def pose(p):
    """p : root, chest (monde), neck (monde), epee (monde), mD / mG : mains dans le repère de l'épée, coudes, pieds"""
    o = {}; root = p['root']; o['Root'] = root; o['Waist'] = R3(root).inverted() @ p['chest']; o['Neck'] = p['chest'].inverted() @ p['neck']
    o['taux'] = {}
    HR = p['epee'] @ p.get('mD', MD); HL = p['epee'] @ p.get('mG', MG) if p.get('HL') is None else p['HL']
    buste = T(*root.translation) @ p['chest']
    for s, i, H in (('R', 1, HR), ('L', -1, HL)):
        sh = buste @ T(.8125 * i, 1.3125, 0)
        h = Vector(p.get('coude' + s, (.74 * i, -1, .45)))
        o[s + 'S'], o[s + 'E'], o[s + 'W'], o['taux'][s] = chaine(sh, (H @ T(0, .1875, 0)).translation, h, H, .9375, 1)
    for s, i in (('R', 1), ('L', -1)):
        f = p['pieds'][s]; hip = root @ T(.3125 * i, -.375, 0)
        R = rot(f.get('pas', 0), 0, f['lacet'])
        lat = f.get('genou', .48)
        o[s + 'H'], o[s + 'K'], o[s + 'A'], o['taux'][s + 'j'] = chaine(hip, Vector((f['x'], -2.625 + f.get('y', 0), f['z'])), Vector((i * lat, 0, -1)), R, 1.125, 1.125)
    o['SwordOffset'] = HR.inverted() @ p['epee'] @ PRISE.inverted()
    return o
def fk(o):
    """positions monde de toutes les pièces (dont l'épée)"""
    P = {}; LT = o['Root'] @ T(0, -.1875, 0); UT = LT @ T(0, .1875, 0) @ o['Waist'] @ T(0, .75, 0)
    P['LT'], P['UT'] = LT, UT; P['Head'] = UT @ T(0, .8, 0) @ o['Neck'] @ T(0, .375, 0)
    for s, i in (('R', 1), ('L', -1)):
        ua = UT @ T(.8125 * i, .5625, 0) @ o[s + 'S'] @ T(0, -.375, 0); fa = ua @ T(0, -.5625, 0) @ o[s + 'E'] @ T(0, -.5, 0)
        P[s + 'UA'], P[s + 'LA'], P[s + 'H'] = ua, fa, fa @ T(0, -.5, 0) @ o[s + 'W'] @ T(0, -.1875, 0)
        ul = LT @ T(.3125 * i, -.1875, 0) @ o[s + 'H'] @ T(0, -.5625, 0); lo = ul @ T(0, -.5625, 0) @ o[s + 'K'] @ T(0, -.5625, 0)
        P[s + 'UL'], P[s + 'LL'], P[s + 'F'] = ul, lo, lo @ T(0, -.5625, 0) @ o[s + 'A'] @ T(0, -.1875, -.125)
    P['epee'] = P['RH'] @ o['SwordOffset'] @ PRISE
    return P
BOX = dict(LT=(1.25, .375, .625), UT=(1.25, 1.5, .625), Head=(.75, .75, .75), RUA=(.375, 1.125, .5), LUA=(.375, 1.125, .5), RLA=(.375, 1.0, .5), LLA=(.375, 1.0, .5),
           RH=(.375, .375, .5), LH=(.375, .375, .5), RUL=(.6, 1.125, .6), LUL=(.6, 1.125, .6), RLL=(.55, 1.125, .55), LLL=(.55, 1.125, .55), RF=(.6, .375, .85), LF=(.6, .375, .85))
def dedans(M, box, p):
    q = M.inverted() @ p; return min(box[k] / 2 - abs(q[k]) for k in range(3))
def ang(A, B): return deg(math.acos(max(-1, min(1, A.col[1].xyz.normalized().dot(B.col[1].xyz.normalized())))))
def mesure(o):
    P = fk(o); r = dict(pD=ang(P['RH'], P['RLA']), pG=ang(P['LH'], P['LLA']), cont={})
    pts = [P['epee'] @ Vector((0, y, dx)) for y in np.linspace(.7, 4.35, 26) for dx in (-.13, 0, .13)]
    r['sol'] = min(p.y for p in pts) + 3
    for k in ('Head', 'UT', 'LT', 'RUL', 'LUL', 'RLL', 'LLL', 'LUA', 'RUA', 'LLA', 'RLA'):
        d = max(dedans(P[k], BOX[k], p) for p in pts)
        if d > .02: r['cont']['lame/' + k] = round(d, 2)
    for s in 'RL':
        c = [P[s + 'LA'] @ Vector((a * .15, b * .5, c * .2)) for a in (-1, 1) for b in (-1, 0, 1) for c in (-1, 1)]
        for k in ('Head', 'UT', 'LT'):
            d = max(dedans(P[k], BOX[k], p) for p in c)
            if d > .06: r['cont'][s + 'avantbras/' + k] = round(d, 2)
    r['taux'] = o['taux']; return r
# --- clip : pistes scalaires (temps, valeur) interpolées sans dépassement
def piste(cles):
    t, v = zip(*cles); return PchipInterpolator(t, v, extrapolate=True) if len(t) > 1 else (lambda x: v[0])
def lisse_mains(poses_fn, N, borne=38, w=6e-3):
    """choisit, image par image, la place des mains autour de la fusée (roulis + bascule) qui plie le moins les poignets, avec continuité"""
    from scipy.ndimage import gaussian_filter1d
    res = {}
    for s in 'DG':
        base = MD if s == 'D' else MG; k = 'm' + s; ps = 'pD' if s == 'D' else 'pG'
        grille = [(a, b) for a in range(-80, 81, 8) for b in range(-borne, borne + 1, 8)]
        cout = np.zeros((N, len(grille)))
        for f in range(N):
            p = poses_fn(f)
            for g, (a, b) in enumerate(grille):
                q = dict(p); q[k] = (p.get('glisse') if s == 'G' and p.get('glisse') else Matrix.Identity(4)) @ main(base, a, b); o = pose(q); P = fk(o); c = 'R' if s == 'D' else 'L'
                an = ang(P[c + 'H'], P[c + 'LA']); cout[f, g] = max(0, an - 25) ** 2 / 400 + (a * a + b * b) * 2e-5
        G = np.array(grille, float); D = ((G[:, None] - G[None]) ** 2).sum(-1) * w
        i0 = grille.index((min(range(-80, 81, 8), key=abs), min(range(-borne, borne + 1, 8), key=abs)))
        inf = 1e9; V = np.full(len(grille), inf); V[i0] = 0; back = []
        for f in range(1, N):
            M = V[None] + D; j = M.argmin(1); back.append(j); V = M[np.arange(len(grille)), j] + cout[f]
        i = i0; ch = [i]
        for j in back[::-1]: i = j[i]; ch.append(i)
        c = G[ch[::-1]]; c = gaussian_filter1d(c, 1.6, axis=0, mode='nearest'); u = np.minimum(np.arange(N), np.arange(N)[::-1]) / 11; u = np.clip(u, 0, 1); c *= (u * u * (3 - 2 * u))[:, None]
        res[k] = c
    return res
def main(base, roulis, bascule):
    """roulis : la main tourne autour de la fusée ; bascule : la fusée s'incline dans la paume"""
    c = base.translation; return Ry(rad(roulis)) @ T(*c) @ Matrix.Rotation(rad(bascule), 4, (R3(base) @ Vector((1, 0, 0))).normalized()) @ T(*(-c)) @ base
