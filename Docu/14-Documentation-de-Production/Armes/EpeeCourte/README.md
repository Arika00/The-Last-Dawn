# Épée courte (Épée d'armes, `ArmingSword`)

Référence : le Centurion de For Honor. Soldat lourd, bas sur ses jambes, lame courte près du corps, poing gauche fermé prêt à frapper.
Règle unique des appuis, pour toute l'arme : **pied gauche devant, pied droit derrière ouvert vers l'extérieur, genoux au-dessus des pieds**. En jeu depuis le 26/12/2026.
Film : `revue/epee_courte_centurion.mp4`. Limite de la référence : seuls des textes ont été trouvés sur le Centurion, aucune image ; la posture est donc une interprétation.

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
| Course | course commune, genou plié deux fois | course propre à l'arme, un pli par foulée (133° au plus), épée basse derrière à droite |
| F | jambe gauche | jambe droite (arrière) |
| Prise en garde | épée inclinée de 25° dans le poing | même prise que les gestes |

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
| Bouclier, rapière, grande épée | gestes d'avant, aucune erreur |
| Deux caméras (`revue/cam_combat.png`, `cam_exploration.png`) | angles relevés en jeu, images refaites dans Blender : droite, gauche et haut se distinguent dès l'armement |

Le rendu 3D de Studio n'était pas visible pendant le travail : l'image a été contrôlée dans Blender, pas dans la fenêtre du jeu.

## Défauts trouvés et corrigés pendant les essais

- E, deux clics ou milieu donnés depuis un autre axe : la lame part de la garde tenue et y revient.
- Suite annulée ou refusée (touché, plus de souffle) : la lame revient d'où elle est, elle sautait.
- Coup ralenti par la fatigue : son départ est ralenti aussi.
- Freinage : la lame passe de l'arrière à l'avant sans à-coup.

## Valeurs de combat

Dégâts, durées et vitesses inchangés. Distance touchée sans verrouillage :

| Coup | Avant | Maintenant |
| --- | --- | --- |
| Droite / gauche / haut | 5,2 / 5,15 / 5,25 studs | 5,4 / 5,4 / 5,2 studs |
| Milieu | environ 5,65 studs | 5,5 studs (raté à 5,8) |

## Fichiers

- `sources/blender/` : `cc.py` (calcul de pose, gardes), `coups_cc.py` (quatre coups), `gestes_cc.py` (E, deux clics, course, arrière), `rel_cc.py` (esquives, F, défense), `pass_cc.py` (enchaînements), `axes_cc.py` (changements de garde), `course_cc.py` (course), `camera_cc.py`, `video_cc.py`, `export_cc.py`. Les autres fichiers sont ceux de la version précédente. Utilise `ge_lib.py` et `rendu.py` (dossier GrandeEpee).
- `sources/luau/` : copies exactes des modules `ReplicatedStorage.Combat` et `CombatClient`.
- Branchements : `GardesAxesR15` (clip de garde de l'arme calculé par `EpeeCourteCle.clipAxes`, souffle), `Locomotion` (clips `centurion` et `centurionVite`), `CombatClient` (`runClip`, bras gauche en marche).
- Sauvegarde Studio d'avant : `ServerStorage.Sauvegardes.avant_centurion`.

Épée + bouclier : garde ses anciens gestes (copies `_BCL`) et sa course, et n'a pas de E.
