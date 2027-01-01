# V20 : retour à la marche et à la course travaillées ensemble (V10 à V19)

Statut au 1er janvier 2027. Sauvegarde dans la place : `ServerStorage.Sauvegardes.avant_retour_course_20270101`.

- Une autre marche et une autre course (`Combat.TLDApprovedGaits`) jouaient à mains nues, sur sol plat et hors garde, avec des vitesses baissées et le sprint coupé. Le module reste en place, éteint.
- Attributs de `Combat.Locomotion` : `TLD_NewGaits = false`, `TLD_SprintEnabled = true`. Pour remettre la version remplacée : `true` et `false`.
- Épée d'armes sur les marches et les pentes : `CombatClient.RaccordDoux` (ressort contre les sauts de pose) enfonçait les pieds dans les marches. Il laisse maintenant les jambes à `AppuisV8` tant que le relief est actif.

| Mesure | Avant | Maintenant |
|---|---|---|
| Mains nues : marche / vitesse de pointe | 5,3 / 14,3 (calculé) | 6,0 / 20,5 (mesuré, bonus de classe compris) |
| Épée d'armes, escalier de 0,5, montée : images dans une marche | 54 sur 419 | 0 sur 418 |
| Épée d'armes, marches de 0,71, montée | 21 sur 198 | 4 sur 396 |
| Épée d'armes, marches de 0,71, descente | 18 sur 198 | 0 sur 396 |

Gardés : pas en garde de l'épée d'armes, de la rapière et de la grande épée, départ et freinage de course du 26 au 28/12. Non vérifié à deux joueurs ni dans un vrai match.
