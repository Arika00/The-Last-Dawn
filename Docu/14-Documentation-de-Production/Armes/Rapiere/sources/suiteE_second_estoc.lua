-- Extraits (25/12/2026) : second estoc de la technique E plus vif.
-- CombatConfig.WEAPONS.Rapier
suiteE = { chainAt = 0.2, premier = 0.79, duree = 0.51, delai = 1.2 }, -- enchaînement plus tôt après le premier ; second coup joué en 65 % du temps
-- CombatClient.startAttack(kind, axe, outil, precedant, suite) : suite = "E1" / "E2", envoyée au serveur ;
-- un clic pendant le premier estoc garde la suite en attente.
local suiteE = suite and kind == "light" and (CC.WEAPONS[wt] or {}).suiteE
if suiteE and suite == "E1" then T.chainAt = suiteE.chainAt elseif suiteE then slow *= suiteE.duree end
-- CombatServer.startAttack(e, kind, dir, suite) : accordé une seule fois par pas de côté, juste après lui
local sE = suite and kind == "light" and (CC.WEAPONS[wt] or {}).suiteE
if sE and suite == "E1" and now - (e.lastSidestep or -10) < sE.delai and e.suiteE ~= e.lastSidestep then
	e.suiteE, e.suiteE2 = e.lastSidestep, now
	T.chainAt = sE.chainAt
elseif sE and suite == "E2" and now - (e.suiteE2 or -10) < sE.delai then
	e.suiteE2 = nil
	slow *= sE.duree
end

-- ===== 25/12/2026, version « flanc » (le E touche un adversaire qui se défend et qui bouge) =====
-- CombatConfig : suiteE = { chainAt = 0.2, premier = 0.79, duree = 0.51, delai = 1.2, flanc = 45, visee = 30, invincible = 0.25 }
-- CombatServer.startAttack : e.atk.suiteE = réglages (coup accordé), e.atk.premierE = premier estoc
-- CombatServer.resolveHit, après le verdict de garde :
if a.premierE and e.evadePos and verdict ~= "hit" then
	local av, ap = (e.evadePos - tRoot.Position) * Vector3.new(1, 0, 1), toAtk
	if av.Magnitude > 0.5 and ap.Magnitude > 0.5 and av.Unit:Dot(ap.Unit) <= math.cos(math.rad(a.suiteE.flanc)) then verdict = "hit" end
end
-- CombatServer.sweep : la pointe suit la cible la plus proche, si elle est déjà à moins de « visee » degrés de l'axe
-- CombatServer "Sidestep" (a2 = "E") : iframesUntil = now + suiteE.invincible (au lieu de 0,07)
-- CombatClient, TECHNIQUES.Rapier : sans cible devant la caméra, prend l'adversaire le plus proche (joueur ou PNJ « Hostile ») à moins de 11 studs

-- ===== 25/12/2026, coups normaux ralentis : le E garde son rythme =====
-- « E1 » : slow *= suiteE.premier (client et serveur), en plus de T.chainAt = suiteE.chainAt
-- RapiereRaccords.queue : act.rrCutVoulu = point d'enchaînement réel (me.cancelAt) ; frame : rrCut le suit
