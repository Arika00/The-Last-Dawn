# Épée d'armes (épée courte)

Reprise de zéro le 28/12, une étape à la fois. Référence : le Centurion de For Honor. L'ancien travail (26 au 28/12) est au commit 4f42f1f.

## Étape 1 : posture de repos, épée en main (28/12) — EN JEU

- Poing droit à la hanche, coude près du flanc, lame vers l'adversaire à 40°, poing gauche prêt à la poitrine, pied gauche devant. Boucle de respiration de 4,4 s.
- Référence regardée : vidéo YouTube `89djK-UJUHU`, à 16,4 s, 18,9 s et 37,8 s.
- `ReplicatedStorage.Combat.EpeePosture` (nouveau) remplace `dir_ArmingSword_tenue` ; une ligne à la fin de `CombatAnims`.
- `CombatData.ArmingSword` : `tenueDelai` 0,06 (0,2), `tenueEntree` 0,35 (0,3), `tenueTient = true`.
- `CombatClient` : avec `tenueTient`, la posture reste dessous pendant un coup ou la garde. Avant, le perso se redressait pieds joints pendant 0,4 s avant d'y revenir.
- Mesures en jeu (poses relevées à 60 images/s) : poignet 21° ; marche, arrêt, course et arrêt de course : aucun saut ; bouclier : aucun contact avec l'épée. Images : `posture_en_jeu.png`.
- Restes : à l'entrée et à la sortie de la garde, les jambes sautent (jusqu'à 33° en une image) ; mesuré identique avant cette étape, à corriger avec la garde. La marche, la garde et les coups sont encore les anciens, à deux mains.
- Retour en arrière : retirer la ligne `EpeePosture` de `CombatAnims` et `tenueTient` de `CombatData`.
