# V21 : départs de course avec une arme, course aux dagues

Sauvegarde : `ServerStorage.Sauvegardes.avant_courses_armes_20270101` (Locomotion, CombatClient, GardesAxesR15, HachesX).

## À-coups au départ (degrés par image, 60 images/s)

| Arme | Articulation | Avant | Après |
|---|---|---|---|
| Arc | bras droit | 30 | 8 à 9 |
| Doubles haches | avant-bras gauche | 22 à 25 | 9 à 12 |
| Dagues | tête | 25 | 4 (maximum du haut du corps : 6) |
| Goupillon | bras droit | 18 à 26 | 0 (bras tenu) |

- Arc, goupillon, tête et buste des dagues : le clip de départ prenait la main en 0,07 s. `Locomotion.departDoux` repart de la pose affichée et rejoint la course en 0,34 s.
- Doubles haches (`HachesX`) : les jambes sont rendues tout de suite, les bras et les prises en 0,3 s (`idle.kb`).
- Dagues : la posture d'attente (buste penché, tête tournée de 44°) transparaissait sous la course. `CombatClient` l'efface du buste et de la tête pendant la course.

## Course aux dagues

Module `Combat.DaguesCourse` (32 images, fait dans Blender sur les appuis de la course commune), lu par `GardesAxesR15.daggerBase`.
Bras en avant et bas, coudes pliés, lames ouvertes vers l'avant, prise inversée gardée. Jambes et vitesse inchangées.
Aucune lame dans le corps au départ, en course, au demi-tour et à l'arrêt.

## Limites

- Haches : pics isolés à 14 ou 15 au départ, et 12 à 15 à l'arrêt. Goupillon : bras gauche à 18 sur un départ lancé juste après l'avoir sorti.
- Un saut isolé de la main gauche des dagues (79° en une image) vu une fois en enchaînant garde et course ; pas revu sur les cinq courses suivantes.
