-- Enchaînements de l'épée courte : dès qu'un coup est en attente, la lame file de l'endroit où elle est vers l'armement du suivant, dans tous les sens, en
-- gardant sa vitesse (EpeeCourteCle.passage). Le moment des coups ne change pas (chainAt de CombatConfig) : seule la pose affichée change.
local RS = game:GetService("ReplicatedStorage")
local EC = require(RS.Combat.EpeeCourteCle)
local CR = require(RS.Combat.CombatRules)
local M = {}
local AXES = { DROITE = true, GAUCHE = true, HAUT = true }
local ARME = .28 -- s : instant du coup suivant où le passage lui rend la main (lame armée)
local DEBUT = { E = .92, IMPARABLE = 1.06 } -- s : à partir de là la lame peut repartir (fin d'accompagnement) ; coups légers : .56
local function ok(a) return a and a.epeeCourte end
local function duree(act) return act.anim.dur * (act.slow or 1) end
-- temps du geste Blender (s) <-> part de l'animation (la riposte est le même geste, armement plus court)
local function tClip(a, p) return (a.enLeger and a.enLeger(math.min(p, 1)) or p) * EC.duree(a.epeeCourte) end
local function part(a, t) local u = t / EC.duree(a.epeeCourte) return a.enRiposte and a.enRiposte(u) or u end
local function finChaine(a) -- moment où le coup suivant peut partir (même calcul que le serveur)
	if a.akind == "technique" or a.akind == "signature" then return 1 end
	local W = CR.Config.WEAPONS.ArmingSword
	return a.fw + a.fa + (1 - a.fw - a.fa) * (((a.akind == "thrust" and W.thrust) or W.light).chainAt or CR.Config.CHAIN_AT or 1)
end
-- où en est la lame affichée : passage en cours ou geste
local function etat(act, now)
	local r = act.ecR
	if r and now - r.t0 < r.p.T then return r.p.etat(now - r.t0) end
	return EC.etat(act.anim.epeeCourte, tClip(act.anim, math.min((now - act.start) / duree(act), 1)))
end
function M.queue(act, me, model, tool)
	if not act or not ok(act.anim) or not tool then return end
	act.ecCible = function()
		local b = me.buffered
		if not b or b.kind ~= "light" or tool.Parent ~= model then return nil end
		return b.axe or me.gdir
	end
end
function M.link(prev, act, now)
	if not prev or not ok(prev.anim) or not ok(act.anim) or not AXES[act.anim.epeeCourte] then return end
	local t = tClip(prev.anim, math.min((now - prev.start) / duree(prev), 1))
	if t < (DEBUT[prev.anim.epeeCourte] or .5) or now - prev.start > duree(prev) + .2 then return end
	local a = act.anim
	act.ecR = { t0 = now, p = EC.passage(etat(prev, now), a.epeeCourte, ARME, part(a, ARME) * duree(act)) }
end
function M.fin(act) return act.ecDest and 1 + .18 / duree(act) or 1 end
function M.frame(act, p, pose, w, now, envoyer)
	local a = act.anim
	if not ok(a) then return pose, w end
	local r = act.ecR
	if not act.ecDest and r and now - r.t0 < r.p.T then pose, w = r.p.pose(now - r.t0), 1 end
	local t = tClip(a, p)
	local dest = t >= (DEBUT[a.epeeCourte] or .56) and (act.ecCible and act.ecCible() or act.grReseau) or nil
	if dest and not AXES[dest] then dest = nil end
	if dest ~= act.ecDest then
		if dest then
			local suiv = CR.timing("ArmingSword", "light").total
			local T = math.max(finChaine(a) - p, 0) * duree(act) + ARME / EC.duree(dest) * suiv
			local E = etat(act, now)
			act.ecR = { t0 = now, p = EC.passage(E, dest, ARME, T) }
			if envoyer then envoyer(dest) end
		else act.ecR = nil end
		act.ecDest = dest
	end
	if dest then return act.ecR.p.pose(now - act.ecR.t0), 1 end
	return pose, w
end
return M
