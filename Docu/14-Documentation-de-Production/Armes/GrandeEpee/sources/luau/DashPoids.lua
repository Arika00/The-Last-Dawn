-- DashPoids : trois niveaux de dash selon le poids (partagé client / serveur). Tout se règle ici.
-- Le niveau vient de l'arme tenue (PoidsConfig.WEAPON_WEIGHT, ou l'attribut « Poids » de l'objet) ; une armure lourde ajoute un niveau.
-- cote = pas de côté / dash en garde (studs), recul = pas en arrière (studs), temps = durée du déplacement (s), attente = délai entre deux
-- dashs (s), roulade = part de la distance de roulade ; rouladeLourde = toujours la roulade lente.
local D={}
D.NIVEAUX={
 leger={cote=4,   recul=5, temps=.34, attente=.80, roulade=1},                        -- rapière, dagues, arc, mains nues (l'ancien dash)
 moyen={cote=3.2, recul=4, temps=.38, attente=.95, roulade=.85},                      -- épée d'armes, haches, lance, fléau, bâton
 lourd={cote=2.4, recul=3, temps=.44, attente=1.15, roulade=.7, rouladeLourde=true},  -- grande épée, marteau
}
D.MOYEN, D.LOURD = 1.9, 3.4 -- kg de l'arme tenue à partir desquels le dash devient moyen, puis lourd
D.ARMURE = 12               -- kg d'armure portée : le dash passe au niveau au-dessus
local ORDRE={"leger","moyen","lourd"}
local PR=require(game:GetService("ReplicatedStorage"):WaitForChild("Poids"):WaitForChild("PoidsRules"))
local Players=game:GetService("Players")
function D.niveau(char)
 local t=char and char:FindFirstChildOfClass("Tool")
 local kg=t and PR.itemWeight(t) or 0
 local n=kg>=D.LOURD and 3 or kg>=D.MOYEN and 2 or 1
 local pl=char and Players:GetPlayerFromCharacter(char)
 if pl and n<3 then
  local armure=0
  for _,o in ipairs(PR.equipped(pl)) do if PR.ARMOR[o:GetAttribute("Emplacement") or ""] then armure+=PR.itemWeight(o) end end
  if armure>=D.ARMURE then n+=1 end
 end
 return D.NIVEAUX[ORDRE[n]],ORDRE[n]
end
-- lenteur du geste par rapport au dash léger
function D.lenteur(char) return D.niveau(char).temps/D.NIVEAUX.leger.temps end
return D
