
import bpy, sys
D=r"D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere"
sys.path.insert(0,D)
import recul as RC, esquive_buste as EB, export_rapiere as EX
J_SB=["Root","Waist","Neck","LS","LE","LW","RH","RK","RA","LH","LK","LA"]
def keys(c, joints, grips=None, pas=1):
    n=len(c)-1; P=EX.poses_lua(c,joints); out=[]
    idx=list(range(0,len(c),pas))
    if idx[-1]!=n: idx.append(n)
    for i in idx:
        p=P[i][:-2] if P[i].endswith(" }") else P[i][:-1]
        gs=(",Grip={%s,0,0}"%EX.g(round(grips[i],1))) if grips is not None else ""
        out.append("\t{%s,%s%s },\"lin\"}"%(EX.g(round(i/n,4)),p,gs))
    return ",\n".join(out)
rc=RC.recul(); es=EB.esquive(); cp=EB.contre_pointe()
gr=[-o['_prise'][0] for o in cp]
L=["-- (ReplicatedStorage.Combat.RapiereAnimsEsquives)",
"-- RAPIERE : esquives (Ctrl) et technique A, faites dans Blender (Perso/Anim_Rapiere/recul.py, esquive_buste.py ; ne pas modifier à la main)",
"-- recul : Ctrl en garde sans direction : retraite sautée, garde tenue (bras droit non écrit : la lame reste celle de la garde).",
"-- esquiveBuste (A) : le buste sort de la ligne pendant un pas de côté arrière gauche ; contrePointe : estoc sans pas porté buste effacé",
"--   (temps du coup léger, recalé comme RapiereAnimsAttaques ; part de la pose où en est le perso : dePose).",
"return function(A)",
"local CR = require(script.Parent:WaitForChild(\"CombatRules\"))",
"local rad = math.rad",
"local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end",
"local function mk(dur, keys, extra) for _, k in ipairs(keys) do k.cf = {} for j, v in pairs(k[2]) do k.cf[j] = cfOf(v) end end",
"\tlocal a = { dur = dur, keys = keys, blendIn = 0.05, blendOut = 0.12, weaponType = 'Rapier' } for k, v in pairs(extra or {}) do a[k] = v end return a end",
"local recul = mk(%s, {\n%s\n}, { cancel = 0.62 })"%(EX.g(round((len(rc)-1)/30,4)),keys(rc,J_SB,None,2)),
"A.dir_Rapier_recul_DROITE, A.dir_Rapier_recul_GAUCHE, A.dir_Rapier_recul_HAUT = recul, recul, recul",
"A.dir_Rapier_esquiveBuste = mk(%s, {\n%s\n})"%(EX.g(round((len(es)-1)/30,4)),keys(es,J_SB)),
"-- contre-pointe : clés de Blender (30 images, armement 0-11, frappe 11-16), recalées sur les temps du coup léger",
"local KC = {\n%s\n}"%keys(cp,EX.J,gr),
"local T = CR.timing(\"Rapier\", \"light\")",
"local a1, a2 = 11 / 29, 16 / 29",
"local function recale(u) if u <= a1 then return u / a1 * T.fw end if u <= a2 then return T.fw + (u - a1) / (a2 - a1) * T.fa end return T.fw + T.fa + (u - a2) / (1 - a2) * (1 - T.fw - T.fa) end",
"for _, k in ipairs(KC) do k[1] = recale(k[1]) end",
"A.dir_Rapier_contrePointe = mk(T.total, KC, { dirAtk = true, fw = T.fw, fa = T.fa, chainSide = \"R\", akind = \"light\", dir = \"DROITE\", estocRapiere = true, dePose = 0.3, blendIn = 0.001 })",
"end"]
open(D+r"\RapiereAnimsEsquives.lua","w",encoding="utf-8").write("\n".join(L)+"\n")
print("OK")
