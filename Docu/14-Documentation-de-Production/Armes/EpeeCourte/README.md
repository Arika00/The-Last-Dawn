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

## Gardes refaites et E remis (02/01/2027)

- Les gardes du 28/12 ont été refusées : main écartée, lame verticale comme une bougie, bras gauche en barre devant le ventre.
- Référence relue image par image (vidéo `89djK-UJUHU`) : droite à 40,0 et 68,0 s, gauche à 120,5 et 121,0 s, haut à 57,0 et 80,7 s. Le Centurion garde les coudes rentrés et le poing gauche haut ; c'est l'épaule qui s'avance et la lame qui change d'angle.
- Droite : main contre le flanc, lame vers l'adversaire, épaule gauche devant. Gauche : buste tourné, épaule droite devant, lame en travers vers la gauche. Haut : main au-dessus du front, lame couchée vers l'arrière, prête à tomber (`planche_garde.jpg`). Bassin et pieds inchangés.
- Recalculés sur ces gardes : droite, gauche, haut, deux clics, les passages entre gardes, les retours de coup, tous les enchaînements, le bras du bouclier, les coups bloqués et parés (`suite31.sh`).
- E : version du 26/12 (direct du gauche qui ouvre la garde, puis taille montante de la hanche droite à l'épaule gauche), `planche_e.jpg`. Mêmes réglages qu'avant : 3 puis 18 de dégâts, recharge 4 s. Coupé avec le bouclier, comme avant. Essai sur le bot à 3,8 studs : les deux touchent ; à 5,5 studs, seulement la taille.
- Mesures en jeu, degrés par image au plus : changement d'axe 12 (bras), entrée et sortie de garde 21, pas en garde 9, trois coups 29. 66 coups au hasard en 45 s : un seul à-coup (20°). Avec le bouclier : axes 10, 15 s de coups au hasard : un à-coup (36°).
- Portée des coups légers : droite et haut touchent à 5,3 studs, gauche à 5,0. Dégâts et durées non modifiés.
- Calcul : poignet 27° au plus en garde ; coup encaissé en garde haute et esquive à droite, jusqu'à 59° un court instant.
- Restes : ces deux poignets ; E avec le bouclier.
- Retour en arrière : `ServerStorage.Sauvegardes.avant_E_et_gardes_20270102`.

## Coude gauche, buste et déplacements (02/01/2027)

- Estoc : le bras gauche pendait, tendu, pendant la frappe. Il pointe maintenant l'adversaire à l'armement, puis le coude tire en arrière, poing à la hanche (`estoc_avant.jpg`, `estoc_apres.jpg`, `planche_estoc.jpg`). À-coup du bras gauche : 5,9° au lieu de 12 pour le premier dessin (`estopt.py`).
- Pas en garde : le coude était figé (109 à 116°). Il s'ouvre et se referme avec les pas (90 à 125°), `planche_pas_garde.jpg`.
- Marche épée en main : le bras libre balance depuis l'épaule.
- Buste : en pas de côté à droite il se détournait à -63° ; il reste entre -47 et -35 (garde : -37). Jusqu'à -55 sur les inversions rapides.
- Pas en garde, huit directions et inversions : les pieds ne se croisent jamais (écart 0,60 au moins), glisse médiane 0,1 à 0,4 stud/s.
- Accroupi : descendre, avancer, côté, reculer, se relever. Au demi-tour accroupi, un pied passait devant l'autre (écart 0,18) ; 0,49 maintenant.
- Outil commun à toutes les armes : `../_Commun/README.md`.
- Restes : coup de pied, genou plié à 150° et cheville à 90° ; deux clics, cou à 79°.

## Coup droit refait (02/01/2027)

- Avant : le bras montait tout droit, lame haute et loin du corps, buste presque vertical à l'impact.
- Référence relue image par image (vidéo `89djK-UJUHU`, 104,0 à 105,3 s) : le Centurion descend d'abord la main à la hanche et se tasse, la lame remonte contre l'épaule, le coude part devant, puis tout le buste se jette dans la taille.
- Maintenant (`planche_droite.jpg`) : main à la hanche et buste fermé (0,06 à 0,16 s), lame couchée derrière l'épaule (0,36 s), contact à 0,45 s buste penché de 30 à 35°, lame à plat vers la gauche, bras gauche jeté en arrière pour l'équilibre, courte tenue, retour en garde.
- Ordre des départs : bassin 0,37 s, buste 0,39, main 0,42, pointe 0,43. La pointe est la plus rapide au contact (105 studs/s ; 81 avant).
- Calcul : poignet 27° au plus, tranchant à moins de 10° de la trajectoire de 0,38 à 0,50 s, à-coup 7° par image, aucun contact lame ou main contre le corps.
- Recalculés : enchaînements, retours, bras du bouclier, coup bloqué et paré qui concernent la droite (`suite_droit.py`, `bgd.py`). Gauche, haut, estoc et E inchangés.
- Durée, dégâts et fenêtre de frappe non modifiés.
- Mis en jeu le 02/01/2027 (sauvegarde `ServerStorage.Sauvegardes.avant_coup_droit_20270102`). Poses relevées en jeu, bouclier au bras : `planche_droite_jeu.jpg`.
- Mesures en jeu, degrés par image. Coup seul : à-coup 7, poignet 28. Enchaînements droite, gauche, haut : à-coup 10 au plus, poignet 37. 51 coups au hasard en 40 s : 19 au plus, poignet 44. Avec le bouclier : mêmes valeurs, aucun contact avec les jambes. Bloqué et paré : 21 au plus, à l'instant du choc.
- Cou : il tournait jusqu'à 88° quand la droite s'enchaînait. `CorpsPropre` le limite à 74° pour cette arme.
- **Portée** : la droite touche à 5,6 studs (5,3 avant), rate à 5,9. Dégâts inchangés.
- Aucune erreur dans la console.
- Restes : droite puis E, poignet à 63° pendant un quart de seconde. Image 3D coupée dans Studio pendant ces essais : rien n'a été vu à l'écran du jeu, seulement mesuré et redessiné.

## Coup droit, deuxième dessin (02/01/2027, soir)

Auto-critique du premier : 74/100. Il ressemblait au coup du haut, s'arrêtait en haut, partait mollement, le bras gauche passait devant la tête, et la portée avait augmenté.

| | Premier dessin | Maintenant |
|---|---|---|
| Angle de coupe à l'impact (0 = vertical) | 24° | 51 à 62° |
| Creux de vitesse de la pointe à l'armé | 7 studs/s | 14 |
| Descente du bassin au départ | 0,2 stud | 0,37 |
| Portée sur le bot | 5,6 | 5,2 à 5,4 |
| Droite puis E, poignet en jeu | 63° | 29° |

- La lame ne passe plus par-dessus la tête : elle monte, se couche derrière l'épaule droite et revient par la droite en une seule boucle. Coude haut devant à l'armé, resserré pendant la coupe.
- Bras gauche bas et en arrière à la frappe. Fin : main devant la hanche gauche, lame dégagée.
- Mesures en jeu : à-coup 9 (coup seul), 14 au plus en enchaînement, poignet 36, cou 71. 51 coups au hasard : 19 au plus (un pied), poignet 53 pendant 10 images. Dégâts inchangés (12,2 sur le bot).
- Planches : `planche_droite.jpg` (dessin), `planche_droite_jeu.jpg` (poses jouées, vues dans l'arène).
- Calcul : `bras.c` impose le coude haut entre 0,25 et 0,36 s puis le resserre ; `reach.py` donne portée, angle et creux de vitesse.
- Restes : gauche puis droite avec le bouclier, il entre de 0,12 stud dans le buste pendant 12 images ; coup paré, un à-coup de 25° à la main à l'instant du choc.
- Retour en arrière : `ServerStorage.Sauvegardes.avant_coup_droit_v2_20270102`.

## Coup droit, troisième passe (02/01/2027, nuit)

- Armé : la lame ne s'arrête plus avant de frapper. Creux de vitesse de la pointe : 22 studs/s (7 au premier dessin, 14 au deuxième).
- Pieds (`CorpsPropre`, bloc « 2 bis ») : pendant la fente, le pied droit reste planté dans le sol, puis il fait un vrai pas de 0,24 s pour rejoindre la garde. Le pied gauche se pose où il doit finir : 0,05 stud d'écart entre la pose et la fin.
- Enchaînements vers la droite : le raccord entre dans le geste à 0,20 s au lieu de 0,28 s (`ARMES` dans `EpeeCourteRaccords`, `IN` dans `pass_cc.py`). L'avant-bras ne se retourne plus.
- Coup paré ou bloqué (`ELAN` dans `EpeeCourteCle.choc`) : la vitesse du geste s'éteint sur 0,13 s (0,085 s bloqué) au lieu de tomber à zéro d'un coup. Réaction courte : le rebond garde son temps, c'est le retour qui raccourcit.
- Mesures en jeu, changement de vitesse par image : coup seul 11° ; main au moment du parer 10 à 19° (29° avant le dernier réglage), à l'image du choc seulement ; jambes 5 à 9°. Poignet 45° au plus, atteint au parer.
- Portée : touche à tout coup jusqu'à 5,2 studs, une fois sur deux à 5,3, rate à 5,5. Dégâts (12,2) et durée inchangés.

## Pied arrière et chevilles des trois coups (02/01/2027, `planche_pied_arriere.jpg`)

- Coups gauche et haut : même appui que le coup droit (`fente` dans `coups9.py`, `FENTE` dans `CorpsPropre`). Le pied droit glissait d'un stud avec le corps ; il reste planté (moins de 0,1 stud), puis rejoint la garde d'un vrai pas. Le pied gauche partait trop loin et revenait de 0,45 stud ; il se pose là où il reste (0,05).
- Cheville droite : pendant la fente et le pas, le talon se lève plus tôt (`cp.chev`). Pliure 44 à 45° au plus (51), rotation complète 53° au plus après un parer (61).
- Poignet : un coup enchaîné paré très tôt pouvait le plier à 91°. Limité en douceur au-delà de 46° : 54° au pire sur 3 minutes de coups au hasard.
- Bras, lame, dégâts et durée inchangés. Portée mesurée : droite et haut 5,2 ; gauche 5,1.
- Marche et course avec l'épée : comme avant.
- Reste, pour la reprise des coups gauche et haut : avant-bras gauche qui saute quand le coup gauche est paré (16 à 32° par image, jusqu'à 46° en enchaînement) ; main droite qui saute quand le coup haut est paré à 0,42-0,43 s.
