# Épée d'armes (épée courte)

Reprise de zéro le 28/12, une étape à la fois. Référence : le Centurion de For Honor. L'ancien travail (26 au 28/12) est au commit 4f42f1f.

## Étape 1 : posture de repos, épée en main (28/12) — EN JEU

- Poing droit à la hanche, coude près du flanc, lame vers l'adversaire à 40°, poing gauche prêt à la poitrine, pied gauche devant. Images prises en jeu : `posture_profil.jpg`, `posture_face.jpg`.
- Référence regardée : vidéo YouTube `89djK-UJUHU`, à 16,4 s, 18,9 s et 37,8 s.
- `ReplicatedStorage.Combat.EpeePosture` (nouveau) remplace `dir_ArmingSword_tenue` ; une ligne à la fin de `CombatAnims`.
- `CombatData.ArmingSword` : `tenueDelai` 0,06 (0,2), `tenueEntree` 0,35 (0,3), `tenueTient = true`.
- `CombatClient` : avec `tenueTient`, la posture reste dessous pendant un coup ou la garde. Avant, le perso se redressait pieds joints pendant 0,4 s avant d'y revenir.
- Mesures en jeu (poses relevées à 60 images/s) : poignet 21° ; marche, arrêt, course et arrêt de course : aucun saut ; bouclier : aucun contact avec l'épée.
- Restes : corrigés à l'étape 2.
- Retour en arrière : retirer la ligne `EpeePosture` de `CombatAnims` et `tenueTient` de `CombatData`.

### Deuxième passe (28/12)

- Bras gauche : l'avant-bras barrait le ventre ; le poing est maintenant devant la poitrine, coude au flanc, avant-bras vers l'adversaire.
- Vie : boucle de 9,6 s (`vie.py`), deux respirations, poids qui passe d'une jambe à l'autre, prise qui se resserre une fois. La pointe bouge de 0,39 stud au plus, la tête de 0,12.
- Appuis : plus bas et plus longs (bassin -0,37 au lieu de -0,32), genou avant plus chargé.
- Mesures : poignet 28° au plus, aucun contact, pieds immobiles dans la boucle. En jeu, 10 s à l'arrêt, marche, course, X : un seul petit écart (coude gauche, 14°, au dégainé).

## Étape 2 : garde, marche, coups, dégainé, bouclier à une main (28/12) — EN JEU

- Garde : trois gardes à une main (`planche_garde.jpg`), avec exactement les pieds de la posture. Jambes à l'entrée et à la sortie : 1° au plus par image (28 à 33° avant). `Locomotion.dejaPlantes15` : sur sol plat, la reprise des appuis ne touche plus aux pieds déjà posés.
- Marche : une main, lame basse, bras gauche libre.
- Coups droite, gauche, haut, estoc, deux clics : tous à une main (`planche_*.jpg`, poses relevées en jeu). Dégâts et durées inchangés.
- Dégainé : coude gauche 5° au plus par image (22° avant).
- Bouclier : porté devant la poitrine au repos et en marche (`bouclier.jpg`), bras gauche redessiné pour les gardes et les coups.
- Suivent aussi : F, esquives, feinte, coup bloqué, coup paré, blocage et parade.
- Portée mesurée (centre à centre, cible immobile) : droite 5,2 (5,2), gauche 5,2 (5,2), haut 5,5 (4,7 avant), estoc 6,1. Marge de touche réduite dans `EpeeCourteCle` (`rayonTouche`) pour compenser le bras plus long.
- Non repris de l'ancien travail : course, saut en courant, technique E, sons, bond avant.
- Studio : `ReplicatedStorage.Combat` (EpeeCourteCle, Courbes, Bouclier, Chocs, Relatifs), `CombatClient` (EpeeCourteRaccords, RaccordDoux), et des lignes dans CombatClient, CombatServer, Locomotion, GardesAxesR15, CombatAnims.
- Retour en arrière : `ServerStorage.Sauvegardes.avant_garde_une_main_20261228` (posture seule).

### Retouches (28/12, soir)

- Garde droite redessinée : main haute, lame ouverte vers la droite. Elle ne ressemble plus au repos. Coup droit, passages, bouclier et réactions aux chocs recalculés avec elle.
- Coup du haut : la lame tombe dans l'axe du corps. De très près (moins de 3,3 studs), il touche une cible décalée de 1 stud à gauche ou à droite (`rayonPres`, lu par `CombatServer`).
- Portée mesurée : droite, gauche et haut 5,2 ; estoc 6,1. Dégâts inchangés (12,4).
- Arrêt de course (`planche_arret_course.jpg`) : `Locomotion.suitJambes`. Les jambes partent de leur pose et de leur vitesse affichées et rejoignent le freinage sur un ressort. 7 arrêts mesurés : plus aucun saut (20 à 29° par image avant). Vaut pour toutes les armes, vérifié aussi à la rapière.
- Saut retiré : `CombatData.SAUT = false` (remettre `true` pour le récupérer). Espace enjambe toujours un muret et relève le personnage accroupi.
- Restes : course et marche accroupie encore d'avant, garde en marche et défense à revoir (voir la roadmap).
