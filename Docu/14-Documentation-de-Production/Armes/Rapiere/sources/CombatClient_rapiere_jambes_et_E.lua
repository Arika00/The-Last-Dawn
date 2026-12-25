-- Extraits de StarterPlayerScripts.CombatClient (place 010, 25/12/2026) : jambes de la rapière et technique E.

-- 1) TECHNIQUE E (remplace esquiveBuste + contrePointe)
require(Combat:WaitForChild("TechniqueA")).TECHNIQUES.Rapier = function(c)
	-- (mêmes refus qu'avant : étourdi, coup en cours, accroupi, en l'air, statuts, endurance, recharge du pas de côté)
	local Ct = require(script:WaitForChild("Contournement"))
	local s = Ct.cote(r, Loco.wantDir, me.gdir)
	remote:FireServer("Sidestep", "dashGarde_" .. s .. "_0")
	playAnim(c, s < 0 and "dir_Rapier_contourne_G" or "dir_Rapier_contourne_D")
	local cible = (me.guard and me.lockTarget) or findLockTarget(r)
	Ct.start(me, MotionL, r, h, s, cible)
	task.delay(Ct.DUREE + 0.015, function()
		local axe = me.gdir
		me.gdir = (s < 0) and "GAUCHE" or "DROITE"
		me.animForce = (s < 0) and "dir_Rapier_pointe_G" or "dir_Rapier_pointe_D"
		startAttack("light")
		me.animForce = nil
		me.gdir = axe
		if me.busyKind == "attack" then startAttack("light") end -- second estoc mis en attente (RapiereRaccords)
	end)
end
-- boucle Heartbeat, après updateLockAndDir :
if me.contour then myAim = require(script.Contournement).frame(me, MotionL, r, now, dt) or myAim end
-- orientation, avant le cas « attack » :
elseif me.contour and now < me.contour.t0 + me.contour.dur then
	Loco.turnToward(r, myAim, dt, 30, 1800)
-- updateLockAndDir : hors garde, la caméra suit aussi l'adversaire contourné (local suivi = me.contour and me.contour.cible)

-- 2) JAMBES : pendant un geste de la rapière, les jambes restent celles de Blender (avant : 10 % dès 1,5 stud/s)
if s.action and (s.action.anim.weaponType == "Rapier" or s.action.anim.feinteRapiere) then legKeepAct = 1 end

-- 3) JAMBES : au départ d'un geste, bassin et jambes partent de la pose affichée et rejoignent le geste en 0,14 s
local jambes0, jambesK = nil, 1
do
	local ac = s.action
	if ac and ac.anim.weaponType == "Rapier" and not ac.anim.dePose and not ac.rrPrev and actPose and s.poseAff then
		if not ac.jambes0 then
			ac.jambes0 = {}
			for jn in pairs(LEG_JOINTS) do ac.jambes0[jn] = s.poseAff[jn] end
		end
		local u = math.clamp((now - ac.start) / 0.14, 0, 1)
		if u < 1 then jambes0, jambesK = ac.jambes0, u * u * (3 - 2 * u) end
	end
end
-- dans la boucle des articulations, après le mélange du geste :
if jambes0 and jambes0[name] then cf = jambes0[name]:Lerp(actPose[name], jambesK) end

-- 4) POSTURE ARQUÉE PRÊTE SOUS LES GESTES (tenue de base, holdLegsDoux) : relâcher la garde pendant un coup ne tend plus les jambes
local gesteR = s.action and s.action.anim.weaponType == "Rapier"
if gesteR then s.hLegGeste = now end
local tenir = arret or (now - (s.hLegGeste or -9) < 0.45 and hum.MoveDirection.Magnitude < 0.1)
s.hLegLin = gesteR and 1 or math.clamp((s.hLegLin or 0) + (tenir and dt / 0.6 or -dt / w.holdLegsDoux), 0, 1)
-- (et le raccord du point 3 dure maintenant 0,22 s)
