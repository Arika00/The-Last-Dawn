from p2 import *
import sys
def charniere(o,k=1.0,cotes='RL'):
    """même pose vue de l'extérieur ; le bras se tourne pour que le coude plie sur son axe (X), l'avant-bras garde son roulis"""
    o=dict(o); ch=R3(o['Root'])@o['Waist']
    for s in cotes:
        A=o[s+'S'].to_3x3().to_4x4(); F=A@o[s+'E']; H=F@o[s+'W']
        u=(-A.col[1].xyz).normalized(); f=(-F.col[1].xyz).normalized(); X=u.cross(f)
        X=X.normalized(); Y=-u; Z=X.cross(Y); A2=Matrix(((X.x,Y.x,Z.x,0),(X.y,Y.y,Z.y,0),(X.z,Y.z,Z.z,0),(0,0,0,1)))
        q=A.to_quaternion().slerp(A2.to_quaternion(),k); A3=q.to_matrix().to_4x4()
        T0=o[s+'S'].translation; o[s+'S']=T(*T0)@A3; o[s+'E']=A3.inverted()@F
        if s=='L':
            F2=A3@Rx(rad(deg(u.angle(f)))); o['LE']=A3.inverted()@(F.to_quaternion().slerp(F2.to_quaternion(),.5).to_matrix().to_4x4() if k<1 else F2)
    return o
def E3(m): e=m.to_3x3().to_euler('ZXY'); return tuple(round(deg(x)) for x in (e.x,e.y,e.z))
MT=dict(Waist=(-8,2,0),LS=(84,-55,62),RW=(-7,-67,-5),RE=(97,0,0),LW=(12,0,-6),LE=(18,0,0),RS=(-31,36,64))  # XYZ Roblox
AH=dict(RE=(78,0,0),RW=(-46,-25,-87),RS=(-19,-1,24))
def XYZ(t): return Rx(rad(t[0]))@Ry(rad(t[1]))@Rz(rad(t[2]))
def lerp(a,b,k): return T(*(a.translation.lerp(b.translation,k)))@a.to_quaternion().slerp(b.to_quaternion(),k).to_matrix().to_4x4()
if __name__=='__main__':
    base=pose(V2['E']); R={'swing':base,'charniere':charniere(base),'mi':charniere(base,.5)}
    for n,o in R.items():
        print(n,{j:E3(o[j]) for j in('RS','RE','RW','LS','LE','LW')})
        for nm,S in(('marcheTenue',MT),('hold',AH)):
            dep=dict(o); dep.update({j:XYZ(t) for j,t in S.items()})
            bilan('  depuis '+nm,[{j:(lerp(dep[j],o[j],k/18) if j!='GRIP' else o[j]) for j in o} for k in range(19)])
    planche([fkea(o) for o in R.values()],'v3.png',list(R),vues=('dos','trois','profil','face'),px=260)
