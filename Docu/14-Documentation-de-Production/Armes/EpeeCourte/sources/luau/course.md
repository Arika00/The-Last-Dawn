# Course à l'épée d'armes : lignes changées (02/01/2027)

`ReplicatedStorage.Combat.CourseEpee` : nouveau module (`CourseEpee.lua`).

## Combat.Locomotion

1. Après le chargement de l'ancienne capture `swordrun` : `MCF.swordrun = CourseEpee`, sauf si l'attribut `CourseEpee` du module Locomotion vaut `false`.
2. Calage de la phase : `if RC.c.cale then mc.rc = mc.ph9 * RC.n` (image 0 = pose du pied droit).
3. Poids de la course d'arme `mc.rw` : deux filtres à la suite (17 et 17) pour les clips `cale`, au lieu d'un seul (9).

## CombatClient

1. `bclEpee` : en course, le bras du bouclier balance sur les pas (`Loco.phaseCourse`), 10° à l'épaule, 6° au coude.
2. `jambes0` : une attaque lancée en pleine course part de la pose affichée des jambes et du bassin (0,22 s), comme la rapière (`ac.enCourse15`).
