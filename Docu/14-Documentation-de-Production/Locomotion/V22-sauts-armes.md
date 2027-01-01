# V22 : derniers sauts des bras (haches, goupillon, dagues)

Sauvegarde : `ServerStorage.Sauvegardes.avant_V22_sauts_armes` (Locomotion, CombatClient, RaccordDoux, GardesAxesR15, HachesX, GoupillonX).

| Arme | Cause | Correction |
|---|---|---|
| Dagues | Une réaction à un coup reçu (`react_*`) remettait les bras à zéro en une image : main gauche 79 à 92° | Elle part de la pose affichée (22° au plus) |
| Dagues | La posture de garde transparaissait sur le buste et la tête pendant la course (21 à 28°) | Effacée par `s.buste21`, comme la posture d'attente |
| Haches | L'avant-bras gauche hésitait avec la vitesse autour de 0,5 stud/s, et revenait trop vite à l'arrêt | `HachesX` : cible à deux positions, retour plus lent |
| Goupillon | Le clip de départ à mains nues lance le bras gauche vers 0,9 s | `departDoux` : 9° par image pendant 1,3 s, limite relâchée jusqu'à 1,7 s |

`CombatClient.raccordArmes` applique le raccord de l'épée courte (`RaccordDoux`) au buste, à la tête et aux bras des dagues, haches, goupillon et arc.
Les coups, le dégainé et la charge ne sont pas touchés. Pour les haches, la garde non plus.
