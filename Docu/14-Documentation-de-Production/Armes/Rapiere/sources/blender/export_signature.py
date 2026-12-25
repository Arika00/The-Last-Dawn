
import bpy, sys
D=r"D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere"
sys.path.insert(0,D)
import signature as SG, export_rapiere as EX
c=SG.clip(); n=len(c)-1; P=EX.poses_lua(c,EX.J)
idx=sorted(set(list(range(0,len(c),2))+list(range(16,27))+[n]))
rows=[]
for i in idx:
    p=P[i][:-2] if P[i].endswith(" }") else P[i][:-1]
    rows.append("\t{%s,%s,Grip={%s,0,0} },\"lin\"}"%(EX.g(round(i/n,4)),p,EX.g(round(-c[i]['_prise'][0],1))))
L=["-- (ReplicatedStorage.Combat.RapiereAnimsSignature)",
"-- RAPIERE : deux clics (clic droit + clic gauche) = FENTE PROFONDE, coup imparable (Blender : Perso/Anim_Rapiere/signature.py ;",
"-- ne pas modifier à la main). Rassemblement lisible (0,6 s), grande fente (pied avant 1,6 stud plus loin, jambe arrière tendue,",
"-- bras tendu), retour lent. Part de la garde tenue (dePose) et y revient (versGarde). Temps : CombatConfig.Rapier.signature.",
"return function(A)",
"local CR = require(script.Parent:WaitForChild(\"CombatRules\"))",
"local rad = math.rad",
"local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end",
"local K = {\n%s\n}"%(",\n".join(rows)),
"local T = CR.timing(\"Rapier\", \"signature\")",
"local a1, a2 = 18 / 40, 23 / 40",
"local function recale(u) if u <= a1 then return u / a1 * T.fw end if u <= a2 then return T.fw + (u - a1) / (a2 - a1) * T.fa end return T.fw + T.fa + (u - a2) / (1 - a2) * (1 - T.fw - T.fa) end",
"for _, k in ipairs(K) do k[1] = recale(k[1]); k.cf = {} for j, v in pairs(k[2]) do k.cf[j] = cfOf(v) end end",
"A.dir_Rapier_signature_HAUT = { dur = T.total, keys = K, blendIn = 0.001, blendOut = 0.12, dirAtk = true, fw = T.fw, fa = T.fa, chainSide = \"R\",",
"\tweaponType = \"Rapier\", akind = \"signature\", dir = \"HAUT\", estocRapiere = true, dePose = 0.15, versGarde = 0.25 }",
"end"]
open(D+r"\RapiereAnimsSignature.lua","w",encoding="utf-8").write("\n".join(L)+"\n")
print("OK",len(idx))
