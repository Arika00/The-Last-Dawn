-- ClassesProgression : fenêtre d'amélioration de la classe (touche N), payée en pièces d'argent.
-- Arbre propre à chaque classe (5 branches). Aucun niveau chiffré n'est montré : seulement les symboles (échelle cachée sur 100).
-- On prépare ses améliorations (+ / -), le total s'affiche, puis on paie. Le serveur (ClassesServer) recalcule tout.
-- Le curseur est libéré par ThirdPersonCamera (CameraConfig.CURSOR_WINDOWS).
local Players = game:GetService("Players")
local UIS = game:GetService("UserInputService")
local TweenService = game:GetService("TweenService")
local Lighting = game:GetService("Lighting")
local RS = game:GetService("ReplicatedStorage")

local K = require(RS:WaitForChild("UI"):WaitForChild("LosangeKit"))
local dossier = RS:WaitForChild("Classes")
local R = require(dossier:WaitForChild("ClassesRules"))
local C = R.Config
local action = dossier:WaitForChild("Action")
local player = Players.LocalPlayer

-- ===================== RÉGLAGES =====================
local TOUCHE = Enum.KeyCode.N
local L, H = 1084, 620        -- taille de la fenêtre (référence 1280 x 720)
local X0, COL, PAS_COL = 276, 154, 160 -- branches : départ, largeur, écart
local Y0, PAS = 84, 68        -- attributs : départ, écart
local hex = Color3.fromHex
local CHARBON, FER, PIERRE, IVOIRE, AMBRE = hex("171917"), hex("292B28"), hex("8C8A7E"), hex("D8D1BC"), hex("C98A45")
local VIDE, ETEINT, ROUGE = hex("3B3D36"), hex("0D0E0C"), hex("C25B45")
-- montants : la police du jeu (Caesar Dressing) dessine le 8 comme un X et le 0 comme un losange, illisible pour un prix
local CHIFFRES = Font.new("rbxasset://fonts/families/Merriweather.json", Enum.FontWeight.Bold)
local G, D, M = Enum.TextXAlignment.Left, Enum.TextXAlignment.Right, Enum.TextXAlignment.Center

-- ===================== OUTILS =====================
local function icone(parent, n, x, y, t, z)
	local i = K.new("ImageLabel", { BackgroundTransparency = 1, Image = C.ATLAS, ImageRectSize = Vector2.new(256, 256),
		Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(t, t), ZIndex = z or 2 }, parent)
	i.ImageRectOffset = Vector2.new((n - 1) % 4 * 256, (n - 1) // 4 * 256)
	return i
end
local function symbole(i, n) i.ImageRectOffset = Vector2.new((n - 1) % 4 * 256, (n - 1) // 4 * 256) end
local function texte(parent, t, x, y, w, h, taille, couleur, aligne)
	local l = K.label(parent, t, x, y, w, h, taille, couleur or IVOIRE, aligne or G, 3)
	return l
end
-- texte qui rétrécit au lieu de déborder
local function ajuste(l, maxi) l.TextScaled = true; K.new("UITextSizeConstraint", { MaxTextSize = maxi, MinTextSize = 8 }, l) return l end
local function nombre(n)
	local s = tostring(math.floor(n))
	repeat local k; s, k = s:gsub("^(%d+)(%d%d%d)", "%1 %2") until k == 0
	return s
end
local function bouton(parent, t, x, y, w, h, taille)
	local b = K.new("TextButton", { Position = UDim2.fromOffset(x, y), Size = UDim2.fromOffset(w, h), BackgroundColor3 = FER,
		AutoButtonColor = false, Text = K.txt(t), FontFace = K.FONT, TextSize = taille, TextColor3 = IVOIRE, ZIndex = 3 }, parent)
	K.new("UICorner", { CornerRadius = UDim.new(0, 3) }, b)
	local o = { b = b, actif = true, fort = false }
	function o.maj(actif, fort)
		o.actif, o.fort = actif, fort
		b.BackgroundColor3 = (actif and fort) and AMBRE or FER
		b.TextColor3 = not actif and hex("5E5D54") or (fort and hex("1B140B") or IVOIRE)
	end
	b.MouseEnter:Connect(function() if o.actif then b.BackgroundColor3 = o.fort and hex("DDA35C") or hex("3C3E39") end end)
	b.MouseLeave:Connect(function() o.maj(o.actif, o.fort) end)
	return o
end

-- ===================== FENÊTRE =====================
local gui = K.new("ScreenGui", { Name = "ClassesProgression", ResetOnSpawn = false, IgnoreGuiInset = true, DisplayOrder = 60,
	ZIndexBehavior = Enum.ZIndexBehavior.Sibling, Enabled = false }, player:WaitForChild("PlayerGui"))
local cadre = K.new("Frame", { Name = "Fenetre", AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5),
	Size = UDim2.fromOffset(L, H), BackgroundColor3 = CHARBON, BackgroundTransparency = 0 }, gui)
K.new("UICorner", { CornerRadius = UDim.new(0, 4) }, cadre)
local echelle = K.new("UIScale", {}, cadre)
-- bloque les clics vers le jeu
K.new("TextButton", { BackgroundTransparency = 1, Text = "", Size = UDim2.fromScale(1, 1), AutoButtonColor = false, ZIndex = 1 }, cadre)

-- ----- colonne de gauche : la classe -----
local gauche = K.box(cadre, 0, 0, 250, H, hex("20221F"), 0, 1)
K.new("UIGradient", { Rotation = 90, Color = ColorSequence.new(hex("FFFFFF"), hex("9A9A9A")) }, gauche)
local nomClasse = ajuste(texte(gauche, "", 15, 20, 220, 36, 32, IVOIRE, M), 32)
local grand = icone(gauche, 1, 45, 62, 160)
local nomSymbole = ajuste(texte(gauche, "", 15, 228, 220, 24, 20, AMBRE, M), 20)
local fondPart = K.box(gauche, 40, 260, 144, 5, VIDE, 0, 2)
local part = K.box(fondPart, 0, 0, 0, 5, AMBRE, 0, 3)
local suivant = icone(gauche, 2, 190, 248, 28)
local echelons = {}
for i = 1, #C.SYMBOLES do
	local rang = i <= 6 and 0 or 1
	local col = rang == 0 and i - 1 or i - 7
	echelons[i] = icone(gauche, i, 16 + rang * 18 + col * 37, 292 + rang * 40, 33)
end
local curseur = K.new("Frame", { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromOffset(6, 6), Rotation = 45, BackgroundColor3 = AMBRE, ZIndex = 4 }, gauche)
texte(gauche, "Spécialités de la classe", 15, 392, 220, 18, 14, PIERRE, M)
local special = {}
for i = 1, 3 do special[i] = ajuste(texte(gauche, "", 15, 392 + i * 25, 220, 22, 18, IVOIRE, M), 18) end
K.box(gauche, 40, 520, 170, 1, PIERRE, 0.6, 2)
icone(gauche, 12, 40, 540, 48)
local bourse = ajuste(texte(gauche, "0", 98, 538, 140, 28, 24, IVOIRE), 24)
bourse.FontFace = CHIFFRES
texte(gauche, "Pièces d'argent", 98, 566, 140, 18, 14, PIERRE)

local vide = texte(cadre, "Choisis d'abord une classe : approche-toi d'une arme près du spawn.", X0, 270, 790, 40, 22, PIERRE, M)
vide.TextWrapped = true
local fermer = bouton(cadre, "X", L - 34, 8, 26, 26, 16)

-- ----- arbre : 5 branches -----
local arbre = K.new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 2 }, cadre)
local noeuds = {} -- [branche][rang] = éléments
for b, cat in ipairs(C.CATEGORIES) do
	local x = X0 + (b - 1) * PAS_COL
	local teinte = hex(C.COULEURS[cat.id])
	ajuste(texte(arbre, cat.nom, x, 38, COL - 6, 22, 16, IVOIRE), 16)
	K.box(arbre, x, 64, COL - 10, 2, teinte, 0, 2)
	noeuds[b] = {}
	for i = 1, #cat.attributs do
		local n = { teinte = teinte }
		local y = Y0 + (i - 1) * PAS
		if i > 1 then n.lien = K.box(arbre, x + 23, y - 20, 2, 18, VIDE, 0, 2) end
		n.b = K.new("TextButton", { Text = "", AutoButtonColor = false, Position = UDim2.fromOffset(x - 4, y - 4), Size = UDim2.fromOffset(COL, 58),
			BackgroundColor3 = hex("4A4334"), BackgroundTransparency = 1, ZIndex = 2 }, arbre)
		K.new("UICorner", { CornerRadius = UDim.new(0, 4) }, n.b)
		n.ico = icone(n.b, 1, 6, 6, 42, 3)
		n.nom = ajuste(texte(n.b, "", 54, 4, COL - 58, 18, 15), 15)
		n.seg = {}
		for k = 1, #C.SYMBOLES do
			local f = K.box(n.b, 54 + (k - 1) * 9, 27, 7, 7, VIDE, 0, 3)
			n.seg[k] = { fond = f, prevu = K.box(f, 0, 0, 0, 7, AMBRE, 0, 4), plein = K.box(f, 0, 0, 0, 7, IVOIRE, 0, 5) }
		end
		n.piece = icone(n.b, 12, 54, 38, 14, 3)
		n.prix = texte(n.b, "", 72, 37, COL - 75, 16, 13, PIERRE)
		noeuds[b][i] = n
	end
end

-- ----- bas : attribut choisi et paiement -----
K.box(cadre, X0, 494, 790, 1, PIERRE, 0.65, 2)
local bas = K.new("Frame", { BackgroundTransparency = 1, Position = UDim2.fromOffset(X0, 500), Size = UDim2.fromOffset(790, 116), ZIndex = 2 }, cadre)
local dNom = texte(bas, "", 0, 6, 380, 26, 22)
local dTexte = texte(bas, "", 0, 34, 390, 36, 15, PIERRE)
dTexte.TextWrapped = true
dTexte.TextYAlignment = Enum.TextYAlignment.Top
local dEtat = ajuste(texte(bas, "", 0, 80, 390, 22, 16, AMBRE), 16)
local bMoins = bouton(bas, "-", 410, 8, 44, 40, 26)
local bPlus = bouton(bas, "+", 460, 8, 44, 40, 26)
local bSuiv = bouton(bas, "Symbole suivant", 510, 8, 270, 40, 17)
icone(bas, 12, 410, 62, 34, 3)
local total = ajuste(texte(bas, "0", 450, 64, 98, 30, 22), 22)
total.FontFace = CHIFFRES
local bAnnuler = bouton(bas, "Annuler", 552, 60, 92, 40, 16)
local bPayer = bouton(bas, "Améliorer", 650, 60, 130, 40, 18)

-- ===================== ÉTAT =====================
local prevu = {}      -- [attribut] = niveau préparé, pas encore payé
local choisi          -- attribut sélectionné
local message         -- { texte, couleur }
local enAchat = false

local function classe() return R.CLASSE[player:GetAttribute("Classe") or ""] end
local function reel(id) return R.niveau(player, id) end
local function niv(id) return prevu[id] or reel(id) end
local function coutPrevu()
	local cl, s = classe(), 0
	if cl then for id, n in pairs(prevu) do s += R.prixTotal(cl.id, id, reel(id), n) end end
	return s
end
local function argent() return player:GetAttribute("PiecesArgent") or 0 end
-- un attribut préparé dont le précédent est redescendu n'est plus permis
local function nettoyer()
	local cl = classe()
	if not cl then prevu = {} return end
	local encore = true
	while encore do
		encore = false
		for id, n in pairs(prevu) do
			if n <= reel(id) or not R.ouvert(cl.id, id, niv) then prevu[id] = nil; encore = true break end
		end
	end
end

local function dessiner()
	local cl = classe()
	arbre.Visible, bas.Visible, vide.Visible = cl ~= nil, cl ~= nil, cl == nil
	bourse.Text = nombre(argent())
	nomClasse.Text = cl and K.txt(cl.nom) or ""
	for _, o in ipairs({ grand, nomSymbole, fondPart, suivant, curseur }) do o.Visible = cl ~= nil end
	for i = 1, 3 do special[i].Text = "" end
	if not cl then
		for _, e in ipairs(echelons) do e.ImageColor3 = ETEINT end
		return
	end
	-- symbole général (celui qu'on aurait après paiement)
	local nom, k, p = R.symbole(R.general(cl.id, niv))
	symbole(grand, k)
	nomSymbole.Text = K.txt(nom)
	part.Size = UDim2.new(p, 0, 1, 0)
	suivant.Visible = k < #C.SYMBOLES
	symbole(suivant, math.min(k + 1, #C.SYMBOLES))
	for i, e in ipairs(echelons) do
		e.ImageColor3 = i <= k and Color3.new(1, 1, 1) or ETEINT
		e.ImageTransparency = i <= k and 0 or 0.25
		if i == k then curseur.Position = e.Position + UDim2.fromOffset(16, 37) end
	end
	local ns = 0
	for _, a in ipairs(R.ORDRE) do
		if cl.max[a.id] == C.NIVEAU_MAX and ns < 3 then ns += 1; special[ns].Text = K.txt(a.nom) end
	end
	-- arbre
	for b, br in ipairs(cl.arbre) do
		for i, a in ipairs(br.attributs) do
			local n = noeuds[b][i]
			n.id = a.id
			local r, v, cap = reel(a.id), niv(a.id), cl.max[a.id]
			local ouvert = R.ouvert(cl.id, a.id, niv)
			local ks, fr = R.segment(v)
			local kr, frr = R.segment(r)
			local kc = R.segment(cap)
			n.nom.Text = K.txt(a.nom)
			n.nom.TextColor3 = ouvert and (cap == C.NIVEAU_MAX and AMBRE or IVOIRE) or hex("6A6960")
			symbole(n.ico, ks)
			n.ico.ImageColor3 = ouvert and Color3.new(1, 1, 1) or hex("2B2C28")
			for j, s in ipairs(n.seg) do
				s.fond.Visible = j <= kc -- rien après le plafond de la classe
				s.fond.BackgroundTransparency = ouvert and 0 or 0.45
				local function largeur(kk, f) return UDim2.new(j < kk and 1 or (j == kk and f or 0), 0, 1, 0) end
				s.plein.Size = ouvert and largeur(kr, frr) or UDim2.new()
				s.prevu.Size = ouvert and largeur(ks, fr) or UDim2.new()
			end
			if n.lien then n.lien.BackgroundColor3 = ouvert and n.teinte or VIDE end
			local aPrix = ouvert and v < cap
			n.piece.Visible = aPrix
			n.prix.Position = UDim2.fromOffset(aPrix and 71 or 54, 37)
			n.prix.FontFace = aPrix and CHIFFRES or K.FONT
			n.prix.Text = K.txt(aPrix and nombre(R.prix(cl.id, a.id, v + 1)) or (ouvert and "Plafond atteint" or "Fermé"))
			n.b.BackgroundTransparency = choisi == a.id and 0.6 or 1
		end
	end
	-- attribut choisi
	if not choisi then choisi = cl.arbre[1].attributs[1].id return dessiner() end
	local a, cap, v = R.ATTRIBUTS[choisi], cl.max[choisi], niv(choisi)
	local ouvert, avant = R.ouvert(cl.id, choisi, niv)
	dNom.Text = K.txt(a.nom)
	dTexte.Text = K.txt(C.DESCRIPTIONS[choisi] or "")
	local reste = argent() - coutPrevu()
	local nomA, nomC = R.symbole(v), R.symbole(cap)
	local etat, coul = nomA .. "  ·  plafond : " .. nomC, PIERRE
	if not ouvert then etat, coul = "S'ouvre avec " .. R.ATTRIBUTS[avant].nom .. " au symbole " .. R.symbole(C.SEUIL_DEBLOCAGE), AMBRE
	elseif v >= cap then etat, coul = "Plafond de la classe atteint : " .. nomC, AMBRE end
	if message then etat, coul = message[1], message[2] end
	dEtat.Text, dEtat.TextColor3 = K.txt(etat), coul
	bMoins.maj(prevu[choisi] ~= nil, false)
	bPlus.maj(ouvert and v < cap and R.prix(cl.id, choisi, v + 1) <= reste, false)
	bSuiv.maj(bPlus.actif, false)
	local c = coutPrevu()
	total.Text = nombre(c)
	total.TextColor3 = c > 0 and IVOIRE or PIERRE
	bAnnuler.maj(c > 0, false)
	bPayer.maj(c > 0 and not enAchat, true)
end

local function plus()
	local cl = classe()
	if not (cl and choisi) then return false end
	local v = niv(choisi)
	if not R.ouvert(cl.id, choisi, niv) or v >= cl.max[choisi] then return false end
	if coutPrevu() + R.prix(cl.id, choisi, v + 1) > argent() then
		message = { "Pas assez de pièces d'argent.", ROUGE }
		return false
	end
	message = nil
	prevu[choisi] = v + 1
	return true
end
local function moins()
	if not (choisi and prevu[choisi]) then return false end
	message = nil
	prevu[choisi] -= 1
	nettoyer()
	return true
end

-- maintien du bouton : répète de plus en plus vite
local function maintenir(o, f)
	local tenu = 0
	o.b.MouseButton1Down:Connect(function()
		tenu += 1
		local moi, attente = tenu, 0.32
		task.spawn(function()
			repeat
				local ok = f()
				dessiner()
				task.wait(attente)
				attente = math.max(0.05, attente * 0.7)
			until tenu ~= moi or not ok or not gui.Enabled
		end)
	end)
	UIS.InputEnded:Connect(function(i) if i.UserInputType == Enum.UserInputType.MouseButton1 or i.UserInputType == Enum.UserInputType.Touch then tenu += 1 end end)
end
maintenir(bPlus, plus)
maintenir(bMoins, moins)
bSuiv.b.Activated:Connect(function()
	if not choisi or not classe() then return end
	local k0 = R.segment(niv(choisi))
	while plus() do if R.segment(niv(choisi)) > k0 then break end end
	dessiner()
end)
bAnnuler.b.Activated:Connect(function() prevu, message = {}, nil; dessiner() end)
bPayer.b.Activated:Connect(function()
	if enAchat or next(prevu) == nil then return end
	enAchat = true
	dessiner()
	local ok, paye, texteR = pcall(function() return action:InvokeServer("Acheter", prevu) end)
	enAchat = false
	if ok and paye then prevu = {} end
	message = ok and { texteR, paye and AMBRE or ROUGE } or { "Le serveur ne répond pas.", ROUGE }
	nettoyer()
	dessiner()
end)
for _, br in ipairs(noeuds) do
	for _, n in ipairs(br) do
		n.b.Activated:Connect(function() choisi, message = n.id, nil; dessiner() end)
		n.b.MouseEnter:Connect(function() if choisi ~= n.id then n.b.BackgroundTransparency = 0.8 end end)
		n.b.MouseLeave:Connect(function() if choisi ~= n.id then n.b.BackgroundTransparency = 1 end end)
	end
end

-- ===================== OUVRIR / FERMER =====================
local flou = K.new("BlurEffect", { Name = "ClassesFlou", Size = 0 }, Lighting)
local ouvertF, taille = false, 1
local info = TweenInfo.new(0.18, Enum.EasingStyle.Quad)
local function ouvrir(v)
	if v == ouvertF then return end
	ouvertF = v
	if v then
		prevu, message = {}, nil
		local vp = workspace.CurrentCamera.ViewportSize
		taille = math.clamp(math.min(vp.X / 1160, vp.Y / 680), 0.4, 1.8)
		echelle.Scale = taille * 0.94
		dessiner()
		gui.Enabled = true
	end
	TweenService:Create(flou, info, { Size = v and 18 or 0 }):Play()
	if v then TweenService:Create(echelle, info, { Scale = taille }):Play() else gui.Enabled = false end
end
fermer.b.Activated:Connect(function() ouvrir(false) end)
UIS.InputBegan:Connect(function(input, traite)
	if traite or UIS:GetFocusedTextBox() then return end
	if input.KeyCode == TOUCHE then ouvrir(not ouvertF) end
end)
player:GetAttributeChangedSignal("Classe"):Connect(function() choisi, prevu, message = nil, {}, nil end)
local prevuMaj = false
player.AttributeChanged:Connect(function(a)
	if not ouvertF or prevuMaj or not (a == "Classe" or a == "PiecesArgent" or a:sub(1, 3) == "At_") then return end
	prevuMaj = true
	task.defer(function() prevuMaj = false; if ouvertF then nettoyer(); dessiner() end end)
end)
