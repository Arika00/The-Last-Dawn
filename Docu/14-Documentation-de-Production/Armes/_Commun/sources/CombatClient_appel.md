# Appels ajoutés (02/01/2027)

`CombatClient`, boucle `RunService.Stepped` :
- avant `breathUndo` : `require(script.CorpsPropre).reset(s, jb)`
- juste avant l'enregistrement de `s.poseAff` : `require(script.CorpsPropre).apply(char, s, j, now, dt, { sol, bras, libre, garde })`
- `piedSeul` / `piedJ` : coup de pied commun, bras rendus à la garde (`GardesAxesR15.apply` et `HachesX.apply` reçoivent un poids de coup nul, puis bassin, buste, tête et jambes du coup sont remis).

`Locomotion.jambesArquees` : `lo.cfVu`, relâche `lo.suite`, `lo.pasCoup` et `s.fl` si le personnage bouge de plus de 1,5 stud ou se retourne en une image.
