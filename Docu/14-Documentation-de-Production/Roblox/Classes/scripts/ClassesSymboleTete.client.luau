-- ClassesSymboleTete : symbole 3D au-dessus de la tête de chaque joueur, selon le niveau général de sa classe (TEMPORAIRE).
-- Attribut lu sur le Player : SymboleIndex (1 à 11, ClassesServer). Modèles faits dans Blender : ReplicatedStorage.Classes.Symboles.
-- Tout est local (rien n'est répliqué). Couper : ClassesConfig.SYMBOLE_TETE = false.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local dossier = game:GetService("ReplicatedStorage"):WaitForChild("Classes")
local C = require(dossier:WaitForChild("ClassesConfig"))
if not C.SYMBOLE_TETE then return end
local MODELES = dossier:WaitForChild("Symboles")

-- ===== RÉGLAGES =====
local HAUTEUR = 1.75      -- studs entre le centre de la tête et le centre du symbole
local TAILLE = 0.5        -- échelle des modèles (2 studs dans Blender)
local DISTANCE_MAX = 80   -- au-delà : caché
local BALANCE = 0.38      -- amplitude (radians) du lent balancement de droite à gauche

local suivis = {} -- [Player] = { index, modele, pieces = { {part, rel, taille, nom} }, depuis }

local function retirer(p)
	local s = suivis[p]
	if s and s.modele then s.modele:Destroy() end
	suivis[p] = nil
end
local function creer(p, index)
	retirer(p)
	local src = MODELES:FindFirstChild(tostring(index))
	if not src then return end
	local m = src:Clone()
	m.Name = "SymboleTete_" .. p.Name
	local s = { index = index, modele = m, pieces = {}, depuis = os.clock() }
	for _, d in ipairs(m:GetChildren()) do
		if d:IsA("BasePart") then table.insert(s.pieces, { part = d, rel = d.CFrame, taille = d.Size, nom = d.Name }) end
	end
	suivis[p] = s
	return s
end

RunService.RenderStepped:Connect(function()
	local cam = workspace.CurrentCamera.CFrame.Position
	local t = os.clock()
	for _, p in ipairs(Players:GetPlayers()) do
		local index = p:GetAttribute("SymboleIndex")
		local char = p.Character
		local tete = char and char:FindFirstChild("Head")
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		local visible = index and tete and hum and hum.Health > 0 and (tete.Position - cam).Magnitude <= DISTANCE_MAX
		local s = suivis[p]
		if not visible then
			if s and s.modele.Parent then s.modele.Parent = nil end
		else
			if not s or s.index ~= index then s = creer(p, index) end
			if s then
				if not s.modele.Parent then s.modele.Parent = workspace end
				-- apparition / changement de symbole : il grandit avec un léger dépassement
				local u = math.clamp((t - s.depuis) / 0.45, 0, 1)
				local k = TAILLE * (1 + 2.2 * (u - 1) ^ 3 + 1.2 * (u - 1) ^ 2)
				local pos = tete.Position + Vector3.new(0, HAUTEUR + 0.05 * math.sin(t * 1.6), 0)
				local base = CFrame.lookAt(pos, Vector3.new(cam.X, pos.Y, cam.Z) + Vector3.new(0, 0, 1e-3)) * CFrame.Angles(0, BALANCE * math.sin(t * 0.8), 0) -- face avant des modèles = -Z
				for _, x in ipairs(s.pieces) do
					local rel, e = x.rel, k
					if x.nom == "Couronne" then -- éclipse animée : la couronne tourne et respire
						rel = CFrame.Angles(0, 0, t * 0.22) * rel
						e = k * (1 + 0.035 * math.sin(t * 2.1))
					elseif x.nom == "Fragments" then -- les éclats dérivent dans l'autre sens
						rel = CFrame.Angles(0, 0, -t * 0.12) * rel
						e = k * (1 + 0.05 * math.sin(t * 0.9))
					elseif index == 10 then rel = CFrame.Angles(0, 0, t * 0.12) * rel end -- soleil
					x.part.Size = x.taille * math.max(e, 0.01)
					x.part.CFrame = base * (rel.Rotation + rel.Position * k)
				end
			end
		end
	end
end)
Players.PlayerRemoving:Connect(retirer)
