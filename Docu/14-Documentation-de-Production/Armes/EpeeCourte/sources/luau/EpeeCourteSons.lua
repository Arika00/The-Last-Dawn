-- Sifflements propres à l'épée d'armes (synthétisés pour D'EN HAUT : son_epee.py). Le souffle culmine quand la pointe va le plus vite.
local EC = require(game:GetService("ReplicatedStorage").Combat.EpeeCourteCle)
local M = {}
local TAILLE = { "rbxassetid://78845986479813", "rbxassetid://90196629982972", "rbxassetid://79305127664108" }
local LOURD, ESTOC = { "rbxassetid://99911703527634" }, { "rbxassetid://89820101469691" }
-- pointe : instant du geste (s) où la lame va le plus vite ; pic : instant du son où il est le plus fort ; avant : on l'entend monter depuis (s)
local COUPS = {
	DROITE = { TAILLE, pointe = .45, vol = .62 }, GAUCHE = { TAILLE, pointe = .48, vol = .62 }, HAUT = { TAILLE, pointe = .45, vol = .68, vit = .94 },
	ESTOC = { ESTOC, pointe = .42, pic = .10, avant = .06, vol = .6 },
	E = { TAILLE, pointe = .74, vol = .72, vit = .92 }, IMPARABLE = { LOURD, pointe = .89, pic = .26, avant = .16, vol = .95 },
	SAUT = { TAILLE, pointe = .54, vol = .72, vit = .88 }, DOS = { TAILLE, pointe = .49, vol = .66 },
}
local tour, pret = 0, {} -- pret : sons réellement chargés ; tant qu'un son ne l'est pas, l'ancien sifflement joue
task.spawn(function()
	local t = {}
	for _, l in { TAILLE, LOURD, ESTOC } do for _, id in l do local s = Instance.new("Sound") s.SoundId = id s.Name = "PrechargeEpee" s.Volume = 0 s.Parent = script t[#t + 1] = s end end
	pcall(function() game:GetService("ContentProvider"):PreloadAsync(t) end)
	for _ = 1, 20 do
		for _, s in t do if s.TimeLength > 0 then pret[s.SoundId] = true end end
		task.wait(.5)
	end
end)
-- à chaque image du coup ; rend vrai si l'arme s'occupe du son
function M.tick(act, p, root)
	local a = act.anim
	local c = a.epeeCourte and COUPS[a.epeeCourte]
	if not c or a.feinte or not pret[c[1][1]] then return false end
	if act.ecSon or not root then return true end
	local pic, avant = c.pic or .15, c.avant or .09
	local t = (a.enLeger and a.enLeger(math.min(p, 1)) or p) * EC.duree(a.epeeCourte)
	if t < c.pointe - avant then return true end
	act.ecSon = true
	if t > c.pointe + .12 then return true end
	tour += 1
	local s = Instance.new("Sound")
	s.SoundId = c[1][tour % #c[1] + 1]
	s.Volume = c.vol
	s.PlaybackSpeed = (c.vit or 1) * (.96 + math.random() * .08) / math.clamp(act.slow or 1, 1, 1.25)
	s.RollOffMaxDistance = 90
	s.TimePosition = pic - avant
	s.Parent = root
	s:Play()
	game:GetService("Debris"):AddItem(s, 3)
	return true
end
return M
