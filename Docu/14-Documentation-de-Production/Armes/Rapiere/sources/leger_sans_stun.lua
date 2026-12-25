-- Extraits (25/12/2026) : attaques légères sans étourdissement (toutes les armes, joueurs et PNJ)
-- CombatConfig
C.SANS_STUN = { light = true }
-- CombatServer.resolveHit (coup qui touche)
local sansStun = CC.SANS_STUN ~= nil and CC.SANS_STUN[a.kind] == true
if te and not sansStun and not sousArmure(te) and not SR.flag(tModel, "SuperArmure") then --[[ stunUntil + stopAttack(te, "hit") ]] end
-- "Hit" envoie sansStun en 7e argument
-- CombatClient, "Hit" : si a7 et que la cible frappe ou esquive déjà, son geste continue (hDipT / hDipA : tassement du buste) ;
-- sinon petite animation de coup reçu, que n'importe quel coup remplace. Ni hitStunUntil, ni me.buffered = nil, ni arrêt de l'élan.
-- Technique E : le flanc pris au premier estoc vaut pour le second (e.flancPris, e.flancCible, 0,8 s)
