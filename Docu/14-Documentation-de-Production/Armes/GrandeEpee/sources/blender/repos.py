# Repos, arme en main : grande épée sur l'épaule droite (référence Warmonger). Poids sur la jambe arrière gauche, pied droit ouvert devant,
# genoux souples, bras gauche relâché et légèrement plié.
from ge_clip import *
def eul(x, y=0, z=0): return Ry(rad(y)) @ Rx(rad(x)) @ Rz(rad(z))
def yxz(M):
    x = math.asin(max(-1, min(1, -M[1][2]))); y = math.atan2(M[0][2], M[2][2]); z = math.atan2(M[1][0], M[1][1]); return [round(deg(v), 1) + 0 for v in (x, y, z)]
ROOT = (-1, 9, -1.5, -.05, -.075, .02)   # rx ry rz px py pz
def pose_repos():
    o = {}; root = T(*ROOT[3:]) @ eul(*ROOT[:3]); o['Root'] = root
    o['Waist'] = eul(1, -11, 2.5); o['Neck'] = eul(0, 3.2, -1)
    o['RS'], o['RE'], o['RW'] = eul(-40.5, 24.8, 27.8), eul(44.4, 180, 180), eul(41, 1.1, 48.7)
    o['LS'], o['LE'], o['LW'] = eul(13, 14, -9), eul(41), eul(13, 0, 8)
    for s, i, x, z, l in (('R', 1, .50, -.36, -20), ('L', -1, -.44, .24, 20)):
        o[s + 'H'], o[s + 'K'], o[s + 'A'], tx = chaine(root @ T(.3125 * i, -.375, 0), Vector((x, -2.625, z)), Vector((i * .3, 0, -1)), eul(0, l, 0), 1.125, 1.125); print(s, round(tx, 3))
    # charnière du genou pure : la vrille passe dans la hanche
    for s in 'RL':
        U = R3(root) @ o[s + 'H']; B = U @ o[s + 'K']; F = B @ o[s + 'A']; u, b = U.col[1].xyz, B.col[1].xyz
        x = (-u).cross(-b); x = x.normalized() if x.length > .03 else F.col[0].xyz
        if x.dot(F.col[0].xyz) < 0: x = -x
        def fr(up):
            d = (x - up * x.dot(up)).normalized(); z = d.cross(up); return Matrix(((d.x, up.x, z.x, 0), (d.y, up.y, z.y, 0), (d.z, up.z, z.z, 0), (0, 0, 0, 1)))
        U2, B2 = fr(u.normalized()), fr(b.normalized()); o[s + 'H'] = R3(root).inverted() @ U2; o[s + 'K'] = U2.inverted() @ B2; o[s + 'A'] = B2.inverted() @ F
    o['SwordOffset'] = Rx(rad(-90)).normalized() @ PRISE.inverted() if 0 else (T(0, -.2, 0) @ Rx(rad(-90))) @ PRISE.inverted()
    return o
if __name__ == '__main__':
    import rendu
    o = pose_repos(); print(mesure(dict(o, taux={}))); rendu.planche([o], 'repos.png', px=230)
    print('Root={%s},' % ','.join(map(str, ROOT)), ',\n'.join('%s={%s}' % (j, ','.join(map(str, yxz(o[j])))) for j in ('Waist','Neck','RS','RE','RW','LS','LE','LW','RH','RK','RA','LH','LK','LA')))
