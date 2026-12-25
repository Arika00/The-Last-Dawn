
import bpy, sys
D=r"D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere"
sys.path.insert(0,D)
import brise_garde as BG, export_rapiere as EX
J_BG=["Root","Waist","Neck","LS","LE","LW","RH","RK","RA","LH","LK","LA"]
def keys(c, joints, grip=True, pas=1):
    n=len(c)-1; P=EX.poses_lua(c,joints); out=[]
    idx=list(range(0,len(c),pas))
    if idx[-1]!=n: idx.append(n)
    for i in idx:
        p=P[i][:-2] if P[i].endswith(" }") else P[i][:-1]
        out.append("\t{%s,%s%s },\"lin\"}"%(EX.g(round(i/n,4)),p,",Grip={0,0,0}" if grip else ""))
    return ",\n".join(out)
L=["-- (ReplicatedStorage.Combat.RapiereAnimsBriseGarde)",
"-- RAPIERE : brise-garde (F) et réactions, faits dans Blender (Perso/Anim_Rapiere/brise_garde.py ; ne pas modifier à la main)",
"-- briseGarde : coup de pied d'arrêt du pied avant, genou armé, contact à 11/30 s ; le bras droit n'est pas écrit (la lame reste",
"--   tenue par la garde en cours). ebranle_<AXE> : la cible encaisse (lame chassée hors ligne, buste rejeté, genoux qui plient).",
"-- ressaisir_<AXE> : molette dans la fenêtre : appuis replantés, lame qui claque en ligne. vacille_<AXE> : l'attaquant perd l'équilibre.",
"return function(A)",
"local rad = math.rad",
"local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end",
"local function mk(dur, keys, extra) for _, k in ipairs(keys) do k.cf = {} for j, v in pairs(k[2]) do k.cf[j] = cfOf(v) end end",
"\tlocal a = { dur = dur, keys = keys, blendIn = 0.06, blendOut = 0.12, weaponType = 'Rapier' } for k, v in pairs(extra or {}) do a[k] = v end return a end"]
c=BG.brise_garde(); L.append("A.dir_Rapier_briseGarde = mk(%s, {\n%s\n}, { brise = true, blendIn = 0.05, blendOut = 0.15 })"%(EX.g(round((len(c)-1)/30,4)),keys(c,J_BG,False)))
for ax in ("DROITE","GAUCHE","HAUT"):
    c=BG.ebranle(ax); L.append("A.dir_Rapier_ebranle_%s = mk(%s, {\n%s\n}, { reactionEpee = true, blendIn = 0.03, dePose = 0.12 })"%(ax,EX.g(round((len(c)-1)/30,4)),keys(c,EX.J,True,2)))
    c=BG.ressaisir(ax); L.append("A.dir_Rapier_ressaisir_%s = mk(%s, {\n%s\n}, { reactionEpee = true, blendIn = 0.04, blendOut = 0.08, dePose = 0.3 })"%(ax,EX.g(round((len(c)-1)/30,4)),keys(c,EX.J)))
    c=BG.vacille(ax); L.append("A.dir_Rapier_vacille_%s = mk(%s, {\n%s\n}, { reactionEpee = true, blendIn = 0.04, dePose = 0.27 })"%(ax,EX.g(round((len(c)-1)/30,4)),keys(c,EX.J,True,2)))
L.append("end")
open(D+r"\RapiereAnimsBriseGarde.lua","w",encoding="utf-8").write("\n".join(L)+"\n")
print("OK")
