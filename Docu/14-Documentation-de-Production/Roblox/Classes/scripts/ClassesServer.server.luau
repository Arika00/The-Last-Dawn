-- ClassesServer (23/12) : choix de classe et progression par attributs. LE SERVEUR FAIT FOI : le client n'envoie rien,
-- il passe par les présentoirs (ProximityPrompt) et les commandes du chat, toutes deux traitées ici.
-- Commandes : /classe [nom]   /ameliorer <attribut> [nombre]
--   admin (AdminMenu.Config) : /attributs   /points <n>   /rang <1-8>   /reinit
-- Sauvegarde : DataStore "Classes_v1", clé User_<UserId> (points et niveaux gardés séparément pour chaque classe).
local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local SS = game:GetService("ServerStorage")
local DSS = game:GetService("DataStoreService")
local TextChatService = game:GetService("TextChatService")
local RunService = game:GetService("RunService")

local dossier = RS:WaitForChild("Classes")
local R = require(dossier:WaitForChild("ClassesRules"))
local C = R.Config
local evMessage = dossier:WaitForChild("Message")
local Admin = require(RS:WaitForChild("AdminMenu"):WaitForChild("Config"))

local store
pcall(function() store = DSS:GetDataStore("Classes_v1") end)

local profils = {} -- [Player] = { classe, rang, classes = { [id] = { points, at = { [attribut] = niveau } } }, charge, sale }

local function estAdmin(p) return Admin.TOUT_LE_MONDE_ADMIN or table.find(Admin.ADMINS, p.UserId) ~= nil end
local function dire(p, texte) evMessage:FireClient(p, texte) end

-- ===== PROFIL =====
local function fiche(pr, id)
	local f = pr.classes[id]
	if not f then f = { points = C.POINTS_DEPART, at = {} }; pr.classes[id] = f end
	return f
end
local function entier(v, defaut, mini, maxi)
	if type(v) ~= "number" or v ~= v then return defaut end
	return math.clamp(math.floor(v), mini, maxi)
end
-- données lues : tout ce qui est inconnu ou hors limites est écarté
local function nettoyer(d)
	local pr = { classes = {}, rang = 1 }
	if type(d) ~= "table" then return pr end
	pr.rang = entier(d.rang, 1, 1, #C.SCEAUX)
	if R.CLASSE[d.classe] then pr.classe = d.classe end
	for id, f in pairs(type(d.classes) == "table" and d.classes or {}) do
		if R.CLASSE[id] and type(f) == "table" then
			local g = { points = entier(f.points, 0, 0, 1e6), at = {} }
			for a, n in pairs(type(f.at) == "table" and f.at or {}) do
				if R.ATTRIBUTS[a] then g.at[a] = entier(n, C.NIVEAU_MIN, C.NIVEAU_MIN, C.NIVEAU_MAX) end
			end
			pr.classes[id] = g
		end
	end
	return pr
end
local enCours = 0 -- écritures en cours (attendues à la fermeture du serveur)
local function sauver(p)
	local pr = profils[p]
	if not (pr and pr.charge and pr.sale and store) then return end -- lecture ratée : on n'écrase jamais la sauvegarde
	pr.sale = false
	local d = { classe = pr.classe, rang = pr.rang, classes = pr.classes }
	enCours += 1
	local ok, err = pcall(function()
		store:UpdateAsync("User_" .. p.UserId, function() return d, { p.UserId } end)
	end)
	enCours -= 1
	if not ok then pr.sale = true; warn("[Classes] sauvegarde impossible : " .. tostring(err)) end
end

-- ===== PUBLICATION =====
local function vie(p, char)
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if not hum then return end
	local base = hum:GetAttribute("VieBase")
	if not base then base = hum.MaxHealth; hum:SetAttribute("VieBase", base) end
	local maxi = math.floor(base * (1 + R.v(p, "Vitalite")) + 0.5)
	if maxi == hum.MaxHealth then return end
	local part = hum.Health / math.max(hum.MaxHealth, 1)
	hum.MaxHealth = maxi
	if hum.Health > 0 and not char:GetAttribute("LD_Down") then hum.Health = maxi * part end
end
local function publier(p)
	local pr = profils[p]
	local f = pr.classe and fiche(pr, pr.classe)
	local function niv(id) return f and f.at[id] or C.NIVEAU_MIN end
	for _, a in ipairs(R.ORDRE) do p:SetAttribute("At_" .. a.id, niv(a.id)) end
	p:SetAttribute("Classe", pr.classe)
	p:SetAttribute("ClassePoints", f and f.points or nil)
	p:SetAttribute("Symbole", pr.classe and R.symbole(R.general(pr.classe, niv)) or nil)
	p:SetAttribute("Sceau", C.SCEAUX[pr.rang])
	vie(p, p.Character)
end

-- ===== ARMES DE CLASSE =====
local function modeleArme(nom)
	for _, d in ipairs({ SS:FindFirstChild("Armes"), SS:FindFirstChild("ArmesAncienDepart") }) do
		for _, t in ipairs(d:GetDescendants()) do if t:IsA("Tool") and t.Name == nom then return t end end
	end
end
local function equiper(p)
	local pr = profils[p]
	local char, sac = p.Character, p:FindFirstChildOfClass("Backpack")
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if not (pr and sac and hum) then return end
	hum:UnequipTools()
	for _, o in ipairs({ sac, char }) do
		for _, t in ipairs(o:GetChildren()) do
			if t:IsA("Tool") then
				local e = t:GetAttribute("Equipe")
				if t:GetAttribute("ArmeDeClasse") then t:Destroy()
				elseif pr.classe and (e == "MainDroite" or e == "MainGauche") then t:SetAttribute("Equipe", nil) end
			end
		end
	end
	if not pr.classe then return end
	p:SetAttribute("Equip_MainDroite", nil)
	p:SetAttribute("Equip_MainGauche", nil)
	for _, a in ipairs(R.CLASSE[pr.classe].armes) do
		local src = modeleArme(a[1])
		if src then
			local t = src:Clone()
			t:SetAttribute("ArmeDeClasse", pr.classe) -- ne se jette pas et ne se donne pas (EquipementServer)
			t:SetAttribute("Equipe", a[2])
			t.Parent = sac
			p:SetAttribute("Equip_" .. a[2], t.Name) -- gardé à la réapparition (EquipementServer)
		else
			warn("[Classes] arme introuvable : " .. a[1])
		end
	end
end

-- ===== ACTIONS =====
local function refus(p)
	local pr, char = profils[p], p.Character
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if not (pr and pr.pret) then return "Ton personnage est en cours de chargement." end
	if not hum or hum.Health <= 0 or char:GetAttribute("LD_Down") or char:GetAttribute("LD_ReviveRole") then
		return "Impossible de changer de classe dans cet état."
	end
	if workspace:GetServerTimeNow() - (p:GetAttribute("DernierCombat") or -100) < C.DELAI_HORS_COMBAT then
		return "Impossible de changer de classe en plein combat."
	end
end
local function choisir(p, id)
	local cl = R.CLASSE[id]
	if not cl then return false, "Classe inconnue." end
	local pr = profils[p]
	local non = refus(p)
	if non then return false, non end
	if pr.classe == id then return false, "Tu es déjà " .. cl.nom .. "." end
	if os.clock() - (pr.dernierChoix or -10) < 1 then return false, "Patiente un instant." end
	pr.dernierChoix = os.clock()
	pr.classe = id
	pr.sale = true
	fiche(pr, id)
	publier(p)
	equiper(p)
	return true, "Tu es maintenant " .. cl.nom .. ". Sors ton arme avec X." .. (cl.sansCoups and " (Cette arme n'a pas encore ses propres coups.)" or "")
end
local function ameliorer(p, id, nombre)
	local pr, a = profils[p], R.ATTRIBUTS[id]
	if not (pr and pr.classe) then return false, "Choisis d'abord une classe." end
	if not a then return false, "Attribut inconnu." end
	local f = fiche(pr, pr.classe)
	local n, gagnes = f.at[id] or C.NIVEAU_MIN, 0
	for _ = 1, math.clamp(nombre or 1, 1, C.NIVEAU_MAX) do
		if n >= C.NIVEAU_MAX or R.cout(n + 1) > f.points then break end
		n += 1
		f.points -= R.cout(n)
		gagnes += 1
	end
	if gagnes == 0 then return false, n >= C.NIVEAU_MAX and (a.nom .. " est au maximum.") or ("Pas assez de points pour " .. a.nom .. ".") end
	f.at[id] = n
	pr.sale = true
	local avant = p:GetAttribute("Symbole")
	publier(p)
	local s = p:GetAttribute("Symbole")
	return true, ("%s : un cran de plus. Points restants : %d."):format(a.nom, f.points)
		.. (s ~= avant and (" Nouveau symbole : " .. s .. ".") or "")
		.. (a.enAttente and " (Sans effet pour l'instant.)" or "")
end
local function reinitialiser(p)
	local pr = profils[p]
	if not (pr and pr.classe) then return false, "Aucune classe." end
	local f = fiche(pr, pr.classe)
	for _, n in pairs(f.at) do f.points += R.depense(n) end
	f.at = {}
	pr.sale = true
	publier(p)
	return true, ("Attributs remis à zéro. Points : %d."):format(f.points)
end
local function donnerPoints(p, n)
	local pr = profils[p]
	if not (pr and pr.classe) then return false, "Choisis d'abord une classe." end
	local f = fiche(pr, pr.classe)
	f.points = math.clamp(f.points + n, 0, 1e6)
	pr.sale = true
	publier(p)
	return true, ("Points : %d."):format(f.points)
end
local function changerRang(p, n)
	local pr = profils[p]
	if not pr or not C.SCEAUX[n] then return false, "Rang de 1 à " .. #C.SCEAUX .. "." end
	pr.rang = n
	pr.sale = true
	publier(p)
	return true, "Sceau : " .. C.SCEAUX[n] .. "."
end

-- ===== COMMANDES DU CHAT =====
local ACCENTS = { ["à"] = "a", ["â"] = "a", ["é"] = "e", ["è"] = "e", ["ê"] = "e", ["î"] = "i", ["ï"] = "i", ["ô"] = "o", ["û"] = "u", ["ù"] = "u", ["ç"] = "c",
	["É"] = "e", ["À"] = "a", ["Ê"] = "e", ["Î"] = "i" }
local function plat(s)
	for k, v in pairs(ACCENTS) do s = s:gsub(k, v) end
	return (s:lower():gsub("[^%w]", ""))
end
-- nom exact, sinon début du nom s'il n'y a qu'une possibilité
local function trouver(liste, texte)
	local t = plat(texte)
	if t == "" then return nil end
	local seul
	for _, x in ipairs(liste) do
		local a, b = plat(x.nom), plat(x.id)
		if a == t or b == t then return x end
		if a:sub(1, #t) == t or b:sub(1, #t) == t then
			if seul then seul = false elseif seul == nil then seul = x end
		end
	end
	return seul or nil
end
local function noms(liste)
	local n = {}
	for _, x in ipairs(liste) do table.insert(n, x.nom) end
	return table.concat(n, ", ")
end

local COMMANDES = {
	{ "/classe", "/class", function(p, reste)
		if reste == "" then
			local s = p:GetAttribute("Symbole")
			local cl = R.CLASSE[p:GetAttribute("Classe") or ""]
			return (cl and ("Classe : %s. Symbole : %s. Sceau : %s. Points : %d.\n"):format(cl.nom, s, p:GetAttribute("Sceau"), p:GetAttribute("ClassePoints") or 0) or "")
				.. "/classe suivi de : " .. noms(C.CLASSES)
		end
		local cl = trouver(C.CLASSES, reste)
		if not cl then return "Classe inconnue. Choix : " .. noms(C.CLASSES) end
		return select(2, choisir(p, cl.id))
	end },
	{ "/ameliorer", "/up", function(p, reste)
		local nom, n = reste:match("^(.-)%s+(%d+)$")
		local a = trouver(R.ORDRE, nom or reste)
		if not a then return "Attribut inconnu ou imprécis. Choix : " .. noms(R.ORDRE) end
		return select(2, ameliorer(p, a.id, tonumber(n) or 1))
	end },
	{ "/attributs", "/stats", function(p)
		local l = {}
		for _, cat in ipairs(C.CATEGORIES) do
			local t = {}
			for _, a in ipairs(cat.attributs) do table.insert(t, a.nom .. " " .. R.niveau(p, a.id)) end
			table.insert(l, cat.nom .. " : " .. table.concat(t, ", "))
		end
		return table.concat(l, "\n") .. ("\nPoints : %d"):format(p:GetAttribute("ClassePoints") or 0)
	end, admin = true },
	{ "/points", "", function(p, reste)
		local n = tonumber(reste)
		if not n or n ~= n then return "/points suivi d'un nombre" end
		return select(2, donnerPoints(p, math.floor(math.clamp(n, -1e6, 1e6))))
	end, admin = true },
	{ "/rang", "/rank", function(p, reste) return select(2, changerRang(p, tonumber(reste))) end, admin = true },
	{ "/reinit", "", function(p) return select(2, reinitialiser(p)) end, admin = true },
}
for _, c in ipairs(COMMANDES) do
	local cmd = Instance.new("TextChatCommand")
	cmd.Name = "Classes_" .. c[1]:sub(2)
	cmd.PrimaryAlias, cmd.SecondaryAlias = c[1], c[2]
	cmd.Triggered:Connect(function(source, texte)
		local p = Players:GetPlayerByUserId(source.UserId)
		if not (p and profils[p]) then return end
		if c.admin and not estAdmin(p) then return dire(p, "Commande réservée aux admins.") end
		dire(p, c[3](p, texte:match("^%S+%s+(.-)%s*$") or ""))
	end)
	cmd.Parent = TextChatService
end

-- ===== PRÉSENTOIRS : les armes de chaque classe, exposées en arc devant le spawn =====
-- lames plantées dans le sol, le reste debout ; aucun modèle ajouté au jeu (copies des armes existantes)
local DE_PROFIL = { Axe = true, Bow = true } -- tournées d'un quart de tour : fer de hache et arc visibles depuis le spawn
local PLANTEE = { ArmingSword = true, Sword = true, Dagger = true, Rapier = true }
local function exposer(nom, sol, cote, parent)
	local src = modeleArme(nom)
	if not src then return end
	local m = Instance.new("Model")
	m.Name = nom
	local copie = src:Clone()
	for _, d in ipairs(copie:GetDescendants()) do if d:IsA("LuaSourceContainer") then d:Destroy() end end
	for _, x in ipairs(copie:GetChildren()) do x.Parent = m end
	copie:Destroy()
	m.PrimaryPart = m:FindFirstChild("Handle")
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("BasePart") then d.Anchored, d.CanCollide, d.CanTouch, d.CanQuery = true, false, false, false end
	end
	local plantee = PLANTEE[src:GetAttribute("WeaponType")]
	m:PivotTo(sol * CFrame.new(cote, 0, 0) * CFrame.Angles(plantee and math.pi or 0, 0, math.rad(cote * 8))
		* CFrame.Angles(0, DE_PROFIL[src:GetAttribute("WeaponType")] and math.pi / 2 or 0, 0))
	local bas = math.huge -- point visible le plus bas, posé au sol (lames : enfoncées de 0,35)
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("BasePart") and d.Transparency < 1 then
			local s, cf = d.Size / 2, d.CFrame
			bas = math.min(bas, d.Position.Y - math.abs(cf.RightVector.Y) * s.X - math.abs(cf.UpVector.Y) * s.Y - math.abs(cf.LookVector.Y) * s.Z)
		end
	end
	m:PivotTo(m:GetPivot() + Vector3.new(0, sol.Position.Y - bas - (plantee and 0.35 or 0), 0))
	m.Parent = parent
end
local function presentoirs()
	local spawn = workspace:FindFirstChildWhichIsA("SpawnLocation", true)
	if not (C.ACTIVER_PRESENTOIRS and spawn) then return end
	local racine = Instance.new("Folder")
	racine.Name = "ChoixClasse"
	local n = #C.CLASSES
	for i, cl in ipairs(C.CLASSES) do
		local a = math.rad((i - (n + 1) / 2) * C.PRESENTOIRS.angle)
		local p = (spawn.CFrame * CFrame.Angles(0, -a, 0) * CFrame.new(0, 0, -C.PRESENTOIRS.rayon)).Position
		local hit = workspace:Raycast(p + Vector3.new(0, 8, 0), Vector3.new(0, -30, 0))
		local y = hit and hit.Position.Y or spawn.Position.Y
		local pos = Vector3.new(p.X, y, p.Z)
		local sol = CFrame.lookAt(pos, Vector3.new(spawn.Position.X, y, spawn.Position.Z))
		local m = Instance.new("Model")
		m.Name = cl.id
		m.Parent = racine
		for k, arme in ipairs(cl.armes) do exposer(arme[1], sol, #cl.armes > 1 and (k - 1.5) * 1.6 or 0, m) end
		local zone = Instance.new("Part")
		zone.Name = "Zone"
		zone.Size, zone.CFrame, zone.Transparency = Vector3.new(1, 1, 1), sol + Vector3.new(0, 2, 0), 1
		zone.Anchored, zone.CanCollide, zone.CanTouch, zone.CanQuery = true, false, false, false
		zone.Parent = m
		local prompt = Instance.new("ProximityPrompt")
		prompt.ActionText, prompt.ObjectText = "Devenir " .. cl.nom, cl.nom
		prompt.KeyboardKeyCode = Enum.KeyCode.E
		prompt.MaxActivationDistance = 5
		prompt.RequiresLineOfSight = false
		prompt.Triggered:Connect(function(p) dire(p, select(2, choisir(p, cl.id))) end)
		prompt.Parent = zone
	end
	racine.Parent = workspace
end

-- ===== JOUEURS =====
local function arriver(p)
	if profils[p] then return end
	local pr = { classes = {}, rang = 1 }
	profils[p] = pr
	local ok, d = false, nil
	if store then
		for essai = 1, 3 do
			ok, d = pcall(function() return store:GetAsync("User_" .. p.UserId) end)
			if ok then break end
			task.wait(essai)
		end
	end
	if not p.Parent then profils[p] = nil return end
	if ok then
		local lu = nettoyer(d)
		pr.classe, pr.rang, pr.classes, pr.charge = lu.classe, lu.rang, lu.classes, true
	else
		warn("[Classes] lecture impossible, progression non sauvegardée pour " .. p.Name .. " : " .. tostring(d))
	end
	pr.pret = true
	publier(p)
	local function apparaitre(char)
		char:WaitForChild("Humanoid", 10)
		p:WaitForChild("Backpack", 10)
		if p.Character ~= char then return end
		vie(p, char)
		if pr.classe then equiper(p) end
	end
	p.CharacterAdded:Connect(apparaitre)
	if p.Character then task.spawn(apparaitre, p.Character) end
	if not pr.classe then dire(p, "Choisis ta classe : approche-toi d'une arme près du spawn (touche E), ou écris /classe.") end
end
Players.PlayerAdded:Connect(arriver)
for _, p in ipairs(Players:GetPlayers()) do task.spawn(arriver, p) end
Players.PlayerRemoving:Connect(function(p) sauver(p); profils[p] = nil end)
game:BindToClose(function()
	for p in pairs(profils) do task.spawn(sauver, p) end
	local t = os.clock()
	while enCours > 0 and os.clock() - t < 20 do task.wait() end
end)
task.spawn(function()
	while true do
		task.wait(120)
		for p in pairs(profils) do task.spawn(sauver, p) end
	end
end)
presentoirs()

-- ===== TEST (Studio seulement) : ServerStorage.TestClasses:Invoke(joueur, action, ...) =====
if RunService:IsStudio() then
	local bf = Instance.new("BindableFunction")
	bf.Name = "TestClasses"
	bf.OnInvoke = function(p, action, a, b)
		local f = ({ choisir = choisir, ameliorer = ameliorer, reinit = reinitialiser, points = donnerPoints, rang = changerRang })[action]
		if action == "commande" then
			for _, c in ipairs(COMMANDES) do if c[1] == a then return c[3](p, b or "") end end
		end
		return f and f(p, a, b)
	end
	bf.Parent = SS
end
