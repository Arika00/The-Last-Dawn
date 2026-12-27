# Épée courte (Épée d'armes, `ArmingSword`)

Référence : le Centurion de For Honor. Soldat lourd, bas sur ses jambes, lame courte près du corps, poing gauche fermé prêt à frapper.
Règle unique des appuis, pour toute l'arme : **pied gauche devant, pied droit derrière ouvert vers l'extérieur, genoux au-dessus des pieds**. En jeu depuis le 26/12/2026.
Films : `revue/epee_courte_ample.mp4` (passe d'avant : les coups, la course et le saut ont encore changé depuis, voir la section suivante) et `revue/epee_courte_centurion.mp4` (première version Centurion ; gardes, E, deux clics, saut et F y sont toujours à jour). Limite de la référence : seuls des textes ont été trouvés sur le Centurion, aucune image ; la posture est donc une interprétation.

## Ce qui a changé (version Centurion)

| Point | Avant | Maintenant |
| --- | --- | --- |
| Appuis | pied droit devant | pied gauche devant, partout |
| Droite, gauche, haut, milieu | anciens dessins | refaits de zéro : petit pas du pied gauche, talon arrière levé, hanche puis épaule |
| Tranchant pendant la taille | non réglé | dans le sens du mouvement à l'impact : 7° d'écart au plus |
| Milieu (molette), main | lame qui tournait de 27° par image, avant-bras à 69° de la lame | 2° par image, avant-bras à 24° de la lame |
| E | battement, coup d'épaule, taille | direct du gauche, puis taille lourde |
| Deux clics | appuis d'escrime | le poids recule, le pied droit passe devant, taille |
| Repos | presque fixe | le poids passe lentement d'une jambe à l'autre, pieds plantés |
| Marche | bras gauche qui pend | poing gauche prêt, balancement des pas conservé |
| Course | course commune, genou plié deux fois | course propre à l'arme, un pli par foulée (133° au plus), coudes en arrière près du corps, épée basse pointée vers l'avant |
| F | jambe gauche | jambe droite (arrière) |
| Prise en garde | épée inclinée de 25° dans le poing | même prise que les gestes |

## Version ample (26/12, après trois enregistrements du jeu)

| Point | Avant | Maintenant |
| --- | --- | --- |
| Droite | le buste tourne de 90° | 124° ; la lame part loin derrière l'épaule, fin à gauche derrière la hanche |
| Gauche | le buste tourne de 68° | 100° ; la lame part de derrière le flanc gauche, fin loin à droite |
| Haut | lame au-dessus du front | lame derrière la tête, fin plus basse |
| Milieu | le buste tourne de 77° | 106° ; main tirée derrière la hanche, pas plus long |
| Poignet au repos / en marche / en course | 66° / non relevé / cassé, lame vers l'arrière | 37° / 26 à 38° / 26° au plus |
| Coudes en course | coude gauche écarté sur le côté, bras droit loin du corps | les deux coudes en arrière, près du corps |
| Départ de course | le bras gauche tombait en une image puis remontait | il passe directement du repos à la course |
| Clic en fin de coup | jusqu'à 1,2 stud de saut de la pointe en une image | 0 saut sur 39 enchaînements arme basse ; 1 petit écart de coude (19°) sur 27 en garde |

Cause des sauts sur un clic tardif : la fin d'un coup se fond déjà dans la tenue ; la suite reprenait d'un coup le plein contrôle de la pose. `EpeeCourteRaccords.frame` remonte
maintenant ce poids en 0,12 s, la suite part de la lame affichée (et non du retour qu'elle remplace), et `CombatClient` lâche la pose de départ quand un coup s'enchaîne.

Le milieu garde un départ très sec du coude droit (19 à 20° d'accélération sur une image à l'extension) : c'est la vitesse de l'estoc, pas une coupure.

## Refonte des trois coups et de la course (27/12) — EN JEU

Installée dans Studio le 27/12 au soir. Images, film et fichier Blender : `revue/refonte/`. Sources : `sources/blender/refonte/`.

| Coup | Geste | Portée dans Blender (version en jeu) | Pic de vitesse de la pointe |
| --- | --- | --- | --- |
| Droite | taille diagonale, haut droit vers bas gauche | 4,88 (4,77) | 0,458 s |
| Gauche | revers des côtes basses au haut du torse | 4,66 (4,59) | 0,425 s |
| Haut | abattage dans l'axe, coude sous la main | 4,91 (4,87) | 0,454 s |

Durée 0,90 s et fenêtre de dégâts 0,36-0,51 s inchangées. Pendant le coup : poignet 20° au plus, tranchant à moins de 12° de la trajectoire de 0,40 à 0,50 s, aucun contact lame ou avant-bras avec le corps, équilibre au-dessus des appuis. Ordre des pics : poids 0,37 s, bassin 0,38, buste 0,40, coude et main 0,42 à 0,45, pointe.

Course : foulée 12 studs au lieu de 9,6 (3 pas/s au lieu de 3,75 à 18 studs/s), bassin plus haut, genou qui se tend à la poussée, épaules qui tournent contre le bassin.

Suite (27/12, soir), film `revue/refonte/enchainements_et_reactions.mp4` :

- **Gardes** (`cc.py`) : poignet gauche 59° -> 21°, droite 47° -> 28°, haut 33° inchangé ; main à la même place, lame un peu plus droite.
- **Enchaînements** (`trans8.py`) : tous les liens recalculés. Lien donné à temps : poignet 28° au plus ; clic très tardif : 40 à 51° pendant 2 à 4 images. Lame dans le corps : 0,08 stud au plus (deux clics vers gauche ou droite).
- **Bouclier** (`bcl_coups.py`, `bcl_liens.py`) : bras gauche refait pour les trois coups.
- **Réactions de l'attaquant** (`chocs8.py`) : calculées depuis la pose à l'instant du choc. Bloqué 0,46 s, paré 0,95 s (étourdi) ou 0,55 s. Vérifiées pour un choc entre 0,375 et 0,505 s : poignet 33° au plus. Coup haut arrêté avant 0,40 s : le bras saute, à borner à l'intégration.

### Intégration et essais en jeu (27/12, soir)

- Modules : `EpeeCourteCourbes`, `EpeeCourteCle`, `EpeeCourteBouclier`, `EpeeCourteChocs` (nouveau) dans `ReplicatedStorage.Combat` ; `CombatClient.EpeeCourteRaccords`. Deux ajouts dans `CombatClient` : `rebondLame` et l'événement `Parry`. `Locomotion` : foulée propre à l'épée courte, phases du saut en course (0,22). `Locomotion.CorpsV9` : pas d'inclinaison de côté au départ.
- Corrigé pendant les essais : garde non tenue, la lame revient au port de repos ; les réactions n'étaient réglées que pour le retour en garde (poignet 79°). Second réglage `r1`, `r2`, tous les chocs de 0,37 à 0,56 s, et réaction affichée tout de suite au lieu d'être mélangée 0,16 s avec le repos. Maximum en jeu : 46°.
- Coups et 21 enchaînements : aucun contact avec le corps, aucun à-coup du bras droit. Clics au hasard : 84 s arme basse, 84 s en garde (poignet 65° une fois), 56 s avec bouclier (86° une fois, changement de coup très tardif), 22 s à 31 images/s.
- Bouclier : aucun contact dans les trois coups ; deux clics, 0,08 stud.
- Course à 18 studs/s, sprint, deux sauts lancés, demi-tours : corps incliné de 8° au plus au départ de côté.
- Portée (cible immobile, au pas de 0,15 stud) : droite et haut entre 6,00 et 6,15 (avant 5,96 et 5,88), gauche entre 5,70 et 5,85 (5,53). Estoc, non modifié, dans la même mesure : 6,15 (5,98). Dégâts 12,4 et durée 0,90 s inchangés.
- Blocages et parades réels contre le bot d'entraînement : la réaction part bien.
- Limites : coup haut arrêté avant 0,40 s, l'avant-bras tourne d'un coup (il touche vers 0,52 s en jeu). Paré à gauche : le bras gauche part un peu vite. Non testé : deux joueurs, sprint avec bouclier.
- Retour en arrière : `ServerStorage.Sauvegardes.avant_epee_refonte`.

## Passes d'après le Centurion en vidéo (27/12) — EN JEU le 28/12

Film `revue/centurion_video/avant_maintenant.mp4`, fichier `epee_centurion.blend`. Sources : `sources/blender/centurion/`.

| | Droite | Gauche | Haut |
| --- | --- | --- | --- |
| Descente de la tête (studs) : en jeu -> passe 3 | 0,20 -> 0,89 | 0,20 -> 0,78 | 0,34 -> 1,21 |
| Buste penché au maximum | 17° -> 40° | 12° -> 36° | 18° -> 48° |
| Rotation du buste | 112° -> 164° | 102° -> 150° | 44° -> 115° |
| Portée dans Blender | 4,88 -> 5,06 | 4,66 -> 4,66 | 4,91 -> 5,10 |

Corps bas jusqu'à 0,66 s environ. Durée 0,90 s, fenêtre 0,36-0,51 s. Poignet 28° au plus dans les coups, 32° dans les enchaînements des trois coups. Aucun contact lame-corps dans les coups ; dans les liens, avant-bras contre buste 0,21 au plus. Gardes : poignet 14°, main à la hanche (droite, gauche). Course : lame basse, épaules +-7,5°.
Notes : passe 1 82, passe 2 86, passe 3 88.

### Passe 4 et mise en jeu (28/12, nuit)

- Estoc, E et deux clics : clips inchangés. Ils partent des anciennes gardes, gardées sous `VD` et `VH` ; le jeu y passe depuis la garde tenue.
- Garde droite recalée : le coude était sur un point instable (retournement de 147° à la moindre esquive). Les gestes relatifs restent à 40° au plus dans Blender.
- Changement de garde : `axes9.py`, poignet 23° au plus (62° avant). Tous les raccords refaits : 54° au plus dans Blender, clics tardifs compris.
- Bouclier refait pour les trois coups, les raccords, le coup de bouclier et la course.
- `RaccordDoux` ne prolonge plus l'élan pendant une réaction : le buste partait 40° trop loin et la pointe passait sous le sol.
- Essais en jeu : 42 combinaisons de gestes (poignet 46° au plus), changements d'axe pendant les coups (37°), réactions garde tenue ou non (37°, pointe à 0,86 stud du sol au moins), course, sprint, deux sauts, bouclier. Clics au hasard : poignet 91° une fois avec bouclier, 79° une fois sans (clics très tardifs).
- Portée (cible immobile) : droite 6,0, gauche 5,7 à 5,85, haut 6,15 à 6,3 ; avant 6,0 à 6,15, 5,7 à 5,85, 6,0 à 6,15. Dégâts 12,4.
- Restes : lame contre jambe 0,09 au retour de la droite ; épée contre avant-bras gauche 0,16 avec bouclier ; à-coup du bras gauche (61 à 64°) deux fois avec bouclier. Non testé : deux joueurs, 30 images/s, course avec bouclier.
- Retour en arrière : `ServerStorage.Sauvegardes.avant_centurion_video`.

## Revue face au Centurion en vidéo (27/12, 22 h 30)

Première fois que la référence est regardée en vidéo (avant : textes seulement). Vidéos YouTube `89djK-UJUHU` (coups, 19,1 à 21,7 s) et `NKUGSlmgK48` (course, 365 s). Lecture à l'œil, caméra mobile. Images : `revue/refonte/revue_mes_trois_coups.jpg`, `revue_course.jpg`.

| | Droite | Gauche | Haut | Estoc | E | Deux clics |
| --- | --- | --- | --- | --- | --- | --- |
| Descente de la tête (studs, sur 4,6) | 0,20 | 0,20 | 0,34 | 0,49 | 0,46 | 0,62 |
| Inclinaison max du buste | 17° | 12° | 18° | 23° | 23° | 24° |
| Rotation du buste | 112° | 102° | 44° | 135° | 119° | 169° |

Constat : le corps bouge trop peu dans les trois coups. Centurion : la tête descend d'environ 15 % à un tiers de sa taille, le buste plonge et montre le dos, il reste bas après l'impact. Gauche : lame cachée par le corps de 0,13 à 0,42 s à la caméra du joueur. Gardes : lame à 62-74°, main haute (Centurion : main à la hanche, lame basse vers l'ennemi). Course : lame dressée à 38-60°, roulis 5° (Centurion : lame basse le long de la cuisse, épaules qui roulent). Note revue : 70/100.

## Audit de posture (27/12)

Images : `revue/posture_avant.jpg`, `revue/posture_apres.jpg`. Mesures dans Blender (`posture.py`) : équilibre, genoux, buste, torsion, regard, coudes. Les planches `coup_*.jpg` datent d'avant cette passe. E, estoc et sons non modifiés.

| Coup | Défaut | Avant | Maintenant |
| --- | --- | --- | --- |
| Droite | bras replié à l'impact ; buste couché sur le côté en fin de coup | coude 121° ; 30° | 93° ; 17° |
| Gauche | buste couché ; genou avant qui se bloque au moment du pas | 25° ; genou 4° | 16° ; 31° |
| Haut | jambe avant raide dans le pas ; coude au-dessus de l'épaule ; buste couché | genou 4° ; coude 110° ; 30° | 37° ; 93° ; 16° |
| Deux clics | pied arrière levé avec tout le poids dessus ; bras replié ; buste couché | hors appui de 0,41 stud ; coude 114° ; 37° | dans l'appui de 0,25 ; 89° ; 24° |

Sans défaut dès le départ : genoux dans l'axe des pieds, regard sur la cible, tête à hauteur constante.
Reste : poignet à 59° dans la garde gauche tenue (la pose elle-même, pas le coup).

Raccord corrigé : un coup léger demandé quand le E, les deux clics ou l'estoc étaient presque revenus en garde retournait le coude (jusqu'à 57° en une image, poignet 76°). Le détour de la lame passe maintenant à celui de la tenue (`EpeeCourteCle.passage`).

Portée mesurée en jeu (cible immobile, sans bouclier) : droite 5,96 (avant 5,71), gauche 5,53 (5,62), haut 5,88 (5,90), estoc 5,98 (5,99), deux clics 6,09 (5,99). Dégâts et durées inchangés.
Essais en jeu, clics au hasard : 44 s arme basse et 120 s en garde, 66 s en garde avec bouclier, et 44 s avec bouclier à 34 images/s. Poignet 60° au plus. Non refait : combat complet contre le bot, deux joueurs.
Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_epee_posture`.

## Coup lourd, haut, E, estoc, son (26/12, nuit)

Images : `revue/coup_*.jpg`. Mesures dans Blender (`mes.py`) ; portée mesurée en jeu sur une cible immobile, de dos, sans bouclier, à 0,1 stud près.

| Geste | Avant | Maintenant |
| --- | --- | --- |
| Deux clics | pointe : 11,4 studs parcourus, 64 studs/s ; buste 113° ; armement presque figé | 18,9 studs, 114 studs/s ; buste 163° ; la lame passe dans le dos pendant tout l'armement, le pied droit passe devant, fin accroupie. C'est le plus grand geste de l'arme (droite : 17,4 studs, 99 studs/s) |
| Deux clics, traînée et son | ceux d'un coup léger | grande traînée et son grave |
| Haut | buste 48°, portée 5,1 | fendant avec grand pas : buste 100°, portée 5,9, lame visible à la caméra jusqu'à la fin de la frappe |
| E, seconde partie | taille descendante, proche de la droite | taille montante, de la hanche droite à l'épaule gauche ; les jambes poussent |
| Estoc | portée 6,6 | portée 6,0 ; bras et lame toujours alignés, pas plus court |
| Poignet pendant le coup | E 60°, deux clics 70°, attaque sautée 82°, coup arrière 48° | 20 à 21° partout |
| Son | un sifflement commun à toutes les armes | trois tailles, un lourd, un estoc, calés sur l'instant où la pointe va le plus vite |

Dégâts, durées et `CombatConfig` inchangés. Portée des autres coups : droite 5,7 à 5,9, gauche 5,6 à 5,7 (inchangée), deux clics 6,0.

Sons : `sources/sons/` (`son_epee.py`), module `CombatClient.EpeeCourteSons`. Tant qu'un son n'est pas chargé, l'ancien sifflement joue.
Raccords corrigés : estoc suivi d'un coup léger (le bras se retournait une fois sur quatre), suite changée en plein passage, coup parti en retard.

Essais en jeu à 60 images/s, clics au hasard : 190 s arme basse, 85 s en garde, avec le bouclier 170 s. Poignet 77° au plus. Reste, rarement (2 à 3 fois en 95 s de clics au hasard), un à-coup du coude droit de 30 à 40° quand un E ou deux clics remplace la suite déjà engagée.
Non refait : 30 images/s, deux joueurs, combat complet contre le bot. Les sons n'ont été contrôlés que par leurs mesures (durée, spectre, calage), pas à l'oreille.
Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_epee_lourd_haut_son`.

## Passe « saut, course, poignet, ampleur » (26/12, soir)

Images : `revue/saut_en_courant.jpg`, `course_avant.jpg`, `course_apres.jpg`, `coup_*.jpg`.

| Point | Avant | Maintenant |
| --- | --- | --- |
| Saut en courant | le corps se pliait en deux (buste à 50°) | le pied au sol pousse, la foulée s'envole, réception sur l'autre pied et la course continue ; buste à 6 à 11° en l'air, 26° à la réception |
| Course | coude et poignet mous | bras de coureur, poignet droit (13° au plus sans bouclier), lame portée devant |
| Poignet pendant l'estoc | 51° à l'impact, jusqu'à 85° | 20° au plus, main, avant-bras et lame alignés ; même règle pour les quatre coups |
| Droite, gauche, milieu | | armement plus loin derrière, fin plus loin de l'autre côté, estoc plus long |
| Poignet entre deux coups, clics au hasard | jusqu'à 148°, l'épaule se retournait en une image | 78° au plus, plus aucun retournement |
| Coup donné en changeant de garde au même instant | la lame sautait (coude : 66° en une image) | elle part de là où elle est, 0 saut |

Trois causes corrigées dans `EpeeCourteRaccords` : un coup ralenti par la fatigue transmettait la vitesse de son dessin et non la sienne (`ralentir`) ; le coup attendu recalculait un second détour au lieu de finir le premier (`suite`) ;
un coup léger partait de sa propre garde et non de la garde affichée (`tenue`, `EpeeCourteCle.entre`).

Essais en jeu à 60 images/s, clics au hasard : environ 180 s arme basse, 80 s en garde, et avec le bouclier 80 s en garde et 80 s arme basse. Il reste de petits à-coups (coude gauche et buste au départ de l'estoc, 10 à 20°) et, avec le bouclier, de rares effleurements lame / bouclier (0,07 stud).
Le E et les deux clics n'ont pas été redessinés : leur poignet monte encore à 60 à 70°.
Non refait dans cette passe : 30 images/s, deux joueurs, combat complet contre le bot.

**Portée : elle augmente.** Dégâts, durées et `CombatConfig` inchangés, mais la lame va plus loin. Même essai avant et après (cible immobile, de dos, sans bouclier, à 0,1 stud près) :

| Coup | Avant | Maintenant |
| --- | --- | --- |
| Droite | 5,3 | 5,9 |
| Gauche | 5,3 | 5,7 |
| Haut | 4,5 | 5,1 |
| Milieu | 5,6 | 6,6 |

Ces chiffres ne se comparent pas à ceux du tableau « Valeurs de combat » plus bas, mesurés autrement.
Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_epee_saut_estoc`.

## Mesures en jeu

Poses affichées relevées image par image. Un « saut » : plus de 18° de changement de vitesse en une image. Les arrêts à l'impact ne comptent pas.

| Essai | Résultat |
| --- | --- |
| Quatre coups, E, deux clics, depuis les trois gardes et arme basse | 0 saut, roulis de la lame 14° par image au plus |
| Neuf enchaînements, liens vers E / deux clics / milieu | 0 saut (un écart de 19° sur un lien vers le E) |
| Rafales, feintes, esquives, changements de garde | 0 saut |
| 30 images/s | seulement les arrêts à l'impact et de petits écarts du pied gauche |
| Combat contre le bot, 22 séries | seuls restent les chocs quand mon coup est paré |
| Molette après un vrai brise-garde du bot | réussie, 0 saut |
| Marche, course, demi-tour, freinage | 0 saut du haut du corps ; petits écarts de pied au départ et en virage |
| Lame dans le corps | un seul contact, 0,12 stud au bassin, en combat |
| Rapière, grande épée | gestes d'avant, aucune erreur |
| Deux caméras (`revue/cam_combat.png`, `cam_exploration.png`) | angles relevés en jeu, images refaites dans Blender : droite, gauche et haut se distinguent dès l'armement |

Ces mesures sont celles de la première version Centurion. Pour la version ample, coups, enchaînements, rafales de clics, feintes, course, saut, distances et 45 s de combat contre le bot ont été refaits, et la fenêtre du jeu a été regardée (repos, course, coups).
Le premier pied au départ de course et au demi-tour est corrigé depuis : voir `../../Locomotion/README.md`.

## Défauts trouvés et corrigés pendant les essais

- E, deux clics ou milieu donnés depuis un autre axe : la lame part de la garde tenue et y revient.
- Suite annulée ou refusée (touché, plus de souffle) : la lame revient d'où elle est, elle sautait.
- Coup ralenti par la fatigue : son départ est ralenti aussi.
- Freinage : la lame passe de l'arrière à l'avant sans à-coup.

## Valeurs de combat

Dégâts, durées et vitesses inchangés. Les coups plus amples touchent un peu plus loin. Dernière distance qui touche, sans verrouillage (mesurée tous les 0,1 à 0,2 stud) :

| Coup | Avant Centurion | Première version Centurion | Version ample |
| --- | --- | --- | --- |
| Droite | 5,2 studs | 5,4 | 5,7 |
| Gauche | 5,15 | 5,4 | 5,5 |
| Haut | 5,25 | 5,2 | 5,4 |
| Milieu | environ 5,65 | 5,5 | 5,7 |

## Fichiers

- `sources/blender/` : `cc.py` (calcul de pose, gardes), `coups_cc.py` (quatre coups), `gestes_cc.py` (E, deux clics, course, arrière), `rel_cc.py` (esquives, F, défense), `pass_cc.py` (enchaînements), `axes_cc.py` (changements de garde), `course_cc.py` (course et saut en courant), `opt_prise.py` et `prises.json` (poignet des coups), `pli3.py` (poignet des raccords), `annule.py` (coups annulés), `camera_cc.py`, `video_cc.py`, `export_cc.py`. Les autres fichiers sont ceux de la version précédente. Utilise `ge_lib.py` et `rendu.py` (dossier GrandeEpee).
- `sources/luau/` : copies exactes des modules `ReplicatedStorage.Combat` et `CombatClient`.
- Branchements : `GardesAxesR15` (clip de garde de l'arme calculé par `EpeeCourteCle.clipAxes`, souffle), `Locomotion` (clips `centurion` et `centurionVite`), `CombatClient` (`runClip`, bras gauche en marche).
- Bouclier : `bcl*.py` et `bcl*.json` (bras du bouclier), `bcl_export.py` ; module `EpeeCourteBouclier.lua`. Modifications de `CombatClient` : `sources/luau/CombatClient_bouclier.diff`.
- Sauvegardes Studio : `ServerStorage.Sauvegardes.avant_centurion`, `avant_centurion_ample` et `avant_bouclier_centurion`.

## Épée + bouclier (26/12)

Mêmes gestes, gardes, marche et course que sans bouclier ; seul le bras gauche change : il tient le bouclier devant le flanc, l'ouvre pour laisser passer la lame, puis le referme.
F est un coup de bouclier dessiné pour chacun des trois axes de garde. Images : `revue/bouclier_*.jpg`.

| Point | Avant | Maintenant |
| --- | --- | --- |
| Sauts sur les coups et les enchaînements | jusqu'à 374 (pointe) | 0 |
| Roulis de la lame | 40 à 45° par image | 18° au plus |
| Lame contre bouclier ou tête | contacts | aucun |
| Droite, gauche (dernière distance qui touche) | 5,4 | 5,5 |
| Haut | 5,1 | 5,2 |
| Milieu | 5,5 | 5,7 |

Dégâts inchangés. Sortir ou ranger l'épée ne fait plus sauter le bouclier.
Restent : six petits mouvements vifs du bouclier quand il encaisse ou pare, et un léger contact du bouclier avec la tête (0,12 stud) vu une fois en combat.
Le E reste coupé avec le bouclier.
