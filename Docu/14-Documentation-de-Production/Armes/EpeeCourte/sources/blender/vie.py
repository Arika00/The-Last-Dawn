from p6 import *
import numpy as np
from mathutils import Quaternion
U=V6['1']; DUR=9.6; H=6; ro=U['ro']
def poseU(u):
    s=lambda k,d:math.sin(2*math.pi*(k*u-d)); v=dict(U)
    bosse=math.exp(-((u-.64)/.045)**2)                    # resserre la prise, une fois par boucle
    v['bx']+=.055*s(1,0); v['bz']+=.040*s(1,.18); v['by']+=.020*s(2,0)-.012*(1-math.cos(2*math.pi*u*2))/2
    v['bc']+=1.6*s(1,.05); v['bb']+=.7*s(1,0); v['ba']+=.6*s(2,.05)
    v['ca']+=2.1*s(2,.03); v['cb']+=1.0*s(1,.55); v['cc']+=2.2*s(1,.10); v['na']-=1.4*s(2,.10); v['nc']+=2.2*s(1,.62)+.8*s(3,.2)
    v['px']+=.055*s(1,.03); v['pz']+=.045*s(1,.2)+.02*s(2,.2); v['py']+=.040*s(2,.10)+.035*bosse
    v['th']+=2.4*s(2,.22)+1.2*s(1,.4)+4.0*bosse; v['psi']+=1.8*s(1,.30)+.8*s(3,.1)
    x,y,z=-.20+.055*s(1,.05)+.02*s(3,.4),.42+.045*s(2,.14)+.03*bosse,-1.62+.05*s(1,.25)+.025*s(2,.3)
    v['ro']=ro; w=monde({k:q for k,q in v.items()},x,y,z); w['ro']=ro; o=fin(w,(-6+3*s(2,.2)-5*bosse,0,4)); return o
N=96; P=[poseU(i/N) for i in range(N)]
# harmoniques : chaque articulation = pose moyenne * petite rotation (vecteur) ; bassin : position aussi
def rv(q):
    q=q if q.w>=0 else -q; a=2*math.acos(min(1,q.w)); s=math.sqrt(max(1e-12,1-q.w*q.w)); return np.array([q.x,q.y,q.z])*(a/s if s>1e-5 else 2)
t=np.arange(N)/N; A=np.column_stack([np.ones(N)]+[f(2*np.pi*k*t) for k in range(1,H+1) for f in(np.sin,np.cos)])
R0={};CO={};err=0;REC=[dict() for _ in range(N)]
for j in JN:
    q0=P[0][j].to_quaternion(); 
    for it in range(3):
        W=np.array([rv(q0.inverted()@o[j].to_quaternion()) for o in P]); m=W.mean(0); a=np.linalg.norm(m); 
        if a>1e-7: q0=q0@Quaternion(m/a,a)
    W=np.array([rv(q0.inverted()@o[j].to_quaternion()) for o in P]); c=np.linalg.lstsq(A,W,rcond=None)[0]; c[0]=0
    R0[j]=q0; CO[j]=np.round(np.degrees(c),2); F=A@np.radians(CO[j]); err=max(err,np.degrees(np.abs(F-W)).max())
    for i in range(N):
        a=np.linalg.norm(F[i]); REC[i][j]=(q0@Quaternion(F[i]/a,a) if a>1e-9 else q0).to_matrix().to_4x4()
X=np.array([list(o['Root'].translation) for o in P]); cx=np.linalg.lstsq(A,X,rcond=None)[0]; cx=np.round(cx,4); XF=A@cx
for i in range(N): REC[i]['Root']=T(*XF[i])@REC[i]['Root']; REC[i]['GRIP']=GRIP
print('ecart max du calcul (deg)',round(err,2),'pos',np.abs(XF-X).max()); bilan('boucle',REC+[REC[0]],dt=DUR/N)
# pieds : glissement dans la boucle
FK=[fkea(o) for o in REC]
for k in('RF','LF'): M=np.array([list(f[k].translation) for f in FK]); print(k,'glisse',np.round(M.max(0)-M.min(0),3))
tip=np.array([list(f['epee']@Vector((0,2.55,0))) for f in FK]); print('pointe bouge de',np.round(tip.max(0)-tip.min(0),2)); hd=np.array([list(f['Head'].translation) for f in FK]); print('tete bouge de',np.round(hd.max(0)-hd.min(0),2))
if __name__=='__main__':
    n=lambda x:('%.4g'%x).replace('-0.','-.').replace('0.','.',1) if abs(x)<1 and x!=0 else ('0' if x==0 else '%.4g'%x)
    L=["-- 28/12 : épée d'armes : posture de repos, épée en main, d'après le Centurion (For Honor) : poing droit à la hanche, lame vers l'adversaire, poing gauche prêt.",
    "-- Boucle de 9,6 s dessinée dans Blender (vie.py) : respiration, poids qui passe d'une jambe à l'autre, prise qui se resserre.",
    "-- b : pose moyenne (degrés, ordre YXZ) ; h : petites rotations ajoutées (degrés), harmoniques sin / cos 1 à %d. Ne pas modifier à la main."%H,
    "-- Retour en arrière : retirer la ligne « EpeePosture » à la fin de CombatAnims.","local K = {"]
    for j in JN:
        e=R0[j].to_matrix().to_euler('ZXY'); L.append('%s={b={%s},h={%s}},'%(j,','.join(n(round(deg(x),2)) for x in(e.x,e.y,e.z)),','.join(n(x) for r in CO[j][1:] for x in r)))
    L+=["}","local P = { b = {%s}, h = {%s} } -- position du bassin"%(','.join(n(x) for x in cx[0]),','.join(n(x) for r in cx[1:] for x in r)),
    "local DUR, N, r = %s, 64, math.rad"%DUR,"local function somme(h, u)","\tlocal x, y, z = 0, 0, 0","\tfor i = 0, #h / 3 - 1 do","\t\tlocal a = 2 * math.pi * (i // 2 + 1) * u","\t\tlocal f = i % 2 == 0 and math.sin(a) or math.cos(a)",
    "\t\tx += h[i * 3 + 1] * f y += h[i * 3 + 2] * f z += h[i * 3 + 3] * f","\tend","\treturn Vector3.new(x, y, z)","end","local M = {}","function M.pose(u)","\tlocal cf = {}","\tfor n, k in pairs(K) do",
    "\t\tlocal w = somme(k.h, u)","\t\tlocal c = CFrame.fromEulerAnglesYXZ(r(k.b[1]), r(k.b[2]), r(k.b[3]))","\t\tcf[n] = w.Magnitude > 1e-6 and c * CFrame.fromAxisAngle(w.Unit, r(w.Magnitude)) or c","\tend",
    "\tcf.Root = CFrame.new(Vector3.new(P.b[1], P.b[2], P.b[3]) + somme(P.h, u)) * cf.Root","\treturn cf","end","function M.installer(A)","\tlocal keys = {}","\tfor i = 0, N do keys[i + 1] = { i / N, {}, \"lin\", cf = M.pose(i / N) } end",
    "\tA.dir_ArmingSword_tenue = { pose = {}, cf = keys[1].cf, loop = true, dur = DUR, keys = keys, cfKeys = true }","end","return M",""]
    s='\n'.join(L); open('EpeePosture2.lua','w').write(s); import zlib; print(len(s.encode()),'%08x'%zlib.adler32(s.encode()))
    planche([FK[i] for i in(0,16,32,48,62,80)],'v7.png',['0 s','1,6','3,2','4,8','6,2 prise','8,0'],vues=('dos','trois','face'),px=200)
