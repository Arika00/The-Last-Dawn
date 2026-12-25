
import bpy, sys
D=r"D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere"
sys.path.insert(0,D)
import contournement as CT, export_rapiere as EX, rapiere_lib as R, brise_garde as BG, clips as CL, planche as PL
from mathutils import Vector
J_SB=["Root","Waist","Neck","LS","LE","LW","RH","RK","RA","LH","LK","LA"]
def keys(c, joints, grips=None):
    n=len(c)-1; P=EX.poses_lua(c,joints); out=[]
    for i in range(len(c)):
        p=P[i][:-2] if P[i].endswith(" }") else P[i][:-1]
        gs=(",Grip={%s,0,0}"%EX.g(round(grips[i],1))) if grips is not None else ""
        out.append("\t{%s,%s%s },\"lin\"}"%(EX.g(round(i/n,4)),p,gs))
    return ",\n".join(out)
L=["-- (ReplicatedStorage.Combat.RapiereAnimsContournement)",
"-- RAPIERE : touche E : contournement (arc autour de l'adversaire, à gauche ou à droite) puis deux estocs enchaînés.",
"-- Fait dans Blender (Perso/Anim_Rapiere/contournement.py, export_contournement.py ; ne pas modifier à la main).",
"-- contourne_G / _D : corps qui sort de la ligne (le bras de l'arme reste dans la pose affichée : brasFige) ; pointe_G / _D : premier",
"-- estoc, porté buste encore effacé de ce côté (temps du coup léger). Le second estoc est le coup léger normal (haut).",
"return function(A)",
"local CR = require(script.Parent:WaitForChild(\"CombatRules\"))",
"local rad = math.rad",
"local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end",
"local function mk(dur, keys, extra) for _, k in ipairs(keys) do k.cf = {} for j, v in pairs(k[2]) do k.cf[j] = cfOf(v) end end",
"\tlocal a = { dur = dur, keys = keys, blendIn = 0.001, blendOut = 0.02, weaponType = 'Rapier' } for k, v in pairs(extra or {}) do a[k] = v end return a end",
"local T = CR.timing(\"Rapier\", \"light\")",
"local a1, a2 = 11 / 29, 16 / 29",
"local function recale(u) if u <= a1 then return u / a1 * T.fw end if u <= a2 then return T.fw + (u - a1) / (a2 - a1) * T.fa end return T.fw + T.fa + (u - a2) / (1 - a2) * (1 - T.fw - T.fa) end"]
for nm,s,dr in (("G",-1,"GAUCHE"),("D",1,"DROITE")):
    e=CT.contourne("DROITE",s); c=CT.pointe(s)
    L.append("do local K = {\n%s\n}"%keys(e,J_SB))
    L.append("\t-- la dernière pose est tenue un instant : le premier estoc part avant la fin du geste")
    L.append("\tfor _, k in ipairs(K) do k[1] = k[1] * 0.8 end table.insert(K, { 1, K[#K][2], \"lin\" })")
    L.append("\tA.dir_Rapier_contourne_%s = mk(0.46, K, { dePose = 0.22, brasFige = true }) end"%nm)
    L.append("do local K = {\n%s\n}"%keys(c,EX.J,[-o['_prise'][0] for o in c]))
    L.append("\tfor _, k in ipairs(K) do k[1] = recale(k[1]) end")
    L.append("\tA.dir_Rapier_pointe_%s = mk(T.total, K, { dirAtk = true, fw = T.fw, fa = T.fa, chainSide = \"R\", akind = \"light\", dir = \"%s\", estocRapiere = true, dePose = 0.3, blendOut = 0.12 }) end"%(nm,dr))
L.append("end")
open(D+r"\RapiereAnimsContournement.lua","w",encoding="utf-8").write("\n".join(L)+"\n")
# demo
sc=bpy.data.scenes['Doubles_Haches']; g=CL.clip_garde_tenue(BG.G['DROITE']); seq=[]; mk=[]
for nm,s in (("gauche",-1),("droite",1)):
    seq+=g[:6]; mk.append(("Contourne "+nm,len(seq))); seq+=CT.contourne("DROITE",s); mk.append(("Estoc 1 "+nm,len(seq))); seq+=CT.pointe(s)
seq+=g[:6]
R.bake(seq); sc.frame_start=0; sc.frame_end=len(seq)-1; sc.timeline_markers.clear()
for n,f in mk: sc.timeline_markers.new(n,frame=f)
bpy.ops.wm.save_as_mainfile(filepath=D+r"\DH_Rapiere_Contournement.blend")
a=mk[0][1]; b=mk[1][1]; c=mk[2][1]; d=mk[3][1]
PL.planche([a,a+3,a+5,a+8,a+11,b+11,b+16], D+r"\_cap\cont_G.png", vues=("face","profil","dos"), W=210, H=290, cible=Vector((0,-0.6,0.95)), zoom=34)
PL.planche([c,c+3,c+5,c+8,c+11,d+11,d+16], D+r"\_cap\cont_D.png", vues=("face","profil","dos"), W=210, H=290, cible=Vector((0,-0.6,0.95)), zoom=34)
print("OK",mk,len(seq))
