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

## Passages entre les gardes (30/12)

- Avant : le passage durait 0,21 s sur une courbe fixe, repartait à l'envers d'un coup si on changeait d'avis, et une troisième garde attendait la fin du passage en cours. Pointes à 25-30° par image au coude et au poignet.
- Maintenant (`EpeeCourteCle.tickAxes`) : chaque partie du corps part de sa position, de sa vitesse et de son accélération du moment. Le buste finit en 0,25 s, le bras en 0,31 s, la lame et le bras gauche en 0,36 s. On peut changer d'axe en route, la lame repart de là où elle est (au plus tous les 0,11 s). L'axe d'attaque et de blocage change toujours tout de suite : seule l'image est plus longue.
- Retour après un coup droite, gauche ou haut (`EpeeCourteRaccords.rendre`) : à 0,68 s du geste, la garde reprend la lame avec sa vitesse et la ramène d'un seul mouvement vers l'axe demandé. Avant, un fondu de 0,08 s la tirait de 60 à 75° en quatre images.
- Coup donné en plein changement de garde : il part de la pose et de la vitesse affichées.
- Bouclier : même mouvement, la face reste debout (elle se couchait en route).
- Mesures en jeu (bras, degrés par image) : passage à l'arrêt 5 à 12 ; retour après un coup 10 à 13 (24 à 26 avant) ; changements enchaînés toutes les 0,09, 0,15 et 0,25 s : 9 à 13. Calcul : poignet 33° au plus, aucun contact de la lame avec le corps.
- Planches : `planche_passages.jpg`, `planche_retour_garde.jpg`, `planche_passages_bouclier.jpg`.
- Dégâts, portée et durée des coups non modifiés.
- Restes : les pas en garde ont encore des à-coups aux genoux et aux chevilles (étape des déplacements).
- Retour en arrière : `ServerStorage.Sauvegardes.avant_passages_gardes_20261230`.

## Pas en garde (30/12)

- Causes des à-coups : le bassin remontait de 0,2 stud dès le premier pas (jambes trop courtes, genou tendu puis relâché d'un coup) ; il se remettait de face puis revenait de profil à l'arrêt ; le pied en l'air remontait d'un coup à chaque arrêt ou demi-tour ; un ressort de sécurité (`RaccordDoux`) décollait les pieds plantés.
- Corrigé : bassin à la hauteur et de profil comme en garde, pas plus longs (2 à 3 par seconde), pieds orientés comme en garde, retour des pieds un par un à l'arrêt.
- Réglages cherchés sur des marches simulées (6 directions, 60 parcours au hasard avec changements et arrêts), puis vérifiés en jeu.
- Mesures en jeu, degrés par image, 8 directions. Genoux en marche établie : 5 à 13, une pointe à 16 (6 à 16 avant). Pendant un changement de direction, un départ ou un arrêt : jambes 18 au plus (30 avant). Montée et descente du bassin : 0,08 à 0,17 stud (0,15 à 0,39 avant).
- Version finale mesurée avec le bouclier ; sans bouclier, mesurée juste avant le dernier réglage (balancement du bassin réduit).
- Autres armes : code non modifié pour elles.
- Détail des lignes : `sources/luau/pas_en_garde.md`. Planche : `planche_pas_en_garde.jpg`.
- Non vérifié : pentes, escaliers, garde + Maj (la touche simulée n'a pas accéléré le personnage).
- Retour en arrière : `ServerStorage.Sauvegardes.avant_pas_garde_epee_20261230` (AppuisV8 et Locomotion).

## Course (02/01/2027)

- Avant : le haut du corps venait d'une vieille capture ; l'épée montait droite devant le visage à chaque foulée, comme une torche, et le buste ne suivait pas nos jambes.
- Maintenant (`CourseEpee`) : les bras sont calculés sur nos propres pas. Main de l'épée à la hanche, balancement court, lame basse pointée vers l'avant et un peu dehors. Bras libre plié, il pompe à l'opposé. Jambes, bassin, buste et tête : ceux de la course commune, non modifiés.
- Bouclier : le bras balance avec les pas ; il restait figé.
- Attaque lancée en pleine course : les jambes partent de leur pose affichée ; le genou arrière sautait de 28° en une image.
- Mesures en jeu, degrés par image. Bras de l'épée en course établie : coude 2 à 8 (14 avant), poignet 4 à 5 (12 avant). Arrêt : coude 9 à 13. Virages, demi-tour, garde levée en courant : 15 au plus aux bras et aux jambes. Calcul : poignet plié de 36° au plus.
- Contacts : aucun, épée et bouclier contre le corps, sur 32 poses relevées (départ, course, arrêt).
- Vitesse, endurance, dégâts et durées non modifiés.
- Planches : `planche_course.jpg` (marche vers course, course, retour à la marche), `planche_course_bouclier.jpg`. Lignes changées : `sources/luau/course.md`.
- Retour en arrière : attribut `CourseEpee = false` sur `Combat.Locomotion`, ou `ServerStorage.Sauvegardes.avant_course_epee_20270102`.

### Finitions de la course (02/01/2027)

- Attaque en course, touche tenue : les jambes restaient à 90 % celles de la marche pendant tout le coup, et le perso se relevait pieds joints avant de repartir. Maintenant les jambes sont celles du saut du début à la fin : appel, fente pied gauche devant, retour à la posture, puis il repart. Genoux 18° par image au plus (29 avant) avec la touche tenue, 13 touche relâchée avec bouclier. Plus aucun pied dans le sol, sauf une image à 0,16 stud. Planches : `planche_attaque_course.jpg`, `planche_attaque_course_bouclier.jpg`.
- Hanche qui sautait de 57° en une image : ce n'était pas un mur. En entraînement, à plus de 32 studs du centre, `TLDLobbyControl` ramène le joueur au point de départ d'un coup. Même essai refait : 18 au plus.
- Cause du saut non amorti : `RaccordDoux` était coupé pour les jambes dès qu'un relief était proche. Il reprend la main au-delà de 26° de changement ou de 30° par image. Vaut aussi pour les autres armes.
- Relief, essayé à pleine vitesse dans les deux sens (pente de 20°, pente de 30°, marches de 0,6 stud) : aucune erreur, genoux 27 au plus (44 avant, dans la descente à 30°). Un pied peut entrer de 0,2 à 0,35 stud dans une arête pendant une à trois images.
- Non vérifié : attaque en course sur une pente, bouclier sur le relief, autres armes après le changement de `RaccordDoux`.
