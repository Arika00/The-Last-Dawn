-- Extraits (25/12/2026) : second estoc de la technique E plus vif.
-- CombatConfig.WEAPONS.Rapier
suiteE = { chainAt = 0.2, duree = 0.65, delai = 1.2 }, -- enchaînement plus tôt après le premier ; second coup joué en 65 % du temps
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
