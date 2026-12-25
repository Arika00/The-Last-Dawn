
# Rapiere : poses FK (repere Roblox : x droite, y haut, z arriere ; sol y = -3). Base : libs de l'epee d'armes et des haches v2.
import sys, math, bpy
for p in (r"D:\1- ROBLOX PROJECT\Perso\Anim_Epee", r"D:\1- ROBLOX PROJECT\Perso\Anim_Haches\v2_tenue_marche"):
    if p not in sys.path: sys.path.insert(0, p)
from mathutils import Matrix, Vector, Quaternion
from degaine_lib import T, Rx, Ry, Rz, eul, yxz, rad, rot, RSJ, LSJ, fk, ik, GRIP
from gardes_lib import legik, handle
from tenue_marche import BOX, prof, coins, C
TAU = 2 * math.pi
# fourreau a la hanche gauche (repere LowerTorso) : embouchure, axe vers la pointe = y local (bas, arriere, un peu dehors)
FOUR_POS, FOUR_INCL, FOUR_ECART, FOUR_ROULIS = (-0.8, 0.0, -0.45), 72, 8, 90   # 21/12 : plus incliné, plus en avant (ne fait plus « canne » de dos)
def four_local(pos=FOUR_POS, incl=FOUR_INCL, ecart=FOUR_ECART, roll=FOUR_ROULIS):
    # roulis 90 : la largeur du fourreau et de la garde reste parallele a la hanche
    return T(*pos) @ Rz(rad(-ecart)) @ Rx(rad(180 - incl)) @ Ry(rad(roll))
EMBOUCHURE = 0.40          # la garde s'arrete a 0,40 stud de l'origine de la poignee : arme rangee = origine 0,40 avant l'embouchure
Gi = GRIP.inverted()

def assemble(Root, W, Ne, bras, jambes):
    LT = Root @ T(0, -.1875, 0); UT = LT @ T(0, .1875, 0) @ W @ T(0, .75, 0)
    P = dict(LT=LT, UT=UT, Head=UT @ T(0, .8, 0) @ Ne @ T(0, .375, 0))
    for n, J, a in (('R', RSJ, 'RS RE RW'), ('L', LSJ, 'LS LE LW')):
        u, f, h = fk(J, *[bras[k] for k in a.split()])
        P[n + 'UA'], P[n + 'LA'], P['main' + n] = UT @ u, UT @ f, UT @ h
    for n, x in (('R', .3125), ('L', -.3125)):
        ul = LT @ T(x, -.1875, 0) @ jambes[n + 'H'] @ T(0, -.5625, 0)
        lo = ul @ T(0, -.5625, 0) @ jambes[n + 'K'] @ T(0, -.5625, 0)
        P[n + 'UL'], P[n + 'LL'], P[n + 'F'] = ul, lo, lo @ T(0, -.5625, 0) @ jambes[n + 'A'] @ T(0, -.1875, -.125)
    P['lame'] = P['mainR'] @ GRIP
    P['fourreau'] = LT @ four_local()
    o = dict(Root=Root, Waist=W, Neck=Ne, **bras, **jambes); o['P'] = P
    return o

PRONATION = 0.65   # part de la torsion du poignet portee par l'avant-bras (pronation / supination)
def torsion_y(M):
    q = M.to_quaternion()
    if q.w < 0: q.negate()
    return 2 * math.atan2(q.y, q.w)          # torsion autour de l'axe de la main (swing-twist), continue
def flexion_poignet(M):
    a = torsion_y(M); sw = M.to_3x3() @ Matrix.Rotation(-a, 3, 'Y')
    return math.degrees(sw.to_quaternion().angle)
def repartir(E, Wr, k=PRONATION, info=None, cle=None):
    a = ((torsion_y(Wr) + math.pi) % (2 * math.pi) - math.pi) * k
    flex = math.degrees(math.acos(max(-1, min(1, E.to_3x3()[1][1])))) if True else 0
    W2 = Ry(-a) @ Wr
    if info is not None: info[cle] = dict(flexion=round(flex), pronation=round(math.degrees(a)), poignet=round(flexion_poignet(W2)), torsion=round(math.degrees(torsion_y(W2))))
    return E @ Ry(a), W2
def pole_swivel(J, cible, phi):
    """pole du coude par angle de pivot autour de l'axe epaule -> main (0 = coude vers le bas), repere UpperTorso"""
    sh = J.translation; w = (cible @ T(0, .1875, 0)).translation; dn = (w - sh).normalized()
    b = Vector((0, -1, 0)); b = (b - dn * b.dot(dn))
    if b.length < 1e-4: b = Vector((1, 0, 0)) - dn * dn.x
    b.normalize()
    return sh + (Matrix.Rotation(rad(phi), 3, dn) @ b) * 2
def pose(q):
    """q : root(rx,ry,rz,px,py,pz) waist neck ; bras R en IK (main : position p, lame d, tranche e, coude polR ; ou matrice H de la poignee)
    ou FK (RS RE RW) ; bras L en IK (hL dL eL polL ; ou matrice HLm de la main) ou FK (LS LE LW) ; pieds pR/pL = (x, z, lacet[, levee]).
    four : matrice locale du fourreau (repere LowerTorso) ; rangee : arme au fourreau."""
    r = q['root']; Root = T(*r[3:6]) @ eul(*r[:3])
    W = eul(*q['waist']); Ne = eul(*q['neck'])
    LT = Root @ T(0, -.1875, 0); UT = LT @ T(0, .1875, 0) @ W @ T(0, .75, 0)
    F = LT @ q.get('four', four_local())
    reach = [0, 0]; info = {}
    if 'H' in q or 'p' in q:
        H = q['H'] if 'H' in q else handle(Vector(q['p']), Vector(q['d']), Vector(q['e']))
        # prise : la poignee peut tourner dans le poing (rapiere : lame dans l'axe de l'avant-bras pour l'estoc)
        g = GRIP @ eul(*q['prise']) if q.get('prise') else GRIP
        cib = UT.inverted() @ H @ g.inverted(); pol = q['polR']
        pol = pole_swivel(RSJ, cib, pol) if isinstance(pol, (int, float)) else Vector(pol)
        S, E, Wr, reach[0] = ik(RSJ, cib, pol)
        E, Wr = repartir(E, Wr, info=info, cle='R')
    else:
        S, E, Wr = eul(*q['RS']), eul(q['RE']), eul(*q['RW'])
    if 'HLm' in q or 'hL' in q:
        HL = q['HLm'] if 'HLm' in q else handle(Vector(q['hL']), Vector(q['dL']), Vector(q['eL']))
        cib = UT.inverted() @ HL; pol = q['polL']
        pol = pole_swivel(LSJ, cib, pol) if isinstance(pol, (int, float)) else Vector(pol)
        LS_, LE_, LW_, reach[1] = ik(LSJ, cib, pol)
        LE_, LW_ = repartir(LE_, LW_, info=info, cle='L')
    else:
        LS_, LE_, LW_ = eul(*q['LS']), eul(q['LE']), eul(*q['LW'])
    bras = dict(RS=S, RE=E, RW=Wr, LS=LS_, LE=LE_, LW=LW_)
    j = {}
    for n, x in (('R', .3125), ('L', -.3125)):
        f = q['p' + n]
        j[n + 'H'], j[n + 'K'], j[n + 'A'] = legik(LT, x, Vector((f[0], -2.625 + (f[3] if len(f) > 3 else 0), f[1])), rad(f[2]))
    o = assemble(Root, W, Ne, bras, j)
    if q.get('prise'): o['P']['lame'] = o['P']['mainR'] @ GRIP @ eul(*q['prise'])
    o['P']['fourreau'] = F
    if q.get('rangee'): o['P']['lame'] = F @ T(0, -EMBOUCHURE, 0)
    o['reach'] = reach; o['bras'] = info
    return o

def pts_rapiere():
    me = bpy.data.objects['Rapiere'].data
    return [v.co.copy() for v in me.vertices] + [Vector((0, y / 10, 0)) for y in range(-5, 33)]

def controle(liste, ignore=()):
    PR = pts_rapiere(); pire = {}; sol = 9; poi = {'R': 0, 'L': 0}; coude = {'R': 0, 'L': 0}
    for o in liste:
        P = o['P']; inv = {k: P[k].inverted() for k in BOX}
        for n in 'RL':
            H = P['main' + n]
            b = o.get('bras', {}).get(n)
            poi[n] = max(poi[n], b['poignet'] if b else min(360 - math.degrees(P[n + 'LA'].to_quaternion().rotation_difference(H.to_quaternion()).angle), math.degrees(P[n + 'LA'].to_quaternion().rotation_difference(H.to_quaternion()).angle)))
            coude[n] = max(coude[n], o.get('bras', {}).get(n, {}).get('flexion', 0))
            for seg, M, hh in (('avantbras', P[n + 'LA'], BOX['RLA']), ('main', H, (.1875,) * 3)):
                for k in ('LT', 'UT', 'Head', 'RUL', 'LUL'):
                    d = max(prof(inv[k], BOX[k], M @ p) for p in coins(hh)); kk = seg + n + '/' + k; pire[kk] = max(pire.get(kk, -9), d)
        ps = [P['lame'] @ p for p in PR]; sol = min(sol, min(p.y for p in ps) + 3)
        for k, h in BOX.items():
            if k == 'RLA': continue
            d = max(prof(inv[k], h, p) for p in ps); kk = 'rapiere/' + k; pire[kk] = max(pire.get(kk, -9), d)
        FS = [P['fourreau'] @ Vector((sx * .06, y / 10, sz * .035)) for y in range(0, 30) for sx in (-1, 1) for sz in (-1, 1)]
        for k, h in BOX.items():
            d = max(prof(inv[k], h, p) for p in FS); kk = 'fourreau/' + k; pire[kk] = max(pire.get(kk, -9), d)
        sol = min(sol, min(p.y for p in FS) + 3 + 10)   # +10 : marque le fourreau (sol_fourreau = sol - 10)
    out0 = None
    out = {k: round(v, 3) for k, v in pire.items() if v > -.03 and k not in ignore}
    return dict(contacts=out, sol_lame=round(sol, 2), poignet={k: round(v) for k, v in poi.items()}, coude={k: round(v) for k, v in coude.items()})

OB = dict(LT='LT', UT='UT', Head='Head', RUA='RUA', RLA='RLA', mainR='RH', LUA='LUA', LLA='LLA', mainL='LH', RUL='RUL', RLL='RLL', LUL='LUL', LLL='LLL', RF='RF', LF='LF', lame='Rapiere', fourreau='Fourreau_Rapiere')
def bake(liste, extra=None):
    sc = bpy.context.scene; sc.frame_start, sc.frame_end = 0, max(0, len(liste) - 1); sc.render.fps = 30
    def key(o, M, f):
        o.rotation_mode = 'QUATERNION'; l, r, _ = M.decompose()
        if f and r.dot(o.rotation_quaternion) < 0: r = -r
        o.location = l; o.rotation_quaternion = r; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
    for n in OB.values(): bpy.data.objects[n].animation_data_clear()
    for f, o in enumerate(liste):
        for k, n in OB.items(): key(bpy.data.objects[n], C @ o['P'][k], f)
        if extra: extra(f, o)
    sc.frame_set(0)
