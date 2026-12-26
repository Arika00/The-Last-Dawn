-- Enchaînements de l'épée courte : dès qu'un coup est en attente, la lame file de l'endroit où elle est vers l'armement du suivant, dans tous les sens, en
-- gardant sa vitesse (EpeeCourteCle.passage). Le moment des coups ne change pas (chainAt de CombatConfig) : seule la pose affichée change.
local RS = game:GetService("ReplicatedStorage")
local EC = require(RS.Combat.EpeeCourteCle)
local CR = require(RS.Combat.CombatRules)
local M = {}
local AXES = { DROITE = true, GAUCHE = true, HAUT = true }
local ARME = .28 -- s : instant du coup suivant où le passage lui rend la main (lame armée)
local SPECIAUX = { E = .16, IMPARABLE = .3, ESTOC = .28 } -- un coup léger file aussi vers le E (Warden : léger puis coup d'épaule), les deux clics et l'estoc
local SORTE = { technique = "E", signature = "IMPARABLE", thrust = "ESTOC" }
local GENRE = { E = "technique", IMPARABLE = "signature", ESTOC = "thrust" }
local DEBUT = { E = .92, IMPARABLE = 1.06, SAUT = .72, DOS = .74 } -- s : à partir de là la lame peut repartir (fin d'accompagnement) ; coups légers : .56
local function ok(a) return a and a.epeeCourte end
local function duree(act) return act.anim.dur * (act.slow or 1) end
-- temps du geste Blender (s) <-> part de l'animation (la riposte est le même geste, armement plus court)
local function tClip(a, p) return (a.enLeger and a.enLeger(math.min(p, 1)) or p) * EC.duree(a.epeeCourte) end
local function part(a, t) local u = t / EC.duree(a.epeeCourte) return a.enRiposte and a.enRiposte(u) or u end
local function finChaine(a) -- moment où le coup suivant peut partir (même calcul que le serveur)
	if a.akind == "technique" or a.akind == "signature" then return 1 end
	if a.akind == "saut" or a.akind == "dos" then return a.fw + a.fa + (1 - a.fw - a.fa) * (CR.timing("ArmingSword", a.akind).chainAt or CR.Config.CHAIN_AT or 1) end
	local W = CR.Config.WEAPONS.ArmingSword
	return a.fw + a.fa + (1 - a.fw - a.fa) * (((a.akind == "thrust" and W.thrust) or W.light).chainAt or CR.Config.CHAIN_AT or 1)
end
-- où en est la lame affichée : passage en cours ou geste
local function etat(act, now)
	local r = act.ecFin or act.ecR
	if r and now - r.t0 < r.p.T then return r.p.etat(now - r.t0) end
	return EC.etat(act.anim.epeeCourte, tClip(act.anim, math.min((now - act.start) / duree(act), 1)))
end
function M.queue(act, me, model, tool)
	if not act or not ok(act.anim) or not tool then return end
	act.ecCible = function()
		local b = me.buffered
		if not b or tool.Parent ~= model then return nil end
		if SORTE[b.kind] then return AXES[act.anim.epeeCourte] and SORTE[b.kind] or nil end
		if b.kind ~= "light" then return nil end
		return b.axe or me.gdir
	end
end
function M.link(prev, act, now)
	if prev and ok(act.anim) and prev.anim.reactionEpee then act.blendIn = .14 end -- riposte juste après une parade ou un blocage : la lame part d'où elle est
	if not prev or not ok(prev.anim) or not ok(act.anim) then return end
	local vers = act.anim.epeeCourte
	if not (AXES[vers] or SPECIAUX[vers] and AXES[prev.anim.epeeCourte]) then return end
	local arme = SPECIAUX[vers] or ARME
	local t = tClip(prev.anim, math.min((now - prev.start) / duree(prev), 1))
	if t < (DEBUT[prev.anim.epeeCourte] or .5) or now - prev.start > duree(prev) + .2 then return end
	local a = act.anim
	act.ecR = { t0 = now, p = EC.passage(etat(prev, now), vers, arme, part(a, arme) * duree(act)) }
	act.ecLie = true
end
-- ===== HORS GARDE : les gestes sont dessinés depuis la garde ; donnés arme basse, la lame part de la tenue de repos et y revient, sans passer par la garde =====
local RETOUR = { DROITE = .3, GAUCHE = .3, HAUT = .3, IMPARABLE = .36, E = .3, ESTOC = .34 } -- s avant la fin : la lame quitte l'accompagnement pour la tenue
local function droit(act, pose) -- arme basse, l'avant-bras gauche n'a pas le demi-tour qu'il a en garde
	local b = act.ecBas or 0
	if b > 0 then pose.LE = pose.LE * CFrame.Angles(0, math.pi * b, 0) end
	return pose
end
-- feinte arme basse : le coup est retenu (la main recule, le poids passe en arrière), puis la lame redescend dans la tenue
function M.feinte(act, now)
	if not act or not ok(act.anim) or not act.ecHors or act.ecBas < .5 or act.anim.epeeCourte == "SAUT" or act.anim.epeeCourte == "DOS" then return end
	local dur, n, K = .42, 26, {}
	local b = { pz = .26, py = .05, th = 8, gz = -.2, bz = .14, by = -.08, ca = 5 }
	if act.anim.epeeCourte == "HAUT" then b.px, b.pz, b.cr = .3, -.12, .6 end -- la main redescend devant l'épaule, pas dedans
	local r = EC.passage(etat(act, now), "SAUT", EC.duree("SAUT"), dur, b)
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = r.pose(i / (n - 1) * dur) } end
	return { dur = dur, keys = K, cfKeys = true, blendIn = .001, blendOut = .1, feinte = true, reactionEpee = true }
end
local function posture(s, char, now) -- à l'arrêt, la posture de repos est déjà là sous la fin du geste
	local r = char:FindFirstChild("HumanoidRootPart")
	if r and (r.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude < .5 then s.tR, s.tT = 1, now - 1 end
end
function M.horsGarde(s, act, p, adur, pose, w, bo, char, now)
	local a = act.anim
	if act.ecOk == nil then
		act.ecOk = not char:FindFirstChild("BouclierBras") and (a.epeeCourte or a.reactionEpee or a.brise) and true or false
		act.ecHors = act.ecOk and s.guardW < .5 -- donné arme basse
	end
	if not act.ecOk then return pose, w end
	local nom = a.epeeCourte
	local bas = 1 - math.clamp(s.guardW, 0, 1) -- 1 : arme basse
	if not act.ecHors and bas > 0 then -- garde brisée ou lâchée en plein geste : le bras gauche se détend en 0,35 s, pas d'un coup
		act.ecBasT = act.ecBasT or now
		bas = math.min(bas, EC.doux((now - act.ecBasT) / .35))
	end
	act.ecBas = bas
	local d0, d1 = a.feinte and .001 or a.akind and .12 or .16, a.feinte and .32 or .22
	if not act.ecHors then -- donné en garde
		if bas <= 0 then return pose, w end
		if act.ecTard == nil then act.ecTard = p > (RETOUR[nom] and part(a, EC.duree(nom) - RETOUR[nom]) or .7) + .02 end
		if act.ecTard then act.ecBas = 0 return pose, w end -- la garde tombe quand le geste est déjà revenu en garde : elle s'abaisse d'elle-même ensuite
	end
	pose = table.clone(pose)
	if nom ~= "SAUT" and nom ~= "DOS" and pose.LE then droit(act, pose) end
	if RETOUR[nom] and bas > 0 then
		if act.ecHors and not act.ecR and not act.ecParti then -- départ : de la tenue à l'armement
			local arme = SPECIAUX[nom] or ARME
			act.ecR = { t0 = act.start, p = EC.passage(EC.repos(), nom, arme, part(a, arme) * duree(act)) }
		end
		act.ecParti = true
		local p1 = part(a, EC.duree(nom) - RETOUR[nom])
		if p > p1 and not act.ecDest then -- retour : de l'accompagnement à la tenue
			if not act.ecFin then
				act.ecFin = { t0 = now, p = EC.passage(EC.etat(nom, tClip(a, p)), "SAUT", EC.duree("SAUT"), (1 - p) * adur) }
				posture(s, char, now)
			end
			local f = droit(act, act.ecFin.p.pose(now - act.ecFin.t0))
			for j, c in pairs(f) do if pose[j] then pose[j] = c:Lerp(pose[j], 1 - bas) end end
		end
	end
	if (a.feinte or nom == "SAUT" or nom == "DOS") and bas > .5 and p > .5 and not act.ecFin2 then act.ecFin2 = true posture(s, char, now) end
	act.ecW = not act.ecHors and (p > .3 and 1 or w) or act.ecLie and 1 or EC.doux(p * adur / d0)
	return pose, math.min(act.ecW, bas > .5 and EC.doux((1 - p) * adur / d1) or math.clamp((1 - p) / bo, 0, 1))
end
function M.fin(act) return act.ecDest and 1 + .18 / duree(act) or 1 end
function M.frame(act, p, pose, w, now, envoyer)
	local a = act.anim
	if not ok(a) then return pose, w end
	local r = act.ecR
	if not act.ecDest and r and now - r.t0 < r.p.T then pose, w = droit(act, r.p.pose(now - r.t0)), act.ecHors and act.ecW or 1 end
	local t = tClip(a, p)
	local dest = t >= (DEBUT[a.epeeCourte] or .56) and (act.ecCible and act.ecCible() or act.grReseau) or nil
	if dest and not AXES[dest] and not SPECIAUX[dest] then dest = nil end
	if dest ~= act.ecDest then
		if dest then
			local arme = SPECIAUX[dest] or ARME
			local suiv = CR.timing("ArmingSword", GENRE[dest] or "light").total
			local T = math.max(finChaine(a) - p, 0) * duree(act) + arme / EC.duree(dest) * suiv
			local E = etat(act, now)
			act.ecR = { t0 = now, p = EC.passage(E, dest, arme, T) }
			if envoyer and AXES[dest] then envoyer(dest) end
		else act.ecR = nil end
		act.ecDest = dest
	end
	if dest then return droit(act, act.ecR.p.pose(now - act.ecR.t0)), 1 end
	return pose, w
end
return M
