from hinge import *
E=V2['E']; DUR=4.4; N=12; ro=E['ro']
def souffle(u):
    s=lambda d:math.sin(2*math.pi*(u-d)); v=dict(E)
    v['by']+=.016*s(0); v['ca']+=1.3*s(.02); v['cb']+=.5*math.sin(2*math.pi*(u-.30)); v['na']-=1.0*s(.05)
    v['py']+=.028*s(.10); v['pz']+=.012*s(.16); v['th']+=1.6*s(.20); v['psi']+=.9*s(.42)
    v['gy']+=.022*s(.12); v['gz']+=.02*s(.25); v['ro']=ro; return v
def e6(m):
    e=(m.to_3x3()).to_euler('ZXY') ; t=m.translation
    # R = Ry*Rx*Rz -> ordre 'ZXY' de mathutils
    r=[deg(e.x),deg(e.y),deg(e.z)]; assert max(abs(x) for q in (eul(*r).to_3x3()-m.to_3x3()) for x in q)<1e-4
    return r+([t.x,t.y,t.z] if t.length>1e-4 else [])
f=lambda x:('%.2f'%x if abs(x)>=.005 else '0').rstrip('0').rstrip('.') if '.' in '%.2f'%x and abs(x)>=.005 else '0'
f3=lambda x:'%.4g'%round(x,3) 
P=[charniere(pose(souffle(i/N))) for i in range(N+1)]
bilan('souffle',P,dt=DUR/N)
L=["-- 28/12 : épée d'armes : posture de repos, épée en main, d'après le Centurion (For Honor) : poing droit à la hanche, lame vers l'adversaire, poing gauche prêt.",
"-- Boucle de respiration dessinée dans Blender (posture.py) ; { rx, ry, rz [, px, py, pz] } en degrés, ordre YXZ. Ne pas modifier à la main.",
"-- Retour en arrière : retirer la ligne « EpeePosture » à la fin de CombatAnims.","local K = {"]
for o in P: L.append('{'+','.join('%s={%s}'%(j,','.join(f(x) if i<3 else f3(x) for i,x in enumerate(e6(o[j])))) for j in JN)+'},')
L+=["}","local r = math.rad","local M = {}","function M.installer(A)","\tlocal keys = {}","\tfor i, p in ipairs(K) do","\t\tlocal cf = {}",
"\t\tfor n, v in pairs(p) do cf[n] = CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(r(v[1]), r(v[2]), r(v[3])) end",
"\t\tkeys[i] = { (i - 1) / (#K - 1), p, \"lin\", cf = cf }","\tend",
"\tA.dir_ArmingSword_tenue = { pose = K[1], cf = keys[1].cf, loop = true, dur = %s, keys = keys, cfKeys = true }"%DUR,"end","return M",""]
s='\n'.join(L); open('EpeePosture.lua','w').write(s)
import zlib; print(len(s.encode()),'%08x'%zlib.adler32(s.encode()))
