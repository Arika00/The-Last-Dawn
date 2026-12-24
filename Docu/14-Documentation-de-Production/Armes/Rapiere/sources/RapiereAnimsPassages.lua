-- (ReplicatedStorage.Combat.RapiereAnimsPassages)
-- RAPIERE : changements d'axe en garde (six passages : droite, gauche, haut, dans les deux sens), 0,233 s
-- (générés dans Blender : Perso/Anim_Rapiere/passages_garde.py ; ne pas modifier à la main)
-- La main suit une courbe un peu en avant du corps, la pointe reste sur la ligne ; entre droite et gauche elle passe un peu
-- sous la ligne (dégagement). Seul le bras droit bouge (les trois gardes ont le même corps) : le reste vient de la garde.
-- Le passage inverse est le même chemin joué à l'envers. Jouées par CombatClient (s.rg, mode "pass").
return function(A)
local rad = math.rad
local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end
local T = { 0, 0.1429, 0.2857, 0.4286, 0.5714, 0.7143, 0.8571, 1 }
local BRAS = {
	DROITE_GAUCHE = {
		{ RS={-14.7,-60.7,37.6},RE={120.9,55.4,51.2},RW={-46.6,-1,-28.5} },
		{ RS={-15.1,-59.6,37.6},RE={122.6,55.5,50.8},RW={-48.2,-1.9,-27.1} },
		{ RS={-16.5,-53.1,37.2},RE={131,57.7,50},RW={-54.5,-9.3,-17.1} },
		{ RS={-17.2,-38.7,34.7},RE={143.7,64.6,51.3},RW={-53.7,-27.1,3.9} },
		{ RS={-14.3,-18,28.5},RE={151,70.7,54.1},RW={-38.9,-33.8,10.9} },
		{ RS={-6.2,0,21.6},RE={149.7,73.7,59.9},RW={-25.4,-31.7,6.8} },
		{ RS={0.5,8.5,18.1},RE={146.6,76,65.6},RW={-19.3,-29.6,2.6} },
		{ RS={1.9,10,17.5},RE={145.9,76.6,67},RW={-18.3,-29.2,1.7} },
	},
	DROITE_HAUT = {
		{ RS={-14.7,-60.7,37.6},RE={120.9,55.4,51.2},RW={-46.6,-1,-28.5} },
		{ RS={-14.5,-60.3,37.5},RE={121.4,55.7,51.4},RW={-47.3,-1.2,-28.1} },
		{ RS={-13.3,-57.8,37.2},RE={124.3,57.6,52.4},RW={-50.2,-3.1,-25.8} },
		{ RS={-11.8,-53.7,36.7},RE={129.5,60.4,53.7},RW={-53.3,-7.7,-20.5} },
		{ RS={-11.2,-49.3,36.3},RE={134.9,62.6,53.8},RW={-52.9,-13.8,-14.1} },
		{ RS={-12,-45.7,35.8},RE={138.6,63.2,52.6},RW={-49.6,-17.8,-10.3} },
		{ RS={-12.9,-43.6,35.5},RE={140.3,63,51.4},RW={-46.8,-19.3,-9.2} },
		{ RS={-13.1,-43.2,35.5},RE={140.5,62.9,51.1},RW={-46.2,-19.5,-9} },
	},
	GAUCHE_HAUT = {
		{ RS={1.9,10,17.5},RE={145.9,76.6,67},RW={-18.3,-29.2,1.7} },
		{ RS={1.2,8.9,18},RE={146.4,76.2,66.1},RW={-19.1,-29.4,2.3} },
		{ RS={-2.2,2.8,20.8},RE={148.3,74.5,62.3},RW={-23.5,-30.7,5} },
		{ RS={-7,-9.3,25.8},RE={149.9,72.1,57.3},RW={-31.9,-32.1,7.8} },
		{ RS={-10.5,-24,30.8},RE={148.3,68.8,53.6},RW={-41,-30.6,6.1} },
		{ RS={-12.3,-35.9,34},RE={144.2,65.2,51.7},RW={-45.8,-25,-1.4} },
		{ RS={-13,-42.1,35.2},RE={141.2,63.2,51.2},RW={-46.3,-20.4,-7.7} },
		{ RS={-13.1,-43.2,35.5},RE={140.5,62.9,51.1},RW={-46.2,-19.5,-9} },
	},
}
-- corps commun des gardes (le .cf n'est calculé qu'après, par CombatAnims : on part des valeurs de la pose)
local gD = A.dir_Rapier_garde_DROITE
local base = {}
for j, v in pairs((gD and gD.pose) or {}) do base[j] = cfOf(v) end
if not next(base) then warn("RapiereAnimsPassages : garde droite absente") return end
-- les gardes du jeu diffèrent d'un poil des poses Blender exportées : l'écart (début / fin) est réparti le long du passage,
-- pour que le passage parte exactement de la garde affichée et y arrive exactement
local function mk(bras, inverse, ga, gb)
	local keys = {}
	local n = #bras
	local pa, pb = A["dir_Rapier_garde_" .. ga].pose, A["dir_Rapier_garde_" .. gb].pose
	local b1, bn = inverse and bras[n] or bras[1], inverse and bras[1] or bras[n]
	for i = 1, n do
		local b = inverse and bras[n + 1 - i] or bras[i]
		local t = T[i]
		local cf = {}
		for j, c in pairs(base) do cf[j] = c end
		local vals = {}
		for j, v in pairs(b) do
			local w = {}
			for k = 1, 3 do
				local d0 = (pa[j] and pa[j][k] or b1[j][k]) - b1[j][k]
				local d1 = (pb[j] and pb[j][k] or bn[j][k]) - bn[j][k]
				w[k] = v[k] + d0 + (d1 - d0) * t
			end
			vals[j] = w
			cf[j] = cfOf(w)
		end
		keys[i] = { t, vals, "lin", cf = cf }
	end
	return { dur = 0.2333, keys = keys, weaponType = "Rapier", passageGarde = true }
end
for nom, bras in pairs(BRAS) do
	local a, b = nom:match("(%u+)_(%u+)")
	A["dir_Rapier_pass_" .. a .. "_" .. b] = mk(bras, false, a, b)
	A["dir_Rapier_pass_" .. b .. "_" .. a] = mk(bras, true, b, a)
end
end
