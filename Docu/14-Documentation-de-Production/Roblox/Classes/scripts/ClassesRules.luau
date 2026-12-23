-- ClassesRules : formules des classes, partagées serveur / client. AUCUNE écriture ici, valeurs dans ClassesConfig.
-- Le serveur (ClassesServer) publie sur le Player : Classe, At_<attribut> (niveau), Symbole, SymboleIndex, Sceau, PiecesArgent ;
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
-- ===== PLAFONDS ET ARBRE DE LA CLASSE =====
for _, cl in ipairs(C.CLASSES) do
	cl.max, cl.arbre, cl.avant = {}, {}, {}
	for _, cat in ipairs(C.CATEGORIES) do
		local branche = {}
		for i, a in ipairs(cat.attributs) do
			cl.max[a.id] = C.PLAFONDS[cl.plafonds[a.id] or cl.plafonds[cat.id]]
			branche[i] = a
		end
		local rang = {}
		for i, a in ipairs(cat.attributs) do rang[a.id] = i end
		table.sort(branche, function(x, y)
			local mx, my = cl.max[x.id], cl.max[y.id]
			if mx ~= my then return mx > my end
			return rang[x.id] < rang[y.id]
		end)
		for i = 2, #branche do cl.avant[branche[i].id] = branche[i - 1].id end
		table.insert(cl.arbre, { categorie = cat, attributs = branche })
	end
end
function R.plafond(classeId, id)
	local cl = CLASSE[classeId]
	return cl and cl.max[id] or C.NIVEAU_MIN
end
-- attribut ouvert ? niv(id) -> niveau. Renvoie aussi l'attribut qui bloque.
function R.ouvert(classeId, id, niv)
	local av = CLASSE[classeId].avant[id]
	return av == nil or niv(av) >= C.SEUIL_DEBLOCAGE, av
end

-- ===== PRIX (pièces d'argent) =====
-- prix du cran qui fait atteindre « niveau »
function R.prix(classeId, id, niveau)
	local pts = math.huge
	for _, t in ipairs(C.COUTS) do if niveau <= t[1] then pts = t[2] break end end
	local k, cap = 1, R.plafond(classeId, id)
	for _, t in ipairs(C.PRIX_CLASSE) do if cap <= t[1] then k = t[2] break end end
	return math.floor(pts * C.PRIX_POINT * k + 0.5)
end
-- prix total pour passer de « de » à « a »
function R.prixTotal(classeId, id, de, a)
	local s = 0
	for n = de + 1, a do s += R.prix(classeId, id, n) end
	return s
end

-- ===== NIVEAU GÉNÉRAL (25 à 100) =====
-- niv(id) -> niveau de l'attribut
function R.general(classeId, niv)
	local cl = CLASSE[classeId]
	if not cl then return C.NIVEAU_MIN end
	local g = 0
	for _, cat in ipairs(C.CATEGORIES) do
		local fait, total = 0, 0
		for _, a in ipairs(cat.attributs) do
			local cap = cl.max[a.id]
			fait += math.clamp(niv(a.id), C.NIVEAU_MIN, cap) - C.NIVEAU_MIN
			total += cap - C.NIVEAU_MIN
		end
		g += fait / total * (cl.profil[cat.id] or 0)
	end
	return C.NIVEAU_MIN + (100 - C.NIVEAU_MIN) * g
end
-- symbole d'un niveau : nom, numéro (1 à 11), part déjà remplie de ce symbole (0..1)
function R.symbole(niveau)
	local k = 1
	for i, s in ipairs(C.SYMBOLES) do if niveau >= s[1] - 1e-6 then k = i end end
	local bas = C.SYMBOLES[k][1]
	local haut = C.SYMBOLES[k + 1] and C.SYMBOLES[k + 1][1] or 100
	return C.SYMBOLES[k][2], k, math.clamp((niveau - bas) / (haut - bas), 0, 1)
end

-- barre d'un attribut : numéro du symbole en cours et part remplie (1 = dernier cran de ce symbole atteint)
function R.segment(niveau)
	local _, k = R.symbole(niveau)
	local bas = C.SYMBOLES[k][1]
	local haut = C.SYMBOLES[k + 1] and C.SYMBOLES[k + 1][1] or C.NIVEAU_MAX + 1
	return k, (niveau - bas + 1) / (haut - bas)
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
