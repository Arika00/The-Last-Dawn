-- ClassesRules : formules des classes, partagées serveur / client. AUCUNE écriture ici, valeurs dans ClassesConfig.
-- Le serveur (ClassesServer) publie sur le Player : Classe, At_<attribut> (niveau), Symbole, Sceau, ClassePoints ;
-- CombatServer publie SerieCoups (coups réussis d'affilée). Un client qui modifie ces attributs ne trompe que lui-même.
local Players = game:GetService("Players")
local C = require(script.Parent:WaitForChild("ClassesConfig"))
local R = { Config = C }

local ATTR, ORDRE, CLASSE = {}, {}, {}
for _, cat in ipairs(C.CATEGORIES) do
	for _, a in ipairs(cat.attributs) do
		a.categorie = cat.id
		ATTR[a.id] = a
		table.insert(ORDRE, a)
	end
end
for _, c in ipairs(C.CLASSES) do CLASSE[c.id] = c end
R.ATTRIBUTS, R.ORDRE, R.CLASSE = ATTR, ORDRE, CLASSE

-- ===== NIVEAUX =====
function R.niveau(player, id)
	local n = player and player:GetAttribute("At_" .. id)
	return type(n) == "number" and math.clamp(n, C.NIVEAU_MIN, C.NIVEAU_MAX) or C.NIVEAU_MIN
end
-- bonus d'un attribut (0 au niveau 25, « max » au niveau 99)
function R.v(player, id)
	local a = ATTR[id]
	if not a or a.enAttente then return 0 end
	return a.max * (R.niveau(player, id) - C.NIVEAU_MIN) / (C.NIVEAU_MAX - C.NIVEAU_MIN)
end
-- même chose depuis le personnage (0 pour un PNJ)
function R.m(model, id)
	local p = model and Players:GetPlayerFromCharacter(model)
	return p and R.v(p, id) or 0
end
-- coût du point qui fait atteindre « niveau »
function R.cout(niveau)
	for _, t in ipairs(C.COUTS) do if niveau <= t[1] then return t[2] end end
	return math.huge
end
-- total dépensé pour être à « niveau » en partant du minimum
function R.depense(niveau)
	local s = 0
	for n = C.NIVEAU_MIN + 1, niveau do s += R.cout(n) end
	return s
end

-- ===== NIVEAU GÉNÉRAL =====
-- niv(id) -> niveau de l'attribut
function R.general(classeId, niv)
	local cl = CLASSE[classeId]
	if not cl then return C.NIVEAU_MIN end
	local g = 0
	for _, cat in ipairs(C.CATEGORIES) do
		local s = 0
		for _, a in ipairs(cat.attributs) do s += niv(a.id) end
		g += s / #cat.attributs * (cl.profil[cat.id] or 0)
	end
	return g
end
function R.symbole(general)
	local k = 1
	for i, s in ipairs(C.SYMBOLES) do if general >= s[1] - 1e-6 then k = i end end
	return C.SYMBOLES[k][2], k
end

-- ===== COMBAT =====
function R.serie(player)
	return math.clamp(player:GetAttribute("SerieCoups") or 0, 0, C.SERIE.max)
end
-- multiplicateur du coût d'une attaque (Enchaînement)
function R.multCoutAttaque(player)
	return 1 - R.v(player, "Enchainement") * R.serie(player)
end
-- multiplicateur de dégâts d'un joueur. a = { kind, apresParade, apresEsquive } ; vie = part de vie de la cible (0..1)
local PAR_COUP = { signature = "ForceBrute", heavy = "ForceBrute", saut = "ForceBrute",
	light = "Dexterite", dos = "Dexterite", thrust = "Perforation" }
function R.multDegats(player, a, vie)
	local b = PAR_COUP[a.kind] and R.v(player, PAR_COUP[a.kind]) or 0
	b += R.v(player, "Elan") * R.serie(player)
	if a.apresParade then b += R.v(player, "Riposte") end
	if a.apresEsquive then b += R.v(player, "ContreAttaque") end
	if vie < C.EXECUTION_SEUIL then b += R.v(player, "Execution") end
	return 1 + math.min(b, C.DEGATS_BONUS_MAX)
end

return R
